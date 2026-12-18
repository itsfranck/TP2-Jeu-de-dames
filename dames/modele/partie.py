# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

from collections.abc import Callable
from enum import Enum, auto

from dames.modele.couleur import Couleur
from dames.modele.coup import Coup
from dames.modele.exceptions import CoupInvalideError
from dames.modele.joueurs import Joueur
from dames.modele.plateau import Plateau
from dames.modele.position import Position
from dames.modele.regles import Regles


class EtatPartie(Enum):
    EN_COURS = auto()
    TERMINEE = auto()


class Partie:
    """Le déroulement d'une partie : le tour, l'historique, et les
    observateurs.

    - Patron Commande : chaque coup joué est gardé dans l'historique pour
    pouvoir l'annuler.
    - Patron Observateur : la vue s'abonne avec `abonner()` et est avertie à
    chaque changement.
      La partie ne connaît jamais la vue : elle appelle seulement des
      fonctions.
    """

    def __init__(
        self,
        regles: Regles,
        joueurs: dict[Couleur, Joueur],
        plateau: Plateau | None = None,
        tour: Couleur = Couleur.BLANC,
    ) -> None:
        self._regles = regles
        self._joueurs = joueurs
        self._plateau = plateau if plateau is not None else Plateau.initial()
        self._tour = tour
        self._historique: list[Coup] = []
        self._observateurs: list[Callable[[], None]] = []
        self._etat = EtatPartie.EN_COURS
        self._gagnant: Couleur | None = None
        self._verifier_fin()  # utile pour une partie chargée déjà terminée

    # --- Lecture de l'état
    # ------------------------------------------------------
    @property
    def plateau(self) -> Plateau:
        return self._plateau

    @property
    def tour(self) -> Couleur:
        return self._tour

    @property
    def etat(self) -> EtatPartie:
        return self._etat

    @property
    def gagnant(self) -> Couleur | None:
        return self._gagnant

    @property
    def joueur_courant(self) -> Joueur:
        return self._joueurs[self._tour]

    @property
    def nombre_coups(self) -> int:
        return len(self._historique)

    @property
    def peut_annuler(self) -> bool:
        return len(self._historique) > 0

    def joueur(self, couleur: Couleur) -> Joueur:
        return self._joueurs[couleur]

    def coups_legaux(self) -> list[Coup]:
        if self._etat is EtatPartie.TERMINEE:
            return []
        return self._regles.coups_legaux(self._plateau, self._tour)

    def coups_depuis(self, depart: Position) -> list[Coup]:
        """Les coups légaux de la pièce sur cette case (pour la vue)."""
        return [coup for coup in self.coups_legaux() if coup.depart == depart]

    # --- Actions
    # ----------------------------------------------------------------
    def jouer(self, coup: Coup) -> None:
        if coup not in self.coups_legaux():
            raise CoupInvalideError("Ce coup n'est pas permis")
        coup.executer(self._plateau)
        self._historique.append(coup)
        self._tour = self._tour.adversaire()
        self._verifier_fin()
        self._notifier()

    def annuler_dernier_coup(self) -> None:
        if not self._historique:
            raise CoupInvalideError("Aucun coup à annuler")
        coup = self._historique.pop()
        coup.annuler(self._plateau)
        self._tour = self._tour.adversaire()
        self._etat = EtatPartie.EN_COURS
        self._gagnant = None
        self._notifier()

    def annuler_tour_humain(self) -> None:
        """Annule jusqu'à revenir au tour d'un humain.

        Contre l'IA, annuler une seule fois redonnerait la main à l'IA, qui
        rejouerait aussitôt.
        On annule donc aussi la réponse de l'IA.
        """
        self.annuler_dernier_coup()
        while self.peut_annuler and not self.joueur_courant.est_humain():
            self.annuler_dernier_coup()

    # --- Observateur
    # ------------------------------------------------------------
    def abonner(self, observateur: Callable[[], None]) -> None:
        self._observateurs.append(observateur)

    def _notifier(self) -> None:
        for observateur in self._observateurs:
            observateur()

    def _verifier_fin(self) -> None:
        if self._regles.est_terminee(self._plateau, self._tour):
            self._etat = EtatPartie.TERMINEE
            self._gagnant = self._tour.adversaire()
