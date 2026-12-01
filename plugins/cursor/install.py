"""Install Openmart in the current user's local Cursor plugin folder."""

import argparse
import subprocess
import sys
from pathlib import Path


if __name__ == "__main__":
    argparse.ArgumentParser(description=__doc__).parse_args()
    packager = Path(__file__).resolve().parents[2] / "scripts" / "package.py"
    destination = Path.home() / ".cursor/plugins/local/openmart"
    result = subprocess.run([sys.executable, packager, "cursor", destination])
    raise SystemExit(result.returncode)
