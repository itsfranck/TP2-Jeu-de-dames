from abc import ABC, abstractmethod

from dames.modele.couleur import Couleur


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
    def symbole(self) -> str:
        """Lettre qui représente la pièce en mode texte."""


class Pion(Piece):
    def directions(self) -> list[tuple[int, int]]:
        if self.couleur is Couleur.BLANC:
            return [(-1, -1), (-1, 1)]      # les blancs MONTENT vers la ligne 0
        return [(1, -1), (1, 1)]          # les noirs DESCENDENT

    def symbole(self) -> str:
        if self.couleur is Couleur.BLANC:
            return "b"
        if self.couleur is Couleur.NOIR:
            return "n"


class Dame(Piece):
    def directions(self) -> list[tuple[int, int]]:
        return [(-1,-1), (-1,1), (1,-1), (1,1)]                           # les QUATRE diagonales

    def symbole(self) -> str:
        if self.couleur is Couleur.BLANC:
            return "B"
        if self.couleur is Couleur.NOIR:
            return "N"

