# Workshop 5 - Systeme de backup
import json
import os
import shutil
from datetime import datetime

# lecture du fichier config
try:
    f = open("config.json")
    config = json.load(f)
    f.close()
except FileNotFoundError:
    print("Erreur : config.json introuvable")
    exit()
except json.JSONDecodeError:
    print("Erreur : config.json est mal ecrit")
    exit()

# un dossier par backup avec la date pour pas ecraser les anciens
date = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
destination = os.path.join(config["destination"], date)
os.makedirs(destination, exist_ok=True)

nb_ok = 0
for chemin in config["fichiers"]:
    nom = os.path.basename(chemin)
    try:
        if os.path.isdir(chemin):
            shutil.copytree(chemin, os.path.join(destination, nom))
        else:
            shutil.copy(chemin, destination)
        print("copie de", chemin, "ok")
        nb_ok += 1
    except FileNotFoundError:
        print("Erreur :", chemin, "n'existe pas")
    except PermissionError:
        print("Erreur : pas la permission pour", chemin)

print(nb_ok, "/", len(config["fichiers"]), "elements sauvegardes dans", destination)
