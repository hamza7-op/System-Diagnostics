import getpass
import platform
import os
import logging
import subprocess

from system_diagnostics.exceptions import InspectionError, CommandExecutionError, ProcessError


logger = logging.getLogger("system_diagnostics.process")


def get_current_process_info() -> dict:

    try:
        logger.info("Debut de l'inspection du processus.")

        pid = os.getpid()
        ppid = os.getppid()
        username = getpass.getuser()
        operating_system = platform.system()
        current_directory = os.getcwd()

        logger.debug("Repertoire actuelle : %s", current_directory)
        logger.debug("PID récupère : %s", pid)
        logger.debug("PPID récupère : %s", ppid)
        logger.debug("Username récupère : %s", username)
        logger.debug("System d'exploitation récupère : %s", operating_system)

        logger.info("Inspection du processus terminée.")

        return {
            "pid": pid,
            "ppid": ppid,
            "username": username,
            "operating_system": operating_system,
            "current_directory": current_directory
        }

    except OSError as err:
        logger.exception("Erreur de récupérer les infos de processus !")
        raise InspectionError("Erreur de récupérer les infos de processus !") from err


def get_running_processes() -> dict:

    operating_system = platform.system()
    result = None
    cmd = None

    try:
        logger.info("Debut de récupérations des processus actifs !")

        if operating_system == "Windows":
            logger.debug("System identifie : Windows")

            cmd = ["tasklist"]


        elif operating_system == "Linux":
            logger.debug("System identifie : Linux")

            cmd = ["ps", "-eo", "pid,ppid,comm"]


        else:
            logger.error("Système non pris en charge : %s", operating_system)
            raise CommandExecutionError(f"System '{operating_system}' non prise en charge pour le moment !")


        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=True,
            timeout=15
        )

        logger.debug("Commande execute : %s", cmd)

        logger.info("Fin de récupérations des processus actifs !")

        return_code = result.returncode
        stdout = result.stdout
        stderr = result.stderr

        return {
            "operating_system": operating_system,
            "command": cmd,
            "return_code": return_code,
            "stdout": stdout,
            "stderr": stderr
        }


    except subprocess.CalledProcessError as err:
        logger.exception("Échec de récupération des processus")
        raise ProcessError("Échec de recuperation du processus !") from err


    except subprocess.TimeoutExpired as err:
        logger.exception("Délai maximal dépassé lors de la récupération des processus.")
        raise ProcessError("Délai maximal dépassé lors de la récupération des processus. !") from err


    except FileNotFoundError as err:
        logger.exception("Commande système introuvable.")
        raise CommandExecutionError("La commande système est introuvable.") from err


    except OSError as err:
        logger.exception("Erreur d'execution de commande !")
        raise CommandExecutionError("Erreur d'execution de commande !") from err

