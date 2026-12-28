"""Director's Cut: original tube shading also lights the logo."""
import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("shading", ROOT / "tools/generate-logo-shading.py")
shading = importlib.util.module_from_spec(spec)
spec.loader.exec_module(shading)


class ShadingTests(unittest.TestCase):
    def test_generated_table(self):
        self.assertEqual((ROOT/"src/logo-shading.i").read_text(), shading.assembly())

    def test_matching_original_tube_rows(self):
        rows = shading.original_rows()
        source = (ROOT/"src/tables.s").read_text()
        steps = source.split("line_step_table:")[1].split("line_step_table_end:")[0]
        self.assertEqual(len(rows), len(re.findall(r"\$[0-9a-fA-F]{8}", steps))*2)
        self.assertEqual(len(rows), 50)
        self.assertEqual(rows, rows[::-1])
        self.assertEqual(max(rows), 12)

    def test_ambient_edges_and_original_centre(self):
        self.assertEqual(shading.palette(12), [i*0x111 for i in range(2, 15, 2)])
        self.assertEqual(shading.palette(0)[-1], 0x555)
        for level in range(12):
            before, after = shading.palette(level), shading.palette(level+1)
            self.assertTrue(all(0 < a <= b for a,b in zip(before, after)))
        for level in shading.original_rows():
            p = shading.palette(level)
            self.assertEqual(p, sorted(p))
            self.assertTrue(all(0 < c <= 0xeee and c % 0x111 == 0 for c in p))

    def test_bound_and_scroll_palette_reset(self):
        # Static prefix, first WAIT+enable, 50*15 MOVEs with 49 WAITs,
        # disable/black, and independent scroll section.
        self.assertLessEqual(60+8+50*15*4+49*4+8+104, 0x1000)
        source = (ROOT/"src/copper-data.s").read_text().split("copper_scroll_section:")[1]
        for reg, color in zip(range(0x182, 0x190, 2),
                              (0xfff,0xfff,0xfff,0x333,0x666,0x999,0xccc)):
            self.assertIn(f"${reg:04x}{color:04x}", source.lower())


if __name__ == "__main__":
    unittest.main()
