"""Offline distribution checks, not a model-behavior or efficacy benchmark."""
from pathlib import Path, PurePosixPath
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "expert-panel-research"


class DistributionTests(unittest.TestCase):
    def release_paths(self):
        index = ROOT / "RELEASE_FILES.txt"
        self.assertFalse(index.is_symlink())
        names = index.read_text(encoding="utf-8").splitlines()
        self.assertEqual(names, sorted(set(names)))
        self.assertIn("RELEASE_FILES.txt", names)
        paths = []
        for name in names:
            self.assertTrue(name)
            parts = PurePosixPath(name)
            self.assertFalse(parts.is_absolute())
            self.assertNotIn("..", parts.parts)
            self.assertNotIn(".git", parts.parts)
            self.assertNotIn("\\", name)
            self.assertNotIn(":", name)
            self.assertEqual(str(parts), name)
            path = ROOT / name
            self.assertIn(ROOT, path.resolve().parents)
            self.assertTrue(path.is_file(), name)
            for ancestor in [path] + list(path.parents):
                if ancestor == ROOT:
                    break
                self.assertFalse(ancestor.is_symlink(), name)
            paths.append(path)
        return paths

    def test_release_allowlist(self):
        self.assertGreater(len(self.release_paths()), 0)

    def test_self_contained_pack_exists(self):
        required = [
            "README.md", "LICENSE", "NOTICE.md", "SECURITY.md", "CONTRIBUTING.md",
            "llms.txt", "docs/agent-guide.md", "docs/releasing.md",
            "skills/expert-panel-research/SKILL.md",
            "skills/expert-panel-research/templates/panel-brief.md",
            "skills/expert-panel-research/templates/decision-record.md",
            "skills/expert-panel-research/templates/research-notes.md",
            "skills/expert-panel-research/references/evaluation.md",
            "skills/expert-panel-research/references/presets.md",
            "skills/expert-panel-research/references/research-gateway.md",
            "examples/offline-queue/brief.md", "examples/offline-queue/sources.md",
            "examples/offline-queue/decision.md", "tests/adversarial-scenarios.md",
            "tests/test_distribution.py", ".github/workflows/checks.yml", ".gitignore",
        ]
        released = self.release_paths()
        for name in required:
            with self.subTest(name=name):
                self.assertIn(ROOT / name, released)
                self.assertGreater((ROOT / name).stat().st_size, 0)

    def test_relative_markdown_links_resolve_inside_pack(self):
        released = self.release_paths()
        for path in released:
            if path.suffix != ".md":
                continue
            for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
                if target.startswith(("https://", "http://", "#")):
                    continue
                target = target.split("#", 1)[0]
                resolved = (path.parent / target).resolve()
                with self.subTest(file=str(path.relative_to(ROOT)), target=target):
                    self.assertIn(resolved, released)

    def test_agent_index_paths_ship(self):
        released = self.release_paths()
        text = (ROOT / "llms.txt").read_text(encoding="utf-8")
        targets = re.findall(r"^- ([^:]+):", text, re.M)
        self.assertTrue(targets)
        for target in targets:
            self.assertIn(ROOT / target, released)

    def test_frontmatter(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"))
        fields, body = text[4:].split("\n---\n", 1)
        self.assertIn("name: expert-panel-research", fields)
        self.assertIn("license: MIT", fields)
        self.assertIsNone(re.search(r"^version:", fields, re.M))
        self.assertIn("metadata:\n  version:", fields)
        match = re.search(r"^description: (.+)$", fields, re.M)
        assert match is not None, "description missing"
        description = match.group(1)
        self.assertLessEqual(len(description), 60)
        self.assertTrue(description.endswith("."))
        self.assertTrue(body.strip())

    def test_adversarial_scenarios_ordered(self):
        text = (ROOT / "tests" / "adversarial-scenarios.md").read_text(encoding="utf-8")
        nums = [int(n) for n in re.findall(r"^## A([0-9]+)\b", text, re.M)]
        self.assertTrue(nums)
        self.assertEqual(nums, list(range(1, len(nums) + 1)))

    def test_worked_example_matches_template_headings(self):
        tmpl = (SKILL / "templates" / "decision-record.md").read_text(encoding="utf-8")
        example = (ROOT / "examples" / "offline-queue" / "decision.md").read_text(encoding="utf-8")
        required = [
            h for h in re.findall(r"^(## .+)$", tmpl, re.M)
            if not h.startswith("## If ")
        ]
        example_headings = set(re.findall(r"^(## .+)$", example, re.M))
        for heading in required:
            with self.subTest(heading=heading):
                self.assertIn(heading, example_headings)

    def test_no_absolute_home_paths_or_symlinks(self):
        pattern = re.compile(r"/(?:Users|home)/[^/\s]+/|[A-Za-z]:\\Users\\")
        for path in self.release_paths():
            with self.subTest(path=str(path.relative_to(ROOT))):
                self.assertIsNone(pattern.search(path.read_text(encoding="utf-8")))

    def test_worked_example_identifies_synthetic_material(self):
        for name in ["brief.md", "sources.md", "decision.md"]:
            text = (ROOT / "examples" / "offline-queue" / name).read_text(encoding="utf-8")
            self.assertIn("SYNTHETIC", text)
        decision = (ROOT / "examples" / "offline-queue" / "decision.md").read_text(encoding="utf-8")
        sources = (ROOT / "examples" / "offline-queue" / "sources.md").read_text(encoding="utf-8")
        source_ids = set(re.findall(r"^## (S[0-9]+)\b", sources, re.M))
        for source_id in re.findall(r"\[(S[0-9]+)\]", decision):
            self.assertIn(source_id, source_ids)


if __name__ == "__main__":
    unittest.main()
