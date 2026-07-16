"""
Utilities for project path management.
"""

from pathlib import Path

PROJECT_ROOT: Path = Path(__file__).resolve().parents[2]

ASSETS_DIR: Path = PROJECT_ROOT / "assets"
CONFIGS_DIR: Path = PROJECT_ROOT / "configs"
DATA_DIR: Path = PROJECT_ROOT / "data"
DOCS_DIR: Path = PROJECT_ROOT / "docs"
MODELS_DIR: Path = PROJECT_ROOT / "models"
NOTEBOOKS_DIR: Path = PROJECT_ROOT / "notebooks"
SCRIPTS_DIR: Path = PROJECT_ROOT / "scripts"
SRC_DIR: Path = PROJECT_ROOT / "src"
TESTS_DIR: Path = PROJECT_ROOT / "tests"
GITHUB_DIR: Path = PROJECT_ROOT / ".github"

WORKFLOWS_DIR: Path = GITHUB_DIR / "workflows"
RAW_DATA_DIR: Path = DATA_DIR / "raw"
EXTERNAL_DATA_DIR: Path = DATA_DIR / "external"
PROCESSED_DATA_DIR: Path = DATA_DIR / "processed"
PACKAGE_DIR: Path = SRC_DIR / "ai_engineering"

DEFAULT_DIRS: tuple[Path] = (
    PROJECT_ROOT,
    ASSETS_DIR,
    CONFIGS_DIR,
    DATA_DIR,
    DOCS_DIR,
    MODELS_DIR,
    NOTEBOOKS_DIR,
    SCRIPTS_DIR,
    SRC_DIR,
    TESTS_DIR,
    GITHUB_DIR,
    WORKFLOWS_DIR,
    RAW_DATA_DIR,
    EXTERNAL_DATA_DIR,
    PROCESSED_DATA_DIR,
    PACKAGE_DIR,
)


def ensure_directories_exist(*dirs: Path) -> None:
    target_dirs = dirs or DEFAULT_DIRS
    for directory in target_dirs:
        directory.mkdir(parents=True, exist_ok=True)
