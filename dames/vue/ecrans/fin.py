# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Écran de fin de partie : la partie assombrie et une fenêtre de résultat."""

from collections.abc import Callable
from typing import TypeAlias

import pygame

from dames.modele.couleur import Couleur
from dames.modele.fabrique import ConfigurationPartie
from dames.modele.partie import Partie
from dames.vue import constantes as c
from dames.vue.application import Application
from dames.vue.dessin import assombrir
from dames.vue.ecran import Ecran
from dames.vue.widgets import Bouton, StyleBouton

DessinFond: TypeAlias = Callable[[pygame.Surface], None]


class EcranFin(Ecran):
    def __init__(
        self,
        application: Application,
        configuration: ConfigurationPartie,
        partie: Partie,
        dessiner_fond: DessinFond,
    ) -> None:
        self.application = application
        self._configuration = configuration
        self._partie = partie
        # Fonction qui redessine la partie terminée derrière la fenêtre
        self._dessiner_fond = dessiner_fond
        self._fenetre = pygame.Rect(160, 188, 480, 264)
        y = self._fenetre.y + 172
        self._boutons = [
            Bouton(
                pygame.Rect(self._fenetre.x + 32, y, 200, 48),
                "Rejouer",
                self._rejouer,
                StyleBouton.PRIMAIRE,
            ),
            Bouton(
                pygame.Rect(self._fenetre.right - 232, y, 200, 48),
                "Menu principal",
                self._menu,
            ),
        ]

    def _rejouer(self) -> None:
        # import local : évite une importation circulaire
        from dames.vue.ecrans.partie import EcranPartie

        self.application.changer_ecran(
            EcranPartie(self.application, self._configuration)
        )

    def _menu(self) -> None:
        # import local : évite une importation circulaire
        from dames.vue.ecrans.menu import EcranMenu

        self.application.changer_ecran(
            EcranMenu(self.application, self._configuration)
        )

    def gerer_evenement(self, evenement: pygame.event.Event) -> None:
        if evenement.type == pygame.MOUSEBUTTONDOWN and evenement.button == 1:
            for bouton in self._boutons:
                if bouton.gerer_clic(evenement.pos):
                    break

    def _textes(self) -> tuple[str, str]:
        nombre = f"Partie terminée en {self._partie.nombre_coups} coups"
        gagnant = self._partie.gagnant
        if gagnant is None:
            return "Partie nulle !", f"25 coups chacun sans prise · {nombre}"
        if gagnant is Couleur.BLANC:
            return "Victoire des Blancs !", nombre
        return "Victoire des Noirs !", nombre

    def dessiner(self, surface: pygame.Surface) -> None:
        app = self.application
        self._dessiner_fond(surface)
        assombrir(surface)

        pygame.draw.rect(surface, c.FOND, self._fenetre, border_radius=4)
        pygame.draw.rect(surface, c.BORDURE, self._fenetre, 1, border_radius=4)

        titre, sous_titre = self._textes()
        cx = self._fenetre.centerx
        image = app.police_titre.render(titre, True, c.TEXTE)
        surface.blit(image, image.get_rect(center=(cx, self._fenetre.y + 56)))
        image = app.police.render(sous_titre, True, c.TEXTE_DOUX)
        surface.blit(image, image.get_rect(center=(cx, self._fenetre.y + 104)))

        for bouton in self._boutons:
            bouton.dessiner(surface, app.police, app.police_grasse)
