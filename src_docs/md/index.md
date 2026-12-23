---
this_file: src_docs/md/index.md
---

# Pythonqtside

Use PySide2 widget names in FontLab 9.1 or later, or run an existing PySide2
script with `run_app`. Pythonqtside uses FontLab's PythonQt classes and event loop
without loading a second Qt binding or creating another QApplication.

```python
from pythonqtside import QtCore, QtGui, QtWidgets
widget = QtWidgets.QWidget()  # Inside FontLab: the original native QWidget.
```

**Compatibility guide:** [src_docs/md/pythonqt-compatibility.md](pythonqt-compatibility.md) lists what
runs unchanged, what is adapted, what is not supported, and the native acceptance
command.

Namespaces load lazily through fontlab-echopy. QtWidgets exposes the 195 native
classes in the verified PySide2 5.15.2.1 intersection. Each known PySide2 name
routes to its joined native module, including QtCore models found in QtGui;
names belonging to other families are excluded. Native extensions remain
available in their original families, and combined Qt remains native.
QObject uses QtCore's native class when present,
otherwise the actual PythonQt.private.QObject. Signals, slots and properties are
routed directly; no fake binding objects are supplied.

QtCore, QtGui, QtWidgets, QtNetwork, QtOpenGL, QtSvg, QtUiTools, QtXmlPatterns and
the native combined Qt namespace are available. Missing members raise
AttributeError. Outside FontLab, Echopy's documentation declarations may load;
constructing native classes raises NativeUnavailable. Names alone do not imply
PySide-compatible callable properties, enums, overloads, ownership or callbacks.
The adapters cover selected calls only. Qt6 is unsupported.

## Documentation map

Read [installation](installation.md), the [complete PythonQt compatibility guide](pythonqt-compatibility.md), [development and limits](development-and-limits.md), and [licence](licence.md).
