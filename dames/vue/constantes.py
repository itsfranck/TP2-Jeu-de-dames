# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Dimensions et couleurs de l'interface."""

LARGEUR_FENETRE = 800
HAUTEUR_FENETRE = 640
TAILLE_CASE = 80  # plateau de 8 x 80 = 640 pixels
LARGEUR_PANNEAU = LARGEUR_FENETRE - 8 * TAILLE_CASE
IMAGES_PAR_SECONDE = 60
DELAI_IA_MS = 600  # pause avant que l'IA joue, pour qu'on voie son coup

Rgb = tuple[int, int, int]

CASE_CLAIRE: Rgb = (238, 220, 180)
CASE_FONCEE: Rgb = (120, 82, 52)
FOND_PANNEAU: Rgb = (40, 44, 52)
PIECE_BLANCHE: Rgb = (245, 245, 240)
PIECE_NOIRE: Rgb = (30, 30, 30)
CONTOUR: Rgb = (90, 90, 90)
ACCENT: Rgb = (46, 160, 90)
AVERTISSEMENT: Rgb = (230, 170, 40)
OR: Rgb = (230, 190, 40)
TEXTE: Rgb = (235, 235, 235)
TEXTE_SOMBRE: Rgb = (30, 30, 30)
BOUTON: Rgb = (70, 76, 88)
BOUTON_SURVOL: Rgb = (90, 98, 112)
BOUTON_INACTIF: Rgb = (55, 58, 64)
