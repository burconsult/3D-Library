"""Use only local data and disposable installations, including on CI."""

import contextlib
import io
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check
import install


class Documentation(unittest.TestCase):
    def test_catalog_coverage(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            guide = root / "guide.md"
            catalog = root / "catalog.md"
            entry = root / "SKILL.md"
            entry.write_text("[Catalog](catalog.md)", encoding="utf-8")
            guide.write_text("# Trial\n## Try it\n## Check\n[Source](https://example.org)", encoding="utf-8")
            for copies in (0, 1, 2):
                catalog.write_text("[Trial](guide.md)\n" * copies, encoding="utf-8")
                if copies == 1:
                    self.assertEqual(check.check_links(root, {entry, guide, catalog})[:2], (1, 2))
                else:
                    with self.assertRaisesRegex(ValueError, "one catalog link"):
                        check.check_links(root, {entry, guide, catalog})

    def test_outside_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve() / "skill"
            root.mkdir()
            (root.parent / "other.md").touch()
            with self.assertRaisesRegex(ValueError, "out-of-scope"):
                check.local_file(root, root, "../other.md")

    def test_local_links(self):
        for doc in [*ROOT.glob("*.md"), *ROOT.glob("evals/*.md")]:
            for raw in check.LINK.findall(doc.read_text(encoding="utf-8")):
                url = urlsplit(raw.strip("<>"))
                if url.scheme in ("https", "http", "mailto") or not url.path:
                    continue
                with self.subTest(doc=doc, link=raw):
                    self.assertFalse(url.scheme or url.netloc)
                    check.local_file(ROOT, doc.parent, unquote(url.path))


class Installer(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        root = Path(work.name).resolve()
        self.home = root / "codex home"
        self.target = self.home / "skills" / "3d-library"
        self.repo = root / "checkout"
        self.source = self.repo / "skills" / "3d-library"
        shutil.copytree(check.DEFAULT, self.source)
        stack = contextlib.ExitStack()
        self.addCleanup(stack.close)
        env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        env.update(CODEX_HOME=str(self.home), GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        stack.enter_context(patch.dict(os.environ, env, clear=True))
        stack.enter_context(patch.object(install, "ROOT", self.repo))
        stack.enter_context(patch.object(install, "DEFAULT", self.source))
        stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
        # No changes to the developer's Git config or actual Codex home.
        install.git("init", "--quiet")
        self.commit()
        install.install()

    def commit(self):
        install.git("add", "--force", "skills")
        install.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                    "-c", "commit.gpgSign=false", "-c", "core.hooksPath=/dev/null",
                    "commit", "-qm", "Test snapshot")

    def update_source(self):
        with (self.source / "catalog.md").open("a", encoding="utf-8") as stream:
            stream.write("\nAn additional example.\n")
        self.commit()

    def test_repeat_install_and_upgrade(self):
        install.install()
        self.assertEqual(install.snapshot(self.source), install.snapshot(self.target))
        self.update_source()
        install.install()
        self.assertEqual(install.snapshot(self.source), install.snapshot(self.target))
        self.assertEqual(list(self.home.glob(".3d-stage-*")), [])

    def test_edited_installation(self):
        note = self.target / "catalog.md"
        note.write_text("Personal edits", encoding="utf-8")
        self.update_source()
        with self.assertRaisesRegex(ValueError, "Preserving"):
            install.install()
        self.assertEqual(note.read_text(encoding="utf-8"), "Personal edits")

    def test_uncommitted_source(self):
        document = self.source / "catalog.md"
        original = document.read_text(encoding="utf-8")
        document.write_text(original + "\nDraft.\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "local changes"):
            install.install()
        self.assertEqual((self.target / "catalog.md").read_text(encoding="utf-8"), original)

    def test_tampered_source(self):
        (self.source / "scripts" / "inspect_gltf.py").write_text("changed", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            install.install()

    def test_symlink_in_installation(self):
        (self.target / "shortcut").symlink_to(self.source)
        with self.assertRaisesRegex(ValueError, "Unexpected entry"):
            install.install()

    def test_interrupted_upgrade(self):
        original = install.snapshot(self.target)
        self.update_source()
        rename = Path.rename

        def interrupt(path, target):
            if path.name == "next":
                raise KeyboardInterrupt
            return rename(path, target)

        with patch.object(Path, "rename", interrupt), self.assertRaises(KeyboardInterrupt):
            install.install()
        self.assertEqual(install.snapshot(self.target), original)

    def test_failed_rollback_retains_backup(self):
        original = install.snapshot(self.target)
        self.update_source()
        rename = Path.rename

        def block_replacement(path, target):
            if target == self.target:
                raise OSError("Destination unavailable")
            return rename(path, target)

        with patch.object(Path, "rename", block_replacement), self.assertRaisesRegex(ValueError, "Recover it"):
            install.install()
        backup, = self.home.glob(".3d-stage-*/previous")
        self.assertEqual(install.snapshot(backup), original)


if __name__ == "__main__":
    unittest.main()
