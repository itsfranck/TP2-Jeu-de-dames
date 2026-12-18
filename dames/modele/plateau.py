# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

from dames.modele.couleur import Couleur
from dames.modele.exceptions import CoupInvalideError
from dames.modele.piece import Piece, Pion
from dames.modele.position import Position


class Plateau:
    """Le damier : sait quelle pièce est sur quelle case."""

    def __init__(self) -> None:
        self._cases: dict[Position, Piece] = {}

    @classmethod
    def initial(cls) -> "Plateau":
        """Crée le plateau de départ : 12 pions de chaque couleur."""
        plateau = cls()
        for ligne in range(8):
            for colonne in range(8):
                if (ligne + colonne) % 2 == 1:  # case foncée
                    if ligne <= 2:  # lignes 0 à 2
                        plateau.placer(
                            Position(ligne, colonne), Pion(Couleur.NOIR)
                        )
                    elif ligne >= 5:  # lignes 5 à 7
                        plateau.placer(
                            Position(ligne, colonne), Pion(Couleur.BLANC)
                        )
        return plateau

    def piece_a(self, pos: Position) -> Piece | None:
        """La pièce sur cette case, ou None si elle est vide."""
        return self._cases.get(pos)

    def placer(self, pos: Position, piece: Piece) -> None:
        """Met une pièce sur une case."""
        self._cases[pos] = piece

    def retirer(self, pos: Position) -> Piece:
        """Enlève la pièce de la case et la retourne."""
        if pos not in self._cases:
            raise CoupInvalideError(f"Aucune pièce en {pos}")
        return self._cases.pop(pos)

    def copier(self) -> "Plateau":
        """Une copie indépendante du plateau (les pièces ne changent jamais, on
        peut les partager).
        """
        copie = Plateau()
        copie._cases = dict(self._cases)
        return copie

    def pieces_de(self, couleur: Couleur) -> list[Position]:
        """Les positions de toutes les pièces d'une couleur."""
        return [
            pos
            for pos, piece in self._cases.items()
            if piece.couleur is couleur
        ]

    def __str__(self) -> str:
        lignes = []
        for ligne in range(8):
            symboles = []
            for colonne in range(8):
                piece = self.piece_a(Position(ligne, colonne))
                symboles.append(piece.symbole() if piece else ".")
            lignes.append(" ".join(symboles))
        return "\n".join(lignes)
