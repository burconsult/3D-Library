"""Exercise the inventory using local, synthetic glTF metadata only."""
from io import BytesIO
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "3d-library" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import inspect_gltf as inspector

DOC = {"asset": {"version": "2.0"}}


def chunk(tag, payload):
    return struct.pack("<I4s", len(payload), tag) + payload


def glb(*chunks):
    data = b"".join(chunks)
    return struct.pack("<4sII", b"glTF", 2, 12 + len(data)) + data


def json_chunk(doc):
    data = json.dumps(doc).encode()
    return chunk(b"JSON", data + b" " * (-len(data) % 4))


class Inventory(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.text = Path(tmp.name) / "scene.gltf"
        self.binary = Path(tmp.name) / "scene.glb"

    def run_cli(self, path):
        return subprocess.run([sys.executable, "-B", str(SCRIPTS / "inspect_gltf.py"), str(path)],
                              text=True, capture_output=True, timeout=10)

    def test_definitions_references_topology_and_names(self):
        doc = {
            **DOC,
            "accessors": [{"count": n} for n in (3, 6, 5, 4)],
            "meshes": [
                {"name": "Block", "primitives": [
                    {"attributes": {"POSITION": 0, "TEXCOORD_0": 0}, "indices": 1},
                    {"attributes": {"POSITION": 2}, "mode": 5},
                ]},
                {"primitives": [
                    {"attributes": {"POSITION": 3, "TEXCOORD_0": 3, "TEXCOORD_1": 3}, "mode": 6},
                    {"attributes": {"POSITION": 3}, "mode": 1},
                ]},
            ],
            "nodes": [{"mesh": 0, "name": "North"}, {"mesh": 0}, {}],
            "materials": [{"name": "Chalk"}],
            "animations": [{"name": "Turn"}],
        }
        self.binary.write_bytes(glb(json_chunk(doc)))
        result = self.run_cli(self.binary)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["file_bytes"], self.binary.stat().st_size)
        self.assertEqual(report["counts"]["nodes"], 3)
        self.assertEqual(report["names"], {"nodes": ["North"], "meshes": ["Block"],
                                           "materials": ["Chalk"], "animations": ["Turn"]})
        defs = report["mesh_definitions"]
        self.assertEqual((defs["meshes"], defs["primitives"], defs["triangles"]), (2, 4, 7))
        self.assertEqual(defs["triangles_by_mode"], {
            "TRIANGLES": 2, "TRIANGLE_STRIP": 3, "TRIANGLE_FAN": 2, "LINES": 0,
        })
        self.assertEqual(report["node_mesh_references"], {"references": 2, "primitives": 4, "triangles": 10})
        self.assertEqual(report["uv_sets"], ["TEXCOORD_0", "TEXCOORD_1"])
        self.assertTrue(any("TEXCOORD_0" in warning for warning in report["warnings"]))

    def test_external_references_are_only_counted(self):
        self.text.write_text(json.dumps({
            **DOC,
            "images": [{"uri": "data:image/png;base64,SECRET"}, {"uri": "https://invalid.example/SECRET"},
                       {"bufferView": 0}, {"uri": "../SECRET"}],
            "buffers": [{"uri": "file:///SECRET"}, {"uri": "DATA:application/octet-stream;base64,SECRET"}],
            "extensionsUsed": ["EXT_mesh_gpu_instancing", "KHR_lights_punctual"],
            "extensionsRequired": ["KHR_lights_punctual"],
        }))
        with patch("pathlib.Path.open", wraps=self.text.open) as opened:
            report = inspector.inspect(self.text)
            opened.assert_called_once()
        self.assertNotIn("SECRET", json.dumps(report))
        self.assertEqual(report["external_uris"], {"buffers": 1, "images": 2})
        self.assertEqual(len(report["extensions_used"]), 2)
        self.assertEqual(report["extensions_required"], ["KHR_lights_punctual"])

    def test_skip_binary_and_unknown_chunks(self):
        class TrackingStream(BytesIO):
            def read(self, n=-1):
                if not 0 <= n <= 128:
                    raise AssertionError("Payload read attempted")
                return super().read(n)
        data = glb(json_chunk(DOC), chunk(b"BIN\x00", bytes(4096)), chunk(b"EXT0", bytes(1024)))
        self.assertEqual(inspector.read_glb(TrackingStream(data), len(data)), DOC)

    def test_bad_headers_and_chunks(self):
        meta, binary = json_chunk(DOC), chunk(b"BIN\x00", bytes(4))
        good = glb(meta)
        cases = [good[:5], b"GLTF" + good[4:], good[:4] + struct.pack("<I", 1) + good[8:],
                 good[:-1], glb(), glb(binary, meta), glb(meta, meta), glb(meta, binary, binary),
                 glb(meta, b"1234"), glb(meta, binary[:-1]), glb(chunk(b"JSON", b"   "))]
        for i, data in enumerate(cases):
            with self.subTest(case=i):
                self.binary.write_bytes(data)
                with self.assertRaises(ValueError):
                    inspector.inspect(self.binary)

    def test_bad_metadata_and_limit(self):
        with patch.object(inspector, "MAX_JSON", 10):
            for path, data in ((self.text, json.dumps(DOC).encode()), (self.binary, glb(json_chunk(DOC)))):
                path.write_bytes(data)
                with self.assertRaisesRegex(ValueError, "limit"):
                    inspector.inspect(path)
        for extra in ({"nodes": [{"mesh": -1}]}, {"materials": {}}, {"asset": {"version": "1.0"}},
                      {"meshes": [{"primitives": [{"attributes": {"POSITION": False}}]}]},
                      {"images": [{"uri": 4}]}):
            self.text.write_text(json.dumps({**DOC, **extra}))
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                inspector.inspect(self.text)
        self.text.write_bytes(b'{"uri":"SECRET"')
        result = self.run_cli(self.text)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(result.stdout)
        self.assertNotIn("Traceback", result.stderr)
        self.assertNotIn("SECRET", result.stderr)
