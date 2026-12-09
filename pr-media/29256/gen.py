import json, math
NAME = "seam-sliver-frame-turn"
cmds = [{"command": "file.new", "params": {"name": NAME, "width": 1000, "height": 600, "units": "Points", "backgroundContents": "white"}}]
def add(c, p):
    cmds.append({"command": c, "params": p}); return len(cmds) - 1
def path(d, fill=None, stroke=None, w=1.5, dash=None):
    i = add("path.create", {"d": d}); ref = "$%d.id" % i
    add("paint.setFill", {"id": ref, "color": fill} if fill else {"id": ref, "none": True})
    add("paint.setStroke", {"id": ref, "color": stroke} if stroke else {"id": ref, "none": True})
    if stroke:
        p = {"id": ref, "weight": w, "cap": "round", "join": "round"}
        if dash: p["dash"] = dash
        add("stroke.set", p)
def text(x, y, t, size=14, style=None):
    p = {"x": x, "y": y, "text": t, "size": size, "font": "Helvetica", "color": "#000000"}
    if style: p["style"] = style
    add("text.create", p)
BLUE, GREY, DARK, BAND, FACE = "#1f6fb2", "#999999", "#555555", "#dce9f5", "#f0f0f0"
path("M0 0 L1000 0 L1000 600 L0 600 Z", fill="#ffffff")
R = 150
def pt(c, a, r=R):
    return (c[0] + r * math.cos(math.radians(a)), c[1] - r * math.sin(math.radians(a)))
def arc(c, a0, a1, r=R, n=120):
    ps = [pt(c, a0 + (a1 - a0) * k / n, r) for k in range(n + 1)]
    return "M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in ps)
def dot(p, col="#000000"):
    x, y = p
    path(f"M{x-4} {y} A4 4 0 1 0 {x+4} {y} A4 4 0 1 0 {x-4} {y} Z", fill=col)
def ray(c, a, r=R + 40, dash=[6, 4], col=GREY):
    x, y = pt(c, a, r)
    path(f"M{c[0]} {c[1]} L{x:.2f} {y:.2f}", stroke=col, dash=dash)
d = 7.0  # the sliver, drawn far wider than it is
# left: as the file frames it
L = (250, 330)
text(30, 40, "As the file frames the cylinder", 20, "Bold")
path(arc(L, 0, 360) + " Z", fill=FACE)
for a in (90, 180, 270):
    ray(L, a, R + 15)
ray(L, 0, R + 70, col=DARK)
path(arc(L, -d, 0, R + 10) + " L" + " L".join(f"{x:.2f} {y:.2f}" for x, y in [pt(L, 0, R - 10), pt(L, -d, R - 10)]) + " Z", fill=BAND)
path(arc(L, -d, 300 - d), stroke=BLUE, w=3)
dot(pt(L, -d)); dot(pt(L, 300 - d))
text(L[0] + R + 26, L[1] - 30, "quarter line 0:", 12)
text(L[0] + R + 26, L[1] - 15, "the form's seam", 12)
x, y = pt(L, -d)
text(x + 14, y + 22, "start vertex,", 12)
text(x + 14, y + 37, "d before the line", 12)
text(x + 14, y + 52, "(d at most tol / R)", 12)
text(L[0] - 140, L[1] + 50, "face: 300 degrees", 12)
text(30, 540, "The face's four quarters from the line close on themselves.", 12)
text(30, 556, "The sliver d lies past the seam: its arcs need a sliver of a fifth", 12)
text(30, 572, "quarter, its trims cross the seam, and the face has no seam edge.", 12)
# right: the frame turned
C = (740, 330)
text(530, 40, "The frame turned about the axis", 20, "Bold")
path(arc(C, 0, 360) + " Z", fill=FACE)
s = 330 - d
for a in (s + 90, s + 180, s + 270):
    ray(C, a, R + 15)
ray(C, s, R + 70, col=DARK)
path(arc(C, -d, 300 - d), stroke=BLUE, w=3)
dot(pt(C, -d)); dot(pt(C, 300 - d))
x, y = pt(C, s, R + 70)
text(x - 30, y + 30, "new quarter line 0:", 12)
text(x - 30, y + 45, "the seam, mid-gap", 12)
text(C[0] - 40, C[1] + 80, "face: 300 degrees", 12)
text(530, 540, "The same surface, its angle counted from the middle of the", 12)
text(530, 556, "face's gap: the face lies on four quarters clear of the seam,", 12)
text(530, 572, "with no sliver and no seam to complete.", 12)
json.dump(cmds, open("fig.json", "w"))
