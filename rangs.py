
def calculer_rangs(matrice):
    n = len(matrice)

    # Dictionnaire contenant le rang de chaque sommet
    rangs = {}

    # Liste des sommets restant à traiter
    sommets_restants = list(range(n))

    # Le premier rang est 0
    rang_actuel = 0

    print("\n* Calcul des rangs des sommets :")

    while sommets_restants:

        points_entree = []

        # Recherche des sommets sans prédécesseur restant
        for sommet in sommets_restants:

            sans_predecesseur = True

            for pred in sommets_restants:
                if matrice[pred][sommet] is not None:
                    sans_predecesseur = False
                    break

            if sans_predecesseur:
                points_entree.append(sommet)

        # Si aucun point d'entrée, il existe un circuit
        if not points_entree:
            print("Impossible de calculer les rangs : circuit détecté.")
            return None

        # Attribution du rang aux points d'entrée
        for sommet in points_entree:
            rangs[sommet] = rang_actuel

        print(f"Rang {rang_actuel} : {points_entree}")

        # Suppression des points d'entrée
        for sommet in points_entree:
            sommets_restants.remove(sommet)

        # Affichage des sommets restants
        print("Sommets restants :", sommets_restants)

        # Passage au rang suivant
        rang_actuel += 1

    afficher_rangs(rangs)

    return rangs


def afficher_rangs(rangs):

    print("\n* Tableau des rangs :")

    sommets = sorted(rangs)

    # Calcul de la largeur des colonnes
    largeur = max(len(str(max(sommets))),
                  len(str(max(rangs.values())))) + 2

    # Affichage des sommets
    print(f"{'Sommet':<10}|", end="")

    for sommet in sommets:
        print(f"{sommet:>{largeur}}", end="")

    print()

    # Affichage des rangs
    print(f"{'Rang':<10}|", end="")

    for sommet in sommets:
        print(f"{rangs[sommet]:>{largeur}}", end="")

    print()


