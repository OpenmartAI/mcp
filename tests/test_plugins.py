import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.package import ROOT, build
from scripts.refresh_marketplace import refresh


def read_json(path):
    return json.loads(path.read_text())


class PluginTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.package = Path(temp.name) / "openmart"

    def manifest(self, platform, path):
        build(platform, self.package)
        manifest = read_json(self.package / path)
        self.assertEqual(manifest["name"], "openmart")
        return manifest

    def server(self, path):
        servers = read_json(self.package / path)["mcpServers"]
        self.assertEqual(set(servers), {"openmart"})
        self.assertEqual(servers["openmart"]["url"], "https://api.openmart.ai/mcp")
        return servers["openmart"]

    def test_shipped_skills(self):
        required = {"onboard", "find-businesses", "research-companies",
                    "enrich-contacts", "manage-exclusions"}
        skills = {p.parent.name for p in (ROOT / "shared/skills").glob("*/SKILL.md")}
        self.assertTrue(required <= skills, required - skills)
        self.assertTrue((ROOT / "shared/assets/icon.png").is_file())

    def test_claude(self):
        catalog = read_json(ROOT / ".claude-plugin/marketplace.json")
        entries = {entry["name"]: entry for entry in catalog["plugins"]}
        manifest = self.manifest("claude", ".claude-plugin/plugin.json")
        server = self.server(".mcp.json")
        self.assertEqual(entries["openmart"], {
            **manifest, "source": "./shared", "strict": False, "mcpServers": {"openmart": server},
        })
        native_root = ROOT / entries["openmart"]["source"]
        self.assertEqual({p.name for p in native_root.iterdir() if not p.name.startswith(".")},
                         {"skills", "assets", "LICENSE"})
        self.assertEqual(server["oauth"], {
            "clientId": "561fa9ea-003f-49cf-83e2-cd1210013edf",
            "callbackPort": 48317,
        })

    def test_marketplace_can_be_regenerated_from_its_sources(self):
        root = self.package
        shutil.copytree(ROOT / "plugins/claude", root / "plugins/claude")
        shutil.copyfile(ROOT / "LICENSE", root / "LICENSE")
        (root / "shared").mkdir()
        refresh(root)
        self.assertEqual(read_json(root / ".claude-plugin/marketplace.json"),
                         read_json(ROOT / ".claude-plugin/marketplace.json"))
        self.assertEqual((root / "shared/LICENSE").read_bytes(), (ROOT / "shared/LICENSE").read_bytes())

    def test_cursor(self):
        manifest = self.manifest("cursor", ".cursor-plugin/plugin.json")
        self.assertEqual(self.package / manifest["skills"], self.package / "skills")
        self.assertTrue((self.package / manifest["logo"]).is_file())
        auth = self.server(manifest["mcpServers"])["auth"]
        self.assertEqual(auth["CLIENT_ID"], "1148891f-41ef-49ff-82e0-10f538c83206")
        self.assertEqual(auth["scopes"], ["openid"])

    def test_openai(self):
        manifest = self.manifest("openai", "plugin.json")["extensions"]["com.openai"]
        self.assertEqual(self.package / manifest["onboardingSkill"],
                         self.package / "skills/onboard/SKILL.md")
        self.assertTrue((self.package / manifest["interface"]["logo"]).is_file())
        app = read_json(self.package / manifest["apps"])["apps"]["openmart"]
        self.assertEqual(app["id"], "asdk_app_6accab1e67648191a3b49c791f7e117e")
        auth = self.server("mcp.json")["extensions"]["com.openai"]["auth"]
        self.assertEqual(auth["client"]["clientId"], "ed532250-a363-4767-862f-4c2a383c4252")
        self.assertEqual(auth["baseScopes"], ["openid"])

    def test_perplexity(self):
        # Perplexity imports this folder from GitHub as it is. Nothing is assembled first.
        folder = ROOT / "plugins/perplexity"
        self.assertEqual({p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()},
                         {"plugin.json", "mcp.json"})
        manifest = read_json(folder / "plugin.json")
        # Perplexity rejects a name with capital letters and shows the name as the plugin's title.
        self.assertEqual(manifest["name"], "openmart")
        self.assertLessEqual(len(manifest["description"]), 1024)
        # Perplexity registers its own OAuth client, so there is no client ID. It adds no
        # connector, without a visible warning, when $schema names Agent Plugins 1.1.0.
        self.assertEqual(read_json(folder / "mcp.json"), {
            "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
            "mcpServers": {"openmart": {"type": "streamable-http", "url": "https://api.openmart.ai/mcp"}},
        })
