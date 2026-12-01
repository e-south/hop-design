# README artwork

[`hop-design-banner.svg`](hop-design-banner.svg) is the editable banner source.
[`hop-design-banner.png`](hop-design-banner.png) is its 2× raster export
(2560 × 360 pixels), used by the main README so its typography renders
consistently in image viewers. Keep both files together when changing the art.

The SVG embeds IBM Plex Sans under the accompanying
[Open Font License](fonts/OFL-IBM-Plex-Sans.txt); the heading uses Georgia.
Render with those fonts loaded, preserve the transparent rounded corners, and
inspect the result at README width. Use consistent molecule and oligo symbols.

[`preparation-figure.webp`](preparation-figure.webp) is the design overview
from Figure 1a. Export the saved page from a disposable copy with the panel
letter hidden, crop above the separator, and add the rounded frame for the [construction model](../docs/start/mental-model.md).

[`preparation-route.webp`](preparation-route.webp) is the worked preparation
from Figure 1b. Export the visible route from the saved manuscript artwork,
remove its panel letter in the export copy, and fit the rounded frame to the route.

[`atlas-demo.webp`](atlas-demo.webp) is the Figure 2 dissertation clip with
the three slide subtitles. The 1480 × 826 WebP plays at up to 740 pixels wide
in the README. The loop keeps all 15 stops and uses transparent rounded corners.

Both READMEs embed the WebP from its own published tag, `atlas-demo-v1`.
For a new animation, export the reviewed clip with its saved subtitle layer.
Push a new `atlas-demo-vN` tag containing the WebP and verify that the raw
URL serves the expected bytes. Then update both embeds. Keep existing asset
tags so published package descriptions can still load their animations.
