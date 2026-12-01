"""Assemble a standalone OpenMart plugin in a local directory."""

import argparse
import filecmp
import shutil
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGINS = ROOT / "plugins"
IGNORE = shutil.ignore_patterns(".DS_Store", "__pycache__", "*.pyc")
MANIFESTS = {
    "claude": (".claude-plugin/plugin.json", ".mcp.json"),
    "cursor": (".cursor-plugin/plugin.json", "mcp.json"),
    "openai": ("plugin.json", ".app.json", "mcp.json"),
}


def assemble(platform, staged):
    for name in MANIFESTS[platform]:
        target = staged / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(PLUGINS / platform / name, target)
    for folder in ("skills", "assets"):
        shutil.copytree(
            PLUGINS / "claude" / folder,
            staged / folder,
            ignore=IGNORE,
        )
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
    if parent == PLUGINS or PLUGINS in parent.parents:
        raise OSError("Choose a destination outside plugins/.")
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
