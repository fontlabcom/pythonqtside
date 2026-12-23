---
this_file: DEPENDENCIES.md
---

## Installer requirements

`install.vfpy` uses the Python standard library to load or bootstrap
`fontlab-python-instamix`. The minimum release is 1.0.21. The stub checks for the
required preflight and installer APIs.
The package itself declares its runtime dependencies in `pyproject.toml`.

# Dependencies

- `fontlab-echopy>=0.1.0`: canonical PythonQt facades (`fontlab_echopy.PythonQt.*`)
  imported by `_routing.py`. For development, use a matching source checkout
  or install its wheel alongside this package.
- Python 3.11 or later for the package. FontLab 9 supplies native PythonQt
  (Qt 5.15, Python 3.11) and the existing QApplication.
- PySide2 5.15.2.1: reference metadata only. The SHA-verified wheel's stubs give API
  names, keyword tables and constructor arities. It is never imported or installed:
  its wheels require Python \<3.11.
- Python standard library ast/zipfile/hashlib/json: inventory extraction, identity
  verification, deterministic JSON.
- `hatchling>=1.27` and `hatch-vcs>=0.4` build wheels and source archives with
  Git-tag versions. `pytest>=8` is the test extra.

## Documentation build

A separate Python 3.13 docs environment uses the 31-package hash lock at `src_docs/requirements.txt`: ProperDocs 1.6.7, MkDocs 1.6.1, MaterialX 10.1.8 and PyMdown 11.0.1. Search is the sole plugin; light fltheme26 assets provide the shared menu/footer. Runtime dependencies and locks remain separate.
