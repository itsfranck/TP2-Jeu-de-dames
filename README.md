# Jeu de dames : TP2 POO 2

> Remise de la partie 1 : proposition de projet et conception préliminaire.
> Option A : jeu vidéo 2D avec `pygame`. Travail individuel.

## 1. Objectif

Un jeu de dames sur un plateau de 8×8 cases. On peut y jouer **contre un ami sur le même ordinateur** ou **contre l'ordinateur**, à deux niveaux de difficulté.

Le projet vise surtout une architecture orientée objet propre. Le **modèle** (les règles du jeu) est entièrement séparé de l'**affichage** `pygame` : il peut être testé avec `pytest` sans ouvrir de fenêtre.

## 2. Règles retenues

- Plateau de 8×8 cases. Chaque joueur a 12 pions, placés sur les cases foncées des 3 premières rangées.
- Les blancs commencent.
- Un pion se déplace d'une case en diagonale, vers l'avant.
- **La prise est obligatoire.** On saute par-dessus une pièce adverse adjacente si la case derrière est libre. Les prises peuvent s'enchaîner.
- Un pion qui atteint la dernière rangée devient une **dame**, qui peut aussi se déplacer vers l'arrière (d'une case).
- La partie se termine quand un joueur n'a plus de pièces ou ne peut plus jouer.

## 3. Fonctionnalités prévues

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
src/dames/
├── modele/          # Règles du jeu : aucun import de pygame
│   ├── couleur.py, position.py, piece.py, plateau.py
│   ├── coup.py, regles.py, partie.py
│   ├── joueurs.py, strategies.py, fabrique.py
│   ├── sauvegarde.py
│   └── exceptions.py
├── vue/             # Affichage et entrées pygame
│   ├── application.py
│   └── ecrans/ (menu.py, partie.py, fin.py)
└── main.py
tests/               # pytest sur le modèle
```

### Classes principales

| Classe | Rôle (une seule responsabilité) |
|---|---|
| `Position` (`@dataclass(frozen=True)`) | Coordonnée d'une case (valeur immuable) |
| `Couleur`, `EtatPartie`, `ModeJeu`, `NiveauIA` (`Enum`) | Valeurs fixes du jeu |
| `Piece` (abstraite) → `Pion`, `Dame` | Savoir dans quelles directions la pièce peut se déplacer |
| `Plateau` | Stocker quelle pièce est sur quelle case |
| `Regles` | Calculer les coups légaux et détecter la fin de partie |
| `Coup` | Un déplacement (avec ses prises) qui sait s'exécuter et s'annuler |
| `Joueur` (abstraite) → `JoueurHumain`, `JoueurIA` | Représenter qui joue |
| `Partie` | Orchestrer les tours, garder l'historique, avertir la vue |
| `FabriqueJoueurs` | Créer les bons joueurs selon le mode choisi au menu |
| `GestionnaireSauvegarde` | Écrire et lire une partie en JSON |
| `DamesError` → `CoupInvalideError`, `SauvegardeCorrompueError` | Exceptions métier |

### Patrons de conception prévus

| Patron | Où | Pourquoi |
|---|---|---|
| **Commande** | `Coup.executer()` / `Coup.annuler()` | Chaque coup garde ce qu'il a changé (pièces capturées, promotion), ce qui rend l'annulation simple et fiable. |
| **Stratégie** | `JoueurIA` reçoit une fonction `StrategieIA` | On change le niveau de l'IA sans créer de sous-classes : la stratégie est une simple fonction (`random.choice`, ou `max` avec une fonction de score). |
| **Observateur** | `Partie.abonner(callback)` | Le modèle avertit la vue quand il change, sans jamais la connaître. C'est ce qui assure le découplage modèle/vue. |
| **État** | `Application` et ses `Ecran` (menu, partie, fin) | Chaque écran gère ses propres événements et son propre dessin, ce qui évite un gros `if/elif` dans la boucle de jeu. |
| **Fabrique** | `FabriqueJoueurs.creer(mode, niveau)` | Le choix fait au menu crée les bons joueurs à un seul endroit. |

### Diagramme de classes

Le code source PlantUML du diagramme se trouve dans [`diagramme_classes.puml`](diagramme_classes.puml).

![Diagramme de classes](docs/diagramme_classes.png)

## 5. Maquettes

| Menu | Partie | Fin de partie |
|---|---|---|
| ![Menu](docs/maquette_menu.png) | ![Partie](docs/maquette_partie.png) | ![Fin](docs/maquette_fin.png) |

## 6. Technologies

- Python 3.12+ avec *type hints* partout
- `pygame` pour l'affichage
- `pytest` pour les tests du modèle
- `uv` pour gérer les dépendances

## 7. Lancement (partie 2)

```bash
uv sync
uv run python -m dames.main
uv run pytest
```