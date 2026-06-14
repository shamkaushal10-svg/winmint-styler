#!/usr/bin/env python3
import os
import pathlib
import subprocess
import tempfile


ROOT = pathlib.Path(__file__).resolve().parents[1]
APP = ROOT / "winmint-styler"


def write_executable(path, content):
    path.write_text(content, encoding="utf-8")
    path.chmod(0o755)


def run_app(environment, *arguments, expected=0):
    result = subprocess.run(
        [str(APP), *arguments],
        env=environment,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    assert result.returncode == expected, result.stdout + result.stderr
    return result


def main():
    with tempfile.TemporaryDirectory() as temp:
        root = pathlib.Path(temp)
        home = root / "home"
        fake_bin = root / "bin"
        home.mkdir()
        fake_bin.mkdir()
        log = root / "commands.log"

        write_executable(
            fake_bin / "xfconf-query",
            """#!/usr/bin/env bash
set -euo pipefail
printf 'xfconf-query %s\n' "$*" >> "$WINMINT_TEST_LOG"
if [[ " $* " == *" -l "* ]]; then
  if [[ " $* " == *" xfce4-panel "* ]]; then
    printf '%s\n' \
      '/plugins/plugin-1/button-title' \
      '/plugins/plugin-1/show-button-title' \
      '/plugins/plugin-6/flat-buttons' \
      '/plugins/plugin-6/show-labels'
  elif [[ " $* " == *" xfce4-desktop "* ]]; then
    printf '%s\n' \
      '/backdrop/screen0/monitor0/workspace0/last-image' \
      '/backdrop/screen0/monitor0/workspace0/image-style'
  fi
elif [[ " $* " != *" -s "* && " $* " != *" -r "* ]]; then
  printf 'original-value\n'
fi
""",
        )
        write_executable(
            fake_bin / "xfce4-panel",
            """#!/usr/bin/env bash
printf 'xfce4-panel %s\n' "$*" >> "$WINMINT_TEST_LOG"
""",
        )

        environment = os.environ.copy()
        environment.update(
            {
                "HOME": str(home),
                "XDG_CONFIG_HOME": str(home / ".config"),
                "PATH": f"{fake_bin}:{environment['PATH']}",
                "WINMINT_TEST_LOG": str(log),
            }
        )

        assert run_app(environment, "--status").stdout.strip() == "not applied"
        run_app(environment, "--apply")

        backup = home / ".config" / "winmint-styler" / "backup.json"
        theme = home / ".themes" / "WinMint" / "gtk-3.0" / "gtk.css"
        wallpaper = home / ".local" / "share" / "winmint-styler" / "winmint-wallpaper.svg"
        assert backup.exists()
        assert theme.exists()
        assert wallpaper.exists()
        assert run_app(environment, "--status").stdout.strip() == "applied"
        run_app(environment, "--apply", expected=1)

        run_app(environment, "--restore")
        assert not backup.exists()
        assert not theme.exists()
        assert not wallpaper.exists()
        assert run_app(environment, "--status").stdout.strip() == "not applied"
        assert "xfconf-query" in log.read_text(encoding="utf-8")

    print("isolated apply/restore: passed")


if __name__ == "__main__":
    main()
