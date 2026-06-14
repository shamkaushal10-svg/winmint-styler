#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
VERSION="1.0.0"
ARCH="all"
BUILD="$ROOT/build/winmint-styler_${VERSION}_${ARCH}"
OUTPUT="$ROOT/dist/winmint-styler_${VERSION}_${ARCH}.deb"

rm -rf "$ROOT/build" "$ROOT/dist"
install -d \
  "$BUILD/DEBIAN" \
  "$BUILD/usr/bin" \
  "$BUILD/usr/share/applications" \
  "$BUILD/usr/share/icons/hicolor/scalable/apps" \
  "$BUILD/usr/share/doc/winmint-styler" \
  "$ROOT/dist"

cat > "$BUILD/DEBIAN/control" <<EOF
Package: winmint-styler
Version: $VERSION
Section: x11
Priority: optional
Architecture: $ARCH
Depends: python3, python3-gi, gir1.2-gtk-3.0, xfconf, xfce4-panel
Maintainer: shamkaushal10-svg <shamkaushal10@gmail.com>
Description: Windows-inspired appearance manager for Linux Mint XFCE
 Preview, apply, and fully restore a Windows-like taskbar, colors,
 wallpaper, controls, and window-button layout without replacing XFCE.
EOF

install -m 755 "$ROOT/winmint-styler" "$BUILD/usr/bin/winmint-styler"
install -m 644 "$ROOT/winmint-styler.desktop" \
  "$BUILD/usr/share/applications/winmint-styler.desktop"
install -m 644 "$ROOT/winmint-styler.svg" \
  "$BUILD/usr/share/icons/hicolor/scalable/apps/winmint-styler.svg"
install -m 644 "$ROOT/README.md" "$BUILD/usr/share/doc/winmint-styler/README.md"

dpkg-deb --root-owner-group --build "$BUILD" "$OUTPUT"
printf '%s\n' "$OUTPUT"
