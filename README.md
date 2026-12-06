# Projet SM501 — Ordonnancement de projets

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![IDE](https://img.shields.io/badge/IDE-PyCharm-21D789?logo=pycharm&logoColor=white)
![Status](https://img.shields.io/badge/Statut-Termin%C3%A9-success)
![Academic](https://img.shields.io/badge/Projet-Acad%C3%A9mique-blue)

## Présentation

Ce projet a été réalisé dans le cadre du module **SM501 — Automates finis, graphes et expressions rationnelles** à l'EFREI Paris, durant l'année universitaire 2026/2027.

Il consiste à développer une application Python permettant de résoudre des problèmes d'ordonnancement de projets à l'aide de la théorie des graphes.

À partir d'un tableau de contraintes fourni sous forme de fichier texte, le programme construit un graphe orienté et pondéré, vérifie sa validité et détermine les calendriers, les marges ainsi que l'ensemble des chemins critiques.

| Informations | Description |
|---|---|
| Établissement | EFREI Paris |
| Année universitaire | 2026/2027 |
| Module | SM501 |
| Groupe | NEW3 |
| Équipe | GRP2 |
| Langage | Python 3 |
| Environnement | PyCharm |
| Versionnement | Git / GitHub |

## Table des matières

- [Objectifs](#objectifs)
- [Fonctionnalités](#fonctionnalités)
- [Architecture du projet](#architecture-du-projet)
- [Fonctionnement du programme](#fonctionnement-du-programme)
- [Algorithmes utilisés](#algorithmes-utilisés)
- [Installation et exécution](#installation-et-exécution)
- [Exemple d'utilisation](#exemple-dutilisation)
- [Tests et validation](#tests-et-validation)
- [Technologies utilisées](#technologies-utilisées)
- [Compétences développées](#compétences-développées)
- [Auteurs](#auteurs)

## Objectifs

L'objectif principal est de concevoir un outil d'analyse et de planification permettant de déterminer l'organisation temporelle optimale d'un ensemble de tâches soumises à des contraintes de précédence.

Le programme permet notamment de répondre aux questions suivantes :

- Dans quel ordre les tâches doivent-elles être réalisées ?
- Quelle est la durée minimale du projet ?
- À quelle date chaque tâche peut-elle commencer ?
- Quel retard une tâche peut-elle accepter sans affecter la fin du projet ?
- Quelles sont les tâches critiques ?
- Le tableau de contraintes permet-il un ordonnancement valide ?

## Fonctionnalités

### Lecture des données

- Importation des tableaux de contraintes depuis des fichiers `.txt`.
- Stockage des tâches dans un dictionnaire Python.
- Identification des durées et des prédécesseurs.
- Affichage structuré des données en mémoire.

### Construction et affichage du graphe

- Construction d'un graphe orienté et pondéré.
- Ajout des sommets fictifs Alpha et Oméga.
- Calcul du nombre de sommets et d'arcs.
- Affichage du graphe sous forme de triplets.
- Génération et affichage de la matrice des valeurs.

### Vérification du graphe

- Détection des circuits par élimination successive des points d'entrée.
- Détection des arcs à valeur négative.
- Validation des propriétés nécessaires à l'ordonnancement.
- Interruption des calculs lorsqu'un graphe est invalide.

### Calcul des rangs

- Identification des points d'entrée.
- Attribution progressive des rangs.
- Tri topologique des sommets.
- Affichage des étapes de l'algorithme.

### Calcul des calendriers

- Calcul des dates au plus tôt.
- Calcul des dates au plus tard.
- Détermination de la durée totale du projet.
- Calcul des marges totales.
- Calcul des marges libres.

### Recherche des chemins critiques

- Identification des sommets critiques.
- Identification des arcs critiques.
- Recherche récursive des chemins critiques.
- Affichage de l'ensemble des chemins critiques reliant Alpha à Oméga.

### Interface utilisateur

- Menu interactif dans le terminal.
- Sélection des tableaux de contraintes.
- Gestion des fichiers introuvables.
- Possibilité de tester plusieurs tableaux sans relancer le programme.

## Architecture du projet

Le projet repose sur une architecture modulaire permettant de séparer les responsabilités de chaque composant.

```text
Ordonnancement_NEW3_GRP2/
│
├── main.py
├── lire_fichier.py
├── graphe.py
├── verification.py
├── rangs.py
├── calendriers.py
├── chemins.py
│
├── table 1.txt
├── table 2.txt
├── ...
├── table 14.txt
│
└── README.md
```

### Description des modules

| Module | Responsabilité |
|---|---|
| `main.py` | Gestion du menu et coordination des différentes étapes |
| `lire_fichier.py` | Lecture, stockage et affichage des contraintes |
| `graphe.py` | Construction du graphe et affichage matriciel |
| `verification.py` | Détection des circuits et des arcs négatifs |
| `rangs.py` | Calcul et affichage des rangs |
| `calendriers.py` | Calcul des calendriers et des marges |
| `chemins.py` | Recherche et affichage des chemins critiques |
| `table 1.txt` à `table 14.txt` | Jeux de données utilisés pour les tests |

Cette organisation facilite la maintenance, la compréhension du code, les tests indépendants et le travail collaboratif.

## Fonctionnement du programme

Le traitement d'un tableau de contraintes suit les étapes suivantes :

```mermaid
flowchart TD
    A["Sélection du fichier texte"] --> B["Lecture des contraintes"]
    B --> C["Construction du graphe"]
    C --> D["Affichage des triplets et de la matrice"]
    D --> E["Vérification du graphe"]
    E --> F{"Graphe valide ?"}
    F -->|Non| G["Affichage des anomalies"]
    G --> A
    F -->|Oui| H["Calcul des rangs"]
    H --> I["Calendrier au plus tôt"]
    I --> J["Calendrier au plus tard"]
    J --> K["Calcul des marges"]
    K --> L["Recherche des chemins critiques"]
    L --> M{"Tester un autre tableau ?"}
    M -->|Oui| A
    M -->|Non| N["Fin du programme"]
```

## Algorithmes utilisés

### 1. Représentation du tableau de contraintes

Les tâches sont stockées dans un dictionnaire Python selon la structure suivante :

```python
numero_tache: (duree, liste_predecesseurs)
```

Cette représentation permet d'accéder aux informations de chaque tâche et de construire les relations de précédence.

### 2. Construction du graphe

Le graphe est représenté par une matrice des valeurs de dimension :

**(N + 2) × (N + 2)**

où N représente le nombre de tâches réelles.

Deux sommets fictifs sont ajoutés :

- **Alpha (α)** : sommet 0, représentant le début du projet.
- **Oméga (ω)** : sommet N + 1, représentant la fin du projet.

Les règles de construction sont les suivantes :

- Chaque tâche réelle correspond à un sommet.
- Chaque relation de précédence correspond à un arc orienté.
- La valeur d'un arc correspond à la durée de sa tâche de départ.
- Les tâches sans prédécesseur sont reliées à Alpha par des arcs de valeur nulle.
- Les tâches sans successeur sont reliées à Oméga par des arcs pondérés par leur durée.

L'absence d'arc est représentée par `None` en mémoire et par `*` lors de l'affichage.

Ce choix permet de distinguer une absence d'arc d'un arc de valeur nulle.

### 3. Détection des circuits

La détection des circuits repose sur la méthode d'élimination successive des points d'entrée.

1. Identifier les sommets sans prédécesseur restant.
2. Supprimer ces sommets de la liste des sommets à traiter.
3. Répéter l'opération.
4. Si des sommets subsistent mais qu'aucun point d'entrée n'est disponible, le graphe contient un circuit.

La matrice des valeurs originale est conservée afin de permettre les calculs suivants.

### 4. Détection des arcs négatifs

L'algorithme parcourt l'ensemble de la matrice des valeurs et vérifie que chaque arc possède une valeur positive ou nulle.

Un graphe contenant au moins un arc négatif est considéré comme invalide pour l'ordonnancement.

### 5. Calcul des rangs

Les rangs sont déterminés par élimination successive des points d'entrée.

À chaque itération, les sommets sans prédécesseur restant reçoivent le rang courant avant d'être retirés.

Le classement obtenu permet de parcourir les sommets dans un ordre topologique.

### 6. Calendrier au plus tôt

La date au plus tôt d'un sommet correspond au maximum des dates de fin de ses prédécesseurs.

```math
T_{tot}(j)=\max_{i\in Pred(j)}(T_{tot}(i)+v(i,j))
```

Les calculs sont effectués dans l'ordre croissant des rangs.

La date au plus tôt d'Alpha est égale à zéro.

La durée totale du projet correspond à la date au plus tôt d'Oméga.

```math
D=T_{tot}(\omega)
```

### 7. Calendrier au plus tard

La date au plus tard d'un sommet correspond à la date maximale à laquelle il peut commencer sans retarder la fin du projet.

```math
T_{tard}(i)=\min_{j\in Succ(i)}(T_{tard}(j)-v(i,j))
```

Les calculs sont effectués dans l'ordre décroissant des rangs.

Conformément aux consignes du projet :

```math
T_{tard}(\omega)=T_{tot}(\omega)
```

### 8. Calcul des marges

**Marge totale**

La marge totale représente le retard maximal qu'une tâche peut accepter sans modifier la date de fin du projet.

```math
MT(i)=T_{tard}(i)-T_{tot}(i)
```

**Marge libre**

La marge libre représente le retard maximal qu'une tâche peut accepter sans modifier la date au plus tôt de ses successeurs.

```math
ML(i)=\min_{j\in Succ(i)}(T_{tot}(j)-T_{tot}(i)-v(i,j))
```

La marge libre d'Oméga est fixée à zéro.

### 9. Recherche des chemins critiques

Un chemin critique est un chemin reliant Alpha à Oméga dont la durée est égale à la durée totale du projet.

Un arc entre deux sommets critiques doit également vérifier :

```math
T_{tot}(i)+v(i,j)=T_{tot}(j)
```

La recherche est réalisée à l'aide d'un parcours récursif avec retour en arrière (*backtracking*).

Cette méthode permet d'identifier plusieurs chemins critiques lorsqu'ils existent.

## Installation et exécution

### Prérequis

- Python 3 installé sur la machine.
- Git pour récupérer le dépôt.
- Un terminal ou un environnement de développement Python.

Aucune bibliothèque externe n'est nécessaire.

### Récupération du projet

Depuis la page GitHub du dépôt, sélectionner **Code**, puis cloner le dépôt ou télécharger son archive ZIP.

Ouvrir ensuite un terminal dans le dossier du projet.

### Lancement du programme

```bash
python main.py
```

Sur macOS ou Linux, selon la configuration de Python :

```bash
python3 main.py
```

### Exécution depuis PyCharm

1. Ouvrir le dossier du projet.
2. Configurer un interpréteur Python.
3. Ouvrir le fichier `main.py`.
4. Effectuer un clic droit sur le fichier.
5. Sélectionner **Run 'main'**.

### Menu principal

```text
==================================================
          ORDONNANCEMENT - MENU
==================================================
Choisissez un tableau de contraintes (1 à 14)
Exemple : 9 pour 'table 9.txt'
Tapez 'quitter' pour quitter

Votre choix :
```

L'utilisateur peut sélectionner un tableau de contraintes, consulter les résultats, puis traiter un autre tableau sans redémarrer l'application.

## Exemple d'utilisation

### Tableau de contraintes

Chaque ligne d'un fichier texte contient le numéro de la tâche, sa durée et ses éventuels prédécesseurs.

```text
1 3
2 2
3 4 1 2 4
4 1 2
```

| Tâche | Durée | Prédécesseurs |
|---|---:|---|
| 1 | 3 | Aucun |
| 2 | 2 | Aucun |
| 3 | 4 | 1, 2, 4 |
| 4 | 1 | 2 |

### Stockage en mémoire

```python
{
    1: (3, []),
    2: (2, []),
    3: (4, [1, 2, 4]),
    4: (1, [2])
}
```

### Représentation graphique

```mermaid
flowchart LR
    A(("0 — α")) -->|0| B((1))
    A -->|0| C((2))
    B -->|3| E((3))
    C -->|2| E
    C -->|2| D((4))
    D -->|1| E
    E -->|4| F(("5 — ω"))

    classDef fictif fill:#2563eb,color:#fff,stroke:#1d4ed8
    class A,F fictif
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

### Vérification du graphe

```text
-> Il n'y a pas de circuit.
-> Il n'y a pas d'arcs négatifs.
-> C'est un graphe d'ordonnancement.
```

### Tableau des rangs

```text
Sommet    |  0  1  2  3  4  5
Rang      |  0  1  1  3  2  4
```

### Calendriers et marges

```text
Rang              |  0  1  1  2  3  4
Sommet            |  0  1  2  4  3  5
Date au plus tôt  |  0  0  0  2  3  7
Date au plus tard |  0  0  0  2  3  7
Marge totale      |  0  0  0  0  0  0
Marge libre       |  0  0  0  0  0  0
```

### Chemins critiques

```text
* Chemins critiques :

Durée totale du projet : 7
Nombre de chemins critiques : 2

Chemin critique 1 : 0 -> 1 -> 3 -> 5
Chemin critique 2 : 0 -> 2 -> 4 -> 3 -> 5
```

### Synthèse des résultats

| Indicateur | Résultat |
|---|---:|
| Nombre de tâches | 4 |
| Nombre de sommets | 6 |
| Nombre d'arcs | 7 |
| Circuit | Non |
| Arc négatif | Non |
| Graphe valide | Oui |
| Durée totale | 7 unités |
| Nombre de chemins critiques | 2 |

## Tests et validation

Le projet dispose de 14 tableaux de contraintes permettant de tester les différentes fonctionnalités du programme.

La stratégie de validation couvre notamment les situations suivantes :

| Cas de test | Résultat attendu |
|---|---|
| Graphe sans circuit | Calcul complet de l'ordonnancement |
| Graphe avec circuit | Détection et arrêt des calculs |
| Graphe avec arc négatif | Détection et rejet du graphe |
| Arc de valeur nulle | Construction et traitement corrects |
| Plusieurs prédécesseurs | Respect des contraintes de précédence |
| Plusieurs tâches initiales | Raccordement correct à Alpha |
| Plusieurs tâches finales | Raccordement correct à Oméga |
| Plusieurs chemins critiques | Identification de tous les chemins critiques |
| Fichier introuvable | Affichage d'un message d'erreur |
| Exécutions successives | Retour au menu sans redémarrage |


## Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python 3 | Développement des algorithmes |
| PyCharm | Développement et débogage |
| Git | Gestion des versions |
| GitHub | Collaboration et partage du code |
| Markdown | Documentation du projet |
| Mermaid | Représentation des graphes et du fonctionnement |

## Compétences développées

La réalisation de ce projet a permis de mobiliser et de développer plusieurs compétences techniques et méthodologiques :

- Théorie des graphes.
- Graphes orientés et pondérés.
- Représentation matricielle des graphes.
- Algorithmique et structures de données.
- Tri topologique.
- Détection de circuits.
- Parcours récursif et retour en arrière.
- Méthodes d'ordonnancement de projets.
- Programmation modulaire en Python.
- Tests et débogage.
- Documentation technique.
- Gestion de versions et développement collaboratif.

## Auteurs

Projet réalisé collectivement par les étudiants de l'**EFREI Paris — NEW3, GRP2**.

Le développement repose sur une répartition des responsabilités entre les membres de l'équipe, avec une intégration commune des différents modules.

## Conclusion

Ce projet met en application les concepts fondamentaux de la théorie des graphes dans un contexte concret de planification et de gestion de projets.

L'application développée permet de transformer un ensemble de contraintes en un graphe exploitable, de vérifier sa validité et de déterminer les informations essentielles à son ordonnancement.

Son architecture modulaire facilite la compréhension des algorithmes, la maintenance du code et l'évolution du programme.

---

**EFREI Paris — 2026/2027**

**SM501 — Automates finis, graphes et expressions rationnelles**

*Projet académique réalisé dans le cadre de la formation d'ingénieur.*
