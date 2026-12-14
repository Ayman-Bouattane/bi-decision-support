# ShopStream – Data Engineering TP

Ce projet correspond au TP de mise en place d’un pipeline de données avec **Apache Airflow**.

L’objectif est d’orchestrer un pipeline quotidien permettant :
- l’extraction des données depuis PostgreSQL,
- le stockage des données dans Amazon S3,
- le chargement des données dans Snowflake,
- la préparation des données pour une exploitation analytique.

---

## Environnement utilisé

- OS : Windows + WSL2 (Ubuntu)
- Python : 3.11 (via environnement virtuel)
- Apache Airflow : 2.8
- Base de données : PostgreSQL 18
- Cloud Storage : Amazon S3
- Data Warehouse : Snowflake

> Airflow a été exécuté sous WSL2 pour éviter les problèmes de compatibilité avec Python 3.12 sous Windows.

---

## Structure du projet

ShopStreamTP/
├── airflow/
│ ├── dags/
│ │ └── shopstream_daily_pipeline.py
│ ├── logs/
│ └── venv/
├── scripts/
│ └── export_to_s3.py
├── shopstream_dbt/
└── README.md
---

## Pipeline Airflow

Le DAG `shopstream_daily_pipeline` orchestre les étapes suivantes :

1. Extraction des données PostgreSQL
2. Upload des fichiers CSV vers Amazon S3
3. Attente de la disponibilité des fichiers S3
4. Chargement des données dans Snowflake (staging)
5. Étapes dbt (partiellement implémentées)

> Le DAG s’arrête à l’étape Snowflake en raison de contraintes de temps et de configuration.

---

## Exécution d’Airflow (WSL2)

Les étapes principales sont :

1. Lancement d’Ubuntu via WSL2
2. Activation de l’environnement virtuel Python
3. Initialisation d’Airflow
4. Démarrage du scheduler et du webserver
Remarques

Le code a été modifié par rapport aux scripts fournis initialement

Plusieurs ajustements ont été nécessaires (paths, versions Python, connexions)

Le pipeline n’est pas entièrement finalisé mais fonctionnel jusqu’à l’étape Snowflake

Auteur

Ayman Bouattane

Big Data / 2026

Module : Data Engineering