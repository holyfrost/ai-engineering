class AIEngineeringError(Exception):
    """Base class for exceptions in the AI Engineering module."""

    pass


class ConfigurationError(AIEngineeringError):
    """Exception raised for errors in the configuration."""

    pass


class DatasetError(AIEngineeringError):
    """Exception raised for errors related to datasets."""

    pass
