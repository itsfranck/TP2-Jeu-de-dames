from dames.modele.couleur import Couleur
from dames.modele.coup import Coup
from dames.modele.piece import Piece, Pion
from dames.modele.plateau import Plateau
from dames.modele.position import Position


class Regles:
    """Calcule les coups légaux et détecte la fin de la partie."""

    def coups_legaux(self, plateau: Plateau, couleur: Couleur) -> list[Coup]:
        prises: list[Coup] = []
        simples: list[Coup] = []
        for depart in plateau.pieces_de(couleur):
            prises.extend(self._prises(plateau, depart))
            simples.extend(self._deplacements_simples(plateau, depart))
        if prises:
            return prises
        return simples

    def est_terminee(self, plateau: Plateau, couleur: Couleur) -> bool:
        return len(self.coups_legaux(plateau, couleur)) == 0

    def doit_promouvoir(self, pos: Position, piece: Piece) -> bool:
        return isinstance(piece, Pion) and pos.ligne == piece.couleur.rangee_promotion()

    def _deplacements_simples(self, plateau: Plateau, depart: Position) -> list[Coup]:
        piece = plateau.piece_a(depart)
        if piece is None:
            return []
        coups: list[Coup] = []
        for d_ligne, d_colonne in piece.directions():
            arrivee = depart.decaler(d_ligne, d_colonne)
            if arrivee.est_sur_plateau() and plateau.piece_a(arrivee) is None:
                coups.append(Coup([depart, arrivee]))
        return coups

    def _prises(self, plateau: Plateau, depart: Position) -> list[Coup]:
        piece = plateau.piece_a(depart)
        if piece is None:
            return []
        return self._prolonger(plateau, piece, [depart], [])

    def _prolonger(
        self, plateau: Plateau, piece: Piece, chemin: list[Position], captures: list[Position]
    ) -> list[Coup]:
        position = chemin[-1]
        coups: list[Coup] = []
        for d_ligne, d_colonne in piece.directions():
            milieu = position.decaler(d_ligne, d_colonne)
            arrivee = position.decaler(2 * d_ligne, 2 * d_colonne)
            if not self._peut_sauter(plateau, piece, chemin, captures, milieu, arrivee):
                continue
            nouveau_chemin = chemin + [arrivee]
            nouvelles_captures = captures + [milieu]
            if self.doit_promouvoir(arrivee, piece):
                suites: list[Coup] = []
            else:
                suites = self._prolonger(plateau, piece, nouveau_chemin, nouvelles_captures)
            if suites:
                coups.extend(suites)
            else:
                coups.append(Coup(nouveau_chemin, nouvelles_captures))
        return coups

    def _peut_sauter(
        self,
        plateau: Plateau,
        piece: Piece,
        chemin: list[Position],
        captures: list[Position],
        milieu: Position,
        arrivee: Position,
    ) -> bool:
        if not arrivee.est_sur_plateau():
            return False
        case_libre = plateau.piece_a(arrivee) is None or arrivee == chemin[0]
        adverse = plateau.piece_a(milieu)
        return (
            case_libre
            and adverse is not None
            and adverse.couleur is not piece.couleur
            and milieu not in captures
        )