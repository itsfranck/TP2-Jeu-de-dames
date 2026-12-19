# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

from enum import Enum, auto


class Couleur(Enum):
    BLANC = auto()
    NOIR = auto()

    def adversaire(self) -> "Couleur":
        if self == Couleur.BLANC:
            return Couleur.NOIR
        else:
            return Couleur.BLANC

    def rangee_promotion(self) -> int:
        """La ligne où un pion de cette couleur devient une dame."""
        return 0 if self is Couleur.BLANC else 7
