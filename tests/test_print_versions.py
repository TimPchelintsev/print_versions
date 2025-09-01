from print_versions import __version__, get_versions, print_versions, get_all_installed_versions, print_all_installed_versions, print_combined_versions


def test_get_versions():
    expected = {"print_versions": __version__}
    res = get_versions(globals(), skip=None)
    assert res == expected


def test_print_versions(capsys):
    expected = f"print_versions={__version__}\n"
    print_versions(globals(), skip=None)
    captured = capsys.readouterr()
    assert captured.out == expected


def test_get_all_installed_versions():
    """Test that we can get versions of installed packages."""
    versions = get_all_installed_versions(skip=["print_versions"])
    # Should contain at least some packages
    assert len(versions) > 0
    # Should not contain skipped packages
    assert "print_versions" not in versions


def test_print_all_installed_versions(capsys):
    """Test printing all installed package versions."""
    print_all_installed_versions(skip=["print_versions"])
    captured = capsys.readouterr()
    # Should print something
    assert len(captured.out) > 0
    # Should not contain skipped packages
    assert "print_versions=" not in captured.out


def test_print_combined_versions(capsys):
    """Test the combined output function."""
    print_combined_versions(globals(), skip=["print_versions"])
    captured = capsys.readouterr()
    # Should contain both sections
    assert "=== Imported Modules ===" in captured.out
    assert "=== All Installed Packages ===" in captured.out
