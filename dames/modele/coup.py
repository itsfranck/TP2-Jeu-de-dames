# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

from dataclasses import dataclass, field

from dames.modele.piece import Dame, Piece, Pion
from dames.modele.plateau import Plateau
from dames.modele.position import Position


@dataclass
class Coup:
    """Un coup (patron Commande) : il sait se jouer et s'annuler."""

    chemin: list[Position]  # départ, ..., arrivée
    # pièces adverses prises
    captures: list[Position] = field(default_factory=list)

    # Mémoire pour l'annulation : pas dans le constructeur (init=False)
    _pieces_capturees: list[Piece] = field(default_factory=list, init=False)
    _a_ete_promu: bool = field(default=False, init=False)

    def copier(self) -> "Coup":
        """Un nouveau coup identique, sans mémoire (pour simuler)."""
        return Coup(list(self.chemin), list(self.captures))

    @property
    def depart(self) -> Position:
        return self.chemin[0]

    @property
    def arrivee(self) -> Position:
        return self.chemin[-1]

    @property
    def est_prise(self) -> bool:
        return len(self.captures) > 0

    def executer(self, plateau: Plateau) -> None:
        piece = plateau.retirer(self.depart)

        # On retire les pièces prises, en les GARDANT pour pouvoir annuler
        self._pieces_capturees = [
            plateau.retirer(pos) for pos in self.captures
        ]

        # Promotion : un pion qui atteint la dernière rangée devient une dame
        self._a_ete_promu = (
            isinstance(piece, Pion)
            and self.arrivee.ligne == piece.couleur.rangee_promotion()
        )
        if self._a_ete_promu:
            piece = Dame(piece.couleur)

        plateau.placer(self.arrivee, piece)

    def annuler(self, plateau: Plateau) -> None:
        piece = plateau.retirer(self.arrivee)
        if self._a_ete_promu:
            piece = Pion(piece.couleur)  # la dame redevient pion
        plateau.placer(self.depart, piece)

        # On remet chaque pièce capturée à sa place
        for i, pos in enumerate(self.captures):
            plateau.placer(pos, self._pieces_capturees[i])
