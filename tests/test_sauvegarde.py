# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Tests de la sauvegarde JSON et de la gestion des fichiers corrompus."""

from pathlib import Path

import pytest

from dames.modele.couleur import Couleur
from dames.modele.exceptions import SauvegardeCorrompueError
from dames.modele.fabrique import (
    ConfigurationPartie,
    FabriqueJoueurs,
    ModeJeu,
    NiveauIA,
)
from dames.modele.sauvegarde import GestionnaireSauvegarde

gestionnaire = GestionnaireSauvegarde()


def test_sauvegarder_puis_charger(tmp_path: Path) -> None:
    configuration = ConfigurationPartie(
        ModeJeu.HUMAIN_CONTRE_IA, NiveauIA.MOYEN
    )
    partie = FabriqueJoueurs.creer_partie(configuration)
    partie.jouer(partie.coups_legaux()[0])
    fichier = tmp_path / "partie.json"

    gestionnaire.sauvegarder(partie, configuration, fichier)
    chargee, configuration_chargee = gestionnaire.charger(fichier)

    assert str(chargee.plateau) == str(partie.plateau)
    assert chargee.tour is Couleur.NOIR
    assert configuration_chargee == configuration


def ecrire_fichier(chemin: Path, contenu: str) -> None:
    """Écrit un fichier texte de test (avec open, comme vu en cours)."""
    with open(chemin, "w", encoding="utf-8") as fichier:
        fichier.write(contenu)


def test_fichier_absent(tmp_path: Path) -> None:
    with pytest.raises(SauvegardeCorrompueError):
        gestionnaire.charger(tmp_path / "inexistant.json")


def test_json_invalide(tmp_path: Path) -> None:
    fichier = tmp_path / "partie.json"
    ecrire_fichier(fichier, "{ pas du json")
    with pytest.raises(SauvegardeCorrompueError):
        gestionnaire.charger(fichier)


def test_champ_manquant(tmp_path: Path) -> None:
    fichier = tmp_path / "partie.json"
    ecrire_fichier(fichier, '{"version": 1, "mode": "HUMAIN_CONTRE_IA"}')
    with pytest.raises(SauvegardeCorrompueError):
        gestionnaire.charger(fichier)


def test_symbole_inconnu(tmp_path: Path) -> None:
    fichier = tmp_path / "partie.json"
    ecrire_fichier(
        fichier,
        '{"version": 1, "mode": "HUMAIN_CONTRE_IA", "niveau": "FACILE",'
        ' "tour": "BLANC",'
        ' "pieces": [{"ligne": 5, "colonne": 0, "symbole": "x"}]}',
    )
    with pytest.raises(SauvegardeCorrompueError):
        gestionnaire.charger(fichier)
