# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Écran du menu principal : choix du mode et du niveau."""

from pathlib import Path

import pygame

from dames.modele.exceptions import SauvegardeCorrompueError
from dames.modele.fabrique import ConfigurationPartie, ModeJeu, NiveauIA
from dames.modele.sauvegarde import GestionnaireSauvegarde
from dames.vue import constantes as c
from dames.vue.application import Application
from dames.vue.ecran import Ecran
from dames.vue.ecrans.partie import EcranPartie
from dames.vue.widgets import Bouton, StyleBouton

FICHIER_SAUVEGARDE = Path("sauvegarde.json")

# Colonne centrale du menu (comme dans la maquette)
GAUCHE = 160
LARGEUR = 480
DEMI = 232  # largeur d'un bouton quand il y en a deux côte à côte


class EcranMenu(Ecran):
    def __init__(
        self,
        application: Application,
        configuration: ConfigurationPartie | None = None,
    ) -> None:
        self.application = application
        configuration = configuration or ConfigurationPartie()
        self._mode = configuration.mode
        self._niveau = configuration.niveau
        self._message = ""

        droite = GAUCHE + LARGEUR - DEMI
        self._zones_mode = {
            ModeJeu.HUMAIN_CONTRE_HUMAIN: pygame.Rect(GAUCHE, 188, DEMI, 56),
            ModeJeu.HUMAIN_CONTRE_IA: pygame.Rect(droite, 188, DEMI, 56),
        }
        self._zones_niveau = {
            NiveauIA.FACILE: pygame.Rect(GAUCHE, 324, DEMI, 48),
            NiveauIA.MOYEN: pygame.Rect(droite, 324, DEMI, 48),
        }
        # Chaque bouton reçoit une lambda : la fonction à appeler au clic
        self._bouton_mode = {
            ModeJeu.HUMAIN_CONTRE_HUMAIN: Bouton(
                self._zones_mode[ModeJeu.HUMAIN_CONTRE_HUMAIN],
                ModeJeu.HUMAIN_CONTRE_HUMAIN.value,
                lambda: self._choisir_mode(ModeJeu.HUMAIN_CONTRE_HUMAIN),
            ),
            ModeJeu.HUMAIN_CONTRE_IA: Bouton(
                self._zones_mode[ModeJeu.HUMAIN_CONTRE_IA],
                ModeJeu.HUMAIN_CONTRE_IA.value,
                lambda: self._choisir_mode(ModeJeu.HUMAIN_CONTRE_IA),
            ),
        }
        self._bouton_niveau = {
            NiveauIA.FACILE: Bouton(
                self._zones_niveau[NiveauIA.FACILE],
                NiveauIA.FACILE.value,
                lambda: self._choisir_niveau(NiveauIA.FACILE),
            ),
            NiveauIA.MOYEN: Bouton(
                self._zones_niveau[NiveauIA.MOYEN],
                NiveauIA.MOYEN.value,
                lambda: self._choisir_niveau(NiveauIA.MOYEN),
            ),
        }
        self._bouton_jouer = Bouton(
            pygame.Rect(GAUCHE, 446, LARGEUR, 60),
            "Jouer",
            self._jouer,
            StyleBouton.PRIMAIRE,
        )
        self._bouton_charger = Bouton(
            pygame.Rect(GAUCHE, 526, 300, 48),
            "Charger une partie",
            self._charger,
        )
        self._bouton_quitter = Bouton(
            pygame.Rect(GAUCHE + 316, 526, LARGEUR - 316, 48),
            "Quitter",
            application.quitter,
        )
        self._actualiser_boutons()

    @property
    def configuration(self) -> ConfigurationPartie:
        return ConfigurationPartie(self._mode, self._niveau)

    def _tous_les_boutons(self) -> list[Bouton]:
        return (
            list(self._bouton_mode.values())
            + list(self._bouton_niveau.values())
            + [self._bouton_jouer, self._bouton_charger, self._bouton_quitter]
        )

    def _choisir_mode(self, mode: ModeJeu) -> None:
        self._mode = mode
        self._actualiser_boutons()

    def _choisir_niveau(self, niveau: NiveauIA) -> None:
        self._niveau = niveau
        self._actualiser_boutons()

    def _actualiser_boutons(self) -> None:
        for mode, bouton in self._bouton_mode.items():
            bouton.selectionne = mode is self._mode
        contre_ia = self._mode is ModeJeu.HUMAIN_CONTRE_IA
        for niveau, bouton in self._bouton_niveau.items():
            bouton.actif = contre_ia
            bouton.selectionne = contre_ia and niveau is self._niveau

    def _jouer(self) -> None:
        self.application.changer_ecran(
            EcranPartie(self.application, self.configuration)
        )

    def _charger(self) -> None:
        try:
            partie, configuration = GestionnaireSauvegarde().charger(
                FICHIER_SAUVEGARDE
            )
        except SauvegardeCorrompueError as erreur:
            self._message = str(erreur)
            return
        self.application.changer_ecran(
            EcranPartie(self.application, configuration, partie)
        )

    def gerer_evenement(self, evenement: pygame.event.Event) -> None:
        if evenement.type == pygame.MOUSEBUTTONDOWN and evenement.button == 1:
            self._message = ""
            for bouton in self._tous_les_boutons():
                if bouton.gerer_clic(evenement.pos):
                    break

    def dessiner(self, surface: pygame.Surface) -> None:
        app = self.application
        surface.fill(c.FOND)
        centre = c.LARGEUR_FENETRE // 2
        titre = app.police_titre.render("Jeu de dames", True, c.TEXTE)
        surface.blit(titre, titre.get_rect(center=(centre, 70)))

        for texte, y in (
            ("Mode de jeu", 150),
            ("Niveau de l'ordinateur", 286),
        ):
            surface.blit(
                app.police_grasse.render(texte, True, c.TEXTE), (GAUCHE, y)
            )
        note = app.police_petite.render(
            "Désactivé en mode Contre un ami", True, c.TEXTE_DOUX
        )
        surface.blit(note, (GAUCHE, 386))

        for bouton in self._tous_les_boutons():
            police_grasse = (
                app.police_grande
                if bouton is self._bouton_jouer
                else app.police_grasse
            )
            bouton.dessiner(surface, app.police, police_grasse)

        if self._message:
            image = app.police.render(self._message, True, c.AVERTISSEMENT)
            surface.blit(image, image.get_rect(center=(centre, 604)))
