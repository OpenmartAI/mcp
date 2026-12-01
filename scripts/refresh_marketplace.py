"""Refresh the files Claude Code reads when installing from this repository."""

import json
from pathlib import Path


def refresh(root):
    claude = root / "plugins/claude"
    manifest = json.loads((claude / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    servers = json.loads((claude / ".mcp.json").read_text(encoding="utf-8"))["mcpServers"]
    license_text = (root / "LICENSE").read_bytes()
    catalog = {
        "name": manifest["name"],
        "description": manifest["description"],
        "owner": manifest["author"],
        "plugins": [{**manifest, "source": "./shared", "strict": False, "mcpServers": servers}],
    }
    path = root / ".claude-plugin/marketplace.json"
    path.parent.mkdir(exist_ok=True)
    path.write_bytes((json.dumps(catalog, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
    (root / "shared/LICENSE").write_bytes(license_text)


if __name__ == "__main__":
    refresh(Path(__file__).resolve().parents[1])
