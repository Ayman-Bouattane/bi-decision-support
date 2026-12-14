"""
export_to_s3.py
Exporte les tables PostgreSQL vers S3 au format CSV
Version corrigée pour WSL2 -> Windows PostgreSQL
"""

import os
import sys
import subprocess
import re
from datetime import datetime
import psycopg2
import pandas as pd
import boto3
from io import StringIO

def get_windows_host_ip():
    """Détecte automatiquement l'IP Windows depuis WSL2"""
    try:
        # Méthode 1 : via ip route (LA BONNE pour votre config !)
        result = subprocess.run(
            ['ip', 'route', 'show'], 
            capture_output=True, 
            text=True,
            timeout=5
        )
        match = re.search(r'default via (\d+\.\d+\.\d+\.\d+)', result.stdout)
        if match:
            ip = match.group(1)
            print(f"✓ IP Windows détectée via ip route : {ip}")
            return ip
    except Exception as e:
        print(f"  Méthode ip route échouée : {e}")
    
    try:
        # Méthode 2 : via /etc/resolv.conf (backup)
        with open('/etc/resolv.conf', 'r') as f:
            for line in f:
                if 'nameserver' in line:
                    ip = line.split()[1]
                    print(f"✓ IP Windows détectée via resolv.conf : {ip}")
                    return ip
    except Exception as e:
        print(f"  Méthode resolv.conf échouée : {e}")
    
    # Fallback : IP par défaut WSL2
    print("⚠ Utilisation de l'IP par défaut 172.17.80.1")
    return '172.17.80.1'

# CONFIGURATION AUTOMATIQUE
WINDOWS_IP = get_windows_host_ip()

DB_CONFIG = {
    'host': WINDOWS_IP,
    'port': 5433,
    'database': 'shopstream',
    'user': 'postgres',
    'password': os.environ['PGPASSWORD'],
    'connect_timeout': 10  # Timeout de 10 secondes
}

S3_CONFIG = {
    'bucket': 'shopstream-datalake-bouattane',
    'region': 'eu-west-3'
}

# Tables à exporter
TABLES = ['users', 'products', 'orders', 'order_items', 'crm_contacts']

def test_postgres_connection():
    """Teste la connexion PostgreSQL avant export"""
    print("\n" + "="*70)
    print("TEST DE CONNEXION POSTGRESQL")
    print("="*70)
    print(f"Host : {DB_CONFIG['host']}")
    print(f"Port : {DB_CONFIG['port']}")
    print(f"Database : {DB_CONFIG['database']}")
    print(f"User : {DB_CONFIG['user']}")
    
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()
        cursor.execute("SELECT version();")
        version = cursor.fetchone()[0]
        print(f"\n✓ CONNEXION RÉUSSIE")
        print(f"  PostgreSQL version : {version[:50]}...")
        conn.close()
        return True
    except psycopg2.OperationalError as e:
        print(f"\n✗ ERREUR DE CONNEXION")
        print(f"  {str(e)}")
        print("\n🔧 SOLUTIONS POSSIBLES :")
        print("  1. Vérifiez que PostgreSQL est démarré sur Windows")
        print("  2. Vérifiez postgresql.conf : listen_addresses = '*'")
        print("  3. Vérifiez pg_hba.conf : ajoutez 'host all all 172.17.0.0/16 md5'")
        print("  4. Ouvrez le pare-feu Windows pour le port 5433")
        print("  5. Redémarrez PostgreSQL après ces changements")
        return False
    except Exception as e:
        print(f"\n✗ ERREUR INATTENDUE : {e}")
        return False

def get_db_connection():
    """Connexion PostgreSQL"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except Exception as e:
        error_msg = f"Erreur de connexion PostgreSQL : {e}"
        raise Exception(error_msg)

def get_s3_client():
    """Client S3"""
    try:
        s3_client = boto3.client('s3', region_name=S3_CONFIG['region'])
        s3_client.head_bucket(Bucket=S3_CONFIG['bucket'])
        return s3_client
    except Exception as e:
        error_msg = f"Erreur de connexion S3 : {e}\nVérifiez votre nom de bucket et vos credentials AWS"
        raise Exception(error_msg)

def export_table_to_s3(table_name, date_partition):
    """
    Exporte une table PostgreSQL vers S3 au format CSV
    """
    print(f"\nExport de la table '{table_name}'...")
    
    conn = get_db_connection()
    
    query = f"SELECT * FROM {table_name}"
    try:
        df = pd.read_sql(query, conn)
        print(f"  ✓ {len(df)} lignes extraites de PostgreSQL")
    except Exception as e:
        print(f"  ✗ Erreur lecture table : {e}")
        conn.close()
        return
    
    conn.close()
    
    if df.empty:
        print(f"  ⚠ Table '{table_name}' vide, pas d'export")
        return
    
    # Conversion en CSV
    csv_buffer = StringIO()
    df.to_csv(csv_buffer, index=False)
    
    # Chemin S3
    s3_key = f"raw/postgres/{table_name}/{date_partition}/{table_name}_{date_partition.replace('-', '')}.csv"
    
    # Upload vers S3
    s3_client = get_s3_client()
    try:
        s3_client.put_object(
            Bucket=S3_CONFIG['bucket'],
            Key=s3_key,
            Body=csv_buffer.getvalue()
        )
        print(f"  ✓ Uploadé vers s3://{S3_CONFIG['bucket']}/{s3_key}")
    except Exception as e:
        print(f"  ✗ Erreur upload S3 : {e}")

def export_events_to_s3(date_partition):
    """Exporte les événements au format JSON"""
    print(f"\nExport de la table 'events'...")
    
    conn = get_db_connection()
    
    query = "SELECT id, user_id, event_type, event_ts, metadata FROM events"
    try:
        df = pd.read_sql(query, conn)
        print(f"  ✓ {len(df)} lignes extraites de PostgreSQL")
    except Exception as e:
        print(f"  ✗ Erreur lecture events : {e}")
        conn.close()
        return
    
    conn.close()
    
    if df.empty:
        print(f"  ⚠ Table 'events' vide, pas d'export")
        return
    
    json_data = df.to_json(orient='records', date_format='iso')
    
    s3_key = f"raw/events/{date_partition}/events_{date_partition.replace('-', '')}.json"
    
    s3_client = get_s3_client()
    try:
        s3_client.put_object(
            Bucket=S3_CONFIG['bucket'],
            Key=s3_key,
            Body=json_data
        )
        print(f"  ✓ Uploadé vers s3://{S3_CONFIG['bucket']}/{s3_key}")
    except Exception as e:
        print(f"  ✗ Erreur upload S3 : {e}")

def main():
    """Point d'entrée principal"""
    print("="*70)
    print("EXPORT POSTGRESQL vers S3")
    print("="*70)
    
    # Test de connexion d'abord
    if not test_postgres_connection():
        print("\n❌ Export annulé : impossible de se connecter à PostgreSQL")
        sys.exit(1)
    
    # Date de partition
    if len(sys.argv) > 1:
        date_partition = sys.argv[1]
    else:
        date_partition = datetime.now().strftime('%Y-%m-%d')
    
    print(f"\n📅 Date de partition : {date_partition}")
    
    try:
        # Export des tables
        for table in TABLES:
            export_table_to_s3(table, date_partition)
        
        # Export des événements
        export_events_to_s3(date_partition)
        
        print("\n" + "="*70)
        print("✅ EXPORT TERMINÉ AVEC SUCCÈS")
        print("="*70)
        print(f"\n🔗 Vérifiez dans S3 : https://s3.console.aws.amazon.com/s3/buckets/{S3_CONFIG['bucket']}")
        
    except Exception as e:
        print(f"\n❌ ERREUR GLOBALE : {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()