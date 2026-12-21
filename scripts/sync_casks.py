#!/usr/bin/env python3
"""Sync authoritative Homebrew Casks from Gotit-zhx/dock-flip and Gotit-zhx/top-switch."""

from __future__ import annotations

import re
import sys
import urllib.request
from pathlib import Path

UPSTREAMS = [
    {
        "cask": "dockflip",
        "repo": "Gotit-zhx/dock-flip",
        "raw_url": "https://raw.githubusercontent.com/Gotit-zhx/dock-flip/main/Casks/dockflip.rb",
    },
    {
        "cask": "topswitch",
        "repo": "Gotit-zhx/top-switch",
        "raw_url": "https://raw.githubusercontent.com/Gotit-zhx/top-switch/main/Casks/topswitch.rb",
    },
]


def fetch_text(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "gotit-zhx-homebrew-tap-sync/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        if resp.status != 200:
            raise RuntimeError(f"HTTP {resp.status} fetching {url}")
        return resp.read().decode("utf-8")


def validate_cask(cask_name: str, text: str) -> tuple[str, str]:
    if not re.search(rf'^cask "{re.escape(cask_name)}" do\s*$', text, re.MULTILINE):
        raise ValueError(f"{cask_name}.rb missing cask header")
    m_ver = re.search(r'^\s*version "([0-9]+\.[0-9]+\.[0-9]+)"\s*$', text, re.MULTILINE)
    m_sha = re.search(r'^\s*sha256 "([0-9a-f]{64})"\s*$', text, re.MULTILINE)
    if not m_ver or not m_sha:
        raise ValueError(f"{cask_name}.rb missing valid version or 64-hex sha256")
    return m_ver.group(1), m_sha.group(1)


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    casks_dir = root / "Casks"
    casks_dir.mkdir(parents=True, exist_ok=True)
    changed = 0

    for item in UPSTREAMS:
        cask = item["cask"]
        text = fetch_text(item["raw_url"])
        version, sha = validate_cask(cask, text)
        dest = casks_dir / f"{cask}.rb"
        prev = dest.read_text(encoding="utf-8") if dest.exists() else ""
        if prev != text:
            dest.write_text(text, encoding="utf-8")
            changed += 1
            print(f"UPDATED {cask} -> v{version} ({sha[:12]}...)")
        else:
            print(f"UNCHANGED {cask} (v{version})")

    print(f"Sync complete ({changed} updated).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
