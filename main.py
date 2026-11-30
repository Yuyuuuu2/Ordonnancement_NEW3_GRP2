from lire_fichier import lire_fichier
from graphe import construire_matrice,afficher_triplets, afficher_matrice
from verification import verifier_graphe
from rangs import calculer_rangs
from calendriers import calculer_calendriers
from chemins import chemins_critiques


def menu_principal():  # affichage du menu
    print("\n" + "=" * 50)
    print("          ORDONNANCEMENT - MENU")
    print("=" * 50)
    print("Entrez le numéro du tableau de contraintes (ex: 1 pour 'table 1.txt')")
    print("Tapez 'quitter' pour quitter")


def demander_continuer():  # retour à la fin du traitement d'un tableau
    return input("\nTester un autre tableau de contraintes ? (o/n) : ").strip().lower() == "o"


def nom_de_fichier(choix):
    # accepte "1", "table 1" ou "table 1.txt" -> "table 1.txt"
    choix = choix.strip()
    if choix.lower().endswith(".txt"):
        choix = choix[:-4].strip()
    if choix.isdigit():
        choix = f"table {choix}"
    return f"{choix}.txt"


def titre(texte):
    print("\n" + "-" * 40)
    print(texte)
    print("-" * 40)


def traiter_tableau(nom_fichier):
    """Pipeline du sujet pour un tableau. Retourne False si le tableau est invalide."""
    # 1 - Lecture + stockage en mémoire
    titre("Lecture du tableau de contraintes")
    N, taches = lire_fichier(nom_fichier)

    # 2 - Graphe : triplets puis matrice (à partir de la mémoire)
    titre("Création du graphe d'ordonnancement")
    matrice = construire_matrice(N, taches)
    afficher_triplets(matrice)
    titre("Matrice des valeurs")
    afficher_matrice(matrice)

    # 3 - Vérification des propriétés
    titre("Vérification des propriétés")
    if not verifier_graphe(matrice):
        print("-> Ce n'est pas un graphe d'ordonnancement.")
        return False

    # 4 - Rangs
    titre("Rangs des sommets")
    rangs = calculer_rangs(matrice)

    # 5 et 6 - Calendriers et marges (fin au plus tard = fin au plus tôt)
    titre("Calendriers et marges")
    au_plus_tot, au_plus_tard, marges = calculer_calendriers(matrice, rangs)

    # 7 - Chemin(s) critique(s)
    titre("Chemin(s) critique(s)")
    chemins_critiques(matrice, au_plus_tot, marges)
    return True


def boucle_principale():
    while True:
        menu_principal()
        choix = input("> ").strip()

        if choix.lower() == "quitter":
            print("Au revoir !")
            break

        try:
            valide = traiter_tableau(nom_de_fichier(choix))
        except FileNotFoundError:
            print("Erreur : fichier introuvable.")
            continue

        if not valide:
            print("Vous pouvez choisir un autre tableau de contraintes.")
            continue  # retour direct au choix du tableau

        if not demander_continuer():
            print("Au revoir !")
            break


if __name__ == "__main__":
    boucle_principale()