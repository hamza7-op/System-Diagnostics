import logging

from system_diagnostics.core.system_inspector import SystemInspector
from system_diagnostics.config import load_configuration
from system_diagnostics.exporters.json_exporter import JSONExporter


logger = logging.getLogger("system_diagnostics.core.manager")


class DiagnosticsManager:

    def __init__(self, inspector: SystemInspector, exporter: JSONExporter):

        if not isinstance(inspector, SystemInspector):
            raise TypeError("L'inspecteur doit etre un instance d'objet SystemInspector !")

        if not isinstance(exporter, JSONExporter):
            raise TypeError("L'exporteure n'est une instance d'objet JSONExporter !")

        self.inspector = inspector
        self.exporter = exporter

        self.configuration = load_configuration()


    def run_environment_diagnostic(self) -> dict:

        logger.info("Debut de diagnostic d'environement !")
        environment_diagnostic = self.inspector.inspect_environment()
        logger.info("Fin de diagnostic d'environement !")

        return environment_diagnostic



    def run_filesystem_diagnostic(self, directory_path: str) -> dict:

        logger.info("Debut de diagnostic des fichier de system !")
        filesystem_diagnostic = self.inspector.inspect_filesystem(directory_path=directory_path)
        logger.info("Fin de diagnostic des fichier de system !")

        return filesystem_diagnostic



    def run_process_diagnostic(self) -> dict:

        logger.info("Debut de diagnostic des processus de system !")
        result = {
            "current_process" : self.inspector.inspect_current_process(),
            "running_processes" : self.inspector.inspect_running_processes()
        }
        logger.info("Fin de diagnostic des processus de system !")

        return result


    def run_full_diagnostic(
            self,
            directory_path: str,
            export: bool = False,
            report_path: str = str(load_configuration().reports_dir / "diagnostic_report.json")
    ) -> dict:

        if type(export) is not bool:
            raise TypeError("Le valeur de l'export doit etre un boolean !")

        if not isinstance(report_path, str):
            raise TypeError("Le chemin d'export de rapport doit etre un string !")

        if not report_path.strip():
            raise ValueError("Aucun chemin associe a l'exportation !")


        logger.info("Debut de diagnostic complet du system !")

        app_name = self.configuration.app_name
        app_version = self.configuration.app_version

        process_diagnostic = self.run_process_diagnostic()

        environment = self.run_environment_diagnostic()
        filesystem = self.run_filesystem_diagnostic(directory_path)
        current_process = process_diagnostic.get("current_process")
        running_processes = process_diagnostic.get("running_processes")

        results = {
            "application": {
                "name": app_name,
                "version": app_version
            },
            "diagnostics": {
                "environment": environment,
                "filesystem": filesystem,
                "current_process": current_process,
                "running_processes": running_processes
            },
            "status": "success"
        }

        logger.info("Fin de diagnostic complet du system !")


        if not export:
            return results


        export_infos = self.export_diagnostic(data=results, file_path=report_path)
        results["export"] = export_infos

        return results


    def export_diagnostic(
            self,
            data: dict,
            file_path: str
    ) -> dict:

        if not isinstance(data, dict):
            raise TypeError("Les donnees doivent êtres dans un dictionnaire !")

        if not data:
            raise ValueError("Aucune donnees n'existe !")

        if not isinstance(file_path, str):
            raise TypeError("Le chemin du fichier d'export doit être un string !")

        if not file_path.strip():
            raise ValueError("Aucun chemin associe a l'exportation !")


        logger.info("Debut de l'export des résultats des diagnostiques !")
        export_info = self.exporter.export(data=data, file_path=file_path)
        logger.info("Fin de l'export des résultats des diagnostiques !")

        return export_info
