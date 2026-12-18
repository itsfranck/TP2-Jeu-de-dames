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

RAYON_PIECE = 28


def rect_case(position: Position) -> pygame.Rect:
    return pygame.Rect(
        position.colonne * c.TAILLE_CASE,
        position.ligne * c.TAILLE_CASE,
        c.TAILLE_CASE,
        c.TAILLE_CASE,
    )


def case_sous_souris(pixel: tuple[int, int]) -> Position | None:
    """Convertit un clic en case du plateau (None hors du plateau)."""
    x, y = pixel
    position = Position(y // c.TAILLE_CASE, x // c.TAILLE_CASE)
    return position if position.est_sur_plateau() else None


def dessiner_plateau(surface: pygame.Surface, plateau: Plateau) -> None:
    for ligne in range(8):
        for colonne in range(8):
            fonce = (ligne + colonne) % 2 == 1
            couleur = c.CASE_FONCEE if fonce else c.CASE_CLAIRE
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
    if couleur is Couleur.BLANC:
        remplissage, contour = c.PIECE_BLANCHE, c.CONTOUR_BLANCHE
    else:
        remplissage, contour = c.PIECE_NOIRE, c.CONTOUR_NOIRE
    pygame.draw.circle(surface, remplissage, centre, RAYON_PIECE)
    pygame.draw.circle(surface, contour, centre, RAYON_PIECE, 1)
    if est_dame:
        # couronne blanche sur une dame noire, foncée sur une dame blanche
        dessiner_couronne(
            surface,
            centre,
            c.BLANC if couleur is Couleur.NOIR else c.PIECE_NOIRE,
        )


def dessiner_couronne(
    surface: pygame.Surface, centre: tuple[int, int], couleur: c.Rgb
) -> None:
    x, y = centre
    points = [
        (x - 11, y + 4),
        (x - 11, y - 7),
        (x - 5, y - 1),
        (x, y - 9),
        (x + 5, y - 1),
        (x + 11, y - 7),
        (x + 11, y + 4),
    ]
    pygame.draw.polygon(surface, couleur, points)
    pygame.draw.rect(surface, couleur, pygame.Rect(x - 11, y + 6, 23, 3))


def entourer_piece(
    surface: pygame.Surface, position: Position, couleur: c.Rgb
) -> None:
    """Anneau autour d'une pièce (sélection ou prise obligatoire)."""
    centre = rect_case(position).center
    pygame.draw.circle(surface, couleur, centre, RAYON_PIECE + 5, 3)


def marquer_destination(surface: pygame.Surface, position: Position) -> None:
    pygame.draw.circle(surface, c.VERT, rect_case(position).center, 9)


def assombrir(surface: pygame.Surface) -> None:
    """Voile sombre sur tout l'écran (derrière une fenêtre de dialogue)."""
    voile = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
    voile.fill((0, 0, 0, 120))
    surface.blit(voile, (0, 0))
