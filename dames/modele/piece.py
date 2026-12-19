# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

from abc import ABC, abstractmethod

from dames.modele.couleur import Couleur

# Une diagonale du damier 8 x 8 compte au plus 7 déplacements.
PORTEE_MAXIMALE = 7


class Piece(ABC):
    """Pièce du jeu : sait dans quelles directions elle peut se déplacer."""

    def __init__(self, couleur: Couleur) -> None:
        self._couleur = couleur

    @property
    def couleur(self) -> Couleur:
        return self._couleur

    @abstractmethod
    def directions(self) -> list[tuple[int, int]]:
        """Décalages (d_ligne, d_colonne) permis pour cette pièce."""

    @abstractmethod
    def portee(self) -> int:
        """Nombre maximal de cases parcourues dans une direction."""

    @abstractmethod
    def symbole(self) -> str:
        """Lettre qui représente la pièce en mode texte."""


class Pion(Piece):
    def directions(self) -> list[tuple[int, int]]:
        if self.couleur is Couleur.BLANC:
            return [(-1, -1), (-1, 1)]  # les blancs MONTENT vers la ligne 0
        return [(1, -1), (1, 1)]  # les noirs DESCENDENT

    def portee(self) -> int:
        return 1  # un pion avance d'une seule case

    def symbole(self) -> str:
        if self.couleur is Couleur.BLANC:
            return "b"
        if self.couleur is Couleur.NOIR:
            return "n"


class Dame(Piece):
    """Dame volante : elle glisse d'autant de cases libres qu'elle veut."""

    def directions(self) -> list[tuple[int, int]]:
        return [(-1, -1), (-1, 1), (1, -1), (1, 1)]  # les QUATRE diagonales

    def portee(self) -> int:
        return PORTEE_MAXIMALE  # toute la diagonale

    def symbole(self) -> str:
        if self.couleur is Couleur.BLANC:
            return "B"
        if self.couleur is Couleur.NOIR:
            return "N"
