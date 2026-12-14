import pandas as pd
from faker import Faker
import random
from collections import defaultdict

fake = Faker('fr_FR')
random.seed(42)
Faker.seed(42)

# Volumes
NB_CLIENTS = 10000
NB_PRODUITS = 500
NB_COMMANDES = 20000
NB_LIGNES = 100000

# ========================================
# CLIENTS (PK unique, email unique)
# ========================================
clients = []
emails_used = set()

for i in range(NB_CLIENTS):
    email = fake.unique.email()  # garantit l’unicité SQL
    clients.append({
        "id_client": i + 1,
        "nom": fake.last_name(),
        "prenom": fake.first_name(),
        "email": email,
        "ville": fake.city(),
        "date_inscription": fake.date_between(start_date='-3y', end_date='today')
    })

df_clients = pd.DataFrame(clients)
df_clients.to_csv("../data/clients.csv", index=False)

# ========================================
# PRODUITS (PK unique)
# ========================================
categories = ["Informatique", "Maison", "Sport", "Mode", "Alimentation"]

produits = []
for i in range(NB_PRODUITS):
    produits.append({
        "id_produit": i + 1,
        "nom_produit": fake.word().capitalize(),
        "categorie": random.choice(categories),
        "prix_unitaire": round(random.uniform(10, 2000), 2)
    })

df_produits = pd.DataFrame(produits)
df_produits.to_csv("../data/produits.csv", index=False)

# Dictionnaire prix produit (cohérence FK + prix)
prix_produits = dict(zip(df_produits.id_produit, df_produits.prix_unitaire))

# ========================================
# COMMANDES (FK valide + montant_total calculé)
# ========================================
commandes = []
for i in range(NB_COMMANDES):
    commandes.append({
        "id_commande": i + 1,
        "id_client": random.randint(1, NB_CLIENTS),
        "date_commande": fake.date_between(start_date='-2y', end_date='today'),
        "montant_total": 0.0  # sera recalculé après les lignes
    })

df_commandes = pd.DataFrame(commandes)

# ========================================
# LIGNES DE COMMANDES
# - FK valides
# - pas de doublon (id_commande, id_produit)
# - prix_unitaire cohérent avec produit
# ========================================
lignes = []
ligne_id = 1
commande_produits = defaultdict(set)
montants = defaultdict(float)

while ligne_id <= NB_LIGNES:
    id_commande = random.randint(1, NB_COMMANDES)
    id_produit = random.randint(1, NB_PRODUITS)

    # éviter doublon produit dans une même commande
    if id_produit in commande_produits[id_commande]:
        continue

    quantite = random.randint(1, 10)
    prix_unitaire = prix_produits[id_produit]

    lignes.append({
        "id_ligne": ligne_id,
        "id_commande": id_commande,
        "id_produit": id_produit,
        "quantite": quantite,
        "prix_unitaire": prix_unitaire
    })

    commande_produits[id_commande].add(id_produit)
    montants[id_commande] += quantite * prix_unitaire
    ligne_id += 1

df_lignes = pd.DataFrame(lignes)
df_lignes.to_csv("../data/lignes_commandes.csv", index=False)

# ========================================
# MISE À JOUR DES MONTANTS DES COMMANDES
# ========================================
df_commandes["montant_total"] = df_commandes["id_commande"].map(
    lambda x: round(montants.get(x, 0.0), 2)
)

df_commandes.to_csv("../data/commandes.csv", index=False)

print("CSV files generated successfully (SQL-consistent).")
