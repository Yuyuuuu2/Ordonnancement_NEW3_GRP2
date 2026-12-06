
def lire_fichier(nom_fichier):

    # Dictionnaire contenant les tâches
    taches = {}

    # Ouverture et lecture du fichier texte
    with open(nom_fichier, "r", encoding="utf-8") as fichier:

        for ligne in fichier:

            # Transformation de la ligne en liste d'entiers
            valeurs = list(map(int, ligne.split()))

            # Ignorer les lignes vides
            if valeurs:

                numero = valeurs[0]
                duree = valeurs[1]
                predecesseurs = valeurs[2:]

                # Stockage de la tâche dans le dictionnaire
                taches[numero] = (duree, predecesseurs)

    # Nombre de tâches
    N = len(taches)

    # Affichage du tableau de contraintes
    afficher_contraintes(taches)

    return N, taches


def afficher_contraintes(taches):

    print("\n* Tableau de contraintes :")
    print("{")

    for numero, valeurs in taches.items():
        print(f"    {numero}: {valeurs},")

    print("}")

    print("\nNombre de tâches :", len(taches))


