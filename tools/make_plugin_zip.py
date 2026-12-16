#!/usr/bin/env python3
"""Build this repository's Mipad DP Touch plugin using only the standard library."""
import argparse
import ast
import hashlib
import io
import json
from pathlib import Path
import re
import zipfile


ROOT = Path(__file__).resolve().parents[1]
PID = "touchtrace"
ENTRY = PID + "_plugin"
RESOURCES = ()


def package(folder=ROOT / "plugin"):
    """Return a reproducible asset. Neither the host nor another repository is needed."""
    files = {"plugin.json": (folder / "plugin.json").read_bytes()}
    meta = json.loads(files["plugin.json"])
    if (meta.get("id") != PID or meta.get("entry") != ENTRY or meta.get("api") != 1
            or not all(isinstance(meta.get(k), str) and meta[k].strip()
                       for k in ("name", "access", "blurb", "brand", "min_host", "version"))
            or not all(re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", meta[k]) for k in ("min_host", "version"))):
        raise ValueError("Invalid plugin.json")
    source = folder / ENTRY
    paths = list(source.glob("*.py")) + [source / name for name in RESOURCES]
    imports = set()
    for path in paths:
        if path.is_symlink() or not path.is_file() or source.is_symlink():
            raise ValueError(f"Missing or linked file: {path}")
        if path.suffix == ".py" and not path.stem.isidentifier():
            raise ValueError(f"Invalid module name: {path.name}")
        name = ENTRY + "/" + path.name
        files[name] = path.read_bytes()
        if path.suffix == ".py":
            tree = ast.parse(files[name], name)
            compile(tree, name, "exec")
            for node in ast.walk(tree):
                if isinstance(node, ast.ImportFrom) and node.level:
                    if node.level != 1:
                        raise ValueError(f"Import outside the plugin: {name}")
                    imports.update([node.module] if node.module else [a.name for a in node.names])
            if path.name == "__init__.py":
                versions = [ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
                            and any(isinstance(t, ast.Name) and t.id == "VERSION" for t in n.targets)]
                if versions != [meta["version"]]:
                    raise ValueError("VERSION and plugin.json disagree")
    required = {"__init__.py", *meta.get("shared", []), *(mod + ".py" for mod in imports)}
    missing = required - {path.name for path in paths}
    if missing:
        raise ValueError("Missing modules: " + ", ".join(sorted(missing)))
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w", zipfile.ZIP_STORED) as z:
        for name, content in sorted(files.items()):
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, content)
    asset = PID + "-plugin-" + meta["version"] + ".zip"
    return asset, data.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    name, blob = package()
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / name).write_bytes(blob)
    print(f"{name}  sha256: {hashlib.sha256(blob).hexdigest()}")


if __name__ == "__main__":
    main()
