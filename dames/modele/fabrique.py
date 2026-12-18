# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

from dataclasses import dataclass
from enum import Enum

from dames.modele.couleur import Couleur
from dames.modele.joueurs import Joueur, JoueurHumain, JoueurIA
from dames.modele.partie import Partie
from dames.modele.plateau import Plateau
from dames.modele.regles import Regles
from dames.modele.strategies import StrategieIA, ia_facile, ia_moyenne


class ModeJeu(Enum):
    HUMAIN_CONTRE_HUMAIN = "Contre un ami"
    HUMAIN_CONTRE_IA = "Contre l'ordinateur"


class NiveauIA(Enum):
    FACILE = "Facile"
    MOYEN = "Moyen"


@dataclass(frozen=True)
class ConfigurationPartie:
    """Les choix faits au menu. Immuable : c'est un simple objet-valeur."""

    mode: ModeJeu = ModeJeu.HUMAIN_CONTRE_IA
    niveau: NiveauIA = NiveauIA.FACILE


class FabriqueJoueurs:
    """Patron Fabrique : crée les joueurs et la partie selon le menu."""

    _STRATEGIES: dict[NiveauIA, StrategieIA] = {
        NiveauIA.FACILE: ia_facile,
        NiveauIA.MOYEN: ia_moyenne,
    }

    @staticmethod
    def creer(configuration: ConfigurationPartie) -> dict[Couleur, Joueur]:
        blanc = JoueurHumain("Joueur 1", Couleur.BLANC)
        noir: Joueur
        if configuration.mode is ModeJeu.HUMAIN_CONTRE_HUMAIN:
            noir = JoueurHumain("Joueur 2", Couleur.NOIR)
        else:
            strategie = FabriqueJoueurs._STRATEGIES[configuration.niveau]
            noir = JoueurIA(
                f"Ordinateur ({configuration.niveau.value})",
                Couleur.NOIR,
                strategie,
            )
        return {Couleur.BLANC: blanc, Couleur.NOIR: noir}

    @staticmethod
    def creer_partie(
        configuration: ConfigurationPartie,
        plateau: Plateau | None = None,
        tour: Couleur = Couleur.BLANC,
    ) -> Partie:
        return Partie(
            Regles(), FabriqueJoueurs.creer(configuration), plateau, tour
        )
