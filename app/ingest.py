# ./app/ingest.py

import os
import pickle
import sys # Pour quitter le script
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import FAISS

# CHEMINS CORRIGÉS POUR DOCKER
# Le Dockerfile a WORKDIR /code, donc le script s'exécute depuis /code
SOURCE_DIR = "/source_documents"     # Volume monté depuis ./source_documents
STORAGE_DIR = "/code/index_storage"  # Sous-dossier de l'app (./app/index_storage)
INDEX_FILE = os.path.join(STORAGE_DIR, "index.faiss")
DOCSTORE_FILE = os.path.join(STORAGE_DIR, "docstore.pkl")

EMBEDDING_MODEL = "paraphrase-multilingual-MiniLM-L12-v2"

def load_documents():
    """Charge les documents PDF depuis le dossier source."""
    print(f"Chargement des documents depuis {SOURCE_DIR}...")
    loader = DirectoryLoader(
        SOURCE_DIR,
        glob="**/*.pdf",
        loader_cls=PyPDFLoader,
        show_progress=True
    )
    documents = loader.load()
    print(f"{len(documents)} documents chargés.")
    return documents

def split_text(documents):
    """Divise les documents en chunks."""
    print("Division des documents en chunks...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_documents(documents)
    print(f"{len(chunks)} chunks créés.")
    return chunks

def create_and_save_index(chunks):
    """Crée l'index FAISS et le sauvegarde sur disque."""
    print(f"Création des embeddings avec le modèle : {EMBEDDING_MODEL}...")
    embeddings = SentenceTransformerEmbeddings(model_name=EMBEDDING_MODEL)
    
    print("Création de l'index FAISS...")
    vectorstore = FAISS.from_documents(chunks, embeddings)
    
    print(f"Sauvegarde de l'index dans {STORAGE_DIR}...")
    vectorstore.save_local(folder_path=STORAGE_DIR, index_name="index")
    
    # Renommer le .pkl pour correspondre à notre CCT
    if os.path.exists(os.path.join(STORAGE_DIR, "index.pkl")):
         os.rename(os.path.join(STORAGE_DIR, "index.pkl"), DOCSTORE_FILE)
         print(f"Docstore renommé en {DOCSTORE_FILE}.")
         
    print("---")
    print("Ingestion terminée avec succès !")
    print(f"Index sauvegardé dans : {INDEX_FILE}")
    print(f"Docstore sauvegardé dans : {DOCSTORE_FILE}")
    print("---")

def main():
    # S'assurer que le dossier de stockage existe
    if not os.path.exists(STORAGE_DIR):
        os.makedirs(STORAGE_DIR)

    # --- LOGIQUE D'AUTOMATISATION AJOUTÉE ---
    # Si l'index existe déjà, ne rien faire et quitter.
    if os.path.exists(INDEX_FILE) and os.path.exists(DOCSTORE_FILE):
        print("L'index FAISS existe déjà. L'ingestion est ignorée.")
        print("Pour forcer la ré-ingestion, supprimez les fichiers dans 'app/index_storage'.")
        sys.exit(0) # Quitte le script avec succès
    # --- FIN DE L'AJOUT ---

    print("Début de la nouvelle ingestion...")
    documents = load_documents()
    chunks = split_text(documents)
    create_and_save_index(chunks)

if __name__ == "__main__":
    main()