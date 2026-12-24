---
this_file: TODO.md
---

- [ ] Compare routing and dialog behaviour with the matching Echopy capture and the App and Glyport callers; reproduce any mismatch in a focused test.
- [ ] Record the supported FontLab, Python and Qt versions in Echopy's capture; after each stub update, regenerate `_inventory.json` and `_qtwidgets.json` and compare the bytes.
- [ ] In FontLab, run `examples/pyside2_dialog.py`, select a file and verify the returned path and empty filter.
- [ ] Check overloads, properties, virtual methods and object ownership in FontLab; repeat the widget checks in the light theme.
- [ ] Confirm the independent installer review (Issue 271).
- [ ] Test dependency resolution and the installed Echopy and pythonqtside origins in FontLab's arm64 Python 3.11; run the installer and dependent scripts and extensions on macOS and Windows.
- [ ] Inventory obsolete branches and files; keep unique work and remove only items with recovery evidence.
- [ ] Check the light-theme menu and footer on the [published site](https://code.fontlab.com/pythonqtside/).
