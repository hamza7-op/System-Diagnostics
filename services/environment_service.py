import logging
import os
import platform
import sys
import getpass

from system_diagnostics.exceptions import InspectionError


logger = logging.getLogger("system_diagnostics.environment")


def get_environment_info() -> dict:

    try:
        logger.info("Debut d'inspection .")

        operating_system = platform.system()
        system_version = platform.version()
        architecture = platform.machine()

        current_directory = os.getcwd()

        python_version = platform.python_version()
        python_executable = sys.executable

        arguments = sys.argv

        username = getpass.getuser()

        logger.debug("Operation d'inspection reussitte !")
        logger.info("Fin d'inspection .")

        return {
            "operating_system": operating_system,
            "system_version": system_version,
            "architecture": architecture,
            "current_directory": current_directory,
            "python_version": python_version,
            "python_executable": python_executable,
            "arguments": arguments,
            "username": username
        }

    except OSError as err:
        logger.exception("Échec de l'inspection de l'environnement")
        raise InspectionError("Erreur d'inspection des informations d'environement !") from err


