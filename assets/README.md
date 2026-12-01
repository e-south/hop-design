# README artwork

[`hop-design-banner.svg`](hop-design-banner.svg) is the editable banner source.
[`hop-design-banner.png`](hop-design-banner.png) is its 2× raster export
(2560 × 360 pixels), used by the main README so its typography renders
consistently in image viewers. Keep both files together when changing the art.

The SVG embeds IBM Plex Sans under the accompanying
[Open Font License](fonts/OFL-IBM-Plex-Sans.txt); the heading uses Georgia.
Render with those fonts loaded, preserve the transparent rounded corners, and
inspect the result at README width. Use consistent molecule and oligo symbols.

The [construction model](../docs/start/mental-model.md) uses
[`preparation-figure.webp`](preparation-figure.webp) to show why the stem arms
must stay complementary, and [`preparation-route.webp`](preparation-route.webp)
to show the preparation from source oligo to released insert.

[`atlas-demo.webp`](atlas-demo.webp) shows how selecting a map point changes
the hairpin and its comparison trace. The 1480 × 826 animation has transparent
rounded corners and displays at 740 pixels wide.

The README loads the animation from `atlas-demo-v1`. Publish each replacement
under a new `atlas-demo-vN` tag and verify the raw URL before updating the
README. Published package descriptions keep using their original tags.
