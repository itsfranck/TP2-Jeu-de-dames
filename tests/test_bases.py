# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Tests des briques de base : Couleur, Position, pièces et Plateau."""

import pytest

from dames.modele.couleur import Couleur
from dames.modele.exceptions import CoupInvalideError
from dames.modele.piece import Dame, Pion
from dames.modele.plateau import Plateau
from dames.modele.position import Position


def test_adversaire() -> None:
    assert Couleur.BLANC.adversaire() is Couleur.NOIR
    assert Couleur.NOIR.adversaire() is Couleur.BLANC


def test_position_sur_plateau() -> None:
    assert Position(0, 0).est_sur_plateau()
    assert Position(7, 7).est_sur_plateau()
    assert not Position(8, 0).est_sur_plateau()
    assert not Position(0, -1).est_sur_plateau()


def test_position_decaler_cree_une_nouvelle_position() -> None:
    depart = Position(3, 4)
    assert depart.decaler(1, -1) == Position(4, 3)
    assert depart == Position(3, 4)  # immuable : l'original ne change pas


def test_pion_blanc_monte_et_pion_noir_descend() -> None:
    assert Pion(Couleur.BLANC).directions() == [(-1, -1), (-1, 1)]
    assert Pion(Couleur.NOIR).directions() == [(1, -1), (1, 1)]


def test_dame_va_dans_les_quatre_directions() -> None:
    assert len(Dame(Couleur.NOIR).directions()) == 4


def test_symboles() -> None:
    assert Pion(Couleur.BLANC).symbole() == "b"
    assert Dame(Couleur.NOIR).symbole() == "N"


def test_plateau_initial_a_douze_pions_par_joueur() -> None:
    plateau = Plateau.initial()
    assert len(plateau.pieces_de(Couleur.BLANC)) == 12
    assert len(plateau.pieces_de(Couleur.NOIR)) == 12


def test_plateau_initial_pieces_sur_cases_foncees() -> None:
    plateau = Plateau.initial()
    for couleur in Couleur:
        for pos in plateau.pieces_de(couleur):
            assert (pos.ligne + pos.colonne) % 2 == 1


def test_retirer_une_case_vide_leve_une_erreur() -> None:
    with pytest.raises(CoupInvalideError):
        Plateau().retirer(Position(4, 4))
