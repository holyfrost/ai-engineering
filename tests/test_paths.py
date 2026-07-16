"""
Tests for the ensure_directories_exist function from paths.py
"""

from ai_engineering.paths import ensure_directories_exist


def test_creates_single_directory(tmp_path):
    """
    Creates one given directory.
    """
    new_dir = tmp_path / "test_data"
    ensure_directories_exist(new_dir)

    assert new_dir.exists()
    assert new_dir.is_dir()


def test_creates_multiple_directories(tmp_path):
    """
    Creates multiple given directories.
    """
    dir1 = tmp_path / "dir1"
    dir2 = tmp_path / "dir2"

    ensure_directories_exist(dir1, dir2)

    assert dir1.exists()
    assert dir2.exists()


def test_creates_nested_directories(tmp_path):
    """
    Creates nested directories if parent paths do not already exist.
    """
    nested_dir = tmp_path / "a" / "b" / "c"

    ensure_directories_exist(nested_dir)

    assert nested_dir.exists()
    assert nested_dir.is_dir()


def test_does_not_fail_if_directory_already_exists(tmp_path):
    """
    Does not throw an exception if the directory already exists.
    """
    existing_dir = tmp_path / "already_here"
    existing_dir.mkdir()

    ensure_directories_exist(existing_dir)

    assert existing_dir.exists()


def test_is_idempotent(tmp_path):
    """
    Is idempotent, meaning calling it multiple times with the same arguments does not cause an error.
    """
    new_dir = tmp_path / "idempotent_dir"

    ensure_directories_exist(new_dir)
    ensure_directories_exist(new_dir)

    assert new_dir.exists()


def test_no_arguments_creates_default_dirs(tmp_path, monkeypatch):
    """
    When no arguments are provided, DEFAULT_DIRS are used.
    """
    fake_root = tmp_path / "fake_project"
    fake_dirs = tuple(fake_root / f"dir_{i}" for i in range(3))

    monkeypatch.setattr("ai_engineering.paths.DEFAULT_DIRS", fake_dirs)

    ensure_directories_exist()

    for d in fake_dirs:
        assert d.exists()
        assert d.is_dir()


def test_empty_call_uses_default_dirs_object(monkeypatch, tmp_path):
    """
    Checks that when called without arguments, the function actually uses DEFAULT_DIRS,
    rather than creating some other set of paths.
    """
    called_dirs = []

    original_mkdir = type(tmp_path).mkdir

    def fake_mkdir(self, *args, **kwargs):
        called_dirs.append(self)
        return original_mkdir(self, *args, **kwargs)

    fake_root = tmp_path / "root"
    fake_dirs = (fake_root / "x", fake_root / "y")
    monkeypatch.setattr("ai_engineering.paths.DEFAULT_DIRS", fake_dirs)
    monkeypatch.setattr("pathlib.Path.mkdir", fake_mkdir)

    ensure_directories_exist()

    assert set(fake_dirs).issubset(set(called_dirs))


def test_no_side_effects_on_unrelated_paths(tmp_path):
    """
    Checks that the function does not create unnecessary directories beyond the ones passed.
    """
    target = tmp_path / "only_this"
    sibling = tmp_path / "sibling"

    ensure_directories_exist(target)

    assert target.exists()
    assert not sibling.exists()
