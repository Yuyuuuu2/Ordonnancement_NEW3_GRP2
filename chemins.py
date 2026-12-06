
def chemins_critiques(matrice, au_plus_tot, marges):

    n = len(matrice)

    # Sommets fictifs
    alpha = 0
    omega = n - 1

    # Liste contenant tous les chemins critiques
    chemins = []

    def rechercher_chemin(sommet, chemin):

        # Si on atteint Omega, le chemin est complet
        if sommet == omega:
            chemins.append(chemin.copy())
            return

        # Recherche des successeurs
        for j in range(n):

            valeur = matrice[sommet][j]

            # Vérification de l'existence d'un arc
            if valeur is not None:

                # Vérification des conditions d'un arc critique
                if (marges[sommet] == 0
                        and marges[j] == 0
                        and au_plus_tot[sommet] + valeur == au_plus_tot[j]):

                    # Ajouter le successeur au chemin
                    chemin.append(j)

                    # Continuer la recherche
                    rechercher_chemin(j, chemin)

                    # Revenir en arrière pour tester un autre chemin
                    chemin.pop()

    # Commencer la recherche depuis Alpha
    rechercher_chemin(alpha, [alpha])

    # Affichage des résultats
    afficher_chemins_critiques(chemins, au_plus_tot[omega])

    return chemins


def afficher_chemins_critiques(chemins, duree):

    print("\n* Chemins critiques :")

    print("Durée totale du projet :", duree)
    print("Nombre de chemins critiques :", len(chemins))

    for i, chemin in enumerate(chemins, start=1):

        print(f"Chemin critique {i} : ", end="")

        print(" -> ".join(str(sommet) for sommet in chemin))

