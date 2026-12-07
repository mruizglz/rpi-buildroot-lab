# Concept diagrams

The SVG files in this folder are generated. Do not edit them by hand.

```
cd docs/diagrams
pip install pillow          # only needed for the label-overflow check
python3 make_diagrams.py    # rewrites every *.svg
git add make_diagrams.py svgkit.py *.svg
git commit -m "diagrams: <what changed>"
```

- `svgkit.py` holds the shared style: colours, fonts, boxes, arrows, legend.
- `make_diagrams.py` holds one function per diagram, in course order.
- The script exits with an error if any label is wider than its box, so a
  broken figure never reaches the docs.

Colour meaning, used in every diagram:

| Colour | Meaning |
| --- | --- |
| Blue | Runs on the host PC (Ubuntu VM) |
| Green | Runs on the Raspberry Pi |
| Orange | Tracked in git |
| Grey | Generated file, not in git |
| Purple | Closed Broadcom firmware |
| Yellow | Hardware |
| Red | Common mistake |

To use a diagram in a chapter:

```rst
.. figure:: diagrams/04-buildroot-pipeline.svg
   :width: 100%
   :align: center

   The eight steps Buildroot runs to turn the defconfig into sdcard.img.
```
