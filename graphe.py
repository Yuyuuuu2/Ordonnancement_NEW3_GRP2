
def construire_graphe(N, taches):

    # Sommets fictifs
    alpha = 0
    omega = N + 1

    # Initialisation de la matrice des valeurs
    matrice = [[None for j in range(N + 2)]
               for i in range(N + 2)]

    # Ensemble des tâches possédant un successeur
    avec_successeur = set()

    for tache in taches:
        duree, predecesseurs = taches[tache]

        # Relier le début aux tâches sans prédécesseur
        if not predecesseurs:
            matrice[alpha][tache] = 0

        # Créer les arcs entre les tâches
        for pred in predecesseurs:
            matrice[pred][tache] = taches[pred][0]
            avec_successeur.add(pred)

    # Relier les tâches sans successeur à la fin
    for tache in taches:
        if tache not in avec_successeur:
            matrice[tache][omega] = taches[tache][0]

    return matrice




def afficher_graphe(matrice):
    nb_sommets = len(matrice)
    nb_arcs = 0

    # Compter le nombre d'arcs
    for ligne in matrice:
        for valeur in ligne:
            if valeur is not None:
                nb_arcs += 1

    # Afficher les informations du graphe
    print("\n* Création du graphe d'ordonnancement :")
    print(nb_sommets, "sommets")
    print(nb_arcs, "arcs")

    # Afficher les sommets fictifs
    print("\nAlpha (début) :", 0)
    print("Oméga (fin) :", nb_sommets - 1)

    # Afficher les triplets
    print()
    for i in range(nb_sommets):
        for j in range(nb_sommets):
            if matrice[i][j] is not None:
                print(f"{i} -> {j} = {matrice[i][j]}")







def afficher_matrice(matrice):
    n = len(matrice)

    # Calculer la largeur des colonnes
    largeur = len(str(n - 1)) + 2

    for ligne in matrice:
        for valeur in ligne:
            if valeur is not None:
                largeur = max(largeur, len(str(valeur)) + 2)

    print("\n* Matrice des valeurs :")

    # Afficher les en-têtes des colonnes
    print(" " * largeur, end="")

    for j in range(n):
        print(f"{j:>{largeur}}", end="")

    print()

    # Afficher les lignes de la matrice
    for i in range(n):
        print(f"{i:>{largeur}}", end="")

        for j in range(n):
            valeur = matrice[i][j]

            if valeur is None:
                valeur = "*"

            print(f"{valeur:>{largeur}}", end="")

        print()


