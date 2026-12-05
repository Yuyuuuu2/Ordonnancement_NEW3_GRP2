def ordre_par_rang(rangs, n):
    """Trie les sommets par rang.
    rangs : dictionnaire {sommet: rang} ou liste où rangs[sommet] = rang."""
    return sorted(range(n), key=lambda sommet: rangs[sommet])


def calculer_calendriers(matrice, rangs):
    n = len(matrice)
    omega = n - 1
    ordre = ordre_par_rang(rangs, n)

    pred = [[i for i in range(n) if matrice[i][j] is not None] for j in range(n)]
    succ = [[j for j in range(n) if matrice[i][j] is not None] for i in range(n)]

    # Dates au plus tôt : maximum sur les prédécesseurs
    au_plus_tot = [0] * n
    for j in ordre:
        au_plus_tot[j] = max((au_plus_tot[i] + matrice[i][j] for i in pred[j]), default=0)

    # Dates au plus tard : minimum sur les successeurs
    fin = au_plus_tot[omega]
    au_plus_tard = [fin] * n
    for i in reversed(ordre):
        au_plus_tard[i] = min((au_plus_tard[j] - matrice[i][j] for j in succ[i]), default=fin)

    # Marges totales et libres
    marges = [au_plus_tard[i] - au_plus_tot[i] for i in range(n)]
    marges_libres = [
        min((au_plus_tot[j] - au_plus_tot[i] - matrice[i][j] for j in succ[i]), default=0)
        for i in range(n)
    ]

    afficher_calendriers(ordre, rangs, au_plus_tot, au_plus_tard, marges, marges_libres)
    return au_plus_tot, au_plus_tard, marges


def afficher_calendriers(ordre, rangs, au_plus_tot, au_plus_tard, marges, marges_libres):
    lignes = [
        ("Rang", [rangs[i] for i in ordre]),
        ("Sommet", ordre),
        ("Date au plus tôt", [au_plus_tot[i] for i in ordre]),
        ("Date au plus tard", [au_plus_tard[i] for i in ordre]),
        ("Marge totale", [marges[i] for i in ordre]),
        ("Marge libre", [marges_libres[i] for i in ordre]),
    ]
    largeur = max(len(str(v)) for _, valeurs in lignes for v in valeurs) + 2
    for nom, valeurs in lignes:
        print(f"{nom:<18}|" + "".join(f"{v:>{largeur}}" for v in valeurs))
