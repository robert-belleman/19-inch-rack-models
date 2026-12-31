# Clip-on 3U front panel for the 68008 cards

`card_front.scad` (rev 2) is a parametric OpenSCAD model of a 3U (128.4 mm)
Eurocard front panel with a pull grip. The board's solder side faces RIGHT
when you look at the front. The rev 1 files are kept as `*_rev1.*`. It **clamps onto the front edge of the PCB**,
so the boards need no mounting holes.

## How it grips the board
* A continuous **spine** behind the panel lies against the *solder side*
  (right) of the board edge: the fixed jaw.
* Short **jaw segments** on the *component side* form a 1.9 mm slot with it.
* Thin vertical **crush ribs** on both jaws give a press fit as you push the
  board edge into the slot.
* One **M3 screw per segment** (M3x8 cap or set screw, the nut drops into a
  pocket from the top of the jaw) pinches the board against the spine. The
  screws go in from the left; the left flange has a cut-out at each screw
  so a hex key reaches it (tighten on the bench before inserting the card).
* Nothing touches the board more than 4.5 mm (`grip`) from its front edge,
  and the top/bottom 3 mm (`guide_clear`) of the board stay free for the card guides.

On the core board the segments sit at 34-51 mm and 83.5-97 mm below the
board's top edge, clear of the reset button, the LEDs and J3.

## Front of the core-board panel
* Windows for the six LEDs with engraved labels (OP6, OP7, BERR, RST, HALT, PWR).
* Cable notch for the FTDI lead on J2, open to the left edge.
* Engraved vertical title "68008 CPU" (or `label_recess = true` for a label).
* Open pull grip at the bottom: hook a fingertip into the pocket from above,
  or pinch the lip, and pull. Nothing sticks out sideways, so it works with
  panels side by side.
* M2.5 rack screw holes top and bottom (122.5 mm apart, 7.5 mm from the left
  edge); the bottom one is reached through a bore in the grip.

## Files
| file | what |
|---|---|
| `card_front.scad` | parametric source (Customizer-friendly) |
| `stl/front_core68008_4hp.stl` | core board panel, 4 HP, print orientation |
| `stl/front_blank_4hp.stl` | plain 4 HP panel with two clamp segments (Junior cards) |
| `stl/front_blank_8hp.stl` | plain 8 HP panel for cards with tall parts |
| `img2/*.png` | renders (rev 2) |
| `freecad/` | parametric FreeCAD model (`card_front.FCStd`), its build script and a STEP |

## Printing
Stand it on its bottom end (the grip sits on the bed). The STLs are
already in that orientation. No supports are needed: every overhang is 45 degrees
and the grip has none at all.
PETG preferred (PLA works), 0.2 mm layers, 4 perimeters, 30 % infill and a
5 mm brim, because the part is 128 mm tall on a 20 x 20 mm footprint.

## Check these on your rack before printing (OpenSCAD Customizer)
| parameter | default | meaning |
|---|---|---|
| `hp` | 4 | slot pitch of the backplane, in HP (5.08 mm) |
| `pcb_x` | 5.0 | solder side of the board, measured from the panel's RIGHT edge |
| `pcb_bottom` | 14.2 | board bottom edge above the panel bottom (centred) |
| `edge_gap` | 1.0 | distance from the board's front edge to the back of the panel when the card is seated |
| `segments` | core board | jaw positions, measured down from the board top edge |
| `mount_holes`, `mount_hole_x` | true, 7.5 | M2.5 rack screw holes; match them to the tapped strips |

For other cards: set `leds = []`, `notches = []`, `title`, and move the
`segments` so they are clear of parts within 5 mm of the front edge.

## Rev 3 (2026-12-25): edge-only wedge clamp (`clamp = "wedge"`, now the default)
For boards with parts at the head, where the screw jaws don't fit. It needs
only **2.5 mm of free board edge** (`clip_grip`) and no screws:
* a thin flexible lip on the component side and the fixed jaw on the solder
  side form the slot;
* behind the lip is a tapered slot that runs **through the front plate**;
* a small printed wedge is pushed in from the front and presses the lip
  against the board. It stands 0.8 mm proud, so it can be pulled out with
  pliers.

`clips = [[top, bottom], ...]` (mm below the board top edge) places the clamp
segments: leave gaps where parts reach the edge or behind LED windows. Each
segment gets its own wedge (`part = "wedge"` exports them, print standing).
The screw jaws are still there as `clamp = "screw"` (core board: `stl3/front_core68008_4hp_screw.stl`).
Files: `stl3/`, `step3/`, `img3/section.png`. Rev 2 source is kept as `card_front_rev2.scad`.
The FreeCAD model in `freecad/` is still rev 2.

## Rev 4 (2026-12-25)
* Grip and panel dimensions from `freecad/floppydrive-sidemount.FCStd` (129 mm tall, 2.7 mm plate, M3 rack holes centred, 3 mm from the edges, 5.3 mm bore through the grip).
* Front plate sides are no longer bevelled.
* `freecad/card_front.FCStd` is now one PartDesign Body (sketches, pads, pockets): select the front face, New Sketch, draw, Pocket. Wedges are separate bodies.
* STLs in `stl4/`. Rev 3 source kept as `card_front_rev3.scad`.

## Rev 5 (2026-12-25): separate grip
* The grip is its own part (`part = "grip"`, FreeCAD body `Grip`, `freecad/grip.step`), so the panel prints **face down** (`part = "print"`).
* A 3 x 1 mm groove in the plate front (y 7.5..10.5, stopping 2 mm from the sides) takes a tongue on the back of the grip (0.1 mm clearance): it only fits in the right place. Glue it in.
* Print the grip on its side. STLs in `stl5/`. Rev 4 kept as `card_front_rev4.scad`, `freecad/*_rev4.*`.

## Rev 6 (2026-12-25): core board front openings
* LED windows centred 10 mm above the board's component side, labels to their right, left-aligned.
* 4 mm reset hole centred in the width below the LEDs, "RESET" label below it.
* Cable slot 22 x 6 mm (vertical), its right side 1 mm above the component side.
* Clamp now in three segments (3-12, 36-52.5, 93-97 mm below the board top) so nothing sits behind the slot or the reset hole: three wedges.
* STLs in `stl6/` (grip unchanged). Rev 5 kept as `card_front_rev5.scad`, `freecad/*_rev5.*`.
