# Worked guide

Open [explore.html](explore.html) locally to step through the example. [The GIF](guide.gif) renders the same sequence.

Run `python3 -IB figures/make_guide.py` from the repository root with Python and Pillow. The default font paths are for macOS. Set `TW_GUIDE_REGULAR` and `TW_GUIDE_BOLD` to use other TrueType fonts.

## Rotating coordinate model

The model illustrates Q3471; see the repo proof for the argument. The vertical offset separates branches on screen; it does not encode a field element.

The HTML viewer is offline and embeds its coordinate data. The GIF is a full 48-frame azimuth rotation. Both use orthographic projection and the same numerical unit on every axis. Categorical and schematic axes are identified in the viewer. The point and edge coordinates and legend are in rotate-model.json.

To regenerate both files from this directory with Python and Pillow:

    python3 render_rotate.py --font '/path/to/Regular.ttf' --bold '/path/to/Bold.ttf'

Use a regular font with Greek and mathematical glyphs. Alternate fonts may change GIF bytes.
