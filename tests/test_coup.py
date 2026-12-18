# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Tests du patron Commande : un coup s'exécute et s'annule."""

from dames.modele.couleur import Couleur
from dames.modele.piece import Dame, Pion
from dames.modele.position import Position
from dames.modele.regles import Regles

from tests.aides import plateau_depuis


def test_executer_puis_annuler_restaure_le_plateau() -> None:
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
    avant = str(plateau)
    coup = Regles().coups_legaux(plateau, Couleur.BLANC)[0]

    coup.executer(plateau)
    assert plateau.piece_a(Position(2, 5)) is not None
    assert plateau.piece_a(Position(5, 2)) is None
    assert plateau.piece_a(Position(3, 4)) is None

    coup.annuler(plateau)
    assert str(plateau) == avant


def test_promotion_puis_annulation() -> None:
    plateau = plateau_depuis("""
        . . . . . . . .
        . . b . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
    """)
    coup = Regles().coups_legaux(plateau, Couleur.BLANC)[0]
    coup.executer(plateau)
    assert isinstance(plateau.piece_a(coup.arrivee), Dame)

    coup.annuler(plateau)
    assert isinstance(plateau.piece_a(Position(1, 2)), Pion)
