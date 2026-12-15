"""Check the 3D library or a separately installed copy, offline."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


DEFAULT = Path(__file__).resolve().parents[1] / "skills" / "3d-library"
# Inline links, images and reference definitions. Ignore titles and URL fragments.
LINK = re.compile(r"(?:\]\(|^ {0,3}\[[^\]\n]+\]:)[ \t]*(<[^>\n]+>|[^\s)]+)", re.M)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique_object(pairs):
    data = dict(pairs)
    require(len(data) == len(pairs), "Duplicate JSON key")
    return data


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def local_file(root, base, name):
    path = (base / name).resolve()
    require(not Path(name).is_absolute() and root in path.parents and path.is_file(),
            f"Missing or out-of-scope file {name!r} from {base}")
    return path


def check_links(root, files):
    guides = {p for p in files if p.name == "guide.md"}
    catalog = Counter()
    links = 0
    external = set()
    linked = set()
    for path in sorted(files):
        if path.suffix.lower() != ".md":
            continue
        text = path.read_text(encoding="utf-8")
        if path in guides:
            headings = re.findall(r"^## (Try it|Check)\s*$", text, re.M)
            require(headings == ["Try it", "Check"], f"Check section headings in {path}")
            require("](https://" in text, f"Missing technical source in {path}")
        if path == root / "catalog.md":
            headings = {re.sub(r"[^a-z0-9 -]", "", s.lower()).replace(" ", "-")
                        for s in re.findall(r"^## (.+)$", text, re.M)}
            for fragment in re.findall(r"\]\(#([^)]+)\)", text):
                require(fragment in headings, f"Missing catalog section {fragment}")
        for raw in LINK.findall(text):
            url = urlsplit(raw.strip("<>"))
            if url.scheme == "https" and url.netloc:
                external.add(raw)
                continue
            require(not url.scheme and not url.netloc, f"Unsupported link {raw!r} in {path}")
            if not url.path:
                continue
            target = local_file(root, path.parent, unquote(url.path))
            links += 1
            linked.add(target)
            if path == root / "catalog.md" and target.name == "guide.md":
                catalog[target] += 1
    require(guides and (root / "catalog.md") in files, "Missing catalog or guides")
    for path in sorted(guides | set(catalog)):
        require(path in guides and catalog[path] == 1,
                f"Expected one catalog link to {path}, found {catalog[path]}")
    for path in files - linked - {root / "SKILL.md", root / "agents/openai.yaml"}:
        raise ValueError(f"Unlinked resource {path}")
    return len(guides), links, external


def check(root):
    files = set()
    for p in root.rglob("*"):
        require(not p.is_symlink(), f"Unexpected symlink {p}")
        if p.is_dir():
            continue
        require(p.is_file() and p.suffix in {".py", ".cpp", ".md", ".yaml", ".json"}
                and not p.stat().st_mode & 0o111, f"Unexpected entry or executable mode at {p}")
        files.add(p)
    skill = root / "SKILL.md"
    require([p for p in files if p.name.lower() == "skill.md"] == [skill],
            "Expected a single skill entry point")
    require(skill.read_text(encoding="utf-8").startswith("---\nname: 3d-library\ndescription: "),
            "Check the skill name and description")
    require("$3d-library" in (root / "agents/openai.yaml").read_text(encoding="utf-8"),
            "Check the interface prompt")
    records = read_json(root / "sources.lock.json")
    helpers = {str(p.relative_to(root)) for p in files if p.suffix in {".py", ".cpp"}}
    require(helpers and helpers == set(records), "Helper files disagree with sources.lock.json")
    for name in helpers:
        path = local_file(root, root, name)
        require(hashlib.sha256(path.read_bytes()).hexdigest() == records[name],
                f"SHA-256 mismatch for {name}")
    guides, links, external = check_links(root, files)
    review = read_json(root / "reviewed-sources.json")["files"]
    require(review and len({item["file"] for item in review}) == len(review),
            "Missing or duplicate GitHub comparison file")
    for item in review:
        require(item["file"].startswith("https://github.com/") and item["file"] in external
                and re.fullmatch(r"[0-9a-f]{40}", item["git_blob"]) and item["topic"].strip(),
                f"Missing or invalid source record {item}")
    print(f"Verified {guides} guides, {links} local links, {len(review)} source records "
          f"and {len(helpers)} helper hashes in {root}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", type=Path, nargs="?", default=DEFAULT)
    try:
        check(parser.parse_args().skill.expanduser().resolve())
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
