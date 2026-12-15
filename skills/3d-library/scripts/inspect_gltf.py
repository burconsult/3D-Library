"""Inventory local glTF 2.0 metadata without reading payloads or resolving URIs."""
import argparse
from collections import Counter
import json
from pathlib import Path
import struct


MAX_JSON = 16 * 1024 * 1024
MODES = ("POINTS", "LINES", "LINE_LOOP", "LINE_STRIP", "TRIANGLES", "TRIANGLE_STRIP", "TRIANGLE_FAN")


def read_json(stream, size):
    if size > MAX_JSON:
        raise ValueError("JSON metadata exceeds the 16 MiB limit")
    data = stream.read(size)
    if len(data) != size:
        raise ValueError("Truncated JSON metadata")
    try:
        doc = json.loads(data.decode("utf-8"))
    except (ValueError, RecursionError):
        raise ValueError("Invalid UTF-8 JSON metadata") from None
    if not isinstance(doc, dict) or not isinstance(doc.get("asset"), dict) or doc["asset"].get("version") != "2.0":
        raise ValueError("Expected glTF asset version 2.0")
    return doc


def read_glb(stream, size):
    magic, version, length = struct.unpack("<4sII", stream.read(12))
    if magic != b"glTF" or version != 2 or length != size:
        raise ValueError("Invalid GLB magic, version or file length")
    doc = None
    chunk = 0
    while stream.tell() < size:
        length, kind = struct.unpack("<I4s", stream.read(8))
        if length % 4 or stream.tell() + length > size:
            raise ValueError("Invalid GLB chunk length or alignment")
        if chunk == 0:
            if kind != b"JSON":
                raise ValueError("Expected JSON as the first GLB chunk")
            doc = read_json(stream, length)
        elif kind == b"JSON" or (kind == b"BIN\x00" and chunk != 1):
            raise ValueError("Duplicate or misplaced GLB chunk")
        else:
            stream.seek(length, 1)  # Skip binary data and unknown extension chunks.
        chunk += 1
    if doc is None:
        raise ValueError("Missing GLB JSON chunk")
    return doc


def array(obj, key, kind=dict):
    items = obj.get(key, [])
    if not isinstance(items, list) or not all(isinstance(item, kind) for item in items):
        raise ValueError(f"Invalid {key} array")
    return items


def index(items, number, label):
    if type(number) is not int or not 0 <= number < len(items):
        raise ValueError(f"Invalid {label} index")
    return items[number]


def topology(primitive, accessors):
    attrs = primitive.get("attributes")
    if not isinstance(attrs, dict) or not attrs:
        raise ValueError("Expected primitive attributes")
    mode = index(MODES, primitive.get("mode", 4), "primitive mode")
    # Without indices all attribute accessors share the same vertex count.
    ref = primitive.get("indices", attrs.get("POSITION", next(iter(attrs.values()))))
    count = index(accessors, ref, "accessor").get("count")
    if type(count) is not int or count < 1:
        raise ValueError("Invalid accessor count")
    triangles = 0
    if mode == "TRIANGLES":
        if count % 3:
            raise ValueError("TRIANGLES count must be divisible by three")
        triangles = count // 3
    elif mode in ("TRIANGLE_STRIP", "TRIANGLE_FAN"):
        if count < 3:
            raise ValueError("A triangle strip or fan needs at least three elements")
        triangles = count - 2
    return mode, triangles


def inspect(path):
    suffix = path.suffix.lower()
    if suffix not in (".glb", ".gltf") or not path.is_file():
        raise ValueError("Expected a local .glb or .gltf file")
    with path.open("rb", buffering=0) as stream:
        size = stream.seek(0, 2)
        stream.seek(0)
        try:
            doc = (read_glb if suffix == ".glb" else read_json)(stream, size)
        except struct.error:
            raise ValueError("Truncated GLB header") from None

    tables = {key: array(doc, key) for key in (
        "scenes", "nodes", "meshes", "materials", "animations", "skins", "textures",
        "images", "buffers", "accessors",
    )}
    names = {}
    for key in ("nodes", "meshes", "materials", "animations"):
        names[key] = [item["name"] for item in tables[key] if isinstance(item.get("name"), str)]
    external = {}
    for key in ("buffers", "images"):
        uris = [item["uri"] for item in tables[key] if "uri" in item]
        if not all(isinstance(uri, str) for uri in uris):
            raise ValueError("Invalid URI field")
        external[key] = sum(uri[:5].lower() != "data:" for uri in uris)

    primitives, triangles = Counter(), Counter()
    uv_sets, mesh_totals = set(), []
    missing_uv = 0
    for mesh in tables["meshes"]:
        parts = array(mesh, "primitives")
        if not parts:
            raise ValueError("Mesh has no primitives")
        total = 0
        for part in parts:
            mode, count = topology(part, tables["accessors"])
            primitives[mode] += 1
            triangles[mode] += count
            total += count
            attrs = part["attributes"]
            uv_sets.update(name for name in attrs if name.startswith("TEXCOORD_"))
            if count and "TEXCOORD_0" not in attrs:
                missing_uv += 1
        mesh_totals.append((len(parts), total))

    refs = [index(mesh_totals, node["mesh"], "mesh") for node in tables["nodes"] if "mesh" in node]
    used = array(doc, "extensionsUsed", str)
    required = array(doc, "extensionsRequired", str)
    warnings = []
    if missing_uv:
        warnings.append(f"{missing_uv} triangle primitive(s) lack TEXCOORD_0. Check if they need textures.")
    if any(external.values()):
        warnings.append("External buffers or images are referenced. Their availability was not checked.")
    if "EXT_mesh_gpu_instancing" in used:
        warnings.append("Node totals exclude expansion of GPU instances.")
    if not set(required).issubset(used):
        warnings.append("Some required extensions are missing from extensionsUsed.")
    return {
        "file_bytes": size,
        "counts": {key: len(items) for key, items in tables.items()},
        "names": names,
        "mesh_definitions": {
            "meshes": len(mesh_totals), "primitives": sum(primitives.values()),
            "triangles": sum(triangles.values()), "primitives_by_mode": primitives,
            "triangles_by_mode": triangles,
        },
        "node_mesh_references": {
            "references": len(refs), "primitives": sum(p for p, _ in refs),
            "triangles": sum(t for _, t in refs),
        },
        "uv_sets": sorted(uv_sets),
        "extensions_used": used,
        "extensions_required": required,
        "external_uris": external,
        "warnings": warnings,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="Local .glb or .gltf file (maximum 16 MiB JSON)")
    try:
        print(json.dumps(inspect(parser.parse_args().path), indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))
