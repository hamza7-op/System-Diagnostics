import logging

from system_diagnostics.services.environment_service import get_environment_info
from system_diagnostics.services.filesystem_service import inspect_directory
from system_diagnostics.services.process_service import get_running_processes, get_current_process_info



logger = logging.getLogger("system_diagnostics.core.inspector")


class SystemInspector:

    @staticmethod
    def inspect_environment() -> dict:

        logger.info("Début de l'inspection de l'environnement.")
        result = get_environment_info()
        logger.info("Inspection de l'environnement terminée.")

        return result


    @staticmethod
    def inspect_filesystem(directory_path: str) -> dict:
        logger.info("Début de l'inspection de chemin '%s' .", directory_path)
        result = inspect_directory(directory_path=directory_path)
        logger.info("Fin de l'inspection de chemin '%s' .", directory_path)

        return result


    @staticmethod
    def inspect_current_process() -> dict:
        logger.info("Début de l'inspection de processus actuel.")
        result = get_current_process_info()
        logger.info("Fin de l'inspection de processus actuel.")

        return result


    @staticmethod
    def inspect_running_processes() -> dict:
        logger.info("Début de l'inspection des processus active du system.")
        result = get_running_processes()
        logger.info("Fin de l'inspection des processus active du system.")

        return result


    @staticmethod
    def inspect_all(directory_path: str) -> dict:

        logger.info("Debut de l'inspection complete.")


        environment = SystemInspector.inspect_environment()
        filesystem = SystemInspector.inspect_filesystem(directory_path)
        current_process = SystemInspector.inspect_current_process()
        running_processes = SystemInspector.inspect_running_processes()

        inspection_result = {
            "environment": environment,
            "filesystem": filesystem,
            "current_process": current_process,
            "running_processes": running_processes
        }


        logger.info("Fin de l'inspection complete.")

        return inspection_result


