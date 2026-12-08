# Workshop 5 - Systeme de backup
import json
import os
import shutil

# lecture du fichier config
f = open("config.json")
config = json.load(f)
f.close()

destination = config["destination"]
os.makedirs(destination, exist_ok=True)

for chemin in config["fichiers"]:
    nom = os.path.basename(chemin)
    if os.path.isdir(chemin):
        shutil.copytree(chemin, os.path.join(destination, nom))
    else:
        shutil.copy(chemin, destination)
    print("copie de", chemin, "ok")
