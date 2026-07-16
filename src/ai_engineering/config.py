from dataclasses import dataclass
from ai_engineering.version import __version__ as version


@dataclass(frozen=True)
class ProjectConfig:
    project_name: str = "AI_engineering"
    version: str = version
    author: str = "Gorskikh Igor"
    python_version: str = ">=3.13"
