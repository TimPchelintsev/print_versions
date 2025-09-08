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
    # Should be sorted alphabetically by package name (case-insensitive)
    package_names = list(versions.keys())
    sorted_names = sorted(package_names, key=str.lower)
    assert package_names == sorted_names, f"Package names should be sorted case-insensitively, got: {package_names[:10]}"


def test_get_all_installed_versions_with_only():
    """Test that we can filter to only specific packages."""
    # Test with a few common packages that should exist
    only_packages = ["numpy", "pandas", "requests"]
    versions = get_all_installed_versions(only=only_packages)
    
    # Should only contain the specified packages
    assert set(versions.keys()) == set(only_packages)
    # Should be sorted alphabetically (case-insensitive)
    package_names = list(versions.keys())
    sorted_names = sorted(package_names, key=str.lower)
    assert package_names == sorted_names, f"Package names should be sorted case-insensitively, got: {package_names}"
    
    # Should contain version information
    for package in only_packages:
        assert package in versions
        assert isinstance(versions[package], str)
        assert len(versions[package]) > 0


def test_get_all_installed_versions_with_skip_and_only():
    """Test that skip and only work together correctly."""
    skip_packages = ["print_versions"]
    only_packages = ["numpy", "pandas", "requests", "print_versions"]
    versions = get_all_installed_versions(skip=skip_packages, only=only_packages)
    
    # Should not contain skipped packages
    assert "print_versions" not in versions
    # Should only contain packages from only list (minus skipped ones)
    expected_packages = {"numpy", "pandas", "requests"}
    assert set(versions.keys()) == expected_packages
    # Should be sorted
    package_names = list(versions.keys())
    sorted_names = sorted(package_names, key=str.lower)
    assert package_names == sorted_names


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
