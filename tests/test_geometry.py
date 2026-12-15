"""Exercise geometry comparisons using disposable, self-contained GLBs."""
import copy
import json
from pathlib import Path
import random
import struct
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "3d-library" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import compare_geometry as geo

SQUARE = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]
FACES = [(0, 1, 2), (0, 2, 3)]


def scene(points=SQUARE, groups=(FACES,), kind=5123):
    doc = {
        "asset": {"version": "2.0"}, "scene": 0, "scenes": [{"nodes": [0]}],
        "nodes": [{"name": "Tile", "mesh": 0}], "meshes": [{"primitives": []}],
        "bufferViews": [], "accessors": [], "buffers": [{}],
    }
    data = bytearray()

    def append(payload, component, shape, count):
        data.extend(bytes(-len(data) % 4))
        view = {"buffer": 0, "byteOffset": len(data), "byteLength": len(payload) + 4}
        data.extend(b"skip" + payload)
        doc["accessors"].append({"bufferView": len(doc["bufferViews"]), "byteOffset": 4,
                                 "componentType": component, "type": shape, "count": count})
        doc["bufferViews"].append(view)

    # Interleave a junk float to exercise stride, view offset and accessor offset.
    append(b"".join(struct.pack("<4f", *p, -88.5) for p in points), 5126, "VEC3", len(points))
    doc["bufferViews"][0]["byteStride"] = 16
    doc["accessors"][0].update(min=list(map(min, zip(*points))), max=list(map(max, zip(*points))))
    for group in groups:
        part = {"attributes": {"POSITION": 0}}
        if group is not None:
            part["indices"] = len(doc["accessors"])
            fmt = "<3" + {5121: "B", 5123: "H", 5125: "I"}[kind]
            append(b"".join(struct.pack(fmt, *face) for face in group), kind, "SCALAR", 3*len(group))
        doc["meshes"][0]["primitives"].append(part)
    doc["buffers"][0]["byteLength"] = len(data)
    return doc, data


def glb(doc, data):
    meta = json.dumps(doc).encode() if isinstance(doc, dict) else doc
    meta += b" " * (-len(meta) % 4)
    data = data + bytes(-len(data) % 4)
    return (struct.pack("<4sIII4s", b"glTF", 2, 28 + len(meta) + len(data), len(meta), b"JSON")
            + meta + struct.pack("<I4s", len(data), b"BIN\0") + data)


class Geometry(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.before, self.after = (Path(tmp.name) / x for x in ("before.glb", "after.glb"))
        self.before.write_bytes(glb(*scene()))

    def compare(self, doc, data, grid=None):
        self.after.write_bytes(glb(doc, data))
        return geo.compare(self.before, self.after, grid)

    def test_seeded_reindexing_cyclic_rotations_and_primitive_splits(self):
        rng = random.Random(83)
        for kind in (5121, 5123, 5125):
            order = list(range(4))
            rng.shuffle(order)
            groups = []
            for face in reversed(FACES):
                k = rng.choice([1, 2])
                groups.append([tuple(order.index(i) for i in face[k:] + face[:k])])
            doc, data = scene([SQUARE[i] for i in order], groups, kind)
            doc["materials"] = [{"name": "Clay"}, {"name": "Glaze"}]
            for i, part in enumerate(doc["meshes"][0]["primitives"]):
                part["material"] = i
            with self.subTest(component=kind):
                self.assertTrue(self.compare(doc, data)["match"])
        points = [SQUARE[i] for face in reversed(FACES) for i in face]
        self.assertTrue(self.compare(*scene(points, [None]))["match"])

    def test_same_counts_and_bounds_but_duplicate_reversed_or_retriangulated(self):
        for faces, delta in (([FACES[0]]*2, 1), ([(0, 2, 1), FACES[1]], 1),
                             ([(0, 1, 3), (1, 2, 3)], 2)):
            with self.subTest(faces=faces):
                report = self.compare(*scene(groups=[faces]))
                self.assertEqual(report["before"], report["after"])
                self.assertFalse(report["match"])
                self.assertEqual(report["changed"], {
                    "Tile": {"removed_triangles": delta, "added_triangles": delta},
                })

    def test_actual_positions_override_metadata(self):
        doc, data = scene()
        struct.pack_into("<f", data, 4, 0.25)  # Keep advertised min and max unchanged.
        self.assertFalse(self.compare(doc, data)["match"])

    def test_parent_matrix_child_trs_and_baked_equivalence(self):
        doc, data = scene()
        doc["nodes"][0].update(translation=[1, 2, 3], rotation=[0, 0, 1, 0], scale=[2, 3, 1])
        doc["nodes"].append({"children": [0], "matrix": [
            1, 0, 0, 0, 0, 0, 1, 0, 0, -1, 0, 0, 9, 10, 11, 1,
        ]})
        doc["scenes"][0]["nodes"] = [1]
        self.before.write_bytes(glb(*scene([(10-2*x, 7, 13-3*y) for x, y, _ in SQUARE])))
        self.assertTrue(self.compare(doc, data)["match"])
        doc["nodes"][1]["matrix"][12] += 1
        self.assertFalse(self.compare(doc, data)["match"])

    def test_grid_is_opt_in_and_rounds_to_even(self):
        doc, data = scene()
        doc["nodes"][0]["translation"] = [0.03125, 0, 0]
        self.assertFalse(self.compare(doc, data)["match"])
        report = self.compare(doc, data, 0.0625)
        self.assertTrue(report["match"])
        self.assertEqual(report["grid_m"], 0.0625)
        doc["nodes"][0]["translation"][0] += 0.00001
        self.assertFalse(self.compare(doc, data, 0.0625)["match"])
        for grid in (0, -1, float("inf"), float("nan"), 1e-30):
            with self.subTest(grid=grid), self.assertRaises(ValueError):
                self.compare(doc, data, grid)

    def test_quarter_turn_and_negative_scale(self):
        doc, data = scene()
        doc["nodes"][0].update(rotation=[0, 0, 0.5**0.5, 0.5**0.5], scale=[-1, 1, 1])
        self.before.write_bytes(glb(*scene([(-y, -x, z) for x, y, z in SQUARE])))
        self.assertTrue(self.compare(doc, data, 1e-6)["match"])

    def test_input_limits(self):
        for field in ("MAX_FILE", "MAX_JSON", "MAX_NODES"):
            with self.subTest(limit=field), patch.object(geo, field, 0), self.assertRaises(ValueError):
                self.compare(*scene())

    def test_name_matching_shared_mesh_and_active_scene(self):
        doc, data = scene()
        doc["nodes"].append({"name": "Copy", "mesh": 0, "translation": [0, 0, 1]})
        doc["scenes"].append({"nodes": [1]})
        self.assertTrue(self.compare(doc, data)["match"])
        doc["scene"] = 1
        report = self.compare(doc, data)
        self.assertEqual((report["added"], report["removed"]), (["Copy"], ["Tile"]))
        doc["scenes"][1]["nodes"] = [1, 0]
        self.before.write_bytes(glb(doc, data))
        doc["scenes"][1]["nodes"].reverse()
        self.assertTrue(self.compare(doc, data)["match"])
        doc["nodes"][1]["translation"][2] += 1
        report = self.compare(doc, data)
        self.assertEqual(report["before"], {"mesh_nodes": 2, "triangles": 4})
        self.assertEqual(list(report["changed"]), ["Copy"])
        with patch.object(geo, "MAX_TRIANGLES", 3), self.assertRaisesRegex(ValueError, "limit"):
            self.compare(doc, data)

    def test_reject_ambiguous_or_unsupported_inputs(self):
        doc, data = scene()
        changes = [
            {"scenes": [{"nodes": [0, 0]}]}, {"scenes": [{"nodes": []}]},
            {"nodes": [{"mesh": 0}]}, {"nodes": [{"children": [0]}]},
            {"nodes": [{"mesh": 0, "name": "A", "children": [1]}, {"mesh": 0, "name": "A"}]},
            {"nodes": [{"mesh": 0, "name": "A", "extensions": {"EXT_mesh_gpu_instancing": {}}}]},
            {"animations": [{}]}, {"skins": [{}]}, {"scene": False}, {"scene": -1},
            {"buffers": [{"uri": "file:///ignored", "byteLength": len(data)}]},
            {"extensionsUsed": ["KHR_draco_mesh_compression"]},
            {"extensionsRequired": ["EXT_meshopt_compression"]},
        ]
        for change in changes:
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.compare({**doc, **change}, data)
        del doc["scene"]
        self.assertTrue(self.compare(doc, data)["match"])
        doc["scenes"].append({"nodes": [0]})
        with self.assertRaises(ValueError):
            self.compare(doc, data)

    def test_reject_malformed_transforms_accessors_and_indices(self):
        doc, data = scene()
        for node in ({"skin": 0}, {"weights": [1]}, {"scale": [1, 2]},
                     {"rotation": [0]*4}, {"translation": [True, 0, 0]},
                     {"matrix": [1]*16}, {"matrix": [1]*16, "scale": [1]*3}):
            bad = copy.deepcopy(doc)
            bad["nodes"][0].update(node)
            with self.subTest(node=node), self.assertRaises(ValueError):
                self.compare(bad, data)
        for key, i, fields in (
            ("accessors", 0, {"sparse": {}}), ("accessors", 0, {"componentType": 5122}),
            ("accessors", 0, {"count": 5}), ("accessors", 0, {"byteOffset": 2}),
            ("accessors", 1, {"normalized": True}), ("accessors", 1, {"count": 4}),
            ("bufferViews", 1, {"byteStride": 4}), ("bufferViews", 0, {"byteLength": len(data)+1}),
            ("bufferViews", 0, {"byteStride": 14}), ("bufferViews", 0, {"buffer": 1}),
            ("buffers", 0, {"byteLength": len(data)-4}),
        ):
            bad = copy.deepcopy(doc)
            bad[key][i].update(fields)
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                self.compare(bad, data)
        for part in ({"mode": 5}, {"targets": [{}]}, {"attributes": {}}, {"indices": 3}):
            bad = copy.deepcopy(doc)
            bad["meshes"][0]["primitives"][0].update(part)
            with self.subTest(part=part), self.assertRaises(ValueError):
                self.compare(bad, data)
        with self.assertRaisesRegex(ValueError, "out of range"):
            self.compare(*scene(groups=[[(0, 1, 4)]]))
        with self.assertRaisesRegex(ValueError, "Reserved"):
            self.compare(*scene(SQUARE*64, [[(0, 1, 255)]], 5121))
        struct.pack_into("<f", data, 4, float("nan"))
        with self.assertRaisesRegex(ValueError, "Non-finite"):
            self.compare(doc, data)

    def test_cli_status_and_json(self):
        doc, data = scene()
        duplicate = b'{"scene":0,' + json.dumps(doc).encode()[1:]
        for payload, status in ((glb(doc, data), 0), (glb(*scene(groups=[FACES[:1]])), 1),
                                (glb(duplicate, data), 2), (glb(doc, data)[:-1], 2), (b"", 2)):
            self.after.write_bytes(payload)
            result = subprocess.run([sys.executable, "-B", str(SCRIPTS / "compare_geometry.py"),
                                     str(self.before), str(self.after)],
                                    text=True, capture_output=True, timeout=10)
            self.assertEqual(result.returncode, status, result.stderr)
            self.assertNotIn("Traceback", result.stderr)
            report = json.loads(result.stdout)
            if status == 2:
                self.assertIn("after", report["error"])
            else:
                self.assertEqual(report["match"], status == 0)


if __name__ == "__main__":
    unittest.main()
