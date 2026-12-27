# Painted and 3D pictures for the tracts

These scripts made the pictures in `docs/tract/<name>/art-*.webp`, `title-*.webp` and `tools/tract_art/`. They are run by hand, only when a picture changes; the site build doesn't need them.

- `lib.py` (Blender helpers; `pip install bpy`), `post.py` (painting helpers in numpy: blur, bloom, noise, ramps).
- `/tract/ducts/`: `files*.py`, `title*.py`, `page_post.py`; `all.sh` runs them.
- `/tract/clock/`: `flame.py` works out the fire, then `road.py`, `road_page.py`.
- `/tract/bats/`: `bat_shapes.js`, `hoard.py` (gold vessels), then `ring.py`, `ring_page.py`.

Paths inside point to `/tmp/b3d/`, where they were run, with the fonts (Google Fonts, `.ttf`) in `/tmp/b3d/fonts/`.
