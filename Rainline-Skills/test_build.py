import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import build


class CatalogTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "games").mkdir()
        for name in ("catalog.tsv", "games/steps.json", "LICENSE"):
            (self.root / name).write_bytes((build.ROOT / name).read_bytes())

    def cli(self, *args):
        with redirect_stdout(io.StringIO()) as output:
            code = build.run(list(args), self.root)
        return code, output.getvalue()

    def test_roundtrip(self):
        self.cli()
        self.assertEqual(self.cli("check")[0], 0)

    def test_search(self):
        self.assertIn("car-drift", self.cli("search", "ДРИФТ", "--lang", "ru")[1])

    def test_empty_result(self):
        self.assertEqual(self.cli("search", "zzz-no-such-guide")[0], 1)

    def test_duplicate(self):
        file = self.root / "catalog.tsv"
        file.write_bytes(file.read_bytes() + b"\n".join([file.read_bytes().splitlines()[0], b""]))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.cli()

    def test_invalid_path(self):
        (self.root / "catalog.tsv").write_text("../test\ta\tb\tc\td")
        with self.assertRaisesRegex(ValueError, "invalid ID"):
            self.cli()

    def test_missing_translation(self):
        (self.root / "catalog.tsv").write_text("ok\ta\tb\t\td")
        with self.assertRaisesRegex(ValueError, "four"):
            self.cli()

    def test_missing_game(self):
        (self.root / "games/steps.json").write_text('{"unknown":["a","b"]}')
        with self.assertRaisesRegex(ValueError, "unknown"):
            self.cli()

    def test_changed(self):
        self.cli()
        (self.root / "dist/rainline-car-drift/SKILL.md").write_text("edited")
        with self.assertRaisesRegex(ValueError, "car-drift"):
            self.cli("check")

    def test_unknown_pack(self):
        out = self.root / "out.zip"
        with self.assertRaises(ValueError):
            self.cli("pack", str(out), "no-such-id")
        self.assertFalse(out.exists())

    def test_archive(self):
        one, two = self.root / "a.zip", self.root / "b.zip"
        self.cli("pack", str(one), "wrestling", "car-drift")
        self.cli("pack", str(two), "car-drift", "wrestling", "wrestling")
        self.assertEqual(one.read_bytes(), two.read_bytes())
        with ZipFile(one) as archive:
            self.assertEqual(archive.namelist(), ["LICENSE", "rainline-car-drift/SKILL.md",
                                                "rainline-wrestling/SKILL.md"])
        with self.assertRaises(FileExistsError):
            self.cli("pack", str(one), "wrestling")
