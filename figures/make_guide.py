"""Render the shared worked example as a GIF and a standalone HTML guide."""

import json
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent

STAGES = [{'heading': 'Encode both endpoints',
  'left': ['X = aaa | aba | E(12)', 'H(aaa) · H(aba) = 3 · 4'],
  'right': ['Y = aaa | aBa | E(15)', 'H(aaa) · H(aBa) = 3 · 5'],
  'note': 'The last block encodes the product of the first two labels.'},
 {'heading': 'Cancel the common prefix',
  'left': ['aaa a  →  ba | E(12)', 'visible suffix of X'],
  'right': ['aaa a  →  Ba | E(15)', 'visible suffix of Y'],
  'note': 'The reduced difference yields both suffixes. Its length also gives the cancelled depth.'},
 {'heading': 'Subtract the visible labels',
  'left': ['H(B) − H(D) = 2 − 3', 'Δ = −1'],
  'right': ['12 − 15 = −3', 'product difference'],
  'note': 'The shared leading a of the second blocks contributes equally and cancels.'},
 {'heading': 'Recover the hidden block',
  'left': ['H(A) · (−1) = −3', 'H(A) = 3'],
  'right': ['12 ÷ 3 = 4', '15 ÷ 3 = 5'],
  'note': 'The labels recover A, B and D because the label map is injective on the retained blocks.'}]


def font(size, bold=False):
    if bold:
        default = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
        path = os.environ.get("TW_GUIDE_BOLD", default)
    else:
        default = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
        path = os.environ.get("TW_GUIDE_REGULAR", default)
    return ImageFont.truetype(path, size)


def draw(stage, index):
    image = Image.new("RGB", (1080, 584), "#101928")
    canvas = ImageDraw.Draw(image)
    canvas.text((55, 40), "DISTINCT DIFFERENCES", fill="#81ddca", font=font(19, True))
    canvas.text((55, 88), stage["heading"], fill="#f7f9ff", font=font(46, True))
    for x, column in ((55, "left"), (555, "right")):
        canvas.rounded_rectangle((x, 178, x + 470, 405), radius=22, fill="#1e2b41")
        for row, line in enumerate(stage[column]):
            canvas.text((x + 25, 211 + 57 * row), line, fill="#f7f9ff", font=font(29))
    note = stage["note"]
    words = note.split()
    lines = [""]
    for word in words:
        candidate = (lines[-1] + " " + word).strip()
        if canvas.textlength(candidate, font=font(25)) > 968:
            lines.append(word)
        else:
            lines[-1] = candidate
    canvas.multiline_text((55, 443), "\n".join(lines), fill="#b8c9dc", font=font(25), spacing=6)
    for step in range(len(STAGES)):
        x = 56 + 37 * step
        canvas.rounded_rectangle((x, 548, x + 24, 556), radius=4,
                                 fill="#81ddca" if step == index else "#3f536d")
    return image


def main():
    frames = [draw(stage, index) for index, stage in enumerate(STAGES)]
    frames[0].save(HERE / "guide.gif", save_all=True, append_images=frames[1:],
                   duration=[2600, 3000, 3200, 3600], loop=0, optimize=False)
    template = (HERE / "viewer-template.html").read_text()
    output = template.replace("__STAGES_JSON__", json.dumps(STAGES, ensure_ascii=False))
    (HERE / "explore.html").write_text(output)


if __name__ == "__main__":
    main()
