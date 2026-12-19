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


def test_dame_volante_glisse_sur_toute_la_diagonale() -> None:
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
    # 3 + 4 + 3 + 3 cases libres sur les quatre diagonales
    assert len(regles.coups_legaux(plateau, Couleur.BLANC)) == 13


def test_dame_s_arrete_devant_sa_propre_piece() -> None:
    plateau = plateau_depuis("""
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        B . . . b . . .
    """)
    arrivees = {
        coup.arrivee
        for coup in regles.coups_legaux(plateau, Couleur.BLANC)
        if coup.depart == Position(7, 0)
    }
    assert Position(1, 6) in arrivees
    assert Position(0, 7) in arrivees


def test_dame_prend_de_loin_et_choisit_sa_case_d_arrivee() -> None:
    # La dame en (7,0) prend le pion noir en (4,3) et peut atterrir
    # en (3,4), (2,5), (1,6) ou (0,7).
    plateau = plateau_depuis("""
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . n . . . .
        . . . . . . . .
        . . . . . . . .
        B . . . . . . .
    """)
    coups = regles.coups_legaux(plateau, Couleur.BLANC)
    assert all(coup.captures == [Position(4, 3)] for coup in coups)
    assert {coup.arrivee for coup in coups} == {
        Position(3, 4),
        Position(2, 5),
        Position(1, 6),
        Position(0, 7),
    }


def test_dame_ne_saute_pas_deux_pieces_collees() -> None:
    plateau = plateau_depuis("""
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . n . . .
        . . . n . . . .
        . . . . . . . .
        . . . . . . . .
        B . . . . . . .
    """)
    coups = regles.coups_legaux(plateau, Couleur.BLANC)
    assert all(not coup.est_prise for coup in coups)


def test_dame_prise_multiple_a_distance() -> None:
    # La dame prend (5,2), atterrit plus loin sur la diagonale, puis
    # continue en prenant (2,5) : les deux prises se font dans le même coup.
    plateau = plateau_depuis("""
        . . . . . . . .
        . . . . . . . .
        . . . . . n . .
        . . . . . . . .
        . . . . . . . .
        . . n . . . . .
        . . . . . . . .
        B . . . . . . .
    """)
    coups = regles.coups_legaux(plateau, Couleur.BLANC)
    assert coups
    assert all(len(coup.captures) == 2 for coup in coups)


def test_pion_ne_prend_pas_de_loin() -> None:
    plateau = plateau_depuis("""
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . n . . . . .
        . . . . . . . .
        . . . . b . . .
        . . . . . . . .
        . . . . . . . .
    """)
    coups = regles.coups_legaux(plateau, Couleur.BLANC)
    assert all(not coup.est_prise for coup in coups)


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
