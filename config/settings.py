import os
from dotenv import load_dotenv

# Charger les variables du fichier .env
load_dotenv()

# Configuration MongoDB
MONGO_URI = os.getenv("MONGO_URI")
MONGO_DB = os.getenv("MONGO_DB")