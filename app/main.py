import os
import redis
from fastapi import FastAPI
from dotenv import load_dotenv

# 1. Charger les variables d'environnement (ex: GOOGLE_API_KEY)
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

# 2. Connexion à Redis
#    Le nom "redis" est crucial : c'est le nom du service 
#    défini dans le docker-compose.yml. Docker s'occupe de la résolution DNS.
try:
    redis_client = redis.Redis(host='redis', port=6379, db=0, decode_responses=True)
    redis_client.ping()
    print("Connecté à Redis avec succès !")
except redis.exceptions.ConnectionError as r:
    print(f"Échec de la connexion à Redis: {r}")
    redis_client = None

# 3. Initialiser FastAPI
app = FastAPI()

# 4. Charger votre index FAISS (au démarrage de l'app)
#    (Assurez-vous que les fichiers sont bien dans ./index_storage/)
try:
    # ... votre code pour charger faiss.read_index(...) ...
    print("Index FAISS chargé en mémoire.")
except Exception as e:
    print(f"Erreur lors du chargement de l'index FAISS: {e}")


# 5. Définir vos endpoints
@app.get("/")
def read_root():
    return {"status": "API du Chatbot de Conformité ISO", "redis_connected": redis_client is not None}

# ...
# @app.post("/api/v1/chat")
# ...