#!/usr/bin/env python3
"""Produce a portable Skill archive. No credentials, network or dependencies."""
import argparse
import hashlib
import io
from pathlib import Path
import re
import stat
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NAME = "wechat-agent-bridge"
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
# The rules and adapter contract are byte-identical to v1.0.2. Pin the local
# interface metadata and both display assets too. Never package by glob.
PINS = {
    "SKILL.md": "33b7691eb9886ef4e566635d4de16574b9c9eb0ba61f9f7356fc6c61cb4a5073",
    "references/agent-adapter.md": "22e36daab450660fca353c56157e76232b149a75b4464503683c91666ca18fe2",
    "agents/openai.yaml": "813ed708e964af9e781a6afe9f0a64a6ee15a240723442eb1da7057dcf414e51",
    "assets/icon.svg": "45127273cb0a6184b09b90185559c819518f2ee670448a73d7da10f7f980142d",
    "assets/icon-512.png": "8f50ba92d21b060d0592e76f9ac270198cde6b3645a93c05c2e4e3247dc5a3f2",
}

def digest(data):
    return hashlib.sha256(data).hexdigest()

def sources():
    base = ROOT / "skills" / NAME
    actual = {p.relative_to(base).as_posix() for p in base.rglob("*") if p.is_file()}
    if base.resolve() != base or actual != set(PINS) or any(p.is_symlink() for p in base.rglob("*")):
        raise ValueError("Unexpected file, missing source or symbolic link in Skill tree")
    data = {}
    for rel, expected in PINS.items():
        raw = (base / rel).read_bytes()
        if digest(raw) != expected:
            raise ValueError("Source differs from reviewed release: " + rel)
        data[NAME + "/" + rel] = raw
    body = data[NAME + "/SKILL.md"].decode("utf-8")
    if not body.startswith("---\nname: " + NAME + "\ndescription:") or "(references/agent-adapter.md)" not in body:
        raise ValueError("Skill metadata or reference path missing")
    large = ROOT / "assets" / "icon-512.png"
    if large.resolve() != large or large.read_bytes() != data[NAME + "/assets/icon-512.png"]:
        raise ValueError("Repository and Skill icons differ")
    license_path = ROOT / "LICENSE"
    license_data = license_path.read_bytes()
    if license_path.is_symlink() or digest(license_data) != "9f5ffc434c39aa3164152118c3a19a2d15388a404953be2f02ec94b1c9c310b2":
        raise ValueError("Release license mismatch")
    data[NAME + "/LICENSE"] = license_data
    return data

def build():
    if not re.fullmatch(r"\d+\.\d+\.\d+", VERSION):
        raise ValueError("Invalid semantic version")
    files = sources()
    buf = io.BytesIO()
    # Plain stored entries and a fixed timestamp: stable across zlib versions.
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_STORED) as z:
        for key, body in sorted(files.items()):
            item = zipfile.ZipInfo(key, date_time=(1980, 1, 1, 0, 0, 0))
            item.create_system = 3
            item.external_attr = (stat.S_IFREG | 0o644) << 16
            z.writestr(item, body)
    with zipfile.ZipFile(buf) as z:
        if z.testzip() or z.namelist() != sorted(files) or any(z.read(k) != v for k, v in files.items()):
            raise ValueError("Archive verification failed")
    return buf.getvalue()

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--output", type=Path, default=ROOT / "dist")
    cli.add_argument("--check", type=Path, help="Compare an existing ZIP without writing files")
    args = cli.parse_args()
    payload = build()
    name = f"{NAME}-{VERSION}.zip"
    message = f"{digest(payload)}  {name}\n"
    if args.check:
        if args.check.read_bytes() != payload:
            raise SystemExit("The archive differs from the reviewed release")
    else:
        args.output.mkdir(parents=True, exist_ok=True)
        for p, data in ((args.output / name, payload), (args.output / (name + ".sha256"), message.encode("ascii"))):
            if p.is_symlink() or (p.exists() and p.read_bytes() != data):
                raise SystemExit("Refusing to replace " + p.name)
            if not p.exists():
                with p.open("xb") as f:
                    f.write(data)
    print(message, end="")

if __name__ == "__main__":
    main()
