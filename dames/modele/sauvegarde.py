# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

from dames.modele.couleur import Couleur
from dames.modele.exceptions import SauvegardeCorrompueError
from dames.modele.fabrique import (
    ConfigurationPartie,
    FabriqueJoueurs,
    ModeJeu,
    NiveauIA,
)
from dames.modele.partie import Partie
from dames.modele.piece import Dame, Piece, Pion
from dames.modele.plateau import Plateau
from dames.modele.position import Position

VERSION_FORMAT = 1

# Pour recréer une pièce à partir de son symbole : un dictionnaire de
# fonctions (lambdas), comme la « table de symboles » vue en cours.
_CREER_PIECE: dict[str, Callable[[], Piece]] = {
    "b": lambda: Pion(Couleur.BLANC),
    "n": lambda: Pion(Couleur.NOIR),
    "B": lambda: Dame(Couleur.BLANC),
    "N": lambda: Dame(Couleur.NOIR),
}


class GestionnaireSauvegarde:
    """Écrit et lit une partie dans un fichier JSON.

    On sauvegarde le plateau, le tour et la configuration (mode et niveau).
    L'historique n'est pas sauvegardé : après un chargement, on ne peut pas
    annuler les anciens coups.
    """

    def sauvegarder(
        self, partie: Partie, configuration: ConfigurationPartie, chemin: Path
    ) -> None:
        pieces: list[dict[str, Any]] = []
        for couleur in Couleur:
            for pos in partie.plateau.pieces_de(couleur):
                piece = partie.plateau.piece_a(pos)
                if piece is not None:
                    pieces.append(
                        {
                            "ligne": pos.ligne,
                            "colonne": pos.colonne,
                            "symbole": piece.symbole(),
                        }
                    )
        donnees: dict[str, Any] = {
            "version": VERSION_FORMAT,
            "mode": configuration.mode.name,
            "niveau": configuration.niveau.name,
            "tour": partie.tour.name,
            "pieces": pieces,
        }
        with open(chemin, "w", encoding="utf-8") as fichier:
            json.dump(donnees, fichier, indent=4, ensure_ascii=False)

    def charger(self, chemin: Path) -> tuple[Partie, ConfigurationPartie]:
        try:
            with open(chemin, "r", encoding="utf-8") as fichier:
                donnees = json.load(fichier)
        except FileNotFoundError:
            raise SauvegardeCorrompueError(
                f"Aucune sauvegarde trouvée ({chemin.name})"
            )
        except (OSError, json.JSONDecodeError) as erreur:
            raise SauvegardeCorrompueError(f"Fichier illisible : {erreur}")

        try:
            if donnees["version"] != VERSION_FORMAT:
                raise SauvegardeCorrompueError(
                    "Version de sauvegarde inconnue"
                )
            configuration = ConfigurationPartie(
                ModeJeu[donnees["mode"]], NiveauIA[donnees["niveau"]]
            )
            tour = Couleur[donnees["tour"]]
            plateau = self._lire_plateau(donnees["pieces"])
        except (KeyError, TypeError, ValueError) as erreur:
            raise SauvegardeCorrompueError(f"Sauvegarde mal formée : {erreur}")

        partie = FabriqueJoueurs.creer_partie(configuration, plateau, tour)
        return partie, configuration

    @staticmethod
    def _lire_plateau(pieces: list[dict[str, Any]]) -> Plateau:
        plateau = Plateau()
        for donnee in pieces:
            position = Position(int(donnee["ligne"]), int(donnee["colonne"]))
            if not position.est_sur_plateau():
                raise ValueError(f"Position hors du plateau : {position}")
            plateau.placer(position, _CREER_PIECE[donnee["symbole"]]())
        return plateau
