# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

from typing import TypeAlias

from dames.modele.couleur import Couleur
from dames.modele.coup import Coup
from dames.modele.piece import Piece, Pion
from dames.modele.plateau import Plateau
from dames.modele.position import Position

Direction: TypeAlias = tuple[int, int]  # (d_ligne, d_colonne)


class Regles:
    """Calcule les coups légaux et détecte la fin de la partie.

    La même logique sert au pion et à la dame : seule la portée change
    (polymorphisme). Un pion va à 1 case; une dame « volante » glisse sur
    toute la diagonale et peut prendre une pièce éloignée, puis atterrir
    sur n'importe quelle case libre derrière elle.
    """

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
        return (
            isinstance(piece, Pion)
            and pos.ligne == piece.couleur.rangee_promotion()
        )

    # --- Déplacements sans prise ---
    def _deplacements_simples(
        self, plateau: Plateau, depart: Position
    ) -> list[Coup]:
        piece = plateau.piece_a(depart)
        if piece is None:
            return []
        coups: list[Coup] = []
        for d_ligne, d_colonne in piece.directions():
            arrivee = depart
            for _ in range(piece.portee()):
                arrivee = arrivee.decaler(d_ligne, d_colonne)
                if not self._case_libre(plateau, arrivee, depart):
                    break  # bord du plateau ou case occupée
                coups.append(Coup([depart, arrivee]))
        return coups

    # --- Prises ---
    def _prises(self, plateau: Plateau, depart: Position) -> list[Coup]:
        piece = plateau.piece_a(depart)
        if piece is None:
            return []
        return self._prolonger(plateau, piece, [depart], [])

    def _prolonger(
        self,
        plateau: Plateau,
        piece: Piece,
        chemin: list[Position],
        captures: list[Position],
    ) -> list[Coup]:
        """Recherche récursive des prises multiples à partir de la fin du
        chemin. On ne garde que les séquences menées jusqu'au bout."""
        position = chemin[-1]
        coups: list[Coup] = []
        for direction in piece.directions():
            for milieu, arrivee in self._sauts(
                plateau, piece, chemin[0], position, direction, captures
            ):
                nouveau_chemin = chemin + [arrivee]
                nouvelles_captures = captures + [milieu]
                if self.doit_promouvoir(arrivee, piece):
                    suites: list[Coup] = []
                else:
                    suites = self._prolonger(
                        plateau, piece, nouveau_chemin, nouvelles_captures
                    )
                if suites:
                    coups.extend(suites)
                else:
                    coups.append(Coup(nouveau_chemin, nouvelles_captures))
        return coups

    def _sauts(
        self,
        plateau: Plateau,
        piece: Piece,
        depart: Position,
        position: Position,
        direction: Direction,
        captures: list[Position],
    ) -> list[tuple[Position, Position]]:
        """Les sauts possibles dans une direction : (pièce prise, arrivée).

        1. On avance sur les cases libres (jusqu'à la portée de la pièce)
           pour trouver la première pièce sur la diagonale.
        2. Elle doit être adverse et pas déjà prise dans cette séquence.
        3. Chaque case libre juste derrière elle est une arrivée possible
           (une seule pour un pion, toutes les suivantes pour une dame).
        """
        d_ligne, d_colonne = direction
        milieu = position.decaler(d_ligne, d_colonne)
        distance = 1
        while distance < piece.portee() and self._case_libre(
            plateau, milieu, depart
        ):
            milieu = milieu.decaler(d_ligne, d_colonne)
            distance += 1

        adverse = plateau.piece_a(milieu) if milieu.est_sur_plateau() else None
        if (
            adverse is None
            or milieu == depart
            or adverse.couleur is piece.couleur
            or milieu in captures
        ):
            return []

        sauts: list[tuple[Position, Position]] = []
        arrivee = milieu.decaler(d_ligne, d_colonne)
        for _ in range(piece.portee()):
            if not self._case_libre(plateau, arrivee, depart):
                break
            sauts.append((milieu, arrivee))
            arrivee = arrivee.decaler(d_ligne, d_colonne)
        return sauts

    @staticmethod
    def _case_libre(
        plateau: Plateau, position: Position, depart: Position
    ) -> bool:
        """Case sur le plateau et vide. La case de départ compte comme vide :
        la pièce qui joue l'a quittée."""
        if not position.est_sur_plateau():
            return False
        return plateau.piece_a(position) is None or position == depart
