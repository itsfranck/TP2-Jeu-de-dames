# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Tests des règles : déplacements, prises et fin de partie."""

from dames.modele.couleur import Couleur
from dames.modele.plateau import Plateau
from dames.modele.position import Position
from dames.modele.regles import Regles

from tests.aides import plateau_depuis

regles = Regles()


def test_sept_coups_possibles_au_depart() -> None:
    # Rangée 5 : 4 pions blancs ; celui du bord n'a qu'une diagonale -> 7 coups
    assert len(regles.coups_legaux(Plateau.initial(), Couleur.BLANC)) == 7


def test_pion_ne_recule_pas() -> None:
    plateau = plateau_depuis("""
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . b . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
    """)
    arrivees = {
        coup.arrivee for coup in regles.coups_legaux(plateau, Couleur.BLANC)
    }
    assert arrivees == {Position(3, 2), Position(3, 4)}


def test_dame_peut_reculer() -> None:
    plateau = plateau_depuis("""
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . B . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
    """)
    assert len(regles.coups_legaux(plateau, Couleur.BLANC)) == 4


def test_prise_obligatoire() -> None:
    # Le pion blanc en (5,2) peut prendre ; le pion en (5,6) ne peut que se
    # déplacer.
    plateau = plateau_depuis("""
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . n . . . .
        . . b . . . b .
        . . . . . . . .
        . . . . . . . .
    """)
    coups = regles.coups_legaux(plateau, Couleur.BLANC)
    assert len(coups) == 1
    assert coups[0].chemin == [Position(5, 2), Position(3, 4)]
    assert coups[0].captures == [Position(4, 3)]


def test_prise_multiple() -> None:
    plateau = plateau_depuis("""
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . n . . .
        . . . . . . . .
        . . n . . . . .
        . b . . . . . .
        . . . . . . . .
    """)
    coups = regles.coups_legaux(plateau, Couleur.BLANC)
    assert len(coups) == 1
    assert coups[0].chemin == [Position(6, 1), Position(4, 3), Position(2, 5)]
    assert coups[0].captures == [Position(5, 2), Position(3, 4)]


def test_pas_de_prise_par_dessus_sa_propre_piece() -> None:
    plateau = plateau_depuis("""
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . b . . . .
        . . b . . . . .
        . . . . . . . .
        . . . . . . . .
    """)
    assert all(
        not coup.est_prise
        for coup in regles.coups_legaux(plateau, Couleur.BLANC)
    )


def test_prise_impossible_si_case_derriere_occupee() -> None:
    plateau = plateau_depuis("""
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . n . . .
        . . . n . . . .
        . . b . . . . .
        . . . . . . . .
        . . . . . . . .
    """)
    assert all(
        not coup.est_prise
        for coup in regles.coups_legaux(plateau, Couleur.BLANC)
    )


def test_prise_s_arrete_a_la_promotion() -> None:
    # Le pion blanc prend et arrive en ligne 0 : il s'arrête même si une autre
    # prise existerait pour une dame.
    plateau = plateau_depuis("""
        . . . . . . . .
        . . n . n . . .
        . . . b . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
    """)
    for coup in regles.coups_legaux(plateau, Couleur.BLANC):
        assert len(coup.captures) == 1
        assert coup.arrivee.ligne == 0


def test_partie_terminee_sans_pieces() -> None:
    plateau = plateau_depuis("""
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . b . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
    """)
    assert regles.est_terminee(plateau, Couleur.NOIR)
    assert not regles.est_terminee(plateau, Couleur.BLANC)


def test_partie_terminee_si_bloque() -> None:
    # Le pion noir en (0,1) est bloqué : (1,0) et (1,2) occupés, et les prises
    # sont impossibles.
    plateau = plateau_depuis("""
        . n . . . . . .
        b . b . . . . .
        . . . b . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
    """)
    assert regles.est_terminee(plateau, Couleur.NOIR)
