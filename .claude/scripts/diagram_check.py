#!/usr/bin/env python3
"""Render and lint the Excalidraw drawings kept in the vault.

The Obsidian plugin stores a drawing as `<topic>.excalidraw.md`, with the scene inside a
`compressed-json` block (LZString over base64) that the official CLI cannot read. This script
unpacks that block and hands a plain `.excalidraw` to `@excalidraw/cli`, so a drawing can be
rendered to PNG and checked for text that overlaps, text that does not fit its shape, arrows
that are not bound and other defects the eye misses at normal zoom.

    python3 .claude/scripts/diagram_check.py pkm/private/diagrams
    python3 .claude/scripts/diagram_check.py --png /tmp/pipeline.png \\
        pkm/private/diagrams/second-brain-pipeline.excalidraw.md

Exit code 0 when every drawing is clean, 1 when any issue is reported: the same command works
as the gate before a drawing is called done.

Needs Node 22+ and a Chrome/Chromium binary (`--browser` or `EXCALIDRAW_BROWSER_PATH`). The
first run downloads the CLI through npx. Standard library only on the Python side.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KEY_B64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/="
BROWSERS = (
    "/home/bis/.cache/ms-playwright/chromium-*/chrome-linux*/chrome",
    "/home/bis/.cache/ms-playwright/chromium_headless_shell-*/chrome-linux*/chrome-headless-shell",
)


def _cli() -> str:
    """Prefer the installed binary; fall back to npx so the script works on a fresh peer."""
    if os.environ.get("EXCALIDRAW_CLI"):
        return os.environ["EXCALIDRAW_CLI"]
    return "excalidraw" if shutil.which("excalidraw") else "npx -y @excalidraw/cli@latest"


def _browser() -> str | None:
    """First Chrome/Chromium we can find: the CLI refuses to render without one."""
    if os.environ.get("EXCALIDRAW_BROWSER_PATH"):
        return os.environ["EXCALIDRAW_BROWSER_PATH"]
    for pattern in BROWSERS:
        found = sorted(glob.glob(pattern))
        if found:
            return found[-1]
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        path = shutil.which(name)
        if path:
            return path
    return None


# --- decompression ---------------------------------------------------------------------------
class _Reader:
    """Bit reader over the base64 alphabet, exactly as lz-string drives it."""

    def __init__(self, get_next, reset_value: int) -> None:
        self._get = get_next
        self._reset = reset_value
        self.value = get_next(0)
        self.position = reset_value
        self.index = 1

    def read(self, count: int) -> int:
        bits, power = 0, 1
        ceiling = 1 << count
        while power != ceiling:
            resb = self.value & self.position
            self.position >>= 1
            if self.position == 0:
                self.position = self._reset
                self.value = self._get(self.index)
                self.index += 1
            if resb > 0:
                bits |= power
            power <<= 1
        return bits


def lz_decompress_base64(text: str) -> str | None:
    """LZString.decompressFromBase64, ported to stay dependency free."""
    text = "".join(text.split())
    if not text:
        return ""

    def value_at(i: int) -> int:
        if i >= len(text):
            return 0
        pos = KEY_B64.find(text[i])
        return 0 if pos < 0 else pos

    reader = _Reader(value_at, 32)
    dictionary: list[str] = ["", "", ""]
    result: list[str] = []
    enlarge_in, dict_size, num_bits = 4, 4, 3

    marker = reader.read(2)
    if marker == 0:
        char = chr(reader.read(8))
    elif marker == 1:
        char = chr(reader.read(16))
    else:
        return ""

    dictionary.append(char)  # index 3
    word = char
    result.append(char)

    while True:
        if reader.index > len(text):
            return ""
        code = reader.read(num_bits)
        if code == 0:
            dictionary.append(chr(reader.read(8)))
            dict_size += 1
            enlarge_in -= 1
            code = dict_size - 1
        elif code == 1:
            dictionary.append(chr(reader.read(16)))
            dict_size += 1
            enlarge_in -= 1
            code = dict_size - 1
        elif code == 2:
            return "".join(result)
        if enlarge_in == 0:
            enlarge_in = 1 << num_bits
            num_bits += 1
        if code < len(dictionary) and code < dict_size:
            entry = dictionary[code]
        elif code == dict_size:
            entry = word + word[0]
        else:
            return None
        result.append(entry)
        dictionary.append(word + entry[0])
        dict_size += 1
        enlarge_in -= 1
        word = entry
        if enlarge_in == 0:
            enlarge_in = 1 << num_bits
            num_bits += 1


# --- reading a vault drawing -----------------------------------------------------------------
def read_drawing(path: Path) -> tuple[dict, str]:
    """Return (scene, how) where how is 'json' or 'compressed-json'."""
    if path.suffix == ".json" or path.name.endswith(".excalidraw"):
        return json.loads(path.read_text(encoding="utf-8")), "plain"

    source = path.read_text(encoding="utf-8")
    match = None
    kind_found = ""
    for kind in ("compressed-json", "json"):
        match = re.search(r"```" + kind + r"\s*\n(.*?)\n```", source, re.S)
        if match:
            kind_found = kind
            break
    if not match:
        raise SystemExit(f"{path}: no drawing block found")

    raw = match.group(1)
    if kind_found == "compressed-json":
        decoded = lz_decompress_base64(raw)
        if not decoded:
            raise SystemExit(f"{path}: the compressed block did not decompress")
        return json.loads(decoded), "compressed-json"
    return json.loads(raw), "json"


def write_plain(scene: dict, target: Path) -> Path:
    payload = {
        "type": "excalidraw",
        "version": scene.get("version", 2),
        "source": scene.get("source", "vault"),
        "elements": scene.get("elements", []),
        "appState": scene.get("appState", {}),
        "files": scene.get("files", {}),
    }
    target.write_text(json.dumps(payload), encoding="utf-8")
    return target


# --- the CLI ---------------------------------------------------------------------------------
def run_cli(args: list[str], browser: str | None) -> dict:
    command = shlex.split(_cli()) + args
    env = dict(os.environ)
    if browser:
        env["EXCALIDRAW_BROWSER_PATH"] = browser
    proc = subprocess.run(command, capture_output=True, text=True, env=env)
    if proc.returncode != 0:
        raise SystemExit(f"{' '.join(command)}\n{proc.stderr.strip() or proc.stdout.strip()}")
    text = proc.stdout.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        raise SystemExit(f"unexpected output from the CLI: {text[:400]}")


def expand(paths: list[str]) -> list[Path]:
    found: list[Path] = []
    for raw in paths:
        path = Path(raw)
        if path.is_dir():
            found.extend(sorted(path.glob("*.excalidraw.md")))
        elif path.exists():
            found.append(path)
        else:
            raise SystemExit(f"{path}: does not exist")
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description="Check and render the vault's Excalidraw drawings.")
    parser.add_argument("paths", nargs="+", help=".excalidraw.md files, .excalidraw files or folders")
    parser.add_argument("--png", help="render to this PNG (one drawing at a time)")
    parser.add_argument("--scale", default="2", help="PNG scale factor, default 2")
    parser.add_argument("--browser", default=_browser(),
                        help="Chrome/Chromium binary; auto-detected when omitted")
    parser.add_argument("--json", action="store_true", help="print the raw CLI output")
    args = parser.parse_args()

    drawings = expand(args.paths)
    if not drawings:
        raise SystemExit("no drawings found")
    if args.png and len(drawings) > 1:
        raise SystemExit("--png takes one drawing at a time")

    failures = 0
    with tempfile.TemporaryDirectory() as workdir:
        for drawing in drawings:
            scene, how = read_drawing(drawing)
            elements = scene.get("elements", [])
            plain = write_plain(scene, Path(workdir) / (drawing.name.replace(".md", "") or "scene.excalidraw"))
            if not plain.name.endswith(".excalidraw"):
                plain = plain.rename(str(plain) + ".excalidraw")

            report = run_cli(["check", str(plain)], args.browser)
            issues = report.get("issues", [])
            name = drawing.stem.replace(".excalidraw", "")
            print(f"{name}: {len(elements)} elements, {len(issues)} issue(s)  [{how}]")
            for issue in issues:
                print(f"   - {issue.get('type')}: {issue.get('message')}")
            if args.json:
                print(json.dumps(report, indent=2))
            if issues:
                failures += 1

            if args.png:
                png = Path(args.png).resolve()
                run_cli(["render", str(plain), "--out", str(png), "--scale", str(args.scale)], args.browser)
                print(f"   rendered {png}")

    if failures:
        print(f"\n{failures} drawing(s) need attention")
        return 1
    print("\nall clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
