# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Petits éléments d'interface réutilisables."""

from collections.abc import Callable

import pygame

from dames.vue import constantes as c


class Bouton:
    """Un bouton cliquable : l'action est une fonction appelée au clic."""

    def __init__(
        self,
        rect: pygame.Rect,
        texte: str,
        action: Callable[[], None],
        actif: bool = True,
        selectionne: bool = False,
    ) -> None:
        self.rect = rect
        self.texte = texte
        self.action = action
        self.actif = actif
        self.selectionne = selectionne

    def gerer_clic(self, position: tuple[int, int]) -> bool:
        """Déclenche l'action si le clic est sur le bouton. Retourne True si le
        clic est utilisé.
        """
        if self.actif and self.rect.collidepoint(position):
            self.action()
            return True
        return False

    def dessiner(
        self, surface: pygame.Surface, police: pygame.font.Font
    ) -> None:
        if not self.actif:
            fond = c.BOUTON_INACTIF
        elif self.selectionne:
            fond = c.ACCENT
        elif self.rect.collidepoint(pygame.mouse.get_pos()):
            fond = c.BOUTON_SURVOL
        else:
            fond = c.BOUTON
        pygame.draw.rect(surface, fond, self.rect, border_radius=8)
        couleur_texte = c.TEXTE if self.actif else (130, 130, 130)
        image = police.render(self.texte, True, couleur_texte)
        surface.blit(image, image.get_rect(center=self.rect.center))
