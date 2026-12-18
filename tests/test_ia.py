# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Tests des stratégies d'IA et de la fabrique de joueurs."""

from dames.modele.couleur import Couleur
from dames.modele.fabrique import (
    ConfigurationPartie,
    FabriqueJoueurs,
    ModeJeu,
    NiveauIA,
)
from dames.modele.joueurs import JoueurHumain, JoueurIA
from dames.modele.plateau import Plateau
from dames.modele.regles import Regles
from dames.modele.strategies import ia_facile, ia_moyenne

from tests.aides import plateau_depuis

regles = Regles()


def test_ia_facile_choisit_un_coup_legal() -> None:
    plateau = Plateau.initial()
    coups = regles.coups_legaux(plateau, Couleur.NOIR)
    assert ia_facile(plateau, coups) in coups


def test_ia_moyenne_evite_de_se_faire_prendre() -> None:
    # Le pion noir en (2,3) : aller en (3,4) le ferait prendre par le blanc en
    # (4,5).
    plateau = plateau_depuis("""
        . . . . . . . .
        . . . . . . . .
        . . . n . . . .
        . . . . . . . .
        . . . . . b . .
        . . . . . . . .
        . . . . . . . .
        . . . . . . . .
    """)
    coups = regles.coups_legaux(plateau, Couleur.NOIR)
    for _ in range(20):
        assert ia_moyenne(plateau, coups).arrivee.colonne == 2


def test_ia_moyenne_ne_modifie_pas_le_plateau() -> None:
    plateau = Plateau.initial()
    avant = str(plateau)
    ia_moyenne(plateau, regles.coups_legaux(plateau, Couleur.NOIR))
    assert str(plateau) == avant


def test_fabrique_deux_humains() -> None:
    joueurs = FabriqueJoueurs.creer(
        ConfigurationPartie(ModeJeu.HUMAIN_CONTRE_HUMAIN)
    )
    assert all(isinstance(joueur, JoueurHumain) for joueur in joueurs.values())


def test_fabrique_contre_ia() -> None:
    joueurs = FabriqueJoueurs.creer(
        ConfigurationPartie(ModeJeu.HUMAIN_CONTRE_IA, NiveauIA.MOYEN)
    )
    assert isinstance(joueurs[Couleur.BLANC], JoueurHumain)
    assert isinstance(joueurs[Couleur.NOIR], JoueurIA)
    assert "Moyen" in joueurs[Couleur.NOIR].nom


def test_partie_complete_ia_contre_ia_se_termine() -> None:
    # Les deux camps jouent avec l'IA moyenne : la partie doit finir sans
    # erreur.
    partie = FabriqueJoueurs.creer_partie(
        ConfigurationPartie(ModeJeu.HUMAIN_CONTRE_HUMAIN)
    )
    for _ in range(500):
        coups = partie.coups_legaux()
        if not coups:
            break
        partie.jouer(ia_moyenne(partie.plateau, coups))
    assert partie.nombre_coups > 0
