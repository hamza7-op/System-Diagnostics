import os

from pathlib import Path
from dataclasses import dataclass
from dotenv import load_dotenv

from system_diagnostics.exceptions import MissingConfigError, InvalidConfigError, DirectoryError



parent_directory = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Configuration:

    app_name: str
    app_version: str
    app_env: str
    debug: bool

    data_dir: Path
    logs_dir: Path
    reports_dir: Path
    temp_dir: Path


    def __post_init__(self):

        if not isinstance(self.app_name, str):
            raise InvalidConfigError("Type de app_name n'est pas un string !")

        if not self.app_name.strip():
            raise MissingConfigError("app_name est vide !")

        if not isinstance(self.app_version, str):
            raise InvalidConfigError("Type de app_version n'est pas un string !")

        if not self.app_version.strip():
            raise MissingConfigError("app_version est vide !")

        if not isinstance(self.app_env, str):
            raise InvalidConfigError("Type de app_env n'est pas un string !")

        if not self.app_env.strip():
            raise MissingConfigError("app_env est vide !")

        valide_app_env = ("development", "testing", "production")

        if self.app_env not in valide_app_env:
            raise InvalidConfigError("La valeur de la variable environment app_env est invalide !")

        if not isinstance(self.debug, bool):
            raise InvalidConfigError("debug doit etre un boolean !")

        if self.debug is None:
            raise MissingConfigError("debug est vide !")


        if self.data_dir is None:
            raise MissingConfigError("data_dir est vide !")

        if not isinstance(self.data_dir, Path):
            raise InvalidConfigError("Le type de data_dir doit etre Path !")

        if self.logs_dir is None:
            raise MissingConfigError("logs_dir est vide !")

        if not isinstance(self.logs_dir, Path):
            raise InvalidConfigError("Le type de logs_dir doit etre Path !")

        if self.reports_dir is None:
            raise MissingConfigError("reports_dir est vide !")

        if not isinstance(self.reports_dir, Path):
            raise InvalidConfigError("Le type de reports_dir doit etre Path !")

        if self.temp_dir is None:
            raise MissingConfigError("temp_dir est vide !")

        if not isinstance(self.temp_dir, Path):
            raise InvalidConfigError("Le type de temp_dir doit etre Path !")



    def create_directories(self) -> None:

        directories = (self.data_dir, self.logs_dir, self.reports_dir, self.temp_dir)

        for d in directories:

            try:
                if d.exists():

                    if not d.is_dir():
                        raise DirectoryError("Le chemin n'est pas une repertoire")

                else:
                    d.mkdir(parents=True, exist_ok=True)

            except OSError as err:
                raise DirectoryError("Impossible de creer la repertoire !") from err



    def __str__(self) -> str:
        return (
            f"--------|{self.app_name} - {self.app_version}|--------\n"
            f"---------------[APPLICATION]--------------\n"
            f"DEBUG : {self.debug}\n"
            f"APP_ENV : {self.app_env}\n"
            f"---------------[DIRECTORIES]--------------\n"
            f"DATA_DIR_NAME : {self.data_dir}\n"
            f"LOGS_DIR_NAME : {self.logs_dir}\n"
            f"REPORTS_DIR_NAME : {self.reports_dir}\n"
            f"TEMP_DIR_NAME : {self.temp_dir}\n"
        )




def parse_bool(value: str) -> bool:

    if not isinstance(value, str):
        raise InvalidConfigError("La valeur a convertir doit etre un string !")

    if not value.strip():
        raise MissingConfigError("LA valeur a convertir et vide !")

    normalized_value = value.strip().lower()

    true_values = ("true", "on", "1", "yes")
    false_values = ("false", "off", "0", "no")

    if normalized_value in true_values:
        return True

    elif normalized_value in false_values:
        return False

    else:
        raise InvalidConfigError("Valeur invalide a convertir en boolean !")



def load_configuration() -> Configuration:

    env_path = parent_directory / ".env"
    load_dotenv(env_path)


    app_name = os.getenv("APP_NAME")
    app_version = os.getenv("APP_VERSION")
    app_env = os.getenv("APP_ENV")
    debug = os.getenv("DEBUG")

    data_dir = os.getenv("DATA_DIR", "data")
    logs_dir = os.getenv("LOGS_DIR", "logs")
    reports_dir = os.getenv("REPORTS_DIR", "reports")
    temp_dir = os.getenv("TEMP_DIR", "temp")


    if app_name is None:
        raise MissingConfigError(" La variable app_name est vide !")

    if app_version is None:
        raise MissingConfigError(" La variable app_version est vide !")

    if app_env is None:
        raise MissingConfigError(" La variable app_env est vide !")

    if debug is None:
        raise MissingConfigError(" La variable debug est vide !")


    configuration = Configuration(
        app_name=app_name.strip().lower(),
        app_version=app_version.strip().lower(),
        app_env=app_env.strip().lower(),
        debug=parse_bool(debug),
        data_dir=parent_directory / data_dir,
        logs_dir=parent_directory / logs_dir,
        reports_dir=parent_directory / reports_dir,
        temp_dir=parent_directory / temp_dir
    )

    return configuration
