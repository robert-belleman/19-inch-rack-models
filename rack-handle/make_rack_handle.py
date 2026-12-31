# make_rack_handle.py - builds rack_handle.FCStd: a sturdy 19" chassis hand
# grip for two M6 holes 89 mm apart (3U), bolted from the back of the panel
# into M6 inserts in the handle feet.
#
# ONE PartDesign Body: a side-profile sketch padded to the handle width,
# two hole pockets, then fillet/chamfer dress-ups. Edit by hand in FreeCAD
# (double-click ProfileSketch, InsertHoles, EdgeChamfer ...), or change the
# values below and run the script again:
#   freecadcmd make_rack_handle.py          (env RACK_HANDLE_OUT=path.FCStd)
#   or in FreeCAD: Macro > Macros... > Execute.
#
# Coordinates: Z = out of the panel (panel front face at Z = 0),
# Y = along the panel, through both mounting holes (holes at Y = +-44.5),
# X = handle width. PRINT ORIENTATION: the X = 0 face goes on the bed, as
# modelled, no rotation needed. Everything is a straight extrusion of the
# side profile, plus 45 deg chamfers (blended) round both faces, and
# teardrop-topped holes, so it prints without support.
import os
import math
import FreeCAD as App
import Part
from FreeCAD import Vector as V, Placement, Rotation

_here = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.path.expanduser("~")
OUT = os.environ.get("RACK_HANDLE_OUT", os.path.join(_here, "rack_handle.FCStd"))

# ================================================================ values
pitch      = 89.0    # M6 hole spacing on the chassis
w          = 16.2    # handle width (print height): 7.2 + 9.0 either side of the hole
hole_x     = 7.2     # hole centre from the X = 0 face (the 7.2 mm clearance side)
depth      = 50.0    # total standoff from the panel
bar_t      = 18.0    # grip bar thickness (Z), at the ridges
foot_l     = 18.0    # foot length along Y, centred on the hole
outer_r    = 14.0    # big outer corner radius
leg_in_z   = 18.0    # inner leg face is straight up to here (insert zone) ...
leg_flare  = 11.0    # ... then flares outward by this much towards the bar
in_r1      = 10.0    # fillet where the leg starts to flare
in_r2      = 6.0     # fillet between leg and grip bar (keep > edge_c)
fingers    = 4       # finger indents on the inside of the bar
grip_half  = None    # indents span Y = -grip_half..+grip_half (None = up to in_r2)
indent     = 2.5     # indent depth
ridge_r    = 5.0     # rounding of the ridges between the indents (keep > edge_c)
edge_c     = 3.5     # 45 deg chamfer round both flat faces (same both sides,
edge_r     = 2.0     # so one part fits left or right) + blend fillet
insert_d   = 7.0     # hole for the M6 insert
insert_l   = 13.0    # insert hole depth from the panel face
bolt_d     = 6.5     # M6 clearance beyond the insert, for a longer bolt
bolt_l     = 18.0    # depth of that clearance from the panel face
tear_flat  = 0.4     # teardrop top is cut flat this far above the circle
# =======================================================================

hy = pitch / 2
fo = hy + foot_l / 2          # outer edge of the foot
fi = hy - foot_l / 2          # inner edge of the foot
z_in = depth - bar_t          # inside face of the bar (ridge tops)

doc = App.newDocument("RackHandle")
body = doc.addObject("PartDesign::Body", "Handle")

SIDE  = Rotation(V(1, 1, 1), 120)   # sketch u,v = Y,Z   normal +X
FRONT = Rotation()                  # sketch u,v = X,Y   normal +Z

def v2(p): return V(p[0], p[1], 0)
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def mul(a, k): return (a[0] * k, a[1] * k)
def norm(a):
    l = math.hypot(*a); return (a[0] / l, a[1] / l)

def corner_fillet(A, P, B, r):
    """Fillet corner P (between A-P and P-B) with radius r.
    Returns (T1, mid, T2): tangent point on PA, arc midpoint, tangent on PB."""
    u, v = norm(sub(A, P)), norm(sub(B, P))
    ang = math.acos(max(-1, min(1, u[0] * v[0] + u[1] * v[1])))
    d = r / math.tan(ang / 2)
    T1, T2 = add(P, mul(u, d)), add(P, mul(v, d))
    bis = norm(add(u, v))
    C = add(P, mul(bis, r / math.sin(ang / 2)))
    mid = add(C, mul(norm(sub(P, C)), r))
    return T1, mid, T2

def lines(pts):
    return [Part.LineSegment(v2(pts[i]), v2(pts[i + 1])) for i in range(len(pts) - 1)
            if math.hypot(*sub(pts[i + 1], pts[i])) > 1e-6]

def arc(a, m, b):
    return Part.ArcOfCircle(v2(a), v2(m), v2(b))

# ------------------------------------------------ side profile (Y, Z)
# right half corners: outer foot, outer top, inner foot, flare start, bar
P_of = (fo, 0.0); P_ot = (fo, depth)
P_if = (fi, 0.0); P_fl = (fi, leg_in_z); P_br = (fi + leg_flare, z_in)
def mir(p): return (-p[0], p[1])

geo = []
# outer top corners (left and right)
oL = corner_fillet(mir(P_of), mir(P_ot), P_ot, outer_r)
oR = corner_fillet(mir(P_ot), P_ot, P_of, outer_r)
# inner corners on the right, going from the foot to the bar
f1R = corner_fillet(P_if, P_fl, P_br, in_r1)
f2R = corner_fillet(P_fl, P_br, mir(P_br), in_r2)
f1L = corner_fillet(mir(P_if), mir(P_fl), mir(P_br), in_r1)
f2L = corner_fillet(mir(P_fl), mir(P_br), P_br, in_r2)
if grip_half is None: grip_half = f2R[2][0]

# outer boundary: left foot -> left top arc -> top -> right arc -> right foot
geo += lines([mir(P_of), oL[0]]); geo.append(arc(*oL))
geo += lines([oL[2], oR[0]]); geo.append(arc(*oR))
geo += lines([oR[2], P_of, P_if, f1R[0]])
geo.append(arc(*f1R)); geo += lines([f1R[2], f2R[0]])
# finger indents along the bar's inside face, right to left. Every concave
# bit of the inside (leg fillet, indents) is a circle; neighbouring circles
# are joined by convex roundings of radius ridge_r, so the top fillet and
# bottom chamfer can run all the way round.
pitch_f = 2 * grip_half / fingers
R = (pitch_f ** 2 / 4 + indent ** 2) / (2 * indent)
ys = [grip_half - i * pitch_f for i in range(fingers + 1)]
circles = [((f2R[2][0], z_in - in_r2), in_r2)]
circles += [(((ys[i] + ys[i + 1]) / 2, z_in + indent - R), R) for i in range(fingers)]
circles += [((f2L[2][0], z_in - in_r2), in_r2)]

def circle_cut(c1, r1, c2, r2):
    """Intersection of two circles, the one with the larger Z."""
    d = math.hypot(*sub(c2, c1)); a = (r1 ** 2 - r2 ** 2 + d ** 2) / (2 * d)
    h = math.sqrt(r1 ** 2 - a ** 2); u = norm(sub(c2, c1))
    m = add(c1, mul(u, a)); n = (-u[1], u[0])
    p1, p2 = add(m, mul(n, h)), add(m, mul(n, -h))
    return p1 if p1[1] > p2[1] else p2

def arc_on(c, r, pa, pb, via):
    """3-point arc on circle (c, r) from pa to pb, on the side of via."""
    ang = lambda p: math.atan2(p[1] - c[1], p[0] - c[0])
    a1, a2, av = ang(pa), ang(pb), ang(via)
    d = (a2 - a1) % (2 * math.pi); dv = (av - a1) % (2 * math.pi)
    if dv > d: d -= 2 * math.pi
    am = a1 + d / 2
    return arc(pa, (c[0] + r * math.cos(am), c[1] + r * math.sin(am)), pb)

rounds = []
for (c1, r1), (c2, r2) in zip(circles, circles[1:]):
    rc = circle_cut(c1, r1 + ridge_r, c2, r2 + ridge_r)
    t1 = add(c1, mul(norm(sub(rc, c1)), r1))
    t2 = add(c2, mul(norm(sub(rc, c2)), r2))
    rounds.append((t1, t2, rc))
# right leg fillet, indents, left leg fillet, with roundings in between
geo.append(arc_on(circles[0][0], in_r2, f2R[0], rounds[0][0], f2R[1]))
for i, (t1, t2, rc) in enumerate(rounds):
    geo.append(arc_on(rc, ridge_r, t1, t2, add(rc, mul(norm(sub(mul(add(t1, t2), 0.5), rc)), ridge_r))))
    if i < fingers:
        c, r = circles[i + 1]
        geo.append(arc_on(c, r, t2, rounds[i + 1][0], (c[0], c[1] + r)))
geo.append(arc_on(circles[-1][0], in_r2, rounds[-1][1], f2L[0], f2L[1]))
geo += lines([f2L[0], f1L[2]])
geo.append(arc(f1L[2], f1L[1], f1L[0]))
geo += lines([f1L[0], mir(P_if), mir(P_of)])

sk = body.newObject("Sketcher::SketchObject", "ProfileSketch")
try: sk.MapMode = "Deactivated"
except Exception: pass
sk.Placement = Placement(V(0, 0, 0), SIDE)
for g in geo: sk.addGeometry(g)
pad = body.newObject("PartDesign::Pad", "Profile")
pad.Profile = sk; pad.Length = w; pad.Refine = True
sk.Visibility = False

# ------------------------------------------- insert + bolt holes (teardrop)
def teardrop(cx, cy, d):
    """Circle with a 45 deg roof pointing +X (up on the print bed), flat top."""
    r = d / 2; s = r / math.sqrt(2)
    xt = r + tear_flat; yt = r * math.sqrt(2) - xt
    a, b = (cx + s, cy + s), (cx + s, cy - s)
    g = [Part.ArcOfCircle(Part.Circle(V(cx, cy, 0), V(0, 0, 1), r), math.radians(45), math.radians(315))]
    g += lines([b, (cx + xt, cy - yt), (cx + xt, cy + yt), a])
    return g

def hole_pocket(name, d, l):
    s = body.newObject("Sketcher::SketchObject", name + "Sketch")
    try: s.MapMode = "Deactivated"
    except Exception: pass
    s.Placement = Placement(V(0, 0, 0), FRONT)
    for y in (-hy, hy):
        for g in teardrop(hole_x, y, d): s.addGeometry(g)
    p = body.newObject("PartDesign::Pocket", name)
    p.Profile = s; p.Type = "Length"; p.Length = l; p.Reversed = True; p.Refine = True
    s.Visibility = False
    return p

hole_pocket("BoltClearance", bolt_d, bolt_l)
last = hole_pocket("InsertHoles", insert_d, insert_l)
doc.recompute()

# ------------------------------------------------------------ dress-ups
def edges_where(feat, test):
    out = []
    for i, e in enumerate(feat.Shape.Edges, 1):
        if test(e.BoundBox): out.append("Edge%d" % i)
    return out
eps = 1e-4
def on_plane_x(x):
    return lambda bb: abs(bb.XMin - x) < eps and abs(bb.XMax - x) < eps and bb.ZMax > eps

c = body.newObject("PartDesign::Chamfer", "EdgeChamfer")
c.Base = (last, edges_where(last, on_plane_x(0)) + edges_where(last, on_plane_x(w))); c.Size = edge_c
doc.recompute()
f2 = body.newObject("PartDesign::Fillet", "EdgeBlend")
f2.Base = (c, edges_where(c, on_plane_x(edge_c)) + edges_where(c, on_plane_x(w - edge_c))); f2.Radius = edge_r
doc.recompute()

for o in body.Group:
    if hasattr(o, "isValid") and not o.isValid():
        print("INVALID:", o.Name)
shp = body.Shape
print("valid", shp.isValid(), "volume %.0f mm3" % shp.Volume, "bbox", shp.BoundBox)
doc.saveAs(OUT)
base = os.path.splitext(OUT)[0]
shp.exportStep(base + ".step")
import Mesh, MeshPart
m = MeshPart.meshFromShape(Shape=shp, LinearDeflection=0.05, AngularDeflection=0.2)
m.write(base + ".stl")
print("wrote", OUT)
