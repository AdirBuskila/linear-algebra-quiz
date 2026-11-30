# -*- coding: utf-8 -*-
"""Widgets for the vectors_complex videos (vectors in R^n, dot/cross products, complex numbers). Class prefix vc-.

Exact algebra (sympy):
  ctex(z)                  TeX of an exact complex number in the form a+bi (3-2i, \\sqrt{3}+i, -\\frac{1}{2}i)
  vtex(v)                  TeX of a vector as a tuple (2,-1,3)
  cross(u, v)              the cross product of two 3-vectors (sympy Matrix), checked perpendicular to both
Stage pieces (HTML/SVG with stable ids; class h = starts hidden):
  plane(pfx, items, lim, ...)  an SVG plane (complex plane or R^2) with a grid, axes and items, each with id
                           {pfx}-{name}, hidden unless listed in shown=[...]. items:
                             ("pt", name, z, cls, label)          a dot at the complex number / pair z
                             ("arrow", name, z0, z1, cls, label)  an arrow from z0 to z1
                             ("circle", name, z0, r, cls)         a circle
                             ("line", name, z0, z1, cls)          a segment
                             ("poly", name, [z...], cls)          a closed polygon
                           cls in a (brand), b (warn), c (brand2), d (bad), m (muted); labels are plain text.
  lines(pfx, items)        TeX lines stacked (ltr), each {pfx}-k (hidden unless shown)
"""
import sympy as sp

I = sp.I


def _re_im(z):
    if isinstance(z, (tuple, list)):
        return sp.nsimplify(z[0]), sp.nsimplify(z[1])
    z = sp.expand(sp.sympify(z))
    return sp.re(z), sp.im(z)


def _num(x):
    return sp.latex(sp.nsimplify(x)).replace(" ", "")


def ctex(z):
    a, b = _re_im(z)
    a, b = sp.simplify(a), sp.simplify(b)
    if b == 0:
        return _num(a)
    if b == 1:
        bi = "i"
    elif b == -1:
        bi = "-i"
    else:
        bi = _num(b) + "i"
    if a == 0:
        return bi
    return _num(a) + (bi if bi.startswith("-") else "+" + bi)


def vtex(v):
    return "(" + ",".join(_num(x) for x in v) + ")"


def cross(u, v):
    u, v = sp.Matrix(u), sp.Matrix(v)
    c = u.cross(v)
    assert c.dot(u) == 0 and c.dot(v) == 0
    return c


def _f(x):
    return float(sp.N(x))


def plane(pfx, items, lim=4, w=640, h=640, shown=(), hidden=False, step=1, axis_labels=("Re", "Im"), ticks=True):
    k = (min(w, h) / 2 - 34) / lim
    cx, cy = w / 2, h / 2
    P = lambda z: (cx + _f(_re_im(z)[0]) * k, cy - _f(_re_im(z)[1]) * k)
    o = [f'<svg id="{pfx}" class="vc-plane{" h" if hidden else ""}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
         "<defs>"]
    for c in "abcdm":
        o.append(f'<marker id="{pfx}-m{c}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.5" markerHeight="4.5" '
                 f'orient="auto"><path d="M0,0 L10,5 L0,10 z" class="vc-f-{c}"/></marker>')
    o.append("</defs>")
    t = -lim
    while t <= lim + 1e-9:
        o.append(f'<line class="vc-gl" x1="{cx + t * k:.1f}" y1="8" x2="{cx + t * k:.1f}" y2="{h - 8}"/>'
                 f'<line class="vc-gl" x1="8" y1="{cy + t * k:.1f}" x2="{w - 8}" y2="{cy + t * k:.1f}"/>')
        if ticks and abs(t) > 1e-9:
            o.append(f'<text class="vc-tk" x="{cx + t * k:.1f}" y="{cy + 26:.1f}">{t:g}</text>'
                     f'<text class="vc-tk" x="{cx - 16:.1f}" y="{cy - t * k + 8:.1f}">{t:g}</text>')
        t += step
    o.append(f'<line class="vc-ax" x1="8" y1="{cy}" x2="{w - 8}" y2="{cy}"/>'
             f'<line class="vc-ax" x1="{cx}" y1="8" x2="{cx}" y2="{h - 8}"/>')
    if axis_labels:
        o.append(f'<text class="vc-axl" x="{w - 52}" y="{cy - 12}">{axis_labels[0]}</text>'
                 f'<text class="vc-axl" x="{cx + 12}" y="32">{axis_labels[1]}</text>')
    for it in items:
        kind, name = it[0], it[1]
        vis = "" if name in shown else " h"
        g = f'<g id="{pfx}-{name}" class="vc-g{vis}">'
        if kind == "pt":
            _, _, z, c, lab = it
            X, Y = P(z)
            o.append(g + f'<circle class="vc-f-{c}" cx="{X:.1f}" cy="{Y:.1f}" r="9"/>'
                     + (f'<text class="vc-lab vc-f-{c}" x="{X + 14:.1f}" y="{Y - 12:.1f}">{lab}</text>' if lab else "") + "</g>")
        elif kind == "arrow":
            _, _, z0, z1, c, lab = it
            (X0, Y0), (X1, Y1) = P(z0), P(z1)
            o.append(g + f'<line class="vc-s-{c} vc-ar" x1="{X0:.1f}" y1="{Y0:.1f}" x2="{X1:.1f}" y2="{Y1:.1f}" '
                     f'marker-end="url(#{pfx}-m{c})"/>'
                     + (f'<text class="vc-lab vc-f-{c}" x="{X1 + 12:.1f}" y="{Y1 - 12:.1f}">{lab}</text>' if lab else "") + "</g>")
        elif kind == "circle":
            _, _, z0, r, c = it
            X, Y = P(z0)
            o.append(g + f'<circle class="vc-s-{c} vc-ring" cx="{X:.1f}" cy="{Y:.1f}" r="{_f(r) * k:.1f}"/></g>')
        elif kind == "line":
            _, _, z0, z1, c = it
            (X0, Y0), (X1, Y1) = P(z0), P(z1)
            o.append(g + f'<line class="vc-s-{c} vc-seg" x1="{X0:.1f}" y1="{Y0:.1f}" x2="{X1:.1f}" y2="{Y1:.1f}"/></g>')
        elif kind == "poly":
            _, _, zs, c = it
            pts = " ".join(f"{P(z)[0]:.1f},{P(z)[1]:.1f}" for z in zs)
            o.append(g + f'<polygon class="vc-s-{c} vc-poly" points="{pts}"/></g>')
        else:
            raise ValueError(kind)
    o.append("</svg>")
    return "".join(o)


def lines(pfx, items, size=40, shown=False, gap=14):
    rows = "".join(f'<div id="{pfx}-{k}" class="vc-ln{"" if shown else " h"}">${t}$</div>' for k, t in enumerate(items))
    return f'<div class="vc-lines" id="{pfx}" dir="ltr" style="font-size:{size}px;gap:{gap}px">{rows}</div>'
