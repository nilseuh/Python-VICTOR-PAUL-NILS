# Workshop 5 - Systeme de backup
import json

# lecture du fichier config
f = open("config.json")
config = json.load(f)
f.close()

print(config["destination"])
print(config["fichiers"])
