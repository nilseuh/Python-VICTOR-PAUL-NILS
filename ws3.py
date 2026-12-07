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


afficher(echiquier)
