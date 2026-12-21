import logging
import platform
import subprocess
import time

from system_diagnostics.exceptions import ProcessError, CommandExecutionError



logger = logging.getLogger("system_diagnostics.command")


WINDOWS_ALLOWED_COMMANDS = {
        "python": ["--version"],
        "whoami": [],
        "hostname": [],
        "ipconfig": []
}

LINUX_ALLOWED_COMMANDS = {
        "python": ["--version"],
        "whoami": [],
        "hostname": [],
        "uname": ["-a"],
        "ip": ["address"]
}


def get_allowed_commands() -> dict:

    operating_system = platform.system()

    if operating_system == "Windows":
        logger.debug("System d'exploitation Windows detecte")
        return WINDOWS_ALLOWED_COMMANDS

    elif operating_system == "Linux":
        logger.debug("System d'exploitation Linux detecte")
        return LINUX_ALLOWED_COMMANDS

    else:
        logger.error(f"System d'exploitation {operating_system} n'est pas en prise de charge pur le moment !")
        raise CommandExecutionError(
            "Système d'exploitation non pris en charge."
        )



def validate_command(command: list[str]) -> None:

    logger.info("Debut de validation de la commande.")

    if not isinstance(command, list):
        raise TypeError("La commande doit être une liste !")

    if not command:
        raise ValueError("Liste de commande est vide !")

    for item in command:
        if not isinstance(item, str):
            raise TypeError("Les arguments de la commandes doivent être des chaines de characters !")

        if not item.strip():
            raise ValueError("Argument vide !")


    ALLOWED_COMMNDS = get_allowed_commands()

    command_principale = command[0]
    command_arguments = command[1:]


    if command_principale  in ALLOWED_COMMNDS:
        logger.debug("Commande '%s' autorisée.", command_principale)

        if command_arguments == list(ALLOWED_COMMNDS[command_principale]):
            logger.info("Arguments '%s' autorise.", command_arguments)

        else:
            logger.error("Arguments '%s' non autorise !", command_arguments)
            raise CommandExecutionError("Argument non autorise !")

    else:
        logger.error("Commande '%s' non autorisée !", command_principale)
        raise CommandExecutionError("Commande non autorisée !")

    logger.info("Fin de validation de la commande.")



def execute_command(command: list[str], timeout: int = 15) -> dict:

    validate_command(command)

    if type(timeout) is not int:
        raise TypeError("Le timeout doit être un nombre entier !")

    if timeout <= 0:
        raise ValueError("Le timeout doit être positif !")


    start_time = time.perf_counter()

    try:
        logger.info("Debut d'exécution de la commande.")

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True,
            shell=False,
            timeout=timeout
        )

        return_code = result.returncode
        stdout = result.stdout
        stderr = result.stderr

        execution_results =  {
            "command": command,
            "return_code": return_code,
            "stdout": stdout,
            "stderr": stderr
        }


    except subprocess.CalledProcessError as err:
        logger.exception("Erreur d'exécution de la commande")
        raise ProcessError("Erreur d'exécution de la commande !") from err

    except subprocess.TimeoutExpired as err:
        logger.exception("Time dépasse pour executer la commande !")
        raise ProcessError("Time dépasse pour executer la commande !") from err

    except FileNotFoundError as err:
        logger.exception("Commande introuvable !")
        raise CommandExecutionError("Commande introuvable !") from err

    except PermissionError as err:
        logger.exception("Permission insuffisante pour exécuter la commande !")
        raise CommandExecutionError("Permission necessaire ! !") from err

    except OSError as err:
        logger.exception("Erreur d'exécution de la commande")
        raise CommandExecutionError("Erreur d'exécution de la commande !") from err


    else:
        logger.debug("Code de retour : %d", return_code)
        logger.debug("Longueur stdout : %d", len(stdout))
        logger.debug("Longueur stderr : %d", len(stderr))

        logger.info("Commande '%s' execute avec success .", command)

        return execution_results


    finally:
        end_time = time.perf_counter()

        temp_execution = end_time - start_time

        logger.debug("Temp d'exécution de la commande %.4f secondes.", temp_execution)
        logger.info("Fin d'exécution de la commande.")

