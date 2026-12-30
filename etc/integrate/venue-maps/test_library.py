"""Independent checks on the drag-and-drop library."""
from pathlib import Path
import json
import unittest
import xml.etree.ElementTree as ET
from make_library import build


class TestLibrary(unittest.TestCase):
    def test_published_copy(self):
        self.assertEqual(Path(__file__).with_name('Venue-Maps.xml').read_bytes(), build())

    def test_geometry(self):
        doc = ET.fromstring(build())
        self.assertEqual(doc.tag, 'mxlibrary')
        rows = json.loads(doc.text)
        self.assertEqual(len(rows), 12)
        self.assertEqual(len(set(r['title'] for r in rows)), len(rows))
        for row in rows:
            with self.subTest(title=row['title']):
                self.assertEqual((row['w'], row['h']), (156, 48))
                model = ET.fromstring(row['xml'])
                cells = model.findall('./root/mxCell')
                ids = [c.get('id') for c in cells]
                self.assertEqual(len(set(ids)), len(cells))
                self.assertEqual(ids[:3], ['0', '1', '2'])
                self.assertEqual([c.get('id') for c in cells if c.get('parent') == '1'], ['2'])
                self.assertTrue(cells[2].get('style').startswith('group;'))
                self.assertEqual(sum(c.get('value') == row['title'] for c in cells), 1)
                for cell in cells[3:]:
                    self.assertEqual(cell.get('parent'), '2')
                    self.assertNotIn('image', cell.get('style'))
                    geo = cell.find('mxGeometry')
                    for origin, extent, limit in [('x','width',156), ('y','height',48)]:
                        self.assertGreaterEqual(float(geo.get(origin)),0)
                        self.assertLessEqual(float(geo.get(origin))+float(geo.get(extent)),limit)
                self.assertNotIn('http', row['xml'])
                self.assertNotIn('link=', row['xml'])
