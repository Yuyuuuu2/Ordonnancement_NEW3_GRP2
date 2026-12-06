
from lire_fichier import lire_fichier
from graphe import construire_graphe, afficher_graphe, afficher_matrice
from verification import verifier_graphe
from rangs import calculer_rangs
from calendriers import calculer_calendriers
from chemins import chemins_critiques


def menu_principal():

    print("\n" + "=" * 50)
    print("          ORDONNANCEMENT - MENU")
    print("=" * 50)

    print("Choisissez un tableau de contraintes (1 à 14)")
    print("Exemple : 9 pour 'table 9.txt'")
    print("Tapez 'quitter' pour quitter")


def demander_continuer():

    return input(
        "\nTester un autre tableau de contraintes ? (o/n) : "
    ).strip().lower() == "o"


def nom_de_fichier(choix):

    # Accepte : 9, table 9 ou table 9.txt
    choix = choix.strip()

    if choix.lower().endswith(".txt"):
        choix = choix[:-4].strip()

    if choix.isdigit():
        choix = f"table {choix}"

    return f"{choix}.txt"


def traiter_tableau(nom_fichier):

    print("\n" + "=" * 50)
    print("TRAITEMENT DU FICHIER :", nom_fichier)
    print("=" * 50)

    # 1 - Lecture du tableau de contraintes
    N, taches = lire_fichier(nom_fichier)

    # 2 - Construction du graphe
    matrice = construire_graphe(N, taches)

    # Affichage du graphe et de la matrice
    afficher_graphe(matrice)
    afficher_matrice(matrice)

    # 3 - Vérification du graphe
    if not verifier_graphe(matrice):
        return False

    # 4 - Calcul des rangs
    rangs = calculer_rangs(matrice)

    if rangs is None:
        return False

    # 5 et 6 - Calcul des calendriers et des marges
    au_plus_tot, au_plus_tard, marges = calculer_calendriers(
        matrice, rangs
    )

    # 7 - Recherche des chemins critiques
    chemins_critiques(matrice, au_plus_tot, marges)

    return True


def boucle_principale():

    while True:

        menu_principal()

        choix = input("\nVotre choix : ").strip()

        # Quitter le programme
        if choix.lower() == "quitter":
            print("\nAu revoir !")
            break

        if not choix:
            print("Veuillez sélectionner un tableau.")
            continue

        try:

            nom_fichier = nom_de_fichier(choix)

            valide = traiter_tableau(nom_fichier)

        except FileNotFoundError:

            print("\nErreur : fichier introuvable.")
            continue

        # Si le graphe est invalide
        if not valide:

            print("\nCalcul de l'ordonnancement impossible.")
            print("Veuillez choisir un autre tableau.")
            continue

        # Si le graphe est valide
        if not demander_continuer():

            print("\nAu revoir !")
            break


if __name__ == "__main__":

    boucle_principale()
