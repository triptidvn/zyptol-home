# Image source scripts

These scripts generated every product and room image with Blender 5.3.1's Cycles renderer. They are only needed to make new illustrations, not to run the website.

They expect one working folder laid out like this: `r3d/` (zy, labels, packs, scenes), `assets/` (created by `download_assets.py`), `logo_t.png` (a copy of `static/images/logo/zyptol-homes.png`), and empty `r3d/labels/`, `out/` and `final/` folders.

1. With Python 3.13: `pip install bpy==5.3.1 pillow --extra-index-url https://download.blender.org/pypi/`
2. From the working folder: `python download_assets.py` (CC0 models and textures from Poly Haven)
3. `python r3d/labels.py` then `python r3d/packs.py`
4. `python r3d/scenes.py p_floor 0.9 64` (scene name, size, quality). Move the result from `out/` to `final/`.
5. `python grade_masters.py PATH-TO/design/masters`, then run `scripts/optimise_images.py` in the project.
