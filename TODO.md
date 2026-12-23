---
this_file: TODO.md
---

# Open checks

- [ ] Compare routing and dialog behaviour with the matching Echopy capture and the App and Glyport callers. Reproduce any mismatch in a focused test.
- [ ] Record the supported FontLab, Python and Qt versions in Echopy's capture. After each stub update, regenerate `_inventory.json` and `_qtwidgets.json` and compare the bytes.
- [ ] Run `examples/pyside2_dialog.py` through `fl-native.sh` with the owner, select a file and verify the returned path and empty filter.
- [ ] Check overloads, properties, virtual methods and object ownership in FontLab. Repeat applicable widget checks in the light theme.
- [ ] Review the Issue 271 installer on current main. Run the repository checks and verify CI and downloaded release archives against the reviewed commit.
- [ ] Verify CI, GitHub release assets and PyPI publication for 1.1.19. Check that the release workflow uses GitHub trusted publishing and that the published archives match the reviewed release.
- [ ] Test ordinary dependency resolution and the installed Echopy and pythonqtside origins in FontLab's arm64 Python 3.11. Verify the installer and dependent scripts and extensions on macOS and Windows once native testing is admitted.
- [ ] Run the repository gates on integrated source, obtain independent review and verify the delivered remote head and CI.
- [ ] After qualified integration, inventory obsolete branches and files. Preserve unique work and remove only items with recovery evidence.
- [ ] Verify that the main documentation workflow builds the reviewed source and reproduces the expected output. Check the light-theme menu and footer on the [published site](https://code.fontlab.com/pythonqtside/).
