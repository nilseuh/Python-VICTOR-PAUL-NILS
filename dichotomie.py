def recherche_dichotomique(tableau, valeur):
    tableau.sort()  # tri par ordre croissant

    gauche = 0
    droite = len(tableau) - 1

    while gauche <= droite:
        milieu = (gauche + droite) // 2

        if tableau[milieu] == valeur:
            return milieu  # trouvé
        elif tableau[milieu] < valeur:
            gauche = milieu + 1  # on cherche dans la moitié droite
        else:
            droite = milieu - 1  # on cherche dans la moitié gauche

    return -1  # pas trouvé


tableau = [42, 7, 19, 3, 88, 25, 61, 12]
valeur = int(input("Entier à rechercher : "))

position = recherche_dichotomique(tableau, valeur)

print("Tableau trié :", tableau)
if position != -1:
    print(valeur, "trouvé à l'indice", position)
else:
    print(valeur, "n'est pas dans le tableau")
