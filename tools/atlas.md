# Atlas production

The eight monochrome SVGs in `assets/` are the print masters. Keep using
`assets/local_group_map.svg` and `assets/map_*.svg` for the books.
The overview and LMC print plates retain the historical WAN symbols.
The LMC–SMC corridor has been offline since SY 5.151.264.

Run `python3 tools/build_atlas.py` from the repository root and commit both
sets of generated SVGs under `assets/atlas/`. The website serves these
static files directly. The Quarto build needs no Python step.

The Local Group and Andromeda layouts are hand-authored in the generator.
For the other four galaxies, keep the ordered location lists in sync with
the order of the markers in the print masters. Boundary segments and node
coordinates are read from those plates. Orion and the species matrix use
the original geometry. Star positions are illustrative.

After a change, render the site and check the home selector and Maps page
in both themes. Verify zoom, the monochrome download, and print preview.
