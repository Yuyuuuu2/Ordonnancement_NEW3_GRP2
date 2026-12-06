def detecter_circuit(matrice):
#récupère le nombre de sommets.
    n = len(matrice)

    # Liste des sommets restant à traiter
    sommets_restants = list(range(n))

    print("\n* Détection de circuit :")
    print("Méthode d'élimination des points d'entrée")

    while sommets_restants:

        points_entree = []

        # Recherche des sommets sans prédécesseur restant
        for sommet in sommets_restants:

            sans_predecesseur = True
#rechercher les prédécesseurs
            for pred in sommets_restants:
                if matrice[pred][sommet] is not None:
                    sans_predecesseur = False
                    break

            if sans_predecesseur:
                points_entree.append(sommet)

        # Aucun point d'entrée : présence d'un circuit
        if not points_entree:
            print("Aucun point d'entrée.")
            print("Sommets restants :", sommets_restants)
            print("-> Le graphe contient un circuit.")
            return True

        print("\nPoints d'entrée :", points_entree)

        # Suppression des points d'entrée
        print("Suppression des points d'entrée")

        for sommet in points_entree:
            sommets_restants.remove(sommet)

        if sommets_restants:
            print("Sommets restants :", sommets_restants)
        else:
            print("Sommets restants : Aucun")

    print("\n-> Il n'y a pas de circuit.")

    return False


def detecter_arcs_negatifs(matrice):
    n = len(matrice)
    negatif = False

    print("\n* Détection des arcs négatifs :")

    # Parcours de la matrice des valeurs
    for i in range(n):
        for j in range(n):

            valeur = matrice[i][j]

            # Vérification de la valeur de chaque arc
            if valeur is not None and valeur < 0:
                print(f"Arc négatif : {i} -> {j} = {valeur}")
                negatif = True

    if negatif:
        print("-> Le graphe contient des arcs négatifs.")
    else:
        print("-> Il n'y a pas d'arcs négatifs.")

    return negatif


def verifier_graphe(matrice):

    print("\n* Vérification du graphe d'ordonnancement :")

    # Vérification des deux conditions
    circuit = detecter_circuit(matrice)
    negatif = detecter_arcs_negatifs(matrice)

    # Le graphe est valide si les deux conditions sont respectées
    if not circuit and not negatif:
        print("\n-> C'est un graphe d'ordonnancement.")
        return True

    else:
        print("\n-> Ce n'est pas un graphe d'ordonnancement.")
        return False
