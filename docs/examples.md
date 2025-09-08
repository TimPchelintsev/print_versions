# print_versions Examples

This document provides practical examples of how to use the `print_versions` package features.

## Case-Insensitive Sorting Example

Demonstrates how packages are sorted alphabetically ignoring case:

```python
#!/usr/bin/env python3
"""
Example: Case-insensitive sorting behavior
"""

from print_versions import get_all_installed_versions

# Get all versions
all_versions = get_all_installed_versions(skip=["print_versions"])

# Find packages that start with 'a' and 'j' to show the case-insensitive sorting
a_packages = {k: v for k, v in all_versions.items() if k.lower().startswith('a')}
j_packages = {k: v for k, v in all_versions.items() if k.lower().startswith('j')}

print("Packages starting with 'a' (case-insensitive):")
for name, version in list(a_packages.items())[:5]:
    print(f"  {name}={version}")

print("\nPackages starting with 'j' (case-insensitive):")
for name, version in list(j_packages.items())[:5]:
    print(f"  {name}={version}")

# Show that 'a' packages come before 'j' packages in the full sorted list
all_names = list(all_versions.keys())
first_a_index = next((i for i, name in enumerate(all_names) if name.lower().startswith('a')), -1)
first_j_index = next((i for i, name in enumerate(all_names) if name.lower().startswith('j')), -1)

print(f"\nIn the full sorted list:")
print(f"  First 'a' package at index: {first_a_index}")
print(f"  First 'j' package at index: {first_j_index}")
print(f"  'a' packages come before 'j' packages: {first_a_index < first_j_index}")
```

**Output:**
```
Packages starting with 'a' (case-insensitive):
  accelerate=1.10.0
  aiohappyeyeballs=2.6.1
  aiohttp=3.12.14
  aiosignal=1.4.0
  anyio=4.9.0

Packages starting with 'j' (case-insensitive):
  jedi=0.19.2
  Jinja2=3.1.6
  joblib=1.5.1
  json5=0.12.0
  jsonpointer=3.0.0

In the full sorted list:
  First 'a' package at index: 0
  First 'j' package at index: 43
  'a' packages come before 'j' packages: True
```

## Only Parameter Example

Shows how to filter to specific packages with unsorted input and sorted output:

```python
#!/usr/bin/env python3
"""
Example: Using the only parameter to filter packages
"""

from print_versions import get_all_installed_versions

# Test with unsorted list of package names
only_packages = ['accelerate', 'numpy', 'transformers', 'certifi']

print("Testing get_all_installed_versions with only parameter:")
print(f"Input (unsorted): {only_packages}")
print()

# Get versions for only these packages
versions = get_all_installed_versions(only=only_packages)

print("Output (sorted alphabetically, case-insensitive):")
print(versions)

# Verify the sorting
package_names = list(versions.keys())
expected_order = ['accelerate', 'certifi', 'numpy', 'transformers']

print(f"\nPackage names in returned order: {package_names}")
print(f"Expected order: {expected_order}")
print(f"Correctly sorted: {package_names == expected_order}")

# Test with skip and only together
print("\n" + "="*50)
print("Testing skip and only together:")
skip_packages = ["print_versions"]
only_packages_with_skip = ['accelerate', 'numpy', 'transformers', 'certifi', 'print_versions']

versions_with_skip = get_all_installed_versions(skip=skip_packages, only=only_packages_with_skip)
print(f"Input only: {only_packages_with_skip}")
print(f"Input skip: {skip_packages}")
print(f"Output: {versions_with_skip}")
print(f"print_versions excluded: {'print_versions' not in versions_with_skip}")
```

**Output:**
```
Testing get_all_installed_versions with only parameter:
Input (unsorted): ['accelerate', 'numpy', 'transformers', 'certifi']

Output (sorted alphabetically, case-insensitive):
{'accelerate': '1.10.0', 'certifi': '2025.7.14', 'numpy': '2.3.1', 'transformers': '4.53.3'}

Package names in returned order: ['accelerate', 'certifi', 'numpy', 'transformers']
Expected order: ['accelerate', 'certifi', 'numpy', 'transformers']
Correctly sorted: True

==================================================
Testing skip and only together:
Input only: ['accelerate', 'numpy', 'transformers', 'certifi', 'print_versions']
Input skip: ['print_versions']
Output: {'accelerate': '1.10.0', 'certifi': '2025.7.14', 'numpy': '2.3.1', 'transformers': '4.53.3'}
print_versions excluded: True
```

## User Example: Exact Function Call

Demonstrates the exact use case mentioned by the user:

```python
#!/usr/bin/env python3
"""
Example: Exact function call as requested by user
"""

from print_versions import get_all_installed_versions

# The exact function call the user mentioned (using None instead of undefined)
result = get_all_installed_versions(None, ['accelerate', 'numpy', 'transformers', 'certifi'])

print("Function call: get_all_installed_versions(None, ['accelerate', 'numpy', 'transformers', 'certifi'])")
print("Result:")
print(result)

# Verify it matches the expected output format
expected_keys = ['accelerate', 'certifi', 'numpy', 'transformers']
actual_keys = list(result.keys())

print(f"\nExpected keys (sorted): {expected_keys}")
print(f"Actual keys: {actual_keys}")
print(f"Matches expected: {actual_keys == expected_keys}")

# Show that it's a proper dictionary with version strings
print(f"\nType of result: {type(result)}")
for key, value in result.items():
    print(f"  {key}: {value} (type: {type(value)})")
```

**Output:**
```
Function call: get_all_installed_versions(None, ['accelerate', 'numpy', 'transformers', 'certifi'])
Result:
{'accelerate': '1.10.0', 'certifi': '2025.7.14', 'numpy': '2.3.1', 'transformers': '4.53.3'}

Expected keys (sorted): ['accelerate', 'certifi', 'numpy', 'transformers']
Actual keys: ['accelerate', 'certifi', 'numpy', 'transformers']
Matches expected: True

Type of result: <class 'dict'>
  accelerate: 1.10.0 (type: <class 'str'>)
  certifi: 2025.7.14 (type: <class 'str'>)
  numpy: 2.3.1 (type: <class 'str'>)
  transformers: 4.53.3 (type: <class 'str'>)
```

## Simple Sorting Verification

Basic example showing that the returned dictionary is sorted:

```python
#!/usr/bin/env python3
"""
Example: Simple verification that returned dictionary is sorted
"""

from print_versions import get_all_installed_versions

# Get a small subset of packages for demonstration
all_versions = get_all_installed_versions(skip=["print_versions"])

# Take first 10 packages to show the sorting
first_10 = dict(list(all_versions.items())[:10])

print("First 10 packages (should be sorted alphabetically):")
print(first_10)

# Verify they are sorted
package_names = list(first_10.keys())
is_sorted = package_names == sorted(package_names, key=str.lower)
print(f"\nAre they sorted? {is_sorted}")

if not is_sorted:
    print(f"Expected: {sorted(package_names, key=str.lower)}")
    print(f"Got:      {package_names}")
```

**Output:**
```
First 10 packages (should be sorted alphabetically):
{'accelerate': '1.10.0', 'aiohappyeyeballs': '2.6.1', 'aiohttp': '3.12.14', 'aiosignal': '1.4.0', 'anyio': '4.9.0', 'appnope': '0.1.4', 'argon2-cffi': '25.1.0', 'argon2-cffi-bindings': '21.2.0', 'arrow': '1.3.0', 'asttokens': '3.0.0'}

Are they sorted? True
```
