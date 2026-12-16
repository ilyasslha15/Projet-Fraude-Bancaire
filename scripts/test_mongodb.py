from pymongo import MongoClient
from config.settings import MONGO_URI, MONGO_DB

# Connexion à MongoDB
client = MongoClient(MONGO_URI)

# Vérifier la connexion
client.admin.command("ping")

# Sélectionner la base
db = client[MONGO_DB]

print("Connexion MongoDB réussie !")

# Afficher les collections
print("Collections :", db.list_collection_names())

# Afficher le nombre de documents
for collection in db.list_collection_names():
    print(collection, ":", db[collection].count_documents({}), "documents")

client.close()
