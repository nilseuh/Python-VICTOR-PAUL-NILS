# Workshop 4 - Histogramme

texte = """Maître Corbeau, sur un arbre perché,
Tenait en son bec un fromage.
Maître Renard, par l'odeur alléché,
Lui tint à peu près ce langage :
Et bonjour, Monsieur du Corbeau.
Que vous êtes joli ! que vous me semblez beau !
Sans mentir, si votre ramage
Se rapporte à votre plumage,
Vous êtes le Phénix des hôtes de ces bois."""

LARGEUR = 40

# on compte les lettres dans un dictionnaire
compteur = {}
for c in texte.lower():
    if c.isalpha():
        if c in compteur:
            compteur[c] += 1
        else:
            compteur[c] = 1

choix = input("Tri par fréquence (f) ou alphabétique (a) ? ")

if choix == "a":
    lettres = sorted(compteur)
else:
    lettres = sorted(compteur, key=compteur.get, reverse=True)

# la lettre la plus fréquente fait 40 de large, les autres sont proportionnelles
maxi = max(compteur.values())
barre = "■" * LARGEUR

for lettre in lettres:
    taille = round(compteur[lettre] * LARGEUR / maxi)
    print(lettre, barre[:taille])
