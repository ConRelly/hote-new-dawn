import hashlib
import io
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import mapdev
import native_script


class MapDevTests(unittest.TestCase):
    def test_bundled_maps_match_current_pins(self):
        names = {
            "normal": "HOTE.New.Dawn.0.61b.w3x",
            "lab": "HOTE.New.Dawn.0.61b.Lab.w3x",
            "legacy": "HOTE.New.Dawn.Legacy.0.58b.w3x",
        }
        for profile, name in names.items():
            with self.subTest(profile=profile):
                actual = mapdev.verify(profile, ROOT / "maps" / name)
                self.assertEqual(actual, mapdev.PROFILES[profile])

    def test_historical_lab_pin_and_profile_isolation(self):
        old = "5ee2ac0847b240ae21e30c1b64c207a9b12b359d41ca1f3f4eabab4c65d938b7"
        self.assertIn(old, mapdev.ARCHIVED_PROFILES["lab"])
        self.assertEqual(mapdev.verify("normal", ROOT / "maps" / "HOTE.New.Dawn.0.60.w3x"), "036559d0479acc603ae66bdbb4ab5ec5299a1c81b9350748a8e4c44afd6aeec0")
        self.assertEqual(mapdev.verify("lab", ROOT / "maps" / "HOTE.New.Dawn.0.60.Lab.w3x"), "dc4e4a8aea5addf82bb29f48464f1556f239655ab4fd1cfb88e6fab6c27e113a")
        self.assertEqual(mapdev.verify("normal", ROOT / "maps" / "HOTE.New.Dawn.0.61.w3x"), "764acb45a52206442d6a9cb503ccc925f053847ee3e57b4c9435aef688185790")
        self.assertEqual(mapdev.verify("lab", ROOT / "maps" / "HOTE.New.Dawn.0.61.Lab.w3x"), "9b3e42fb3b2d13d3ee015d3056a998aed72aa18e84cc2d60487b33201b295ad8")
        self.assertNotEqual(mapdev.PROFILES["normal"], mapdev.PROFILES["lab"])
        self.assertEqual(mapdev.verify("normal", ROOT / "maps" / "HOTE.New.Dawn.0.60b.w3x"), "e315fd68752680cf03dca717e4c2060ee38f939d33ac8405aefbdb5223f182b5")
        self.assertEqual(mapdev.verify("lab", ROOT / "maps" / "HOTE.New.Dawn.0.60b.Lab.w3x"), "f22a504b55d3152a4e4d52abf2eeda28c7400f4c6e61d868e603e867a7abfb7a")
        current = ROOT / "maps" / "HOTE.New.Dawn.0.61b.Lab.w3x"
        with self.assertRaisesRegex(ValueError, "normal input SHA-256 mismatch"):
            mapdev.verify("normal", current)
        old_file = ROOT / "maps" / "HOTE.New.Dawn.0.58.Lab.w3x"
        if old_file.is_file():
            self.assertEqual(mapdev.verify("lab", old_file), old)

    def test_verify_requires_matching_profile(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "fixture.w3x"
            path.write_bytes(b"fixture")
            fixture_hash = hashlib.sha256(b"fixture").hexdigest()
            with patch.dict(mapdev.PROFILES, normal=fixture_hash):
                self.assertEqual(mapdev.verify("normal", path), fixture_hash)
                with self.assertRaisesRegex(ValueError, "lab input SHA-256 mismatch"):
                    mapdev.verify("lab", path)

    def test_replacements_are_explicit_and_unique(self):
        with tempfile.TemporaryDirectory() as temporary:
            script = Path(temporary) / "My script.j"
            script.write_bytes(b"")
            self.assertEqual(mapdev.parse_replacements([f"war3map.j={script}"]),
                             {"war3map.j": script})
            with self.assertRaisesRegex(ValueError, "Duplicate replacement"):
                mapdev.parse_replacements([f"war3map.j={script}", f"war3map.j={script}"])
            with self.assertRaisesRegex(ValueError, "Supported members"):
                mapdev.parse_replacements([f"../../war3map.j={script}"])

    def test_comment_guard_recognizes_native_cr_boundary(self):
        valid = b'// comment\r\nfunction example takes nothing returns nothing\nendfunction\n'
        self.assertEqual(native_script.check(valid)["visible_function_count"], 1)
        with self.assertRaisesRegex(ValueError, "Unsafe native comment"):
            native_script.check(valid.replace(b"\r\n", b"\r"))

    def test_cli_refuses_unrecognized_input(self):
        with tempfile.TemporaryDirectory() as temporary:
            map_path = Path(temporary) / "fixture.w3x"
            map_path.write_bytes(b"fixture")
            result = subprocess.run(
                [sys.executable, ROOT / "tools/mapdev.py", "verify", "normal", map_path],
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 1)
            self.assertIn("normal input SHA-256 mismatch", result.stderr)

    def test_trace_reads_mixed_line_endings_and_exact_names(self):
        with tempfile.TemporaryDirectory() as temporary:
            script = Path(temporary) / "war3map.j"
            original = (
                b"function caseTest takes nothing returns nothing\rendfunction\r"
                b"function CaseTest takes nothing returns nothing\r\n"
                b"    call Present()\nendfunction\r"
            )
            script.write_bytes(original)
            printed = io.StringIO()
            with redirect_stdout(printed):
                mapdev.trace(script, ["CaseTest"])
            self.assertIn(":3-5\nfunction CaseTest", printed.getvalue())
            self.assertIn("call Present()", printed.getvalue())
            self.assertNotIn("function caseTest", printed.getvalue())
            self.assertEqual(script.read_bytes(), original)
            with self.assertRaisesRegex(ValueError, "No exact JASS function"):
                mapdev.trace(script, ["casetest"])
