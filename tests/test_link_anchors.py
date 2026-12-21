import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from agentic_ai_security_lab import link_check


class MarkdownAnchorTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.page = self.root / "README.md"

    def test_repeated_headings_have_distinct_anchors(self):
        self.page.write_text("# Setup\n## Setup\n### Setup\n", encoding="utf-8")
        self.assertEqual(link_check.markdown_anchors(self.page),
                         {"setup", "setup-1", "setup-2"})

    def test_existing_numbered_anchor_is_not_reused(self):
        self.page.write_text("# Setup\n# Setup-1\n# Setup\n", encoding="utf-8")
        self.assertEqual(link_check.markdown_anchors(self.page),
                         {"setup", "setup-1", "setup-2"})

    def test_unique_headings_keep_existing_anchors(self):
        self.page.write_text("# Quick Start\n## What is next?\n", encoding="utf-8")
        self.assertEqual(link_check.markdown_anchors(self.page),
                         {"quick-start", "what-is-next"})

    def test_internal_links_resolve_numbered_anchors(self):
        self.page.write_text("# Setup\n# Setup\n[Second](#setup-1)\n", encoding="utf-8")
        (self.root / "guide.md").write_text(
            "[Second setup](README.md#setup-1)\n", encoding="utf-8")
        with patch.object(link_check, "ROOT", self.root):
            self.assertEqual(link_check.validate_internal_links(), [])
