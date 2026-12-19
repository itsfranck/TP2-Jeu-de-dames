# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Tests de la Partie : tours, annulation, observateurs et fin."""

import pytest

from dames.modele.couleur import Couleur
from dames.modele.coup import Coup
from dames.modele.exceptions import CoupInvalideError
from dames.modele.fabrique import ConfigurationPartie, FabriqueJoueurs, ModeJeu
from dames.modele.partie import COUPS_AVANT_NULLE, EtatPartie, Partie
from dames.modele.position import Position

from tests.aides import plateau_depuis

DEUX_HUMAINS = ConfigurationPartie(ModeJeu.HUMAIN_CONTRE_HUMAIN)


def nouvelle_partie() -> Partie:
    return FabriqueJoueurs.creer_partie(DEUX_HUMAINS)


def test_les_blancs_commencent_et_le_tour_change() -> None:
    partie = nouvelle_partie()
    assert partie.tour is Couleur.BLANC
    partie.jouer(partie.coups_legaux()[0])
    assert partie.tour is Couleur.NOIR
    assert partie.nombre_coups == 1


def test_coup_invalide_refuse() -> None:
    partie = nouvelle_partie()
    with pytest.raises(CoupInvalideError):
        partie.jouer(Coup([Position(5, 0), Position(3, 0)]))
    assert partie.tour is Couleur.BLANC  # rien n'a changé


def test_annuler_restaure_le_plateau_et_le_tour() -> None:
    partie = nouvelle_partie()
    avant = str(partie.plateau)
    partie.jouer(partie.coups_legaux()[0])
    partie.annuler_dernier_coup()
    assert str(partie.plateau) == avant
    assert partie.tour is Couleur.BLANC


def test_annuler_sans_historique_leve_une_erreur() -> None:
    with pytest.raises(CoupInvalideError):
        nouvelle_partie().annuler_dernier_coup()


def test_observateur_est_averti() -> None:
    partie = nouvelle_partie()
    appels: list[str] = []
    partie.abonner(lambda: appels.append("changement"))
    partie.jouer(partie.coups_legaux()[0])
    partie.annuler_dernier_coup()
    assert appels == ["changement", "changement"]


def test_coups_depuis_une_case() -> None:
    partie = nouvelle_partie()
    assert len(partie.coups_depuis(Position(5, 2))) == 2
    assert partie.coups_depuis(Position(6, 1)) == []  # bloqué derrière


def test_victoire_quand_l_adversaire_n_a_plus_de_pieces() -> None:
    plateau = plateau_depuis("""
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . n . . . .
        . . b . . . . .
        . . . . . . . .
        . . . . . . . .
    """)
    partie = FabriqueJoueurs.creer_partie(DEUX_HUMAINS, plateau)
    partie.jouer(partie.coups_legaux()[0])
    assert partie.etat is EtatPartie.TERMINEE
    assert partie.gagnant is Couleur.BLANC
    assert partie.coups_legaux() == []


def test_annuler_tour_humain_annule_aussi_la_reponse_de_l_ia() -> None:
    partie = FabriqueJoueurs.creer_partie(
        ConfigurationPartie(ModeJeu.HUMAIN_CONTRE_IA)
    )
    partie.jouer(partie.coups_legaux()[0])  # humain (blancs)
    ia = partie.joueur_courant
    assert not ia.est_humain()
    partie.jouer(partie.coups_legaux()[0])  # IA (noirs)
    partie.annuler_tour_humain()
    assert partie.nombre_coups == 0
    assert partie.tour is Couleur.BLANC


def test_partie_nulle_apres_25_coups_de_dames_sans_prise() -> None:
    plateau = plateau_depuis("""
        . N . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        B . . . . . . .
    """)
    partie = FabriqueJoueurs.creer_partie(DEUX_HUMAINS, plateau)
    # Les deux dames font des allers-retours sans jamais se prendre.
    aller_retour = {
        Couleur.BLANC: (Position(7, 0), Position(6, 1)),
        Couleur.NOIR: (Position(0, 1), Position(1, 2)),
    }
    for numero in range(COUPS_AVANT_NULLE):
        assert partie.etat is EtatPartie.EN_COURS
        case_a, case_b = aller_retour[partie.tour]
        depart, arrivee = (
            (case_a, case_b)
            if numero % 4 < 2
            else (
                case_b,
                case_a,
            )
        )
        partie.jouer(Coup([depart, arrivee]))
    assert partie.etat is EtatPartie.TERMINEE
    assert partie.est_nulle
    assert partie.gagnant is None

    partie.annuler_dernier_coup()
    assert partie.etat is EtatPartie.EN_COURS


def test_un_coup_de_pion_remet_le_compteur_a_zero() -> None:
    partie = nouvelle_partie()
    for _ in range(10):
        partie.jouer(partie.coups_legaux()[0])
    assert partie.etat is EtatPartie.EN_COURS
    assert not partie.est_nulle
