from importlib.metadata import version, distributions

_skip = ["IPython", "print_versions"]
_only = []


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


def get_all_installed_versions(skip=_skip, only=_only):
    """Get versions of all installed packages."""
    skip_modules = set(skip or [])
    only_modules = set(only or [])
    versions = {}
    
    for dist in distributions():
        name = dist.metadata["Name"]
        if name not in skip_modules:
            # If only_modules is specified, only include packages in that list
            if only_modules and name not in only_modules:
                continue
            try:
                versions[name] = dist.version
            except:
                pass
    
    # Return dictionary sorted alphabetically by package name (case-insensitive)
    return dict(sorted(versions.items(), key=lambda x: x[0].lower()))


def print_versions(_globals, skip=_skip):
    for [n, v] in get_versions(_globals, skip=skip).items():
        print(f"{n}={v}")


def print_all_installed_versions(skip=_skip, only=_only):
    """Print versions of all installed packages."""
    versions = get_all_installed_versions(skip=skip, only=only)
    for name, version in versions.items():
        print(f"{name}={version}")


def print_combined_versions(_globals, skip=_skip, only=_only):
    """Print both imported module versions and all installed package versions."""
    print("=== Imported Modules ===")
    print_versions(_globals, skip=skip)
    print("\n=== All Installed Packages ===")
    print_all_installed_versions(skip=skip, only=only)
