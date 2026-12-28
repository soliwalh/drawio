"""Build twelve native, editable diagrams.net venue markers without external assets."""
from pathlib import Path
import json
import xml.etree.ElementTree as ET

# A symbol is a list of native primitives on a 24-unit design grid.
# R = rectangle, O = ellipse, T = triangle, optional final value = rotation.
ARROW = [('R', 2, 11, 14, 2), ('T', 13, 5, 9, 14)]
DOOR = [('R', 4, 2, 16, 2), ('R', 4, 4, 2, 18), ('R', 18, 4, 2, 18)]
MARKERS = [
    ('Entrance', 'entry way in', 0, ARROW + [('R', 21, 3, 2, 18)]),
    ('Exit', 'way out', 0, [('R', 1, 3, 2, 18), ('R', 7, 11, 15, 2), ('T', 2, 5, 9, 14, 180)]),
    ('Gate', 'departure platform', 0, DOOR + [('R', 11, 5, 2, 17)]),
    ('Ticket desk', 'counter sales', 1, [('R', 2, 5, 20, 14), ('R', 14, 5, 2, 14, 0, 'cut'),
                                      ('R', 5, 9, 6, 2, 0, 'cut'), ('R', 5, 13, 4, 2, 0, 'cut')]),
    ('Information', 'help reception', 1, [('O', 10, 2, 4, 4), ('R', 10, 9, 4, 12), ('R', 7, 19, 10, 2)]),
    ('Meeting point', 'clock landmark', 1, [('O', 1, 1, 22, 22), ('O', 3, 3, 18, 18, 0, 'cut'),
                                        ('R', 11, 5, 2, 8), ('R', 11, 11, 7, 2)]),
    ('Lift', 'elevator floor', 2, [('T', 2, 5, 8, 8, 270), ('R', 5, 13, 2, 7),
                               ('T', 14, 11, 8, 8, 90), ('R', 17, 4, 2, 7)]),
    ('Stairs', 'floor steps', 2, [('R', 1, 18, 22, 3), ('R', 6, 13, 17, 5),
                                 ('R', 11, 8, 12, 5), ('R', 16, 3, 7, 5)]),
    ('Toilets', 'restroom washroom', 2, [('O', 3, 2, 5, 5), ('O', 16, 2, 5, 5),
                                      ('R', 2, 9, 7, 8), ('R', 15, 9, 7, 8),
                                      ('R', 4, 17, 3, 5), ('R', 17, 17, 3, 5)]),
    ('Cafe', 'food drink', 3, [('O', 14, 5, 9, 10), ('O', 16, 7, 5, 6, 0, 'cut'),
                              ('R', 3, 5, 14, 13), ('R', 1, 20, 20, 2)]),
    ('Shop', 'retail kiosk', 3, [('R', 7, 2, 10, 12), ('R', 9, 4, 6, 9, 0, 'cut'), ('R', 3, 8, 18, 14)]),
    ('Garden', 'park outdoors tree', 3, [('R', 11, 12, 2, 10), ('O', 5, 1, 14, 16),
                                       ('O', 2, 7, 11, 10), ('O', 11, 7, 11, 10)])
]
PALETTE = [('#00695c', '#ddf5eb'), ('#265485', '#e4efff'),
           ('#614597', '#f0e9fa'), ('#8c490c', '#fff0d9')]


def marker(title, tags, scheme, symbol):
    ink, paper = PALETTE[scheme]
    model = ET.Element('mxGraphModel')
    root = ET.SubElement(model, 'root')
    ET.SubElement(root, 'mxCell', id='0')
    ET.SubElement(root, 'mxCell', id='1', parent='0')

    def cell(style, x, y, w, h, label='', parent='2'):
        item = ET.SubElement(root, 'mxCell', id=str(len(root)), parent=parent, vertex='1',
                             style=style, value=label)
        ET.SubElement(item, 'mxGeometry', {'x': str(x), 'y': str(y), 'width': str(w),
                                         'height': str(h), 'as': 'geometry'})

    cell('group;html=0;', 0, 0, 156, 48, parent='1')
    cell('rounded=1;arcSize=24;fillColor=#ffffff;strokeColor=#bbcbd3;', 0, 0, 156, 48)
    cell('rounded=1;arcSize=28;strokeColor=none;fillColor=' + paper + ';', 6, 6, 36, 36)
    for kind, x, y, w, h, *opts in symbol:
        angle = opts[0] if opts else 0
        color = paper if 'cut' in opts else ink
        shape = {'R': 'rectangle', 'O': 'ellipse', 'T': 'triangle'}[kind]
        cell(f'shape={shape};rotation={angle};fillColor={color};strokeColor=none;', 12+x, 12+y, w, h)
    cell('text;html=0;align=left;verticalAlign=middle;fontFamily=Arial;fontSize=13;'
         'fontStyle=1;fontColor=#173449;strokeColor=none;fillColor=none;', 49, 6, 104, 36, title)
    return dict(title=title, tags=tags, w=156, h=48, xml=ET.tostring(model, encoding='unicode'))


def build():
    library = ET.Element('mxlibrary', tags='venue indoor map')
    library.text = json.dumps([marker(*item) for item in MARKERS], indent=1, ensure_ascii=False)
    return ET.tostring(library, encoding='utf-8') + b'\n'


if __name__ == '__main__':
    Path(__file__).with_name('Venue-Maps.xml').write_bytes(build())
