import random

nombre = random.randint(1, 100)
essais = 0

print("J'ai choisi un nombre entre 1 et 100. Devine-le !")

while True:
    saisie = input("Ton nombre : ")
    if not saisie.strip().isdigit():
        print("Entre un nombre entier.")
        continue

    proposition = int(saisie)
    essais += 1

    if proposition < nombre:
        print("Plus")
    elif proposition > nombre:
        print("Moins")
    else:
        print(f"Bravo ! Trouvé en {essais} essai(s).")
        break
