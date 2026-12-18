# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

import random
from collections.abc import Callable

from dames.modele.coup import Coup
from dames.modele.piece import Dame, Pion
from dames.modele.plateau import Plateau
from dames.modele.regles import Regles

# Une stratégie d'IA : reçoit le plateau et les coups permis, retourne le coup
# choisi.
# Patron Stratégie « à la Python » : une simple fonction, pas une hiérarchie de
# classes.
StrategieIA = Callable[[Plateau, list[Coup]], Coup]

_regles = Regles()


def ia_facile(plateau: Plateau, coups: list[Coup]) -> Coup:
    """Choisit un coup au hasard."""
    return random.choice(coups)


def ia_moyenne(plateau: Plateau, coups: list[Coup]) -> Coup:
    """Choisit le coup qui a le meilleur score (au hasard entre les coups ex
    aequo).
    """
    return max(
        coups, key=lambda coup: (_score(plateau, coup), random.random())
    )


def _score(plateau: Plateau, coup: Coup) -> int:
    """Plus un coup capture de pièces, mieux c'est; une promotion vaut aussi
    des points.
    On perd des points si la pièce peut être prise juste après."""
    piece = plateau.piece_a(coup.depart)
    if piece is None:
        return 0

    score = 10 * len(coup.captures)

    # On simule le coup sur une COPIE du plateau : le vrai plateau ne change
    # pas.
    simulation = plateau.copier()
    coup.copier().executer(simulation)

    if isinstance(piece, Pion) and isinstance(
        simulation.piece_a(coup.arrivee), Dame
    ):
        score += 5

    reponses = _regles.coups_legaux(simulation, piece.couleur.adversaire())
    if any(coup.arrivee in reponse.captures for reponse in reponses):
        score -= 8
    return score
