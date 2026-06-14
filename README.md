# WinMint Styler

Single Linux Mint XFCE tool that previews, applies, and restores a Windows-inspired desktop
appearance.

**Website:** https://shamkaushal10-svg.github.io/winmint-styler/

## Features

- Native GTK interface with built-in preview
- Bottom taskbar with Start label
- Light controls and blue accent
- Windows-inspired wallpaper
- Familiar minimize, maximize, and close button order
- Automatic backup before any appearance change
- One-click restoration of original Linux Mint settings
- CLI support for automation

WinMint Styler changes appearance only. It does not replace Linux Mint, install Windows, copy
Microsoft assets, or change application behavior.

## Build Project

```bash
chmod +x build-deb.sh
./build-deb.sh
```

Output:

```text
dist/winmint-styler_1.0.0_all.deb
```

Building does not install or apply anything.

## Install Later

Download `winmint-styler_1.0.0_all.deb` from the
[latest release](https://github.com/shamkaushal10-svg/winmint-styler/releases/latest).
This project does not install itself. To install manually:

```bash
sudo apt install ./dist/winmint-styler_1.0.0_all.deb
```

Then open **WinMint Styler** from Linux Mint's Settings menu.

## Use

GUI:

1. Review preview.
2. Select **Apply Windows Look**.
3. Select **Restore Linux Mint** to return exact backed-up settings.

CLI:

```bash
winmint-styler --status
winmint-styler --apply
winmint-styler --restore
```

## Files Created When Applied

```text
~/.config/winmint-styler/backup.json
~/.themes/WinMint/
~/.local/share/winmint-styler/
```

Restore removes generated theme assets after restoring backed-up XFCE values.

## Compatibility

Designed for Linux Mint XFCE. Cinnamon and MATE use different panel and settings systems and
are intentionally rejected rather than changed incorrectly.

## Safety

- No root access needed to apply or restore.
- No commands run during package build.
- Existing settings are saved before changes.
- A second apply is blocked until restore, preventing backup overwrite.
