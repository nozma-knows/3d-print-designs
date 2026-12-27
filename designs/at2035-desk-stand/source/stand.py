"""AT2035 pedestal and threaded locking nut, dimensions in mm. Python 3.11. See requirements.txt.
Run this file to regenerate both STLs. Use the supplied Bambu 3MF for printing.
+Y points away from the user. Thread direction is right-handed about the vertical post.
"""

from pathlib import Path
import numpy as np
import trimesh

out = Path(__file__).resolve().parent / "build"
out.mkdir(exist_ok=True)
angle = 0.0
seat_height = 172.5
seat_y = 63.0
width, depth = 84.0, 112.0
thick = 26.0
pitch = 25.4 / 27.0
clearance = 0.30  # diametral allowance on the nominal male thread
length = 17.5
major = (15.875 - clearance) / 2
minor = major - 0.61 * pitch
n = 216
theta = np.arange(n) * 2 * np.pi / n
layers = []


def ring(y, z, r, rot=0):
    layers.append(
        np.column_stack(
            [
                r * np.cos(theta),
                y + r * np.sin(theta) * np.cos(rot),
                z - r * np.sin(theta) * np.sin(rot),
            ]
        )
    )


def neck(h, r):
    ring(seat_y + h * np.sin(angle), seat_height + h * np.cos(angle), r, angle)


# Superellipse footprint. Keep the thread size and post angle independent of the base.
def footprint(z, inset):
    a, b = width / 2 - inset, depth / 2 - inset
    p = 4.0
    r = (np.abs(np.cos(theta) / a) ** p + np.abs(np.sin(theta) / b) ** p) ** (-1 / p)
    ring(0, z, r)


# Flat foot, chamfered sole and rolled top edge.
for z, i in [(0, 1), (1, 0), (4, 0), (5, 1), (5.6, 1), (6.6, 0), (thick - 3, 0)]:
    footprint(z, i)
for a in np.linspace(0, np.pi / 2, 19)[1:]:
    footprint(thick - 3 + 3 * np.sin(a), 3 - 3 * np.cos(a))


# A front gusset runs smoothly into a straight post. At the back, the
# curved bracket grows outwards gradually to print without support.
def path(t, points):
    u = 1 - t
    return np.array([u**3, 3 * t * u * u, 3 * t * t * u, t**3]) @ np.array(points)


for t in np.linspace(0, 1, 100):
    z, xr, front, back = path(
        t,
        [
            (thick, 37, -9, depth / 2 - 4.5),
            (thick + 3, 30, 15, depth / 2 - 4.6),
            (66, 22, seat_y - 22, seat_y + 22),
            (90, 22, seat_y - 22, seat_y + 22),
        ],
    )
    layers.append(
        np.column_stack(
            [
                xr * np.cos(theta),
                (front + back) / 2 + (back - front) / 2 * np.sin(theta),
                np.full(n, z),
            ]
        )
    )
ring(seat_y, seat_height - 2, 22)
for a in np.linspace(0, np.pi / 2, 19)[1:]:
    neck(-2 + 2 * np.sin(a), 20 + 2 * np.cos(a))
# Mount seating face, blended root and lead-in on last turn.
for a in np.linspace(0, np.pi / 2, 7):
    neck(0.135 * (1 - np.cos(a)), minor + 0.135 * (1 - np.sin(a)))
for h in np.linspace(0.18, length, round((length - 0.18) / 0.016) + 1):
    # Match the right-handed helix in the printed nut.
    phase = ((h / pitch - theta / (2 * np.pi) + 0.5) % 1) - 0.5
    # Truncate the underside of each ridge inside the basic thread envelope.
    flank = np.maximum(0, abs(phase) - 0.0625) * pitch * np.sqrt(3)
    std = np.maximum(0, major - minor - flank)
    slope_limit = np.maximum(0, (phase + 0.414) * pitch * 1.38)
    height = np.minimum(std, slope_limit)
    r = minor + np.clip((h - 0.28) / 0.72, 0, 1) * height
    neck(h, np.minimum(r, major - 0.83 * np.clip((h - length + 0.98) / 0.98, 0, 1)))
# Stitch sections without separate solids, booleans or coincident internal faces.
v = np.vstack(layers)
i = np.arange(len(v) - n)
j = i + 1 - ((i + 1) % n == 0) * n
k = np.arange(1, n - 1)
last = len(v) - n
f = np.vstack(
    [
        np.c_[i, j, j + n],
        np.c_[i, j + n, i + n],
        np.c_[0 * k, k + 1, k],
        last + np.c_[0 * k, k, k + 1],
    ]
)
m = trimesh.Trimesh(v, f, process=False)
file = out / "Stand-190mm.stl"
m.export(file)
m = trimesh.load_mesh(file)
assert m.is_volume and m.body_count == 1 and m.euler_number == 2
assert np.isclose(m.bounds[0, 2], 0) and max(m.extents) < 230
print(m, m.extents, m.volume / 1000, m.center_mass, m.is_watertight)

# Right-hand 5/8-27 locking nut. The internal groove follows the same
# phase as the stud and is offset outwards to give an FDM running clearance.
thickness = 8.0
gap = 0.225
nut_layers = []


def nut_ring(z, r):
    nut_layers.append(
        np.column_stack([r * np.cos(theta), r * np.sin(theta), np.full(n, z)])
    )


# A round, fluted outer edge with beveled rims. No tool flats.
grip = 19.95 + 0.65 * np.cos(24 * theta)
for z, rad in [
    (0, 18.6),
    (0.9, grip - 0.9),
    (1.8, grip),
    (thickness - 1.8, grip),
    (thickness - 0.9, grip - 0.9),
    (thickness, 18.6),
]:
    nut_ring(z, rad)
# Traverse the bore downwards to close the annulus, chamfered on both sides.
for h in np.linspace(thickness, 0, 501):
    phase = ((h / pitch - theta / (2 * np.pi) + 0.5) % 1) - 0.5
    groove = np.maximum(
        minor, major - np.maximum(0, abs(phase) - 0.0625) * pitch * np.sqrt(3)
    )
    nut_ring(h, np.maximum(groove + gap, 8.42 - min(h, thickness - h)))
v = np.vstack(nut_layers)
i = np.arange(len(v))
j = i + 1 - ((i + 1) % n == 0) * n
f = np.vstack(
    [np.c_[i, j, (j + n) % len(v)], np.c_[i, (j + n) % len(v), (i + n) % len(v)]]
)
nut = trimesh.Trimesh(v, f, process=False)
file = out / "Locknut.stl"
nut.export(file)
nut = trimesh.load_mesh(file)
assert nut.is_volume and nut.body_count == 1 and nut.euler_number == 0
print(nut, nut.extents, nut.volume / 1000, nut.is_watertight)
print(
    "Available stud above nut",
    length - thickness - pitch,
    "to",
    length - thickness,
    "mm",
)
