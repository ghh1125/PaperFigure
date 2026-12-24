"""Original SVG primitives. All geometry is local to a 132 by 62 canvas."""

PALETTE = {
    "ink": ("#354962", "#F0F4F8"),
    "blue": ("#2755A6", "#ECF3FF"),
    "teal": ("#006E69", "#E5F6F2"),
    "plum": ("#724190", "#F6EFFB"),
    "gold": ("#995108", "#FFF4DE"),
    "red": ("#A23D37", "#FFF0EB"),
}
SYMBOLS = "tokens mask output image graph neighbors aggregate matrix memory docs search rank agent brain score merge layers expert robot trajectory prompt".split()


def symbol(name, color):
    a = []

    def box(x, y, w, h, fill="white", r=4):
        a.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{color}" stroke-width="2.8"/>'
        )

    def circle(x, y, r, fill="white"):
        a.append(
            f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="3"/>'
        )

    def path(d, fill="none", sw=3):
        a.append(
            f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-linecap="round" stroke-linejoin="round" stroke-width="{sw}"/>'
        )

    if name in ("tokens", "mask", "output"):
        for i in range(5):
            filled = i in (0, 2, 3)
            box(
                3 + 26 * i,
                14,
                21,
                34,
                color if (filled or name == "output") else "white",
            )
            if name == "mask" and not filled:
                path(f"M{6 + 26 * i} 39 l15 -16")
    elif name in ("graph", "neighbors", "aggregate", "expert"):
        if name == "expert":
            for y in (9, 31, 53):
                path(f"M29 31 L85 {y}")
                box(84, y - 7, 24, 14, color if y == 31 else "white")
            circle(29, 31, 11, color)
        else:
            pts = [(66, 31), (23, 13), (109, 13), (23, 49), (109, 49)]
            for x, y in pts[1:]:
                path(f"M{x} {y} L66 31")
            if name == "graph":
                path("M23 49 V13 H109 V49")
            for i, (x, y) in enumerate(pts):
                circle(
                    x,
                    y,
                    11 if i == 0 else 8,
                    color
                    if i == 0 or (name == "neighbors" and i in [2, 3])
                    else "white",
                )
            if name == "aggregate":
                path("M61 31 h10 M66 26 v10", "none", 2)
                a[-1] = a[-1].replace(color, "white")
    elif name == "matrix":
        for i in range(3):
            for j in range(5):
                box(
                    18 + 20 * j,
                    3 + 20 * i,
                    15,
                    15,
                    color if i + j in (2, 4) else "white",
                    1,
                )
    elif name == "memory":
        for y in [34, 20, 6]:
            path(f"M29 {y + 6} v10 c0 11 74 11 74 0 v-10 Z", "white")
            a.append(
                f'<ellipse cx="66" cy="{y + 6}" rx="37" ry="8" fill="white" stroke="{color}" stroke-width="3"/>'
            )
    elif name in ("docs", "prompt"):
        if name == "docs":
            for x, y in [(34, 3), (44, 8), (54, 13)]:
                box(x, y, 43, 46)
                path(f"M{x + 10} {y + 13} h22 m-22 10 h22 m-22 10 h13")
        else:
            path("M19 5 H113 V42 H56 L36 57 V42 H19 Z", "white")
            path("M35 18 h60 M35 29 h42")
    elif name in ("search", "score", "rank"):
        if name == "search":
            circle(57, 25, 20)
            path("M72 40 L92 57", "none", 7)
            path("M48 22 h18 M48 30 h11")
        else:
            for i, w in enumerate([76, 42, 92] if name == "score" else [92, 76, 42]):
                box(19, 5 + i * 20, w, 12, color if w >= 76 else "white", 3)
    elif name == "agent":
        box(24, 14, 84, 43, "white", 13)
        path("M66 14 V5 M16 28 v14 M116 28 v14")
        circle(66, 5, 3, color)
        for x in (49, 83):
            circle(x, 34, 5, color)
        path("M58 47 h16")
    elif name == "robot":
        path(
            "M25 55 H69 L62 45 H32 Z M44 45 L62 13 L96 26 M90 40 L97 28 L109 35 M90 40 v8 M109 35 v8",
            "white",
            5,
        )
        circle(44, 45, 8)
        circle(62, 13, 8)
        circle(96, 26, 5)
    elif name == "trajectory":
        path("M13 46 C44 46 32 14 63 14 S79 47 113 47")
        for i, (x, y) in enumerate([(13, 46), (38, 31), (63, 14), (87, 31), (113, 47)]):
            circle(x, y, 6, color if i in [0, 4] else "white")
    elif name in ("image", "layers"):
        if name == "image":
            box(24, 5, 84, 52)
            path("M25 51 L52 24 L72 44 L84 32 L106 53")
            circle(86, 18, 6, color)
        else:
            for y in [30, 17, 4]:
                path(f"M16 {y + 14} l50 -14 50 14 -50 14 Z", "white")
    elif name == "brain":
        for y in (10, 31, 52):
            for z in (20, 42):
                path(f"M28 {z} L66 {y} L104 {z}")
        for x in (28, 104):
            for y in (20, 42):
                circle(x, y, 7, "white")
        for y in (10, 31, 52):
            circle(66, y, 7, color)
    elif name == "merge":
        path("M10 11 H36 L65 31 H118 M10 51 H36 L65 31")
        circle(65, 31, 11)
        path("M60 31 h10 M65 26 v10")
    else:
        raise ValueError("Unknown symbol " + name)
    return "".join(a)
