import logging

from system_diagnostics.exceptions import DirectoryError, InspectionError
from pathlib import Path


logger = logging.getLogger("system_diagnostics.filesystem")


def inspect_directory(directory_path: str) -> dict:

    if not isinstance(directory_path, str):
        raise TypeError("Le chemin doit etre une chaine de caractères !")

    if not directory_path.strip():
        raise ValueError("Le chemin est vide !")


    valide_directory_path = directory_path.strip()
    directory_full_path = Path(valide_directory_path).resolve()

    if not directory_full_path.exists():
        raise DirectoryError("Le chemin de repertoire n'existe pas !")

    if not directory_full_path.is_dir():
        raise DirectoryError("Le chemin n'est pas une repertoire !")


    directory = str(directory_full_path)
    total_files = 0
    files = []
    total_directories = 0
    directories = []
    total_size_bytes = 0
    extensions = {}
    largest_files = []

    try:
        logger.info("Debut de l'inspection.")

        for item in directory_full_path.iterdir():

            if item.is_dir():
                total_directories += 1
                directories.append(item.name)

            elif item.is_file():
                total_files += 1
                files.append(item.name)

                file_size = item.stat().st_size
                total_size_bytes += file_size

                extension = item.suffix.lower() if item.suffix else "[sans extension]"
                extensions[extension] = extensions.get(extension, 0) + 1

                largest_files.append(
                    {
                        "name" : item.name,
                        "size_bytes" : file_size
                    }
                )

        largest_files = sorted(
            largest_files,
            key = lambda f : f['size_bytes'],
            reverse = True
        )


        logger.debug("Chemin analyse '%s'", directory_full_path)
        logger.debug("Nombre de fichiers '%d'", total_files)
        logger.debug("Nombre de repertoire '%d'", total_directories)
        logger.debug("Taille totale : %d octets", total_size_bytes)

        logger.info("Inspection terminée .")

        return {
            "directory": directory,
            "total_files": total_files,
            "files": files,
            "total_directories": total_directories,
            "directories": directories,
            "total_size_bytes": total_size_bytes,
            "extensions": extensions,
            "largest_files": largest_files[:5]
        }


    except OSError as err:
        logger.exception("Inspection du chemin échouée !")
        raise InspectionError("Erreur d'inspection du chemin !") from err



#print(inspect_directory(r"C:\Users\hamza\PycharmProjects\LearnPython\Python_pro_data_ml\7-Advanced_modules\3-Logs_module_logging\system_diagnostics"))
