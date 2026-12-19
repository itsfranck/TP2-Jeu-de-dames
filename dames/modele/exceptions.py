# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck


class DamesError(Exception):
    """Erreur de base de toutes les erreurs du jeu de dames."""


class CoupInvalideError(DamesError):
    """Levée quand un joueur tente un coup interdit par les règles."""


class SauvegardeCorrompueError(DamesError):
    """Levée quand un fichier de sauvegarde est illisible ou mal formé."""
