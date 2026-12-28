# Editable venue markers

Open **File → Open Library from → Device** and select [Venue-Maps.xml](Venue-Maps.xml). Choose a marker in the sidebar to insert it, then double-click its text to rename it. Drag the group to move it. Use the editor's Ungroup action to adjust the icon or the coloured tile separately.

The twelve original symbols use native rectangles, ellipses, triangles and text. Their letters, geometry and colours remain editable at any zoom. No network or additional shape libraries are required. These markers are for conceptual maps and make no claim about the location, availability or safety of a service.

| Category | Markers |
|---|---|
| Arrival | Entrance, exit, gate |
| Information | Ticket desk, information, meeting point |
| Facilities | Lift, stairs, toilets |
| Destinations | Cafe, shop, garden |

## Rebuild

Run from this directory with Python 3.10 or later.

```sh
python3 make_library.py
python3 -m unittest -v
```

The generator builds the documented [custom library format](https://www.drawio.com/docs/reference/format-custom-shape-library/). It serializes a first-layer group per entry with local coordinates and one editable label. The tests parse the generated XML, JSON and nested graph models independently, check group membership and dimensions, and compare the committed bytes. A release check should also insert each entry and undo it in an offline editor.

This is a downstream example for the fork. No changes to editor defaults, product icons, upstream stencils or runtime network behavior are needed.
