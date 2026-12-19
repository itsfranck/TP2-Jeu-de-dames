# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Classe abstraite des écrans (patron État)."""

from abc import ABC, abstractmethod

import pygame


class Ecran(ABC):
    """Un état de l'application (menu, partie, fin).

    Chaque écran gère ses propres événements et son propre dessin.
    L'application délègue simplement à l'écran courant : pas de gros
    if/elif dans la boucle. Chaque sous-classe garde une référence vers
    l'application (self.application).
    """

    @abstractmethod
    def gerer_evenement(self, evenement: pygame.event.Event) -> None: ...

    def mettre_a_jour(self, temps_ms: int) -> None:
        """Appelé à chaque image. Par défaut, rien à faire."""

    @abstractmethod
    def dessiner(self, surface: pygame.Surface) -> None: ...
