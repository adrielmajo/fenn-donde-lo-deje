# 🧭 Pick Up Where You Left Off: a Fenn plugin

When you come back to your PC, it reminds you what you were doing and puts everything back with one click.

*[Leer en español](README.es.md)*

Plugin for the [Fenn](https://fenn.click) notch (Windows). Plugin id: `vd-retorno`.

## What it does

When you step away from the computer (no keyboard or mouse for 5 minutes, configurable),
the plugin takes a snapshot of what you were doing:

- the **active window** and its title (the document, the tab, the video…),
- the **open windows** in the order they were in,
- the **files you used** in the previous hours (from Windows' *Recent* list).

When you come back, **the notch opens by itself** with a card like "You're back after 23 min. You were in Word —
report.docx", and a **"Put everything back the way it was"** button that:

- brings each window to the front in its original order (the one you were using ends on top),
- reopens apps that were closed in the meantime,
- keeps the recent files one click away.

You'll also see your recent breaks (when you left and for how long).

## Details

- Away after 2, 5, 10 or 15 minutes.
- "Open when I'm back" can be turned off. Then you only get a hint on the tile.
- A **fullscreen** video or game in front doesn't count as being away.

## Language

The interface is in **English** and **Spanish**. It follows your Windows display language
(Spanish if Windows is in Spanish, English otherwise), and you can switch it any time with the
**English / Español** chips at the bottom of the plugin's page.

## Requirements

- Windows 10 or 11 with [Fenn](https://fenn.click) 0.6 or later.
- [Python 3.8+](https://www.python.org/downloads/windows/) available as `python` on the PATH.
- Nothing else: it only uses Python's standard library.

## Install

**From Fenn (recommended)**

1. In Fenn, open **Plugins** and choose to install from a GitHub link.
2. Paste this repository's address: `https://github.com/adrielmajo/fenn-donde-lo-deje`.
3. Accept the notice: plugins run with your permissions, like any program.

**By hand**

1. Download the ZIP of the latest version (**Releases**) or click **Code → Download ZIP**.
2. Copy the folder to `%APPDATA%\Fenn\plugins\vd-retorno` (the folder must be named `vd-retorno`).
3. Fenn picks it up within a few seconds. If not, restart Fenn.

To uninstall, delete `%APPDATA%\Fenn\plugins\vd-retorno` and its data in `%APPDATA%\Fenn\plugin-data\vd-retorno`.

## Files

| File | What for |
|---|---|
| `LICENSE` | GNU GPL v3.0 |
| `README.es.md` | This document in Spanish |
| `README.md` | This document |
| `THIRD-PARTY-NOTICES.txt` | MIT license of the `fenn.py` SDK |
| `fenn.py` | Fenn's Python plugin SDK (MIT) |
| `i18n.py` | English / Spanish interface texts |
| `main.py` | The plugin (logic and notch views) |
| `plugin.toml` | Manifest Fenn reads (name, icon, command, size) |
| `win.py` | Windows helpers with ctypes (windows, idle time, clipboard, Recycle Bin) |

## Privacy

Everything stays on your PC (`%APPDATA%\Fenn\plugin-data\vd-retorno`). No network connections.

## License

Code under **GNU GPL v3.0** (see [LICENSE](LICENSE)). `fenn.py` is Fenn's plugin SDK,
distributed under the MIT license (see [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)).

Unofficial plugin: not affiliated with Fenn or its authors.
