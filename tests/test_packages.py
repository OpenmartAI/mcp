import json
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

from scripts.package import ROOT, build


class PackageTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)

    def test_host_configs_and_shared_files(self):
        manifests = {
            "claude": (".claude-plugin/plugin.json", ".mcp.json"),
            "cursor": (".cursor-plugin/plugin.json", "mcp.json"),
            "openai": ("plugin.json", "mcp.json", ".app.json"),
        }
        servers = {}
        for platform, (manifest, config, *extra) in manifests.items():
            with self.subTest(platform=platform):
                package = self.folder / platform
                build(platform, package)
                expected = {manifest, config, *extra, "LICENSE"}
                for folder in ("skills", "assets"):
                    for original in (ROOT / folder).rglob("*"):
                        if original.is_file() and not original.name.startswith("."):
                            name = original.relative_to(ROOT)
                            self.assertEqual((package / name).read_bytes(), original.read_bytes())
                            expected.add(name.as_posix())
                required_skills = {"onboard", "find-businesses", "research-companies",
                                   "enrich-contacts", "manage-exclusions"}
                packaged_skills = {p.parent.name for p in (package / "skills").glob("*/SKILL.md")}
                self.assertTrue(required_skills <= packaged_skills, required_skills - packaged_skills)
                self.assertTrue((package / "assets/icon.png").is_file())
                paths = {p.relative_to(package).as_posix() for p in package.rglob("*") if p.is_file()}
                self.assertEqual(paths, expected)
                metadata = json.loads((package / manifest).read_text())
                self.assertEqual(metadata["name"], "openmart")
                if platform == "cursor":
                    self.assertEqual(package / metadata["skills"], package / "skills")
                server = json.loads((package / config).read_text())["mcpServers"]["openmart"]
                self.assertEqual(server["url"], "https://api.openmart.ai/mcp")
                servers[platform] = server

        # Each public client is registered for its host's redirect URI.
        self.assertEqual(servers["claude"]["oauth"], {
            "clientId": "561fa9ea-003f-49cf-83e2-cd1210013edf",
            "callbackPort": 48317,
        })
        self.assertEqual(servers["cursor"]["auth"]["CLIENT_ID"], "1148891f-41ef-49ff-82e0-10f538c83206")
        openai = servers["openai"]["extensions"]["com.openai"]["auth"]["client"]
        self.assertEqual(openai["clientId"], "ed532250-a363-4767-862f-4c2a383c4252")

    def test_claude_marketplace_source(self):
        marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        plugins = {entry["name"]: entry for entry in marketplace["plugins"]}
        source = ROOT / plugins["openmart"]["source"]
        self.assertTrue((source / "skills").samefile(ROOT / "skills"))
        for path in (".claude-plugin/plugin.json", ".mcp.json"):
            self.assertTrue((source / path).is_file(), path)

    def test_concurrent_and_repeated_install(self):
        destination = self.folder / "openmart"
        with ThreadPoolExecutor(max_workers=2) as workers:
            attempts = [workers.submit(build, "cursor", destination) for _ in range(2)]
            self.assertCountEqual([task.result() for task in attempts], ["Created", "Already present"])
        (destination / ".DS_Store").touch()
        self.assertEqual(build("cursor", destination), "Already present")

    def test_existing_files_are_preserved(self):
        destination = self.folder / "openmart"
        build("cursor", destination)
        config = destination / "mcp.json"
        config.write_text('{"custom": true}')
        with self.assertRaises(FileExistsError):
            build("cursor", destination)
        self.assertEqual(config.read_text(), '{"custom": true}')

    def test_interrupted_copy_can_be_retried(self):
        destination = self.folder / "openmart"
        with patch("scripts.package.shutil.copytree", side_effect=OSError("copy interrupted")):
            with self.assertRaises(OSError):
                build("cursor", destination)
        self.assertEqual(list(self.folder.iterdir()), [])
        self.assertEqual(build("cursor", destination), "Created")
