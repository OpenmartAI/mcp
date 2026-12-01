"""Install OpenMart in the current user's local Cursor plugin folder."""

import argparse
from pathlib import Path

from scripts.package import write_package


if __name__ == "__main__":
    argparse.ArgumentParser(description=__doc__).parse_args()
    write_package("cursor", Path.home() / ".cursor/plugins/local/openmart")
