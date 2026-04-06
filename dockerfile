FROM python:3.9-slim

# On définit le dossier de travail dans le conteneur
WORKDIR /app

# On copie le fichier des dépendances
COPY requirements.txt .

# On installe les librairies (sans cache pour gagner de la place)
RUN pip install --no-cache-dir -r requirements.txt

# On copie tout le reste du code
COPY . .

# On lance le navigateur
# Note : Il faut lancer le conteneur avec -it pour que l'interface soit interactive
CMD ["python", "navigator.py"]
