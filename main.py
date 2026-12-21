import json
import logging
import sys

from system_diagnostics.exceptions import ApplicationError, ExportError

from system_diagnostics.logging_config import setup_logging

from system_diagnostics.core.system_inspector import SystemInspector
from system_diagnostics.core.diagnostics_manager import DiagnosticsManager

from system_diagnostics.exporters.json_exporter import JSONExporter
from system_diagnostics.cli.argument_parser import parse_arguments


def main():

    # --------------------------------------------------
    # 1. Initialisation
    # --------------------------------------------------

    setup_logging()

    logger = logging.getLogger("system_diagnostics.main")

    try:
        args = parse_arguments()

        system_inspector = SystemInspector()
        json_exporter = JSONExporter()

        diagnostic_manager = DiagnosticsManager(
            inspector=system_inspector,
            exporter=json_exporter
        )

        # --------------------------------------------------
        # 2. Validation des combinaisons d'arguments
        # --------------------------------------------------

        if (args.export is not None or args.report is not None) and not args.full_diagnostic:
            raise ValueError(
                "L'exportation est uniquement disponible avec --full-diagnostic."
            )

        if args.report is not None and args.export is None:
            raise ValueError(
                "L'option --report nécessite l'option --export json."
            )

        # --------------------------------------------------
        # 3. Exécution du diagnostic sélectionné
        # --------------------------------------------------

        logger.info("Démarrage de l'application.")

        results = None

        if args.environment:

            results = diagnostic_manager.run_environment_diagnostic()

        elif args.filesystem:

            results = diagnostic_manager.run_filesystem_diagnostic(
                directory_path=args.directory
            )

        elif args.processes:

            results = diagnostic_manager.run_process_diagnostic()

        elif args.full_diagnostic:

            if args.export == "json":

                if args.report is not None:

                    results = diagnostic_manager.run_full_diagnostic(
                        directory_path=args.directory,
                        export=True,
                        report_path=args.report
                    )

                else:

                    results = diagnostic_manager.run_full_diagnostic(
                        directory_path=args.directory,
                        export=True
                    )

            else:

                results = diagnostic_manager.run_full_diagnostic(
                    directory_path=args.directory,
                    export=False
                )

        # --------------------------------------------------
        # 4. Affichage des résultats
        # --------------------------------------------------

        print(
            json.dumps(
                results,
                indent=4,
                ensure_ascii=False,
                default=str
            )
        )

        logger.info("Fin de l'application.")

        return 0


    except ApplicationError as err:
        logger.error("Erreur de l'application : %s", err)
        print("[ERREUR] Erreur d'application !")
        return 1

    except KeyboardInterrupt:
        logger.info("Arrêt propre du programme")
        return 130

    except Exception:
        logger.exception("Erreur inattendue de l'application.")
        print("[ERREUR] Une erreur inattendue est survenue. Consultez les logs.")
        return 1


if __name__ == "__main__":
    sys.exit(main())


