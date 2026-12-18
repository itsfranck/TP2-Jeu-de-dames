# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Fenêtre pygame et boucle de jeu."""

import pygame

from dames.vue import constantes as c
from dames.vue.ecran import Ecran


class Application:
    """Contexte du patron État : garde l'écran courant et lui délègue tout."""

    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("Jeu de dames")
        self.surface = pygame.display.set_mode(
            (c.LARGEUR_FENETRE, c.HAUTEUR_FENETRE)
        )
        self.horloge = pygame.time.Clock()
        self.police_titre = pygame.font.Font(None, 64)
        self.police = pygame.font.Font(None, 32)
        self.police_moyenne = pygame.font.Font(None, 28)
        self.police_petite = pygame.font.Font(None, 24)
        self._ecran: Ecran | None = None
        self._en_cours = True

    def changer_ecran(self, ecran: Ecran) -> None:
        self._ecran = ecran

    def quitter(self) -> None:
        self._en_cours = False

    def executer(self, premier_ecran: Ecran) -> None:
        self.changer_ecran(premier_ecran)
        while self._en_cours and self._ecran is not None:
            for evenement in pygame.event.get():
                if evenement.type == pygame.QUIT:
                    self.quitter()
                else:
                    self._ecran.gerer_evenement(evenement)
            self._ecran.mettre_a_jour(pygame.time.get_ticks())
            self._ecran.dessiner(self.surface)
            pygame.display.flip()
            self.horloge.tick(c.IMAGES_PAR_SECONDE)
        pygame.quit()
