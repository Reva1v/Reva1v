"""Put the day's koi into the profile banners: compose.py KOI_GIF OUTPUT_DIR"""
import base64
import sys
from pathlib import Path

koi_gif, output_dir = Path(sys.argv[1]), Path(sys.argv[2])
gif = koi_gif.read_bytes()
if not gif.startswith(b"GIF89a"):
    sys.exit(f"{koi_gif} is not a GIF")

# The 448x256 pond covers the contribution grid and stays clear of the text.
image = (
    '  <image x="548" y="-8" width="448" height="256" style="image-rendering:pixelated" '
    f'href="data:image/gif;base64,{base64.b64encode(gif).decode()}"/>\n'
)
output_dir.mkdir(parents=True, exist_ok=True)
for theme in ("dark", "light"):
    svg = Path(f"assets/profile-banner-{theme}.svg").read_text(encoding="utf-8")
    head, closing, tail = svg.rpartition("</svg>")
    if not closing:
        sys.exit(f"the {theme} banner has no closing </svg>")
    (output_dir / f"banner-{theme}.svg").write_text(head + image + closing + tail, encoding="utf-8", newline="\n")
