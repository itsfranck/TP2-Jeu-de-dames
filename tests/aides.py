# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Outils communs aux tests : construire un plateau à partir d'un dessin."""

from dames.modele.couleur import Couleur
from dames.modele.piece import Dame, Piece, Pion
from dames.modele.plateau import Plateau
from dames.modele.position import Position

_SYMBOLES: dict[str, Piece] = {
    "b": Pion(Couleur.BLANC),
    "n": Pion(Couleur.NOIR),
    "B": Dame(Couleur.BLANC),
    "N": Dame(Couleur.NOIR),
}


def plateau_depuis(dessin: str) -> Plateau:
    """Crée un plateau à partir de 8 lignes de 8 symboles (. = case vide).

    Exemple de ligne : ". n . . . . . ."
    """
    plateau = Plateau()
    lignes = [ligne.split() for ligne in dessin.strip().splitlines()]
    for ligne, symboles in enumerate(lignes):
        for colonne, symbole in enumerate(symboles):
            if symbole != ".":
                modele = _SYMBOLES[symbole]
                plateau.placer(
                    Position(ligne, colonne), type(modele)(modele.couleur)
                )
    return plateau
