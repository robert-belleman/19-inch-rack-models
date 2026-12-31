# make_card_front.py (rev 5) - builds card_front.FCStd: the clip-on 3U card
# front panel as ONE PartDesign Body made of ordinary sketches, pads and
# pockets, so you can add your own pockets by hand:
#   select the front face of the panel -> New sketch -> draw -> Pocket.
#
# Same design as ../card_front.scad rev 5: edge-only wedge clamp, grip and
# panel dimensions as in floppydrive-sidemount.FCStd, flat-sided plate.
# The grip is a separate body ("Grip") so the panel prints face down; a
# tongue on the grip fits a groove in the plate front (glue it in place).
#
# Run:  freecadcmd make_card_front.py
#   (env vars: CARD_FRONT_OUT=path.FCStd, CARD_FRONT_FONT=font.ttf)
#   or in FreeCAD: Macro > Macros... > Execute.
# To make a panel for another board, edit the values below and run it again,
# or open the FCStd and edit/delete/add features by hand.
#
# Coordinates as seen from the front of the rack: X = width (+X = right),
# Y = up (0 = panel bottom), Z = towards the viewer (front face at Z = 0,
# grip at +Z, card at -Z). The board's SOLDER side faces RIGHT.
# Sketches are not attached (MapMode Deactivated, explicit placement), so
# they never jump when an earlier feature changes.
import os
import FreeCAD as App
import Part
from FreeCAD import Vector as V, Placement, Rotation

_here = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.expanduser("~")
OUT = os.environ.get("CARD_FRONT_OUT", os.path.join(_here, "card_front.FCStd"))
FONT = os.environ.get("CARD_FRONT_FONT")
if not FONT:
    for f in ["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/Library/Fonts/Arial Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf"]:
        if os.path.exists(f): FONT = f; break

# ================================================================ values
hp          = 4          # panel width in HP (5.08 mm)
panel_gap   = 0.3        # width tolerance between panels
H           = 129.0      # panel height (as the floppy drive panel)
t           = 2.7        # front plate thickness
mount_y     = 3.0        # rack holes from top/bottom edge (centred in width)
mount_d     = 3.2        # rack hole (M3 clearance)
mount_bore  = 5.3        # screw head bore through the grip
pcb_t       = 1.6
pcb_h       = 100.0
pcb_x       = 5.0        # solder side of the board from the panel's RIGHT edge
pcb_bottom  = (H - 100.0) / 2
edge_gap    = 1.0        # board front edge to back of the plate, card seated
guide_clear = 3.0        # board edge kept free top and bottom for the card guides
slot_clr    = 0.15
spine_t     = 3.5        # fixed jaw (solder side)
rib_h, rib_w = 0.25, 0.6 # crush ribs
flange_t, flange_d = 1.6, 5.0
clip_grip   = 2.5        # how far the clamp reaches onto the board
lip_t       = 1.2        # flexible lip
wedge_top   = 2.0        # wedge slot width at the front face
wedge_bot   = 1.4        # wedge slot width at its rear end
wedge_press = 0.3        # wedge oversize
wedge_proud = 0.8        # wedge stands this far out of the front
wall_t      = 1.8        # backing wall behind the wedge
# clamp segments, mm below the board top edge: (top, bottom)
clips       = [(3, 52.5), (84, 97)]
# grip, as the floppy drive panel
grip_d, grip_h, lip_h, lip_d, grip_r, lip_r = 16.0, 10.0, 12.0, 4.0, 3.0, 1.0
# alignment groove in the plate front / tongue on the grip
key_y, key_h, key_d, key_end, key_clr = 9.0, 3.0, 1.0, 2.0, 0.1
# LED windows: (mm below the board top edge, label)
leds        = [(55.73, "OP6"), (60.73, "OP7"), (65.73, "BERR"),
               (70.73, "RST"), (75.73, "HALT"), (80.73, "PWR")]
led_h, led_x0, led_x1 = 3.0, 8.6, 12.6
led_lbl_x, led_lbl_size = 8.0, 1.8   # labels end at led_lbl_x (right-aligned)
notches     = [(24.0, 8.0)]          # cable notch: (centre below board top, height), open to the left
notch_x1    = 8.0
title, title_size, title_x, title_y = "68008 CPU", 5.0, 16.4, 66.0
engrave     = 0.6
# =======================================================================

W = hp * 5.08 - panel_gap
btop = pcb_bottom + pcb_h
def bY(yb): return btop - yb
cy0, cy1 = pcb_bottom + guide_clear, btop - guide_clear
zb = -t
zedge = -t - edge_gap
zend = zedge - clip_grip
sx_hi = W - pcb_x + slot_clr            # slot face, solder side
sx_lo = W - pcb_x - pcb_t - slot_clr    # slot face, component side
xi = sx_lo - lip_t                      # lip back face
xo = xi - wedge_top - wall_t            # wall back face
def wgap(z): return wedge_top + (wedge_bot - wedge_top) * (z / zend)
rib_zs = [zedge - clip_grip / 2] if clip_grip < 3.5 else [zedge - 1.2, zend + 1.2]
eps = 0.01

doc = App.newDocument("CardFront")
body = doc.addObject("PartDesign::Body", "Panel")

FRONT = Rotation()                      # sketch u,v = X,Y   normal +Z
SIDE  = Rotation(V(1, 1, 1), 120)       # sketch u,v = Y,Z   normal +X
TOP   = Rotation(V(1, 0, 0), 90)        # sketch u,v = X,Z   normal -Y

def sketch(name, rot, base, polys=(), circles=(), geo=(), bdy=None):
    sk = (bdy or body).newObject("Sketcher::SketchObject", name)
    try: sk.MapMode = "Deactivated"
    except Exception: pass
    sk.Placement = Placement(V(*base), rot)
    for poly in polys:
        n = len(poly)
        for i in range(n):
            a, b = poly[i], poly[(i + 1) % n]
            sk.addGeometry(Part.LineSegment(V(a[0], a[1], 0), V(b[0], b[1], 0)))
    for (cx, cy, d) in circles:
        sk.addGeometry(Part.Circle(V(cx, cy, 0), V(0, 0, 1), d / 2))
    for g in geo: sk.addGeometry(g)
    return sk

def pad(name, sk, length, reversed=False, bdy=None):
    p = (bdy or body).newObject("PartDesign::Pad", name)
    p.Profile = sk; p.Length = length; p.Reversed = reversed; p.Refine = True
    sk.Visibility = False
    return p

def pocket(name, sk, length=None, bdy=None):
    p = (bdy or body).newObject("PartDesign::Pocket", name)
    p.Profile = sk; p.Refine = True
    if length is None: p.Type = "ThroughAll"
    else: p.Type = "Length"; p.Length = length
    sk.Visibility = False
    return p

def rear_block(name, x0, x1, y0, y1, zf, zr, top=False):
    """Block behind the plate, 45 deg chamfer at the bottom end (and the top)."""
    d = zf - zr
    yt = max(y1 - d, y0 + d + 0.5) if top else y1
    sk = sketch(name + "Sketch", SIDE, (x0, 0, 0), [[(y0, zf), (y1, zf), (yt, zr), (y0 + d, zr)]])
    return pad(name, sk, x1 - x0)

# ------------------------------------------------------------- front plate
pad("Plate", sketch("PlateSketch", FRONT, (0, 0, 0), [[(0, 0), (W, 0), (W, H), (0, H)]]), t, reversed=True)

# ------------------------------------------------------- rear flanges
fl_y0, fl_y1 = pcb_bottom + 1, btop - 1
rear_block("FlangeLeft", 0, flange_t, fl_y0, fl_y1, zb + eps, zb - flange_d, top=True)
rear_block("FlangeRight", W - flange_t, W, fl_y0, fl_y1, zb + eps, zb - flange_d, top=True)

# ------------------------------------- fixed jaw on the solder side (right)
rear_block("Spine", sx_hi, sx_hi + spine_t, cy0, cy1, zb + eps, zend)
if sx_hi + spine_t < W - flange_t:
    rear_block("SpineWeb", sx_hi + spine_t - eps, W - flange_t + eps, cy0, cy1, zb + eps, zb - flange_d + 1)
for i, z in enumerate(rib_zs):
    rear_block("SpineRib%d" % i, sx_hi - rib_h, sx_hi + eps, cy0 + 2, cy1, z + rib_w / 2, z - rib_w / 2)

# ------------------- wedge clamp segments on the component side (left)
for n, (ct, cb) in enumerate(clips, 1):
    ytop, ybot = bY(ct), max(bY(cb), cy0)
    lip = [(xi, zb + eps), (sx_lo, zb + eps), (sx_lo, zend), (xi, zend)]
    wall = [(xo, zb + eps), (xi - wgap(zb), zb + eps), (xi - wedge_bot, zend), (xo, zend)]
    pad("Clip%d" % n, sketch("Clip%dSketch" % n, TOP, (0, ytop, 0), [lip, wall]), ytop - ybot)
    if xo > flange_t:
        rear_block("Clip%dWeb" % n, flange_t - eps, xo + eps, ybot, ytop, zb + eps, zb - min(zb - zend, flange_d - 1))
    for i, z in enumerate(rib_zs):
        rear_block("Clip%dRib%d" % (n, i), sx_lo - eps, sx_lo + rib_h, ybot + 2, ytop, z + rib_w / 2, z - rib_w / 2)
    # 45 deg chamfer under the segment, so it prints standing up
    d = zb - zend; xr = sx_lo + rib_h + 0.05
    sk = sketch("Clip%dChamferSketch" % n, SIDE, (xr, 0, 0),
                [[(ybot - 0.01, zb), (ybot - 0.01, zend - 1), (ybot + d + 1, zend - 1)]])
    pocket("Clip%dChamfer" % n, sk, xr - flange_t - 0.01)
    # tapered wedge slot through the front plate
    sk = sketch("Clip%dSlotSketch" % n, TOP, (0, ybot, 0),
                [[(xi - wedge_top - 0.01, 0.5), (xi, 0.5), (xi, zb - 0.01), (xi - wgap(zb - 0.01), zb - 0.01)]])
    pocket("Clip%dSlot" % n, sk, ytop - ybot)

# lead-in chamfers at the slot mouth (both jaws)
sk = sketch("LeadInSketch", TOP, (0, cy0 - 1, 0),
            [[(sx_hi - 0.3, zend - 0.01), (sx_hi + 0.8, zend - 0.01), (sx_hi - 0.3, zend + 1.1)],
             [(sx_lo + 0.3, zend - 0.01), (sx_lo + 0.3, zend + 1.1), (sx_lo - 0.8, zend - 0.01)]])
pocket("LeadIn", sk, cy1 - cy0 + 2)

# --------------------------------------------------------- front openings
if leds:
    rects = [[(led_x0, bY(y) - led_h / 2), (led_x1, bY(y) - led_h / 2),
              (led_x1, bY(y) + led_h / 2), (led_x0, bY(y) + led_h / 2)] for y, _ in leds]
    pocket("LedWindows", sketch("LedWindowsSketch", FRONT, (0, 0, 0), rects), t + 0.5)
for n, (c, h) in enumerate(notches, 1):
    yc = bY(c)
    poly = [(notch_x1, yc - h / 2 + 1.5), (notch_x1 - 1.5, yc - h / 2), (-1, yc - h / 2),
            (-1, yc + h / 2 + notch_x1 + 1), (notch_x1, yc + h / 2)]
    pocket("CableNotch%d" % n, sketch("CableNotch%dSketch" % n, FRONT, (0, 0, 0), [poly]))
pocket("MountHoles", sketch("MountHolesSketch", FRONT, (0, 0, 0),
       circles=[(W / 2, mount_y, mount_d), (W / 2, H - mount_y, mount_d)]), t + 1)
pocket("GripGroove", sketch("GripGrooveSketch", FRONT, (0, 0, 0),
       [[(key_end, key_y - key_h / 2), (W - key_end, key_y - key_h / 2),
         (W - key_end, key_y + key_h / 2), (key_end, key_y + key_h / 2)]]), key_d)

def engrave_text(name, s, size, x, y, rot=0, just="Middle-Left"):
    import Draft
    ss = Draft.make_shapestring(String=s, FontFile=FONT, Size=size)
    ss.Label = name + "Text"
    try:
        ss.Justification = just
        ss.JustificationReference = "Cap Height"
    except Exception:
        if just.endswith("Right"): x -= 0.72 * len(s) * size
        y -= size / 2
    ss.Placement = Placement(V(x, y, 0), Rotation(V(0, 0, 1), rot))
    body.addObject(ss)
    p = body.newObject("PartDesign::Pocket", name)
    p.Profile = ss; p.Type = "Length"; p.Length = engrave; p.Refine = True
    ss.Visibility = False
    return p
if FONT:
    for y, lbl in leds:
        engrave_text("Label" + lbl, lbl, led_lbl_size, led_lbl_x, bY(y), just="Middle-Right")
    if title:
        engrave_text("Title", title, title_size, title_x, title_y, rot=90)
else:
    print("WARNING: no font found, engraved text skipped")

# ------------------------------------------------------------- pull grip
import math
def arc(c, r, a0, a1):
    return Part.ArcOfCircle(Part.Circle(V(c[0], c[1], 0), V(0, 0, 1), r), math.radians(a0), math.radians(a1))
lz = grip_d - lip_d
g = [Part.LineSegment(V(0, 0, 0), V(0, grip_d, 0)),
     Part.LineSegment(V(0, grip_d, 0), V(lip_h - lip_r, grip_d, 0)),
     arc((lip_h - lip_r, grip_d - lip_r), lip_r, 0, 90),
     Part.LineSegment(V(lip_h, grip_d - lip_r, 0), V(lip_h, lz + lip_r, 0)),
     arc((lip_h - lip_r, lz + lip_r), lip_r, -90, 0),
     arc((grip_h + lip_r, lz - lip_r), lip_r, 90, 180),
     Part.LineSegment(V(grip_h, lz - lip_r, 0), V(grip_h, grip_r, 0)),
     arc((grip_h + grip_r, grip_r), grip_r, 180, 270),
     Part.LineSegment(V(grip_h + grip_r, 0, 0), V(0, 0, 0))]
grip = doc.addObject("PartDesign::Body", "Grip")
pad("GripBlock", sketch("GripSketch", SIDE, (0, 0, 0), geo=g, bdy=grip), W, bdy=grip)
k = key_end + key_clr
pad("GripTongue", sketch("GripTongueSketch", FRONT, (0, 0, 0),
    [[(k, key_y - key_h / 2 + key_clr), (W - k, key_y - key_h / 2 + key_clr),
      (W - k, key_y + key_h / 2 - key_clr), (k, key_y + key_h / 2 - key_clr)]], bdy=grip),
    key_d - key_clr, reversed=True, bdy=grip)
pocket("GripBore", sketch("GripBoreSketch", FRONT, (0, 0, grip_d),
       circles=[(W / 2, mount_y, mount_bore)], bdy=grip), grip_d + key_d, bdy=grip)
try: grip.ViewObject.ShapeColor = (0.55, 0.6, 0.66)
except Exception: pass


# ------------------------------------------- the wedges (separate bodies)
for n, (ct, cb) in enumerate(clips, 1):
    ytop, ybot = bY(ct), max(bY(cb), cy0)
    wb = doc.addObject("PartDesign::Body", "Wedge%d" % n)
    prof = [(xi - wedge_top, wedge_proud), (xi + wedge_press, wedge_proud),
            (xi + wedge_press, zend + 0.3), (xi - wgap(zend + 0.3), zend + 0.3)]
    pad("Wedge%dPad" % n, sketch("Wedge%dSketch" % n, TOP, (0, ytop - 0.2, 0), [prof], bdy=wb),
        ytop - ybot - 0.4, bdy=wb)
    try: wb.ViewObject.ShapeColor = (0.95, 0.6, 0.1)
    except Exception: pass

doc.recompute()
bad = [o.Name for o in doc.Objects if "Invalid" in o.State or "Error" in o.State]
s = body.Shape
print("Panel valid=%s solids=%d volume=%.0f mm3 bbox=%s" % (s.isValid(), len(s.Solids), s.Volume, s.BoundBox))
for o in doc.Objects:
    if o.TypeId == "PartDesign::Body" and o is not body:
        print(o.Name, "valid=%s volume=%.1f" % (o.Shape.isValid(), o.Shape.Volume))
if bad: print("OBJECTS WITH ERRORS:", bad)
doc.saveAs(OUT)
print("saved", OUT)
