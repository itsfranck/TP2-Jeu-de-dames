# Jeu de dames : TP2 POO 2

> Remise finale (partie 2).
> Option A : jeu vidéo 2D avec `pygame`. Travail individuel.

## 1. Objectif

Un jeu de dames sur un plateau de 8×8 cases. On peut y jouer **contre un ami sur le même ordinateur** ou **contre l'ordinateur**, à deux niveaux de difficulté.

Le projet vise surtout une architecture orientée objet propre. Le **modèle** (les règles du jeu) est entièrement séparé de l'**affichage** `pygame` : il peut être testé avec `pytest` sans ouvrir de fenêtre.

## 2. Règles retenues

- Plateau de 8×8 cases. Chaque joueur a 12 pions, placés sur les cases foncées des 3 premières rangées.
- Les blancs commencent.
- Un pion se déplace d'une case en diagonale, vers l'avant.
- **La prise est obligatoire.** On saute par-dessus une pièce adverse adjacente si la case derrière est libre. Les prises peuvent s'enchaîner.
- Un pion qui atteint la dernière rangée devient une **dame volante** : elle se déplace d'autant de cases libres qu'elle veut sur une diagonale, vers l'avant ou vers l'arrière.
- La dame **prend à distance** : elle peut sauter une pièce adverse éloignée sur sa diagonale (si les cases entre les deux sont libres), puis atterrir sur **n'importe quelle case libre** derrière elle, et continuer à prendre.
- La partie se termine quand un joueur n'a plus de pièces ou ne peut plus jouer.

## 3. Fonctionnalités

| # | Fonctionnalité | Priorité |
|---|---|---|
| 1 | Menu : choix du mode (humain contre humain, ou humain contre IA) et du niveau de l'IA | Essentielle |
| 2 | Plateau interactif à la souris : sélection d'une pièce et mise en surbrillance des coups légaux | Essentielle |
| 3 | Respect des règles : prise obligatoire, prises multiples, promotion en dame | Essentielle |
| 4 | Indicateur du tour et compteur de pièces | Essentielle |
| 5 | IA **facile** (coup au hasard) et IA **moyenne** (meilleur coup selon une fonction de score) | Essentielle |
| 6 | Écran de fin : gagnant, rejouer, retour au menu | Essentielle |
| 7 | Annuler le dernier coup (contre l'IA, annule aussi la réponse de l'IA) | Importante |
| 8 | Sauvegarder et charger une partie (JSON) | Importante |

## 4. Architecture

```
main.py                  # Point d'entrée : uv run main.py
dames/
├── modele/              # Règles du jeu : aucun import de pygame
│   ├── couleur.py       # Couleur (Enum)
│   ├── position.py      # Position (dataclass gelée)
│   ├── piece.py         # Piece (abstraite), Pion, Dame
│   ├── plateau.py       # Plateau
│   ├── coup.py          # Coup (patron Commande)
│   ├── regles.py        # Regles : coups légaux, prises obligatoires et multiples
│   ├── partie.py        # Partie, EtatPartie (patron Observateur)
│   ├── joueurs.py       # Joueur (abstraite), JoueurHumain, JoueurIA
│   ├── strategies.py    # ia_facile, ia_moyenne (patron Stratégie)
│   ├── fabrique.py      # ModeJeu, NiveauIA, ConfigurationPartie, FabriqueJoueurs (patron Fabrique)
│   ├── sauvegarde.py    # GestionnaireSauvegarde (JSON)
│   └── exceptions.py    # DamesError, CoupInvalideError, SauvegardeCorrompueError
└── vue/                 # Affichage et entrées pygame
    ├── application.py   # Application : boucle de jeu (contexte du patron État)
    ├── ecran.py         # Ecran (abstraite)
    ├── ecrans/          # EcranMenu, EcranPartie, EcranFin
    ├── widgets.py       # Bouton
    ├── dessin.py        # Dessin du plateau et des pièces
    └── constantes.py    # Dimensions et couleurs
tests/                   # pytest sur le modèle (aucune fenêtre ouverte)
```

### Classes principales

| Classe | Rôle (une seule responsabilité) |
|---|---|
| `Position` (`@dataclass(frozen=True)`) | Coordonnée d'une case (valeur immuable) |
| `Couleur`, `EtatPartie`, `ModeJeu`, `NiveauIA` (`Enum`) | Valeurs fixes du jeu |
| `Piece` (abstraite) → `Pion`, `Dame` | Savoir dans quelles directions et à quelle distance (`portee()`) la pièce peut aller : 1 case pour le pion, toute la diagonale pour la dame |
| `Plateau` | Stocker quelle pièce est sur quelle case |
| `Regles` | Calculer les coups légaux et détecter la fin de partie |
| `Coup` | Un déplacement (avec ses prises) qui sait s'exécuter et s'annuler |
| `Joueur` (abstraite) → `JoueurHumain`, `JoueurIA` | Représenter qui joue |
| `ConfigurationPartie` (`@dataclass(frozen=True)`) | Les choix du menu (mode et niveau) |
| `Partie` | Orchestrer les tours, garder l'historique, avertir la vue |
| `FabriqueJoueurs` | Créer les bons joueurs selon le mode choisi au menu |
| `GestionnaireSauvegarde` | Écrire et lire une partie en JSON |
| `DamesError` → `CoupInvalideError`, `SauvegardeCorrompueError` | Exceptions métier |

### Patrons de conception prévus

| Patron | Où | Pourquoi |
|---|---|---|
| **Commande** | `Coup.executer()` / `Coup.annuler()` | Chaque coup garde ce qu'il a changé (pièces capturées, promotion), ce qui rend l'annulation simple et fiable. |
| **Stratégie** | `JoueurIA` reçoit une fonction `StrategieIA` (`ia_facile` ou `ia_moyenne`) | On change le niveau de l'IA sans créer de sous-classes : la stratégie est une simple fonction. `ia_moyenne` simule chaque coup sur une copie du plateau et choisit le meilleur score (captures, promotion, danger). |
| **Observateur** | `Partie.abonner(callback)`, utilisé par `EcranPartie` | Le modèle avertit la vue quand il change, sans jamais la connaître. C'est ce qui assure le découplage modèle/vue. |
| **État** | `Application` et ses `Ecran` (menu, partie, fin) | Chaque écran gère ses propres événements et son propre dessin, ce qui évite un gros `if/elif` dans la boucle de jeu. |
| **Fabrique** | `FabriqueJoueurs.creer(configuration)` | Le choix fait au menu crée les bons joueurs (et la partie) à un seul endroit. |

### Diagramme de classes

Diagramme à jour avec le code final. Le code source PlantUML se trouve dans [`diagramme_classes.puml`](diagramme_classes.puml).

![Diagramme de classes](docs/diagramme_classes.png)

## 5. Maquettes

| Menu | Partie | Fin de partie |
|---|---|---|
| ![Menu](docs/maquette_menu.png) | ![Partie](docs/maquette_partie.png) | ![Fin](docs/maquette_fin.png) |

## 6. Technologies

- Python 3.13 avec *type hints* partout
- `pygame` pour l'affichage
- `pytest` pour les tests du modèle
- `uv` pour gérer les dépendances

## 7. Installation et lancement

Prérequis : [uv](https://docs.astral.sh/uv/) installé.

```bash
uv sync              # installe Python 3.13, pygame et pytest
uv run main.py       # lance le jeu
uv run pytest        # lance les tests du modèle
```

## 8. Comment jouer

- **Menu** : choisis « Contre un ami » ou « Contre l'ordinateur » (niveau Facile ou Moyen), puis **Jouer**.
- **Jouer un coup** : clique sur une de tes pièces (elle s'encadre en vert), puis sur une case marquée d'un point vert.
- **Prise obligatoire** : quand une prise est possible, les pièces qui doivent prendre sont encadrées en orange. Une prise multiple se joue en un seul clic sur la case d'arrivée finale.
- **Annuler** (ou Ctrl+Z) : annule ton dernier coup. Contre l'ordinateur, annule aussi sa réponse.
- **Sauvegarder** : enregistre la partie dans `sauvegarde.json`. **Charger une partie** (au menu) la reprend.
- Les blancs (en bas) commencent. Les pièces couronnées sont des dames.

## 9. Tests

Les tests (`tests/`) couvrent les règles critiques du domaine :

| Fichier | Ce qui est vérifié |
|---|---|
| `test_bases.py` | Couleur, Position, directions des pièces, plateau de départ |
| `test_regles.py` | Déplacements, prise obligatoire, prises multiples, dame volante (déplacement et prise à distance), arrêt à la promotion, fin de partie |
| `test_coup.py` | Exécution et annulation d'un coup (avec captures et promotion) |
| `test_partie.py` | Tours, coup invalide refusé, annulation, observateurs, victoire |
| `test_ia.py` | Stratégies d'IA, fabrique de joueurs, partie complète IA contre IA |
| `test_sauvegarde.py` | Aller-retour JSON et fichiers corrompus ou absents |

`tests/aides.py` permet de dessiner un plateau en texte (`. n . b`) pour écrire des tests lisibles.

## 10. Limites connues

- L'historique n'est pas sauvegardé : après un chargement, on ne peut pas annuler les coups joués avant.
- Les pions ne prennent que vers l'avant, et la règle de la « prise majoritaire » (obligation de prendre le plus de pièces possible) n'est pas appliquée.
- Il n'y a pas de partie nulle : s'il ne reste que quelques dames de chaque côté, la partie peut durer longtemps. On peut revenir au menu à tout moment.
- Le code respecte la PEP 8 (lignes de 79 caractères), vérifiée avec `pycodestyle`, et les *type hints* sont vérifiés avec `mypy --strict`.
