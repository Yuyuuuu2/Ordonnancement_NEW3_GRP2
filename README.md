# Projet SM501 – Ordonnancement

**EFREI Paris – Année universitaire 2026/2027**

- **Module :** Automates finis, graphes et expressions rationnelles
- **Groupe :** NEW3 – GRP2
- **Langage :** Python 3
- **Environnement de développement :** PyCharm

## Présentation du projet

Ce projet universitaire a pour objectif de développer un programme permettant de résoudre des problèmes d'ordonnancement à l'aide de la théorie des graphes.

À partir d'un tableau de contraintes contenu dans un fichier texte, le programme construit un graphe orienté et pondéré, vérifie ses propriétés et, lorsque celui-ci est valide, calcule les calendriers, les marges et les chemins critiques du projet.

## Fonctionnalités

- Lecture et stockage des tableaux de contraintes en mémoire.
- Construction du graphe d'ordonnancement.
- Ajout des sommets fictifs Alpha (début) et Oméga (fin).
- Affichage du nombre de sommets et d'arcs.
- Affichage du graphe sous forme de triplets.
- Affichage de la matrice des valeurs.
- Détection des circuits.
- Détection des arcs à valeur négative.
- Calcul des rangs des sommets.
- Calcul du calendrier au plus tôt.
- Calcul du calendrier au plus tard.
- Calcul de la durée totale du projet.
- Calcul des marges.
- Recherche des chemins critiques.
- Possibilité de tester plusieurs tableaux sans relancer le programme.

## Structure du projet

| Fichier | Description |
|---|---|
| `main.py` | Programme principal et gestion du menu |
| `lire_fichier.py` | Lecture et stockage des tableaux de contraintes |
| `graphe.py` | Construction et affichage des graphes |
| `verification.py` | Détection des circuits et des arcs négatifs |
| `rangs.py` | Calcul des rangs des sommets |
| `calendriers.py` | Calcul des calendriers et des marges |
| `chemins.py` | Recherche des chemins critiques |
| `table 1.txt` à `table 14.txt` | Tableaux de contraintes utilisés pour les tests |

## Construction du graphe

Le graphe est représenté en mémoire par une matrice des valeurs de taille (N+2) × (N+2), où N correspond au nombre de tâches.

Les règles de construction sont les suivantes :

- Chaque tâche correspond à un sommet.
- Alpha, noté 0, représente le début du projet.
- Oméga, noté N+1, représente la fin du projet.
- Chaque arc possède comme valeur la durée de sa tâche de départ.
- Les tâches sans prédécesseur sont reliées à Alpha par des arcs de valeur nulle.
- Les tâches sans successeur sont reliées à Oméga.
- L'absence d'arc est représentée par `None` en mémoire et par `*` à l'affichage.

## Format des fichiers de contraintes

Chaque ligne d'un fichier texte contient :

1. Le numéro de la tâche.
2. La durée de la tâche.
3. Les éventuels prédécesseurs de la tâche.

### Exemple de tableau

```text
1 3
2 2
3 4 1 2 4
4 1 2
```

### Tableau stocké en mémoire

```python
{
    1: (3, []),
    2: (2, []),
    3: (4, [1, 2, 4]),
    4: (1, [2])
}
```

### Affichage du graphe

```text
* Création du graphe d'ordonnancement :
6 sommets
7 arcs

Alpha (début) : 0
Oméga (fin) : 5

0 -> 1 = 0
0 -> 2 = 0
1 -> 3 = 3
2 -> 3 = 2
2 -> 4 = 2
3 -> 5 = 4
4 -> 3 = 1
```

### Matrice des valeurs

```text
     0  1  2  3  4  5
  0  *  0  0  *  *  *
  1  *  *  *  3  *  *
  2  *  *  *  2  2  *
  3  *  *  *  *  *  4
  4  *  *  *  1  *  *
  5  *  *  *  *  *  *
```

## Installation et utilisation

### Prérequis

- Python 3
- Un terminal ou un environnement de développement tel que PyCharm.

### Exécution

Ouvrir un terminal dans le dossier du projet et exécuter :

```bash
python main.py
```

Le menu principal permet de sélectionner un tableau de contraintes.

```text
==================================================
          ORDONNANCEMENT - MENU
==================================================
Entrez le numéro du tableau de contraintes
(ex: 1 pour 'table 1.txt')
Tapez 'quitter' pour quitter
```

Saisir le numéro du tableau souhaité pour lancer son traitement.

Lorsque le traitement est terminé, le programme propose de tester un autre tableau.

## Tests

Le projet dispose de 14 tableaux de contraintes permettant de tester les différents algorithmes.

Les tests permettent notamment de vérifier :

- La construction correcte des graphes.
- La cohérence des matrices des valeurs.
- La détection des circuits.
- La détection des arcs négatifs.
- L'exactitude des calendriers et des marges.
- L'identification des chemins critiques.

## Objectifs pédagogiques

Ce projet permet de mettre en pratique les notions étudiées en cours :

- Théorie des graphes.
- Graphes orientés et pondérés.
- Représentation matricielle.
- Tri topologique.
- Algorithmes d'ordonnancement.
- Programmation modulaire en Python.
- Travail collaboratif avec Git et GitHub.

## Auteurs

Étudiants de l'EFREI Paris – Groupe NEW3, équipe GRP2.

---

Projet réalisé dans le cadre du module SM501 – Automates finis, graphes et expressions rationnelles – 2026/2027.
