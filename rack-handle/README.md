# 19" chassis hand grip (3U, M6 at 89 mm)

| File | |
|---|---|
| `rack_handle.FCStd` | FreeCAD model: one PartDesign Body `Handle` |
| `make_rack_handle.py` | script that builds it (values at the top) |
| `rack_handle.step`, `rack_handle.stl` | exports |
| `render.png` | preview |

* 107 x 50 x 16.2 mm, about 39 cm3. Holes 89 mm apart, 7.2 mm from one face and 9.0 mm from the other (chassis-side clearance / covers the unused hole). Both faces have the same edges, so one part fits left or right (turn it over). M6 inserts from the panel side: Ø7.0 x 13 deep, then Ø6.5 clearance to 18 mm so a longer bolt fits.
* Grip opening ~34 mm deep (at the finger indents), ~80 mm wide; four finger indents (2.5 mm deep, 17 mm pitch) on the inside of the bar.
* Body tree: ProfileSketch -> Profile (pad 16.2) -> BoltClearance, InsertHoles (teardrop pockets) -> EdgeChamfer (3.5 mm, 45 deg, both faces) -> EdgeBlend (R2).
* Print: the X=0 face (the 7.2 mm side) on the bed as modelled. Only overhangs are the 2 mm flat tops of the teardrop holes (bridges). Suggested: PETG/PLA, 4-5 perimeters, 30-40 % infill for strength.
* Rules if you change values: edge_c must stay below in_r2 and ridge_r, and the leg (~11.7 mm) must stay wider than 2 x edge_c. Insert wall on the 7.2 side is 3.7 mm.
