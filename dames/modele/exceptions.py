class DamesError(Exception):
    """Erreur de base de toutes les erreurs du jeu de dames."""


class CoupInvalideError(DamesError):
    """Levée quand un joueur tente un coup qui n'est pas permis par les règles."""


class SauvegardeCorrompueError(DamesError):
    """Levée quand un fichier de sauvegarde est illisible ou mal formé.""" 