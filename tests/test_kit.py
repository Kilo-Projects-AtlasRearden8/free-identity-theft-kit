"""Offline tests for the Identity Theft Freebies Kit.

Run with:  pytest tests/test_kit.py -v
"""

import os
import re
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "idea.md",
    "STATUS.md",
    "overview.md",
    "credit-freeze.md",
    "ftc-police-report.md",
    "creditor-letters.md",
    "account-alert-checklist.md",
    "index.html",
]


def _read(name):
    path = os.path.join(ROOT, name)
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


class TestFilesExist:
    def test_required_files_present(self):
        missing = [f for f in REQUIRED_FILES if not os.path.isfile(os.path.join(ROOT, f))]
        assert not missing, f"Missing required files: {missing}"


class TestNoStubs:
    FORBIDDEN = ["TODO", "FIXME", "placeholder", "Lorem ipsum", "STUB", "XXX"]

    def test_no_forbidden_markers(self):
        for fname in REQUIRED_FILES:
            text = _read(fname)
            for marker in self.FORBIDDEN:
                assert marker not in text, f"Forbidden marker '{marker}' found in {fname}"


class TestLinks:
    def test_local_links_resolve(self):
        md_files = glob.glob(os.path.join(ROOT, "*.md"))
        problems = []
        for path in md_files:
            text = _read(os.path.basename(path))
            for match in re.finditer(r"\[([^\]]*)\]\(([^)]+)\)", text):
                label, target = match.group(1), match.group(2)
                if target.startswith("http://") or target.startswith("https://"):
                    continue
                target_path = os.path.join(os.path.dirname(path), target)
                if not os.path.isfile(target_path):
                    problems.append(f"{os.path.basename(path)}: broken link [{label}]({target})")
        assert not problems, f"Broken local links: {problems}"


class TestGuideContent:
    GUIDES = [
        "overview.md",
        "credit-freeze.md",
        "ftc-police-report.md",
        "creditor-letters.md",
        "account-alert-checklist.md",
    ]

    def test_three_plus_guides(self):
        assert len(self.GUIDES) >= 3

    def test_word_count_over_three_thousand(self):
        total = sum(len(_read(g).split()) for g in self.GUIDES)
        assert total >= 3000, f"Guide word count {total} is below 3000"


class TestHtml:
    def test_index_html_exists_and_is_fillable(self):
        text = _read("index.html")
        assert "<html" in text.lower()
        assert "checkbox" in text.lower() or "fill" in text.lower()
        assert "@media print" in text
        assert "Asdale Dynamics, LLC" in text


class TestLicense:
    def test_exact_copyright_line(self):
        text = _read("LICENSE")
        assert "Copyright (c) 2026 Asdale Dynamics, LLC" in text


class TestReadme:
    def test_usage_section_with_commands(self):
        text = _read("README.md")
        assert "Usage" in text
        assert "```" in text or "cat " in text or "pytest" in text
        assert "Asdale Dynamics, LLC" in text
