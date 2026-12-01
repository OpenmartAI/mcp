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

    def test_only_shared_files_and_the_selected_platform_ship(self):
        shared_root = ROOT / "shared"
        shared = {p.relative_to(shared_root).as_posix(): p for p in shared_root.rglob("*")
                  if p.is_file() and not p.name.startswith(".")}
        self.assertEqual(shared["LICENSE"].read_bytes(), (ROOT / "LICENSE").read_bytes())

        for platform in ("claude", "cursor", "openai"):
            with self.subTest(platform=platform):
                source = ROOT / "plugins" / platform
                expected = {p.relative_to(source).as_posix(): p for p in source.rglob("*.json")}
                expected.update(shared)
                package = self.folder / platform
                build(platform, package)
                paths = list(package.rglob("*"))
                self.assertFalse(any(path.is_symlink() for path in paths))
                self.assertEqual({p.relative_to(package).as_posix() for p in paths if p.is_file()},
                                 set(expected))
                for name, original in expected.items():
                    self.assertEqual((package / name).read_bytes(), original.read_bytes(), name)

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

    def test_destinations_inside_source_directories_are_rejected_before_staging(self):
        with patch("scripts.package.tempfile.TemporaryDirectory", side_effect=AssertionError):
            for name in ("plugins", "shared"):
                with self.subTest(name=name), self.assertRaisesRegex(OSError, "outside"):
                    build("cursor", ROOT / name / "openmart-export")

    def test_interrupted_copy_can_be_retried(self):
        destination = self.folder / "openmart"
        with patch("scripts.package.shutil.copytree", side_effect=OSError("copy interrupted")):
            with self.assertRaises(OSError):
                build("cursor", destination)
        self.assertEqual(list(self.folder.iterdir()), [])
        self.assertEqual(build("cursor", destination), "Created")

    def test_missing_shared_inputs_leave_no_partial_install(self):
        destination = self.folder / "openmart"
        with patch("scripts.package.SHARED", self.folder / "missing"), self.assertRaises(FileNotFoundError):
            build("cursor", destination)
        self.assertEqual(list(self.folder.iterdir()), [])
