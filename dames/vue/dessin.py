# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Dessin du plateau, partagé par l'écran de partie et l'écran de fin."""

import pygame

from dames.modele.couleur import Couleur
from dames.modele.piece import Dame
from dames.modele.plateau import Plateau
from dames.modele.position import Position
from dames.vue import constantes as c


def rect_case(position: Position) -> pygame.Rect:
    return pygame.Rect(
        position.colonne * c.TAILLE_CASE,
        position.ligne * c.TAILLE_CASE,
        c.TAILLE_CASE,
        c.TAILLE_CASE,
    )


def case_sous_souris(pixel: tuple[int, int]) -> Position | None:
    """Convertit un clic en position sur le plateau (None si on clique sur le
    panneau).
    """
    x, y = pixel
    position = Position(y // c.TAILLE_CASE, x // c.TAILLE_CASE)
    return position if position.est_sur_plateau() else None


def dessiner_plateau(surface: pygame.Surface, plateau: Plateau) -> None:
    for ligne in range(8):
        for colonne in range(8):
            couleur = (
                c.CASE_FONCEE if (ligne + colonne) % 2 == 1 else c.CASE_CLAIRE
            )
            pygame.draw.rect(
                surface, couleur, rect_case(Position(ligne, colonne))
            )

    for camp in Couleur:
        for position in plateau.pieces_de(camp):
            piece = plateau.piece_a(position)
            if piece is not None:
                dessiner_piece(
                    surface, position, piece.couleur, isinstance(piece, Dame)
                )


def dessiner_piece(
    surface: pygame.Surface,
    position: Position,
    couleur: Couleur,
    est_dame: bool,
) -> None:
    centre = rect_case(position).center
    rayon = c.TAILLE_CASE // 2 - 10
    remplissage = (
        c.PIECE_BLANCHE if couleur is Couleur.BLANC else c.PIECE_NOIRE
    )
    pygame.draw.circle(
        surface, (0, 0, 0), (centre[0] + 2, centre[1] + 3), rayon
    )  # ombre
    pygame.draw.circle(surface, remplissage, centre, rayon)
    pygame.draw.circle(surface, c.CONTOUR, centre, rayon, 2)
    pygame.draw.circle(surface, c.CONTOUR, centre, rayon - 8, 1)
    if est_dame:
        dessiner_couronne(surface, centre)


def dessiner_couronne(
    surface: pygame.Surface, centre: tuple[int, int]
) -> None:
    x, y = centre
    points = [
        (x - 14, y + 8),
        (x - 14, y - 6),
        (x - 7, y + 1),
        (x, y - 10),
        (x + 7, y + 1),
        (x + 14, y - 6),
        (x + 14, y + 8),
    ]
    pygame.draw.polygon(surface, c.OR, points)
    pygame.draw.polygon(surface, (120, 90, 10), points, 2)


def surligner_case(
    surface: pygame.Surface,
    position: Position,
    couleur: c.Rgb,
    epaisseur: int = 4,
) -> None:
    pygame.draw.rect(surface, couleur, rect_case(position), epaisseur)


def marquer_destination(surface: pygame.Surface, position: Position) -> None:
    pygame.draw.circle(surface, c.ACCENT, rect_case(position).center, 12)
