import json
import logging

from pathlib import Path
from system_diagnostics.exceptions import DirectoryError, ExportError


logger = logging.getLogger("system_diagnostics.exporter.json")


class JSONExporter:

    @staticmethod
    def validate_data(data: dict) -> None:

        if not isinstance(data, dict):
            raise TypeError("Les donnees a exportés doivent être un dictionnaire !")

        if not data:
            raise ValueError("Le dictionnaire et vide !")


    @staticmethod
    def validate_path(file_path: str) -> Path:

        if not isinstance(file_path, str):
            raise TypeError("Le chemin de fichier doit être une chaine de charateres !")

        if not file_path.strip():
            raise ValueError("Aucun chemin de fichier associe !")


        valide_file_path = Path(file_path.strip())


        if valide_file_path.suffix.lower().strip() != ".json":
            raise DirectoryError("Le fichier n'est sous forme JSON File !")

        if not valide_file_path.parent.exists():
            raise DirectoryError("Dossier parent n'existe pas !")

        if not valide_file_path.parent.is_dir():
            raise DirectoryError("L'élément parent n'est pas un dossier !")

        if valide_file_path.is_dir():
            raise DirectoryError("Le chemin est un dossier pas un fichier !")


        return valide_file_path


    def export(self, data: dict, file_path: str) -> dict:

        self.validate_data(data=data)
        valide_path = self.validate_path(file_path=file_path)

        try:
            logger.info("Debut d'exportation !")

            with valide_path.open("w", encoding="utf-8") as file:
                json.dump(
                    data,
                    file,
                    indent=4,
                    ensure_ascii=False,
                )


        except PermissionError as err:
            logger.exception("Permission necessaire !")
            raise ExportError("Permission necessaire !") from err

        except FileNotFoundError as err:
            logger.exception("Fichier introuvable !")
            raise ExportError("Fichier introuvable !") from err

        except OSError as err:
            logger.exception("Impossible d'exporter le fichier !")
            raise ExportError("Impossible d'exporter le fichier !") from err


        else:
            status = "success"
            exported_file_path = valide_path.resolve()
            file_size_bytes = valide_path.stat().st_size

            logger.info("Exportation a effectuée avec success.")

            return {
                    "status": status,
                    "file_path": str(exported_file_path),
                    "file_size_bytes": file_size_bytes
            }

        finally:
            logger.info("Fin d'exportation !")
