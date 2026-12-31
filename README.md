# 19 inch rack models

3D-printable parts for the 3U 19" rack (Eurocard, 100 x 160 mm boards) that
houses the 68008 computer and its Elektor Junior bus cards. All models are
FreeCAD PartDesign bodies (made and tested in FreeCAD 1.1.x); the `.3mf` files
are print exports of those bodies, in millimetres. Each folder has one subject.

| Folder | What it is |
|---|---|
| [`rack-front/`](rack-front/) | Clip-on front panels for the plug-in cards |
| [`rack-handle/`](rack-handle/) | Hand grip for the front of the 19" chassis |
| [`rack-rail/`](rack-rail/) | Snap-in card guide (rail) |
| [`rack-floppy/`](rack-floppy/) | Front panel and tray for a 3.5" floppy drive |
| [`rack-blind-plate/`](rack-blind-plate/) | Blank plate to close an empty part of the rack |
| [`rack-pad/`](rack-pad/) | Small pad with a 6 mm hole |

Shared house style (taken from `rack-floppy/floppydrive-sidemount.FCStd`):
panels are 129 mm tall with a 2.7 mm front plate, flat sides, M3 rack holes
3 mm from the top and bottom edge, and a pull grip with R3 and R1 fillets.

## rack-front: card front panels
A 4 HP (20 mm) front panel that clamps onto the front edge of a card, so the
boards need no mounting holes. An edge-only wedge clamp (needs 2.5 mm of free
board edge) holds it: a printed wedge pushed in from the front presses a
flexible lip against the board. The board's solder side faces right as seen
from the front. The pull grip is a separate part that slots into a 3 x 1 mm
groove in the plate and is glued in, so the panel prints face down.

| File | |
|---|---|
| `card_front.FCStd` | Model with five bodies: `Panel`, `Grip`, `Wedge1`..`Wedge3`. `Panel` holds the openings and engraved labels for the core board (LEDs OP6, OP7, BERR, RESET, HALT, Power, reset hole, FTDI cable slot, title "68008 CPU") plus later hand-made pockets for the current card |
| `make_card_front_rev5.py` | Macro that builds the rev 5 model from scratch (values at the top; run with `freecadcmd` or Macro > Execute) |
| `card_front-Panel.3mf` | Core board (68008 CPU) panel |
| `card_front-Panel-VDU.3mf` | Panel for the VDU card |
| `card_front-Panel-FDC.3mf` | Panel for the floppy disk controller card |
| `card_front-Panel-blank.3mf` | Panel without openings |
| `card_front-Grip.3mf` | Pull grip (one per panel) |
| `card_front-Wedge1..3.3mf` | Clamp wedges for the core board's three clamp segments (8.6, 16.1 and 4.6 mm long) |
| `README.md` | Design notes and revision history (rev 1 to 6) |

## rack-handle: chassis hand grip
A rounded grip, 107 x 50 x 16.2 mm, bolted to the chassis from behind with two
M6 bolts 89 mm apart into threaded inserts (7.0 mm holes). Both faces are the
same, so one part fits on either side; print two. Four finger indents on the
inside. Prints flat without supports (teardrop insert holes).

| File | |
|---|---|
| `rack_handle.FCStd` | Model: one PartDesign Body `Handle` |
| `make_rack_handle.py` | Macro that builds it (values at the top) |
| `rack_handle-Handle.3mf` | Print export |
| `render.png` | Preview image |
| `README.md` | Dimensions, body tree and print notes |

## rack-rail: card guide
A 145 mm Eurocard card guide with a 2 x 2 mm PCB groove and four 2 mm
positioning pins (135 x 5.3 mm pitch) plus clip lips that snap into the rack's
cross rails. Every dimension is in the spreadsheet `Parameters` (labelled
"Maten (mm) – hier aanpassen"); the measured values are at the top and the
estimated ones below it. Labels and notes are in Dutch.

| File | |
|---|---|
| `eurocard-rail.FCStd` | Parametric model (body "Kaartgeleider 145 mm (parametrisch)") |
| `eurocard-geleider-Kaartgeleider 145 mm (parametrisch).3mf` | Print export |

## rack-floppy: floppy drive mount
A 7 HP (35 mm) wide, 129 mm tall front panel with an opening for a 3.5" drive
standing on its side, a pull grip and a 1.6 mm base plate that runs back to
178.7 mm. The panel has M3 rack holes 123 mm apart.

| File | |
|---|---|
| `floppydrive.FCStd` | First version: the drive is screwed through its bottom holes onto four 5 mm standoffs (M3, 70 x 94 mm pattern) on the base plate |
| `floppydrive-Body.3mf` | Print export of `floppydrive.FCStd` |
| `floppydrive-sidemount.FCStd` | Current version: the drive is held by its side holes in two 10 mm high side rails. The house style for the other panels comes from this file |
| `floppydrive-sidemount-Body.3mf` | Print export of `floppydrive-sidemount.FCStd` |

## rack-blind-plate: blank plate
A flat 1.6 mm plate, 152 x 129 mm (about 30 HP), with four 3.2 mm holes
(132 x 123 mm pitch) to cover an unused part of the rack front.

| File | |
|---|---|
| `frontpanel.FCStd` | Model |
| `frontpanel-Body.3mf` | Print export |

## rack-pad: pad
A 25 x 10 x 5 mm block with a 6 mm hole through it and 0.4 mm rounded edges.

| File | |
|---|---|
| `pad.FCStd` | Model |
| `pad-Body.3mf` | Print export |

## Printing
PETG is preferred (PLA works). The 3MF files are exported in model
orientation; turn them onto the face named in the folder's notes before
slicing (card panels face down, grip on its side, wedges standing, handle on
its 7.2 mm face).

## Editing
Open the `.FCStd` file and edit the sketches, or change the values at the top
of a `make_*.py` macro and run it again (that rebuilds the file from scratch,
so hand-made changes are lost). Export a body with File > Export as 3MF;
FreeCAD names the file `<document>-<body>.3mf`.
