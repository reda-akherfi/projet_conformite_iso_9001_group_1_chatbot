# 1. Partir d'une image Python 3.10 légère
FROM python:3.10-slim

# 2. Définir le répertoire de travail dans le conteneur
WORKDIR /code

# 3. Copier le fichier des dépendances
COPY ./requirements.txt /code/requirements.txt

# 4. Installer les dépendances
RUN pip install --no-cache-dir --upgrade \
    --trusted-host pypi.org \
    --trusted-host files.pythonhosted.org \
    -r /code/requirements.txt

# 5. Copier TOUT le reste du code de l'application (main.py, index_storage/, etc.)
COPY . /code/

# 6. Exposer le port que l'API va utiliser
EXPOSE 8000

# 7. Commande pour lancer l'application (Uvicorn)
#    --host 0.0.0.0 est crucial pour que Docker puisse l'exposer
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]