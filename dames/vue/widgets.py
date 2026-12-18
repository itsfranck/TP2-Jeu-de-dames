# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Petits éléments d'interface réutilisables."""

from collections.abc import Callable
from enum import Enum, auto

import pygame

from dames.vue import constantes as c


class StyleBouton(Enum):
    PRIMAIRE = auto()  # vert plein (action principale : Jouer, Rejouer)
    SECONDAIRE = auto()  # blanc avec bordure grise


class Bouton:
    """Un bouton cliquable : l'action est une fonction appelée au clic."""

    def __init__(
        self,
        rect: pygame.Rect,
        texte: str,
        action: Callable[[], None],
        style: StyleBouton = StyleBouton.SECONDAIRE,
        actif: bool = True,
        selectionne: bool = False,
    ) -> None:
        self.rect = rect
        self.texte = texte
        self.action = action
        self.style = style
        self.actif = actif
        self.selectionne = selectionne

    def gerer_clic(self, position: tuple[int, int]) -> bool:
        """Déclenche l'action si le clic est sur le bouton."""
        if self.actif and self.rect.collidepoint(position):
            self.action()
            return True
        return False

    def dessiner(
        self,
        surface: pygame.Surface,
        police: pygame.font.Font,
        police_grasse: pygame.font.Font,
    ) -> None:
        survol = self.actif and self.rect.collidepoint(pygame.mouse.get_pos())
        if self.style is StyleBouton.PRIMAIRE:
            fond = c.VERT_SURVOL if survol else c.VERT
            pygame.draw.rect(surface, fond, self.rect, border_radius=4)
            self._ecrire(surface, police_grasse, c.BLANC)
            return

        fond = c.SURVOL if survol else c.BLANC
        pygame.draw.rect(surface, fond, self.rect, border_radius=4)
        if self.selectionne:
            pygame.draw.rect(surface, c.VERT, self.rect, 2, border_radius=4)
            self._ecrire(surface, police_grasse, c.VERT, avec_point=True)
        else:
            pygame.draw.rect(surface, c.BORDURE, self.rect, 1, border_radius=4)
            couleur = c.TEXTE if self.actif else c.TEXTE_INACTIF
            self._ecrire(surface, police, couleur)

    def _ecrire(
        self,
        surface: pygame.Surface,
        police: pygame.font.Font,
        couleur: c.Rgb,
        avec_point: bool = False,
    ) -> None:
        image = police.render(self.texte, True, couleur)
        zone = image.get_rect(center=self.rect.center)
        if avec_point:  # le petit point devant l'option choisie
            zone.x += 8
            pygame.draw.circle(
                surface, couleur, (zone.x - 14, self.rect.centery), 4
            )
        surface.blit(image, zone)
