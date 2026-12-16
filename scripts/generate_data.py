
import random
from datetime import datetime, timedelta
from pymongo import MongoClient
from config.settings import MONGO_URI, MONGO_DB

# Connexion à MongoDB
client = MongoClient(MONGO_URI)
db = client[MONGO_DB]

print("Connexion MongoDB réussie !")

# Générer 200 clients
customers = []

for i in range(1, 11):
    customers.append({
        "customer_id": f"CUST{i:03}",
        "nom": f"Nom{i}",
        "prenom": f"Prenom{i}",
        "email": f"client{i}@gmail.com",
        "telephone": f"060000{i:04}",
        "statut": "actif"
    })

# Générer 300 comptes
accounts = []

for i in range(1, 11):
    accounts.append({
        "account_id": f"ACC{i:03}",
        "customer_id": f"CUST{random.randint(1, 200):03}",
        "numero_compte": f"123456{i:04}",
        "solde": round(random.uniform(1000, 50000), 2),
        "devise": "MAD",
        "statut": "actif"
    })

# Générer 1500 transactions
transactions = []
account_ids = [a["account_id"] for a in accounts]

for i in range(1, 11):
    source = random.choice(account_ids)
    destination = random.choice(account_ids)

    while destination == source:
        destination = random.choice(account_ids)

    transactions.append({
        "transaction_id": f"TRX{i:04}",
        "compte_source": source,
        "compte_destination": destination,
        "montant": round(random.uniform(100, 20000), 2),
        "devise": "MAD",
        "date_transaction": datetime.now() - timedelta(days=random.randint(0, 90)),
        "statut": "effectuee",
        "details": {
            "canal": random.choice(["mobile", "web", "agence"]),
            "device_id": f"DEV{random.randint(1, 100):03}",
            "ip_id": f"IP{random.randint(1, 50):03}"
        }
    })

# Générer 100 alertes
alerts = []

for i in range(1, 11):
    alerts.append({
        "alert_id": f"ALERT{i:03}",
        "account_id": random.choice(account_ids),
        "transaction_id": f"TRX{random.randint(1, 1500):04}",
        "type_alerte": random.choice([
            "transactions_rapides",
            "appareil_partage",
            "montant_suspect"
        ]),
        "score_risque": random.randint(30, 100),
        "niveau": random.choice(["moyen", "eleve", "critique"]),
        "raisons": ["Comportement inhabituel"],
        "date_creation": datetime.now(),
        "statut": "ouverte"
    })

# Insérer les données dans MongoDB
db.customers.insert_many(customers)
db.accounts.insert_many(accounts)
db.transactions.insert_many(transactions)
db.alerts.insert_many(alerts)

# Afficher les résultats
print("\nGénération terminée !")

for collection in ["customers", "accounts", "transactions", "alerts"]:
    print(collection, ":", db[collection].count_documents({}), "documents")

client.close()
