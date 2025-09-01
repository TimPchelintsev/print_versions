# print_versions

A Python package for printing version information of Python modules and packages.

## Features

- **Original functionality**: Print versions of currently imported modules from globals
- **New functionality**: Discover and print versions of all installed packages
- **Case-insensitive sorting**: All package lists are sorted alphabetically ignoring case
- **Flexible filtering**: Filter packages using `skip` and `only` parameters
- **Combined output**: Get both imported modules and all installed packages in one call

## Installation

```sh
pip install print-versions
```

## Usage

### Basic Usage (Original Functionality)

```python
from print_versions import print_versions

# Print versions of currently imported modules
print_versions(globals())
```

### Print All Installed Packages

```python
from print_versions import print_all_installed_versions

# Print versions of all installed packages (sorted case-insensitively)
print_all_installed_versions()

# Skip specific packages
print_all_installed_versions(skip=["numpy", "pandas"])

# Only include specific packages
print_all_installed_versions(only=["torch", "transformers", "datasets"])

# Combine skip and only parameters
print_all_installed_versions(skip=["print_versions"], only=["numpy", "pandas", "requests"])

# Use default skip, and return only parameters 
print_all_installed_versions(None, only=["numpy", "pandas", "requests"])
```

### Programmatic Access

```python
from print_versions import get_versions, get_all_installed_versions

# Get versions as dictionaries
imported_versions = get_versions(globals())
all_versions = get_all_installed_versions()

# Get only specific packages (unsorted input, sorted output)
specific_versions = get_all_installed_versions(only=['accelerate', 'numpy', 'transformers', 'certifi'])
# Returns: {'accelerate': '1.10.0', 'certifi': '2025.7.14', 'numpy': '2.3.1', 'transformers': '4.53.3'}

# Combine skip and only
filtered_versions = get_all_installed_versions(skip=['print_versions'], only=['numpy', 'pandas', 'requests'])
```

### Combined Output

```python
from print_versions import print_combined_versions

# Print both imported modules and all installed packages
print_combined_versions(globals())

# With filtering
print_combined_versions(globals(), skip=["print_versions"], only=["torch", "transformers"])
```

## Functions

- `get_versions(globals, skip=None)`: Get versions of imported modules
- `print_versions(globals, skip=None)`: Print versions of imported modules
- `get_all_installed_versions(skip=None, only=None)`: Get versions of all installed packages
- `print_all_installed_versions(skip=None, only=None)`: Print versions of all installed packages
- `print_combined_versions(globals, skip=None, only=None)`: Print both imported and installed package versions

## Parameters

### skip
List of package names to exclude from the results. Default: `["IPython", "print_versions"]`

### only
List of package names to include in the results. If specified, only these packages will be returned. Default: `[]` (include all)

## Sorting Behavior

All package lists are sorted alphabetically using **case-insensitive sorting**. This means:
- Packages starting with 'a' or 'A' come before packages starting with 'b' or 'B'
- 'accelerate' comes before 'Jinja2' (not after as with case-sensitive sorting)
- Original package name capitalization is preserved in the output

## Example Output

```
=== Imported Modules ===
numpy=1.21.0
pandas=1.3.0

=== All Installed Packages ===
accelerate=1.10.0
aiohttp=3.8.1
anyio=4.9.0
click=8.0.1
flask=2.0.1
Jinja2=3.1.6
numpy=1.21.0
pandas=1.3.0
requests=2.26.0
torch=2.7.1
transformers=4.53.3
```

## Testing

```bash
python -m pytest tests/
```

## Examples

For more detailed examples showing how to use the package features, see [docs/examples.md](docs/examples.md).