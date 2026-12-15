"""Compare oriented world-space triangles per named mesh node in two static GLBs.

Only the default scene (or sole scene) is compared. Materials, other attributes,
vertex sharing, unused vertices and primitive boundaries are outside this check.
Exit 0 for a match, 1 for differences and 2 for invalid or unsupported inputs.
"""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import struct
import sys

if __name__ == "__main__":
    sys.dont_write_bytecode = True
from inspect_gltf import array, index


MAX_FILE = 128 * 1024 * 1024
MAX_JSON = 4 * 1024 * 1024
MAX_NODES = 10_000
MAX_TRIANGLES = 250_000
INDEX_TYPES = {5121: "B", 5123: "H", 5125: "I"}
APPEARANCE = {
    "KHR_lights_punctual", "KHR_texture_transform", "KHR_texture_basisu",
    "EXT_texture_webp", "EXT_texture_avif",
    *("KHR_materials_" + suffix for suffix in (
        "anisotropy", "clearcoat", "diffuse_transmission", "dispersion",
        "emissive_strength", "ior", "iridescence", "pbrSpecularGlossiness",
        "sheen", "specular", "transmission", "unlit", "variants", "volume",
    )),
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def integer(value, minimum=0):
    require(type(value) is int and value >= minimum, "Invalid integer field")
    return value


def unique_object(pairs):
    obj = dict(pairs)
    require(len(pairs) == len(obj), "Duplicate JSON key")
    extensions = obj.get("extensions", {})
    require(isinstance(extensions, dict) and extensions.keys() <= APPEARANCE,
            "Unsupported extension on glTF object")
    return obj


def invalid_constant(_):
    raise ValueError("Non-finite JSON number")


def read_glb(path):
    # This narrower reader requires exactly JSON + BIN, without URI resolution.
    require(path.suffix.lower() == ".glb" and path.is_file(), "Expected a local .glb file")
    with path.open("rb") as stream:
        size = stream.seek(0, 2)
        require(size <= MAX_FILE, "GLB exceeds file size limit")
        stream.seek(0)
        magic, version, length, meta_size, kind = struct.unpack("<4sIII4s", stream.read(20))
        require((magic, version, length, kind) == (b"glTF", 2, size, b"JSON"), "Invalid GLB header")
        require(meta_size <= MAX_JSON and meta_size % 4 == 0, "Invalid or oversized JSON chunk")
        doc = json.loads(stream.read(meta_size).decode("utf-8"), object_pairs_hook=unique_object,
                         parse_constant=invalid_constant)
        require(isinstance(doc, dict) and isinstance(doc.get("asset"), dict)
                and doc["asset"].get("version") == doc["asset"].get("minVersion", "2.0") == "2.0",
                "Expected glTF 2.0")
        for field in ("extensionsUsed", "extensionsRequired"):
            require(set(array(doc, field, str)) <= APPEARANCE, "Unsupported extension")
        require("animations" not in doc and "skins" not in doc, "Animations and skins are unsupported")
        buffers = array(doc, "buffers")
        require(len(buffers) == 1 and "uri" not in buffers[0], "Expected one embedded buffer")
        length = integer(buffers[0].get("byteLength"), 1)
        bin_size, kind = struct.unpack("<I4s", stream.read(8))
        require(kind == b"BIN\0" and bin_size % 4 == 0 and stream.tell() + bin_size == size
                and 0 <= bin_size - length <= 3, "Invalid or missing BIN chunk")
        data = stream.read(length)
        require(len(data) == length, "Truncated buffer")
        require(stream.read(3) == bytes(bin_size - length), "Invalid BIN padding")
        return doc, data


def vector(values, size):
    require(isinstance(values, list) and len(values) == size
            and all(type(v) in (int, float) and math.isfinite(v) for v in values),
            "Invalid transform vector")
    return tuple(map(float, values))


def local_matrix(node):
    # Row-major internally. glTF stores a matrix by columns or supplies T * R * S.
    if "matrix" in node:
        require(not node.keys() & {"translation", "rotation", "scale"}, "Mixed matrix and TRS")
        m = vector(node["matrix"], 16)
        require(m[3::4] == (0, 0, 0, 1), "Expected an affine node matrix")
        return tuple(m[i::4] for i in range(4))
    tx, ty, tz = vector(node.get("translation", [0, 0, 0]), 3)
    sx, sy, sz = vector(node.get("scale", [1, 1, 1]), 3)
    x, y, z, w = vector(node.get("rotation", [0, 0, 0, 1]), 4)
    norm = math.hypot(x, y, z, w)
    require(abs(norm - 1) <= 1e-6, "Expected a unit quaternion")
    x, y, z, w = x / norm, y / norm, z / norm, w / norm
    return (
        ((1 - 2*(y*y + z*z))*sx, 2*(x*y - z*w)*sy, 2*(x*z + y*w)*sz, tx),
        (2*(x*y + z*w)*sx, (1 - 2*(x*x + z*z))*sy, 2*(y*z - x*w)*sz, ty),
        (2*(x*z - y*w)*sx, 2*(y*z + x*w)*sy, (1 - 2*(x*x + y*y))*sz, tz),
        (0, 0, 0, 1),
    )


def active_meshes(doc):
    scenes, nodes, meshes = (array(doc, key) for key in ("scenes", "nodes", "meshes"))
    require(len(nodes) <= MAX_NODES, "Node limit exceeded")
    require("scene" in doc or len(scenes) == 1, "Expected a default or sole scene")
    scene = index(scenes, doc.get("scene", 0), "scene")
    roots = array(scene, "nodes", int)
    require(len(roots) <= len(nodes), "Too many scene roots")
    identity = local_matrix({})
    stack = [(i, identity) for i in roots]
    visited, names = set(), set()
    while stack:
        ref, parent = stack.pop()
        node = index(nodes, ref, "node")
        require(ref not in visited, "Repeated node or cycle in active scene")
        visited.add(ref)
        require("skin" not in node and "weights" not in node, "Skins and morphs are unsupported")
        local = local_matrix(node)
        world = tuple(tuple(sum(a * b for a, b in zip(row, col)) for col in zip(*local))
                      for row in parent)
        require(all(math.isfinite(v) for row in world for v in row), "Transform overflow")
        children = array(node, "children", int)
        require(len(visited) + len(stack) + len(children) <= len(nodes), "Too many node references")
        stack.extend((child, world) for child in children)
        if "mesh" in node:
            name = node.get("name")
            require(isinstance(name, str) and name.strip() and name not in names,
                    "Expected unique, nonempty mesh node names")
            names.add(name)
            mesh = index(meshes, node["mesh"], "mesh")
            parts = array(mesh, "primitives")
            require(parts and "weights" not in mesh, "Missing primitives or unsupported morphs")
            yield name, parts, world
    require(names, "No mesh nodes in active scene")


def accessor(accessors, views, data, ref, *, positions):
    acc = index(accessors, ref, "accessor")
    require("sparse" not in acc and acc.get("normalized", False) is False,
            "Sparse and normalized accessors are unsupported")
    view = index(views, acc.get("bufferView"), "bufferView")
    require(integer(view.get("buffer")) == 0, "Expected buffer 0")
    component = integer(acc.get("componentType"))
    if positions:
        require(component == 5126 and acc.get("type") == "VEC3", "Expected FLOAT VEC3 positions")
        fmt = struct.Struct("<3f")
        stride = integer(view.get("byteStride", fmt.size), fmt.size)
        require(stride <= 252 and stride % 4 == 0, "Invalid vertex stride")
    else:
        require(component in INDEX_TYPES and acc.get("type") == "SCALAR"
                and "byteStride" not in view, "Expected packed unsigned scalar indices")
        fmt = struct.Struct("<" + INDEX_TYPES[component])
        stride = fmt.size
    count = integer(acc.get("count"), 1)
    start, length = integer(view.get("byteOffset", 0)), integer(view.get("byteLength"), 1)
    offset = integer(acc.get("byteOffset", 0))
    alignment = min(4, fmt.size)
    require(start % alignment == offset % alignment == 0, "Misaligned accessor")
    require(start + length <= len(data) and offset + (count - 1) * stride + fmt.size <= length,
            "Accessor or bufferView out of bounds")

    def element(i):
        require(0 <= i < count, "Vertex index out of range")
        values = fmt.unpack_from(data, start + offset + i * stride)
        if positions:
            return values
        require(values[0] != (1 << (8 * fmt.size)) - 1, "Reserved index value")
        return values[0]

    return count, element


def point_key(point, world, grid_m):
    x, y, z = point
    xyz = tuple(a * x + b * y + c * z + t for a, b, c, t in world[:3])
    require(all(map(math.isfinite, xyz)), "Non-finite world position")
    if grid_m is not None:
        xyz = tuple(v / grid_m for v in xyz)
        require(all(abs(v) < 2**53 for v in xyz), "Grid too fine for world coordinates")
        return struct.pack("<3q", *map(round, xyz))
    # Fixed-width keys bound memory. Canonicalize signed zero for exact comparisons.
    return struct.pack("<3d", *(v or 0.0 for v in xyz))


def geometry(path, grid_m):
    doc, data = read_glb(path)
    accessors, views = array(doc, "accessors"), array(doc, "bufferViews")
    result = {}
    remaining = MAX_TRIANGLES
    for name, parts, world in active_meshes(doc):
        triangles = result[name] = Counter()
        for part in parts:
            require(integer(part.get("mode", 4)) == 4 and "targets" not in part,
                    "Only static TRIANGLES are supported")
            attrs = part.get("attributes")
            require(isinstance(attrs, dict) and "POSITION" in attrs, "Missing POSITION")
            count, position = accessor(accessors, views, data, attrs["POSITION"], positions=True)
            indices = None
            if "indices" in part:
                count, indices = accessor(accessors, views, data, part["indices"], positions=False)
            require(count % 3 == 0, "Incomplete triangle")
            remaining -= count // 3
            require(remaining >= 0, "Active scene triangle limit exceeded")
            for i in range(0, count, 3):
                vertices = (indices(j) if indices else j for j in range(i, i + 3))
                a, b, c = (point_key(position(v), world, grid_m) for v in vertices)
                # Only cyclic rotations preserve winding. Keep repeated faces.
                triangles[min(a + b + c, b + c + a, c + a + b)] += 1
    return result


def summary(nodes):
    return {"mesh_nodes": len(nodes), "triangles": sum(faces.total() for faces in nodes.values())}


def compare(before, after, grid_m=None):
    if grid_m is not None:
        require(math.isfinite(grid_m) and grid_m > 0, "Grid spacing must be positive and finite")
    side = "before"
    try:
        old = geometry(before, grid_m)
        side = "after"
        new = geometry(after, grid_m)
    except (OSError, ValueError, OverflowError, RecursionError, struct.error) as error:
        raise ValueError(f"Cannot compare {side} file ({error})") from None
    changed = {}
    for name in sorted(old.keys() & new.keys()):
        a, b = old[name], new[name]
        if a != b:
            changed[name] = {"removed_triangles": (a - b).total(), "added_triangles": (b - a).total()}
    return {
        "match": not changed and old.keys() == new.keys(), "grid_m": grid_m,
        "before": summary(old), "after": summary(new),
        "removed": sorted(old.keys() - new.keys()), "added": sorted(new.keys() - old.keys()),
        "changed": changed,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--grid-m", type=float, metavar="METRES",
                        help="Round each world coordinate to the nearest grid point (ties to even). "
                             "This can hide changes inside a cell. Default is exact comparison.")
    args = parser.parse_args()
    try:
        report = compare(args.before, args.after, args.grid_m)
    except ValueError as error:
        print(json.dumps({"error": str(error)}))
        sys.exit(2)
    print(json.dumps(report, separators=(",", ":")))
    sys.exit(0 if report["match"] else 1)
