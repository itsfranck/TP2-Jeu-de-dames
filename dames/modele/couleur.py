from enum import Enum, auto


class Couleur(Enum):
    BLANC = auto()
    NOIR = auto()

    def adversaire(self) -> "Couleur":
        if self == Couleur.BLANC:
            return Couleur.NOIR
        else:
            return Couleur.BLANC