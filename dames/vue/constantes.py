# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Dimensions, couleurs et polices de l'interface (thème des maquettes)."""

from typing import TypeAlias

LARGEUR_FENETRE = 800
HAUTEUR_FENETRE = 640
TAILLE_CASE = 80  # plateau de 8 x 80 = 640 pixels
LARGEUR_PANNEAU = LARGEUR_FENETRE - 8 * TAILLE_CASE
IMAGES_PAR_SECONDE = 60
DELAI_IA_MS = 600  # pause avant que l'IA joue, pour qu'on voie son coup

# Polices essayées dans l'ordre (Inter comme dans les maquettes Figma).
POLICES = "inter,segoeui,helveticaneue,arial"

Rgb: TypeAlias = tuple[int, int, int]  # (rouge, vert, bleu)

FOND: Rgb = (244, 244, 244)
TEXTE: Rgb = (34, 34, 34)
TEXTE_DOUX: Rgb = (110, 110, 110)
TEXTE_INACTIF: Rgb = (175, 175, 175)
BORDURE: Rgb = (190, 190, 190)
SEPARATEUR: Rgb = (210, 210, 210)
BLANC: Rgb = (255, 255, 255)
SURVOL: Rgb = (236, 236, 236)
VERT: Rgb = (36, 90, 64)
VERT_SURVOL: Rgb = (28, 72, 51)
AVERTISSEMENT: Rgb = (196, 120, 20)

CASE_CLAIRE: Rgb = (232, 232, 232)
CASE_FONCEE: Rgb = (143, 143, 143)
PIECE_BLANCHE: Rgb = (255, 255, 255)
CONTOUR_BLANCHE: Rgb = (85, 85, 85)
PIECE_NOIRE: Rgb = (42, 42, 42)
CONTOUR_NOIRE: Rgb = (15, 15, 15)
