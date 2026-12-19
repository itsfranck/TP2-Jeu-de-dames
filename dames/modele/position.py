# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

from dataclasses import dataclass


@dataclass(frozen=True)
class Position:
    ligne: int
    colonne: int

    def est_sur_plateau(self) -> bool:
        return 0 <= self.ligne <= 7 and 0 <= self.colonne <= 7

    def decaler(self, d_ligne: int, d_colonne: int) -> "Position":
        return Position(self.ligne + d_ligne, self.colonne + d_colonne)
