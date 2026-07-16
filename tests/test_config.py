"""
Tests for the ProjectConfig dataclass in config.py.
"""

import dataclasses

import pytest

from ai_engineering.config import ProjectConfig
from ai_engineering.version import __version__ as expected_version


def test_default_values():
    """
    When created without arguments, all fields use their default values.
    """
    config = ProjectConfig()

    assert config.project_name == "AI_engineering"
    assert config.version == expected_version
    assert config.author == "Gorskikh Igor"
    assert config.python_version == ">=3.13"


def test_custom_values():
    """
    When created with arguments, all specified fields use their provided values.
    """
    config = ProjectConfig(
        project_name="OtherProject",
        version="9.9.9",
        author="Someone Else",
        python_version=">=3.10",
    )

    assert config.project_name == "OtherProject"
    assert config.version == "9.9.9"
    assert config.author == "Someone Else"
    assert config.python_version == ">=3.10"


def test_partial_override_keeps_other_defaults():
    """
    If only some fields are specified, the rest keep their default values.
    """
    config = ProjectConfig(author="Someone Else")

    assert config.project_name == "AI_engineering"
    assert config.version == expected_version
    assert config.author == "Someone Else"
    assert config.python_version == ">=3.13"


def test_instance_is_immutable():
    """
    After creation, no field can be modified (frozen=True).
    """
    config = ProjectConfig()

    with pytest.raises(dataclasses.FrozenInstanceError):
        config.project_name = "changed"

    with pytest.raises(dataclasses.FrozenInstanceError):
        config.version = "changed"

    with pytest.raises(dataclasses.FrozenInstanceError):
        config.author = "changed"

    with pytest.raises(dataclasses.FrozenInstanceError):
        config.python_version = "changed"


def test_instance_is_hashable():
    """
    Frozen dataclass supports hashing (can be used in set/dict).
    """
    config = ProjectConfig()

    assert hash(config) == hash(ProjectConfig())


def test_two_default_instances_are_equal():
    """
    Two instances with the same field values are equal.
    """
    assert ProjectConfig() == ProjectConfig()


def test_instances_with_different_values_are_not_equal():
    """
    Instances with different field values are not equal.
    """
    assert ProjectConfig() != ProjectConfig(project_name="Other")


def test_repr_contains_field_values():
    """
    String representation of the object includes values of all fields.
    """
    config = ProjectConfig()
    text = repr(config)

    assert "AI_engineering" in text
    assert "Gorskikh Igor" in text
    assert ">=3.13" in text


def test_version_field_uses_project_version_by_default():
    """
    By default, the version field is taken from the version.py module, not hardcoded.
    """
    config = ProjectConfig()

    assert config.version == expected_version
