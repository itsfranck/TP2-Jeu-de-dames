from dames.modele.couleur import Couleur
from dames.modele.coup import Coup
from dames.modele.plateau import Plateau
from dames.modele.position import Position


class Regles:
    """Calcule les coups légaux et détecte la fin de la partie."""

    def coups_legaux(self, plateau: Plateau, couleur: Couleur) -> list[Coup]:
        """Tous les coups que ce joueur a le droit de jouer."""
        coups: list[Coup] = []
        for depart in plateau.pieces_de(couleur):
            coups.extend(self._deplacements_simples(plateau, depart))
        return coups

    def est_terminee(self, plateau: Plateau, couleur: Couleur) -> bool:
        """La partie est finie si ce joueur ne peut plus jouer."""
        return len(self.coups_legaux(plateau, couleur)) == 0

    def _deplacements_simples(self, plateau: Plateau, depart: Position) -> list[Coup]:
        """Les déplacements d'une case en diagonale, vers une case libre."""
        piece = plateau.piece_a(depart)
        if piece is None:
            return []
        coups: list[Coup] = []
        for d_ligne, d_colonne in piece.directions():
            arrivee = depart.decaler(d_ligne, d_colonne)
            if arrivee.est_sur_plateau() and plateau.piece_a(arrivee) is None:
                coups.append(Coup([depart, arrivee]))
        return coups