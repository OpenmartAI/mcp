"""Assemble a standalone Openmart plugin in a local directory."""

import argparse
import filecmp
import shutil
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGINS = ROOT / "plugins"
SHARED_DIRS = (ROOT / "skills", ROOT / "assets")
IGNORE = shutil.ignore_patterns(".DS_Store", "__pycache__", "*.pyc")
MANIFESTS = {
    "claude": (".claude-plugin/plugin.json", ".mcp.json"),
    "cursor": (".cursor-plugin/plugin.json", "mcp.json"),
    "openai": ("plugin.json", ".app.json", "mcp.json"),
}


def assemble(platform, staged):
    plugin_root = ROOT if platform == "claude" else PLUGINS / platform
    for name in MANIFESTS[platform]:
        target = staged / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(plugin_root / name, target)
    for folder in SHARED_DIRS:
        shutil.copytree(folder, staged / folder.name, ignore=IGNORE)
    shutil.copyfile(ROOT / "LICENSE", staged / "LICENSE")


def identical(source, existing):
    if existing.is_symlink():
        return False
    if source.is_file():
        return existing.is_file() and filecmp.cmp(source, existing, shallow=False)
    if not existing.is_dir():
        return False
    children = {child.name for child in source.iterdir()}
    installed = {child.name for child in existing.iterdir()}
    if children != installed - IGNORE(existing, installed):
        return False
    return all(identical(source / name, existing / name) for name in children)


def build(platform, destination):
    parent = destination.parent.resolve()
    if any(parent == folder or folder in parent.parents for folder in (PLUGINS, *SHARED_DIRS)):
        raise OSError("Choose a destination outside plugins/, skills/, and assets/.")
    parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=parent, prefix=".openmart-") as temp:
        staged = Path(temp) / "plugin"
        assemble(platform, staged)

        if not destination.exists() and not destination.is_symlink():
            try:
                staged.rename(destination)
                return "Created"
            except OSError:
                if not destination.exists():
                    raise

        if identical(staged, destination):
            return "Already present"
        raise FileExistsError(
            f"{destination} already exists and differs from this package. "
            "Inspect it or choose a new directory."
        )


def write_package(platform, destination):
    try:
        result = build(platform, destination)
    except OSError as error:
        raise SystemExit(str(error)) from error
    print(f"{result}: {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("platform", choices=MANIFESTS)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    write_package(args.platform, args.destination.expanduser())
