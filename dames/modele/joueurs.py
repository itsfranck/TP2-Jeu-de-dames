# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

from abc import ABC, abstractmethod

from dames.modele.couleur import Couleur
from dames.modele.coup import Coup
from dames.modele.plateau import Plateau
from dames.modele.strategies import StrategieIA


class Joueur(ABC):
    """Un joueur de la partie : humain ou IA."""

    def __init__(self, nom: str, couleur: Couleur) -> None:
        self._nom = nom
        self._couleur = couleur

    @property
    def nom(self) -> str:
        return self._nom

    @property
    def couleur(self) -> Couleur:
        return self._couleur

    @abstractmethod
    def est_humain(self) -> bool: ...


class JoueurHumain(Joueur):
    """Le coup est choisi par un clic dans la vue."""

    def est_humain(self) -> bool:
        return True


class JoueurIA(Joueur):
    """Le coup est choisi par une stratégie (patron Stratégie)."""

    def __init__(
        self, nom: str, couleur: Couleur, strategie: StrategieIA
    ) -> None:
        super().__init__(nom, couleur)
        self._strategie = strategie

    def est_humain(self) -> bool:
        return False

    def choisir_coup(self, plateau: Plateau, coups: list[Coup]) -> Coup:
        return self._strategie(plateau, coups)
