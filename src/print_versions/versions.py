from importlib.metadata import version, distributions

_skip = ["IPython", "print_versions"]


def get_versions(_globals, skip=_skip):
    skip_modules = set(["__main__", "importlib", *(skip or [])])
    versions = {}
    for m in [*_globals.values()]:
        if getattr(m, "__version__", None):
            versions[m.__name__] = m.__version__
        elif getattr(m, "__module__", None):
            n = m.__module__.split(".")[0]
            if not n in skip_modules:
                skip_modules.add(n)
                try:
                    versions[n] = version(n)
                except:
                    pass
    return versions


def get_all_installed_versions(skip=_skip):
    """Get versions of all installed packages."""
    skip_modules = set(skip or [])
    versions = {}
    
    for dist in distributions():
        name = dist.metadata["Name"]
        if name not in skip_modules:
            try:
                versions[name] = dist.version
            except:
                pass
    
    return versions


def print_versions(_globals, skip=_skip):
    for [n, v] in get_versions(_globals, skip=skip).items():
        print(f"{n}={v}")


def print_all_installed_versions(skip=_skip):
    """Print versions of all installed packages."""
    versions = get_all_installed_versions(skip=skip)
    for name, version in sorted(versions.items()):
        print(f"{name}={version}")


def print_combined_versions(_globals, skip=_skip):
    """Print both imported module versions and all installed package versions."""
    print("=== Imported Modules ===")
    print_versions(_globals, skip=skip)
    print("\n=== All Installed Packages ===")
    print_all_installed_versions(skip=skip)
