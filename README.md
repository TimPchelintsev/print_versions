# print_versions

A Python package for printing version information of Python modules and packages.

## Features

- **Original functionality**: Print versions of currently imported modules from globals
- **New functionality**: Discover and print versions of all installed packages
- **Combined output**: Get both imported modules and all installed packages in one call

## Installation

```bash
pip install -e .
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

# Print versions of all installed packages
print_all_installed_versions()

# Skip specific packages
print_all_installed_versions(skip=["numpy", "pandas"])
```

### Combined Output

```python
from print_versions import print_combined_versions

# Print both imported modules and all installed packages
print_combined_versions(globals())
```

### Programmatic Access

```python
from print_versions import get_versions, get_all_installed_versions

# Get versions as dictionaries
imported_versions = get_versions(globals())
all_versions = get_all_installed_versions()
```

## Functions

- `get_versions(globals, skip=None)`: Get versions of imported modules
- `print_versions(globals, skip=None)`: Print versions of imported modules
- `get_all_installed_versions(skip=None)`: Get versions of all installed packages
- `print_all_installed_versions(skip=None)`: Print versions of all installed packages
- `print_combined_versions(globals, skip=None)`: Print both imported and installed package versions

## Default Skip List

By default, the following packages are skipped:
- `IPython`
- `print_versions`

## Example Output

```
=== Imported Modules ===
numpy=1.21.0
pandas=1.3.0

=== All Installed Packages ===
aiohttp=3.8.1
asyncio=3.4.3
click=8.0.1
flask=2.0.1
numpy=1.21.0
pandas=1.3.0
requests=2.26.0
```

## Testing

```bash
python -m pytest tests/
```