class ApplicationError(Exception):
    pass


class ConfigurationError(ApplicationError):
    pass


class MissingConfigError(ConfigurationError):
    pass

class InvalidConfigError(ConfigurationError):
    pass


class DirectoryError(ApplicationError):
    pass


class InspectionError(ApplicationError):
    pass


class ProcessError(ApplicationError):
    pass


class CommandExecutionError(ApplicationError):
    pass


class ExportError(ApplicationError):
    pass
