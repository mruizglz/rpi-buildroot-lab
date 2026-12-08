# Concept diagrams

The diagrams are draw.io files saved as `.drawio.svg`: each one is a normal
SVG image (Sphinx, the web and the PDF use it as it is) that also contains the
editable draw.io diagram.

## Editing a diagram

Open the `.drawio.svg` file with any of these, change it and save it with the
same name:

- **draw.io desktop** (https://www.drawio.com, free): *File → Open*.
- **draw.io in the browser** (https://app.diagrams.net): *File → Open from →
  Device*, then *File → Save* (keep the `.drawio.svg` extension).
- **VS Code** with the *Draw.io Integration* extension (`hediet.vscode-drawio`):
  open the file and it opens in the draw.io editor.

Then commit it:

```
git add docs/diagrams/<name>.drawio.svg
git commit -m "diagrams: <what changed>"
```

Do not edit these files with Inkscape or a text editor: draw.io rewrites the
picture from the embedded diagram, so changes made only to the picture are
lost the next time someone opens it in draw.io.

## Style

Keep the same style so that all the diagrams read as one set. The easiest way
is to copy a box from another diagram (Ctrl+C / Ctrl+V) and change its text.

- Page 760 px wide, white background; title 17 px bold, subtitle 12.5 px.
- Font DejaVu Sans; commands, paths and code in DejaVu Sans Mono.
- Rounded boxes, title 13.5 px bold, body lines 12.5 px.
- Arrows: grey `#6B7280`, 1.5 px, block arrowhead.

Colour meaning, used in every diagram (fill / border):

| Colour | Fill | Border | Meaning |
| --- | --- | --- | --- |
| Blue | `#E8F0FB` | `#2F6DB5` | Runs on the host PC (Ubuntu) |
| Green | `#E6F4EA` | `#2E7D4F` | Runs on the Raspberry Pi |
| Orange | `#FDF0E1` | `#C26A12` | Tracked in git |
| Grey | `#F4F4F5` | `#6B7280` | Generated file, not in git |
| Purple | `#F1E8FB` | `#7B4FB8` | Closed Broadcom firmware |
| Yellow | `#FFF8D6` | `#A08000` | Hardware |
| Red | `#FDECEC` | `#C62828` | Common mistake |

## Using a diagram in a chapter

```rst
.. figure:: diagrams/04-buildroot-pipeline.drawio.svg
   :name: fig-buildroot-pipeline
   :width: 100%
   :align: center

   The eight steps Buildroot runs to turn the defconfig into sdcard.img.
```

## History

Until December 2026 the diagrams were generated from Python
(`make_diagrams.py` and `svgkit.py`); those scripts are in the git history.
The `.drawio.svg` files were created from them with the same layout.
