
import argparse


def parse_arguments():

    parser = argparse.ArgumentParser(
        prog="system-diagnostics",
        description=(
            "System Diagnostics : outil d'inspection "
            "et de diagnostic du système."
        ),
        epilog=(
            "Exemple : python main.py --full-diagnostic "
            "--export json"
        ),
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
        allow_abbrev=False
    )

    # --------------------------------------------------
    # 1. Modes de diagnostic
    # --------------------------------------------------

    diagnostic_group = parser.add_mutually_exclusive_group(
        required=True
    )

    diagnostic_group.add_argument(
        "--environment",
        action="store_true",
        help="Inspecter l'environnement système."
    )

    diagnostic_group.add_argument(
        "--filesystem",
        action="store_true",
        help="Inspecter un répertoire du système de fichiers."
    )

    diagnostic_group.add_argument(
        "--processes",
        action="store_true",
        help="Inspecter les processus du système."
    )

    diagnostic_group.add_argument(
        "--full-diagnostic",
        action="store_true",
        help="Effectuer un diagnostic complet du système."
    )

    # --------------------------------------------------
    # 2. Options générales
    # --------------------------------------------------

    general_group = parser.add_argument_group(
        "Options générales"
    )

    general_group.add_argument(
        "--directory",
        type=str,
        default=".",
        help="Répertoire à inspecter."
    )

    # --------------------------------------------------
    # 3. Options d'exportation
    # --------------------------------------------------

    export_group = parser.add_argument_group(
        "Options d'exportation"
    )

    export_group.add_argument(
        "--export",
        choices=("json",),
        default=None,
        help="Format d'exportation du diagnostic."
    )

    export_group.add_argument(
        "--report",
        type=str,
        default=None,
        help="Chemin du rapport à générer."
    )

    # --------------------------------------------------
    # 4. Analyse des arguments
    # --------------------------------------------------

    args = parser.parse_args()

    return args
