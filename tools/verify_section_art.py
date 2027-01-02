
"""Regression checks for the original animated README section illustrations."""
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "assets" / "readme" / "sections"
NS = "{http://www.w3.org/2000/svg}"
EXPECTED = {'languages': ['README.md'], 'portfolio': ['README.md'], 'verification': ['README.md']}

class SectionArtTests(unittest.TestCase):
    def test_every_illustration_has_an_accessible_static_twin(self):
        for slug, readmes in EXPECTED.items():
            with self.subTest(illustration=slug):
                animated_file = ART / f"{slug}.svg"
                static_file = ART / f"{slug}-still.svg"
                animated = animated_file.read_text(encoding="utf-8")
                static = static_file.read_text(encoding="utf-8")
                self.assertLess(len(animated.encode("utf-8")), 18000)
                self.assertIn("@keyframes ", animated)
                self.assertIn("prefers-reduced-motion:reduce", animated)
                self.assertNotIn("@keyframes", static)
                self.assertNotIn("animate", ET.tostring(ET.fromstring(static), encoding="unicode").split("<ns0:title>")[0])
                self.assertEqual(re.sub(r"\s*<style>.*?</style>", "", animated, flags=re.S), static.replace("\n \n", "\n", 1))
                for svg in (animated, static):
                    xml = ET.fromstring(svg)
                    self.assertEqual(xml.get("viewBox"), "0 0 1200 300")
                    self.assertTrue(xml.findtext(NS+"title"))
                    self.assertTrue(xml.findtext(NS+"desc"))
                    self.assertEqual(xml.get("role"), "img")
                    for node in xml.iter():
                        self.assertNotIn(node.tag.split("}")[-1], {"script", "foreignObject", "image", "a"})
                        self.assertFalse(any(k.lower().startswith("on") or k.endswith("href") for k in node.attrib))
                for f in readmes:
                    readme = (ROOT / f).read_text(encoding="utf-8")
                    marker = f'<picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/readme/sections/{slug}-still.svg" /><img src="./assets/readme/sections/{slug}.svg" width="100%" alt="'
                    self.assertEqual(readme.count(marker), 1)
                    self.assertNotIn('<details>\n'+marker, readme)

if __name__ == "__main__":
    unittest.main()
