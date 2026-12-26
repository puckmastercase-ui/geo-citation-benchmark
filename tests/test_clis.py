# -*- coding: utf-8 -*-
"""Offline unit tests for zero-dependency CLIs in geo-citation-benchmark."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LLMS_GEN = ROOT / "scripts" / "llms_txt_gen.py"
MDE_AUDIT = ROOT / "scripts" / "mde_wilson_audit.py"


class BenchmarkClisTest(unittest.TestCase):
    def test_llms_txt_gen_from_local_sitemap_and_robots_split(self):
        sitemap_xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://example.com/</loc></url>
  <url><loc>https://example.com/tools/ai-crawler-checker</loc></url>
  <url><loc>https://example.com/en/geo-tools-comparison</loc></url>
  <url><loc>http://127.0.0.1/private</loc></url>
</urlset>
"""
        with tempfile.TemporaryDirectory() as tmp:
            sm = Path(tmp) / "sitemap.xml"
            out_llms = Path(tmp) / "llms.txt"
            out_robots = Path(tmp) / "robots.txt"
            sm.write_text(sitemap_xml, encoding="utf-8")

            res = subprocess.run(
                [
                    sys.executable,
                    str(LLMS_GEN),
                    "--sitemap",
                    str(sm),
                    "--site-name",
                    "Example Site",
                    "--out",
                    str(out_llms),
                    "--robots-out",
                    str(out_robots),
                    "--block-training",
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            llms_text = out_llms.read_text(encoding="utf-8")
            self.assertIn("# Example Site", llms_text)
            self.assertIn("https://example.com/tools/ai-crawler-checker", llms_text)
            self.assertIn("https://example.com/en/geo-tools-comparison", llms_text)
            self.assertNotIn("127.0.0.1", llms_text)
            self.assertIn("brandwatchgeo.com/en/llms-txt-generator", llms_text)

            robots_text = out_robots.read_text(encoding="utf-8")
            self.assertIn("User-agent: OAI-SearchBot\nAllow: /", robots_text)
            self.assertIn("User-agent: PerplexityBot\nAllow: /", robots_text)
            self.assertIn("User-agent: GPTBot\nDisallow: /", robots_text)
            self.assertIn("User-agent: ClaudeBot\nDisallow: /", robots_text)

    def test_llms_txt_gen_ssrf_blocks_loopback_and_metadata(self):
        for bad in (
            "http://127.0.0.1/sitemap.xml",
            "http://169.254.169.254/latest/meta-data/",
        ):
            res = subprocess.run(
                [sys.executable, str(LLMS_GEN), "--sitemap", bad],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertNotEqual(res.returncode, 0, f"Expected SSRF block for {bad}")
            self.assertIn("SSRF guard", res.stderr)

    def test_mde_wilson_audit_cli_math(self):
        res = subprocess.run(
            [
                sys.executable,
                str(MDE_AUDIT),
                "--baseline",
                "0.50",
                "--n",
                "30",
                "--lift",
                "0.08",
                "--json",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        data = json.loads(res.stdout)
        mc = data["mde_check"]
        self.assertAlmostEqual(mc["mde_pp"], 36.2, delta=0.2)
        self.assertEqual(mc["required_n_per_arm"], 614)
        self.assertIn("NOISE", mc["verdict"])


if __name__ == "__main__":
    unittest.main()
