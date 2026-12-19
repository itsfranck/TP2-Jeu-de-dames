# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Écran de jeu : le plateau à gauche, le panneau d'informations à droite."""

import pygame

from dames.modele.couleur import Couleur
from dames.modele.coup import Coup
from dames.modele.exceptions import CoupInvalideError
from dames.modele.fabrique import ConfigurationPartie, FabriqueJoueurs
from dames.modele.joueurs import JoueurIA
from dames.modele.partie import EtatPartie, Partie
from dames.modele.position import Position
from dames.modele.sauvegarde import GestionnaireSauvegarde
from dames.vue import constantes as c
from dames.vue.application import Application
from dames.vue.dessin import (
    case_sous_souris,
    dessiner_plateau,
    entourer_piece,
    marquer_destination,
)
from dames.vue.ecran import Ecran
from dames.vue.ecrans.fin import EcranFin
from dames.vue.widgets import Bouton

NOMS_COULEURS = {Couleur.BLANC: "Blancs", Couleur.NOIR: "Noirs"}
DELAI_AVANT_FIN_MS = 900


class EcranPartie(Ecran):
    def __init__(
        self,
        application: Application,
        configuration: ConfigurationPartie,
        partie: Partie | None = None,
    ) -> None:
        self.application = application
        self._configuration = configuration
        self._partie = (
            partie
            if partie is not None
            else FabriqueJoueurs.creer_partie(configuration)
        )
        self._partie.abonner(self._sur_changement)  # patron Observateur
        self._selection: Position | None = None
        self._message = ""
        self._moment_coup_ia: int | None = None
        self._moment_fin: int | None = None

        x = 8 * c.TAILLE_CASE + 16
        largeur = c.LARGEUR_PANNEAU - 32
        self._bouton_annuler = Bouton(
            pygame.Rect(x, 216, largeur, 44), "Annuler", self._annuler
        )
        self._boutons = [
            self._bouton_annuler,
            Bouton(
                pygame.Rect(x, 276, largeur, 44),
                "Sauvegarder",
                self._sauvegarder,
            ),
            Bouton(
                pygame.Rect(x, 336, largeur, 44), "Menu", self._retour_menu
            ),
        ]

    # --- Observateur : appelé par la Partie à chaque changement ---
    def _sur_changement(self) -> None:
        self._selection = None
        self._moment_coup_ia = None

    # --- Actions ---
    def _jouer(self, coup: Coup) -> None:
        try:
            self._partie.jouer(coup)
        except CoupInvalideError as erreur:
            self._message = str(erreur)

    def _annuler(self) -> None:
        try:
            self._partie.annuler_tour_humain()
            self._message = "Coup annulé"
        except CoupInvalideError as erreur:
            self._message = str(erreur)

    def _sauvegarder(self) -> None:
        from dames.vue.ecrans.menu import (
            FICHIER_SAUVEGARDE,
        )  # import local : évite un cycle

        try:
            GestionnaireSauvegarde().sauvegarder(
                self._partie, self._configuration, FICHIER_SAUVEGARDE
            )
            self._message = "Partie sauvegardée"
        except OSError as erreur:
            self._message = f"Échec : {erreur.strerror}"

    def _retour_menu(self) -> None:
        from dames.vue.ecrans.menu import (
            EcranMenu,
        )  # import local : évite un cycle

        self.application.changer_ecran(
            EcranMenu(self.application, self._configuration)
        )

    # --- Événements ---
    def gerer_evenement(self, evenement: pygame.event.Event) -> None:
        if (
            evenement.type == pygame.KEYDOWN
            and evenement.key == pygame.K_z
            and evenement.mod & pygame.KMOD_CTRL
        ):
            self._annuler()
        if evenement.type != pygame.MOUSEBUTTONDOWN or evenement.button != 1:
            return
        self._message = ""
        for bouton in self._boutons:
            if bouton.gerer_clic(evenement.pos):
                return
        if (
            self._partie.etat is EtatPartie.EN_COURS
            and self._partie.joueur_courant.est_humain()
        ):
            case = case_sous_souris(evenement.pos)
            if case is not None:
                self._cliquer_case(case)

    def _cliquer_case(self, case: Position) -> None:
        if self._selection is not None:
            for coup in self._partie.coups_depuis(self._selection):
                if coup.arrivee == case:
                    self._jouer(coup)
                    return
        if self._partie.coups_depuis(case):
            self._selection = case
        else:
            self._selection = None
            if (
                self._partie.plateau.piece_a(case) is not None
                and self._prise_obligatoire()
            ):
                self._message = "Prise obligatoire !"

    def _prise_obligatoire(self) -> bool:
        return any(coup.est_prise for coup in self._partie.coups_legaux())

    # --- Mise à jour : tour de l'IA et fin de partie ---
    def mettre_a_jour(self, temps_ms: int) -> None:
        if self._partie.etat is EtatPartie.TERMINEE:
            if self._moment_fin is None:
                self._moment_fin = temps_ms + DELAI_AVANT_FIN_MS
            elif temps_ms >= self._moment_fin:
                self.application.changer_ecran(
                    EcranFin(
                        self.application,
                        self._configuration,
                        self._partie,
                        self.dessiner,
                    )
                )
            return
        self._moment_fin = None

        joueur = self._partie.joueur_courant
        if isinstance(joueur, JoueurIA):
            if self._moment_coup_ia is None:
                self._moment_coup_ia = temps_ms + c.DELAI_IA_MS
            elif temps_ms >= self._moment_coup_ia:
                self._jouer(
                    joueur.choisir_coup(
                        self._partie.plateau, self._partie.coups_legaux()
                    )
                )

    # --- Dessin ---
    def dessiner(self, surface: pygame.Surface) -> None:
        dessiner_plateau(surface, self._partie.plateau)
        if (
            self._partie.joueur_courant.est_humain()
            and self._partie.etat is EtatPartie.EN_COURS
        ):
            self._dessiner_aides(surface)
        self._dessiner_panneau(surface)

    def _dessiner_aides(self, surface: pygame.Surface) -> None:
        coups = self._partie.coups_legaux()
        if any(coup.est_prise for coup in coups):
            # prise obligatoire : on entoure les pièces qui doivent prendre
            for depart in {coup.depart for coup in coups}:
                entourer_piece(surface, depart, c.AVERTISSEMENT)
        if self._selection is not None:
            entourer_piece(surface, self._selection, c.VERT)
            for coup in self._partie.coups_depuis(self._selection):
                marquer_destination(surface, coup.arrivee)

    def _dessiner_panneau(self, surface: pygame.Surface) -> None:
        app = self.application
        x0 = 8 * c.TAILLE_CASE
        panneau = pygame.Rect(x0, 0, c.LARGEUR_PANNEAU, c.HAUTEUR_FENETRE)
        pygame.draw.rect(surface, c.FOND, panneau)

        def ecrire(
            texte: str,
            x: int,
            y: int,
            police: pygame.font.Font,
            couleur: c.Rgb = c.TEXTE,
        ) -> None:
            surface.blit(police.render(texte, True, couleur), (x0 + x, y))

        # « ○ Tour : Blancs » (pastille vide pour les blancs, pleine sinon)
        tour = self._partie.tour
        pastille = (x0 + 18, 40)
        if tour is Couleur.NOIR:
            pygame.draw.circle(surface, c.PIECE_NOIRE, pastille, 6)
        pygame.draw.circle(surface, c.TEXTE, pastille, 6, 1)
        ecrire(f"Tour : {NOMS_COULEURS[tour]}", 32, 31, app.police_grasse)

        plateau = self._partie.plateau
        blancs = len(plateau.pieces_de(Couleur.BLANC))
        noirs = len(plateau.pieces_de(Couleur.NOIR))
        ecrire(f"Blancs : {blancs}", 16, 96, app.police)
        ecrire(f"Noirs : {noirs}", 16, 130, app.police)
        pygame.draw.line(
            surface, c.SEPARATEUR, (x0 + 16, 184), (x0 + 144, 184)
        )

        self._bouton_annuler.actif = self._partie.peut_annuler
        for bouton in self._boutons:
            bouton.dessiner(surface, app.police, app.police_grasse)

        joueur = self._partie.joueur_courant
        if (
            isinstance(joueur, JoueurIA)
            and self._partie.etat is EtatPartie.EN_COURS
        ):
            lignes = ["L'ordinateur", "réfléchit..."]
            couleur = c.TEXTE_DOUX
        else:
            lignes = _couper(self._message, 18)
            couleur = c.AVERTISSEMENT
        for i, ligne in enumerate(lignes):
            ecrire(ligne, 16, 404 + 20 * i, app.police_petite, couleur)
        ecrire(
            f"Coups joués : {self._partie.nombre_coups}",
            16,
            606,
            app.police_petite,
            c.TEXTE_DOUX,
        )


def _couper(texte: str, largeur: int) -> list[str]:
    """Coupe un message en lignes d'au plus `largeur` caractères."""
    lignes: list[str] = []
    for mot in texte.split():
        if lignes and len(lignes[-1]) + 1 + len(mot) <= largeur:
            lignes[-1] += " " + mot
        else:
            lignes.append(mot)
    return lignes
