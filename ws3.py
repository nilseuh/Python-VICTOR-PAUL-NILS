# Workshop 3 - N-Reines
# Placer n dames sur un échiquier n x n sans qu'aucune ne soit en danger.

n = 8

# échiquier n x n rempli de 0 (1 = une dame)
echiquier = []
for i in range(n):
    echiquier.append([0] * n)


def afficher(echiquier):
    for ligne in echiquier:
        for case in ligne:
            if case == 1:
                print("D", end=" ")
            else:
                print(".", end=" ")
        print()


# on place les dames ligne par ligne, donc il suffit de regarder les lignes au-dessus
def est_valide(echiquier, ligne, colonne):
    # même colonne
    for i in range(ligne):
        if echiquier[i][colonne] == 1:
            return False

    # diagonale en haut à gauche
    i = ligne - 1
    j = colonne - 1
    while i >= 0 and j >= 0:
        if echiquier[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # diagonale en haut à droite
    i = ligne - 1
    j = colonne + 1
    while i >= 0 and j < n:
        if echiquier[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


afficher(echiquier)
