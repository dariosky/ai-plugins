"""Build only public release files, with stable order and timestamps."""

import argparse
import hashlib
import io
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "": ("plugin.json", "mcp.json", "assets/icon.png", "assets/logo.png"),
    "-claude": (
        ".claude-plugin/plugin.json",
        ".mcp.json",
        "README.md",
        "assets/icon.png",
        "assets/logo.png",
    ),
}


def read(root, name):
    path = root / name
    if path.resolve() != path:
        raise ValueError(f"Refusing symlink {path}")
    return path.read_bytes()


def build(root):
    version = json.loads(read(root, "plugin.json"))["version"]
    prefix = f"{root.name}-{version}"
    files = {prefix + "-server.json": read(root, "server.json")}
    for suffix, names in FILES.items():
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as archive:
            for name in names:
                info = zipfile.ZipInfo(name)
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive.writestr(info, read(root, name))
        with zipfile.ZipFile(buffer) as archive:
            if tuple(archive.namelist()) != names or archive.testzip():
                raise ValueError("Invalid archive")
        files[prefix + suffix + ".zip"] = buffer.getvalue()
    files["SHA256SUMS"] = "".join(
        f"{hashlib.sha256(data).hexdigest()}  {name}\n"
        for name, data in sorted(files.items())
    ).encode()
    return files


if __name__ == "__main__":
    from validate import validate_plugin

    parser = argparse.ArgumentParser()
    parser.add_argument("tag")
    args = parser.parse_args()
    name, _, version = args.tag.rpartition("-v")
    root = ROOT / "plugins" / name
    if root not in (ROOT / "plugins").iterdir() or validate_plugin(root) != version:
        parser.error("Expected <plugin>-v<manifest version>")
    output = ROOT / "dist" / args.tag
    output.mkdir(parents=True, exist_ok=True)
    for filename, data in build(root).items():
        (output / filename).write_bytes(data)
