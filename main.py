# Nom : Franck Junior
# Numéro d'étudiant : 2544779
# GitHub : itsfranck

"""Point d'entrée du jeu de dames : uv run main.py"""

from dames.vue.application import Application
from dames.vue.ecrans.menu import EcranMenu


def main() -> None:
    application = Application()
    application.executer(EcranMenu(application))


if __name__ == "__main__":
    main()
