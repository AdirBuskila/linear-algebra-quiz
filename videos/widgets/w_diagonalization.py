# -*- coding: utf-8 -*-
"""Widgets for the diagonalization videos (eigenvalues, eigenvectors, P and D). Class prefix dg-.

Exact algebra (sympy):
  L                        the symbol lambda
  charpoly(A)              det(L*I - A), expanded
  is_eig(A, v, l)          A v == l v and v != 0
  multiple(A, v)           the lambda with A v = lambda v, or None
  kernel_basis(M)          sympy nullspace, each vector scaled to integer entries
  rank(M)
  homog(pfx-free) via w_param_systems.Elim: elim(M, ops) runs row ops on (M | 0) and checks them
Stage pieces (HTML with stable ids; class h = starts hidden):
  mat(pfx, M, ...)         a matrix as a CSS grid with round brackets (kind="p") or determinant bars (kind="d").
                           Ids: {pfx} block, {pfx}-c-i-j cell ring, {pfx}-v-i-j the entry itself (hidden when
                           reveal=True), {pfx}-row-i row band, {pfx}-col-j column band
  row(*parts)              items side by side (ltr); strings are TeX ($..$ added)
  stack(pfx, layers)       several pieces drawn in the same spot (show one, hide the previous)
  steps(pfx, E, ...)       every state of an Elim (rhs column dropped) stacked, ids {pfx}-s{k}, with its op tag
  plane(pfx, arrows, ...)  a small SVG plane with arrows [(id, (x, y), color class, label[, (dx, dy) label offset])]
"""
import sympy as sp
import w_param_systems as ps

L = sp.Symbol("lambda")
S = sp.Matrix


def ent(x):
    x = sp.sympify(x)
    if x.free_symbols:
        return sp.latex(sp.expand(x)).replace(" ", "")
    return ps.ent(x)


def charpoly(A):
    A = S(A)
    return sp.expand((L * sp.eye(A.rows) - A).det())


def is_eig(A, v, l):
    A, v = S(A), S(v)
    return any(c != 0 for c in v) and sp.simplify(A * v - l * v) == sp.zeros(v.rows, 1)


def multiple(A, v):
    A, v = S(A), S(v)
    w = A * v
    k = next(i for i in range(v.rows) if v[i] != 0)
    l = w[k] / v[k]
    return l if w == l * v else None


def kernel_basis(M):
    out = []
    for b in S(M).nullspace():
        den = sp.ilcm(*[sp.fraction(sp.nsimplify(c))[1] for c in b])
        out.append(b * den)
    return out


def rank(M):
    return S(M).rank()


def elim(M, ops):
    """row ops on the homogeneous system (M | 0); ops = [("swap", i, j) | ("scale", i, c) | ("add", i, c, j)]"""
    M = S(M)
    E = ps.Elim(M.row_join(sp.zeros(M.rows, 1)).tolist(), M.cols)
    for o in ops:
        getattr(E, o[0])(*o[1:])
    return E


def mat(pfx, M, size=44, hidden=False, kind="p", gap=34, reveal=False, cls="", tex=False):
    """M: sympy Matrix / list of rows (numbers, sympy, or TeX strings when tex=True)"""
    if isinstance(M, sp.MatrixBase):
        rows = [[ent(M[i, j]) for j in range(M.cols)] for i in range(M.rows)]
    else:
        M = [r if isinstance(r, (list, tuple)) else [r] for r in M]       # a flat list is a column
        rows = [[c if tex else ent(c) for c in r] for r in M]
    n, m = len(rows), len(rows[0])
    g = []
    for j in range(m):
        g.append(f'<i id="{pfx}-col-{j}" class="dg-band h" style="grid-row:1/{n + 1};grid-column:{j + 1}/{j + 2}"></i>')
    for i in range(n):
        g.append(f'<i id="{pfx}-row-{i}" class="dg-band h" style="grid-row:{i + 1}/{i + 2};grid-column:1/{m + 1}"></i>')
    rh = " h" if reveal else ""
    for i in range(n):
        for j in range(m):
            g.append(f'<span class="dg-cell" style="grid-row:{i + 1}/{i + 2};grid-column:{j + 1}/{j + 2}">'
                     f'<i id="{pfx}-c-{i}-{j}" class="dg-chi h"></i>'
                     f'<span id="{pfx}-v-{i}-{j}" class="dg-val{rh}">${rows[i][j]}$</span></span>')
    return (f'<div id="{pfx}" class="dg-matw dg-{kind}{" h" if hidden else ""} {cls}" dir="ltr" style="font-size:{size}px">'
            f'<div class="dg-grid" style="grid-template-columns:repeat({m},auto);column-gap:{gap}px">{"".join(g)}</div></div>')


def row(*parts, pfx=None, hidden=False, size=None, gap=22):
    items = []
    for p in parts:
        if isinstance(p, tuple):                 # (id, TeX) visible with an id; (id, TeX, "h") starts hidden
            hh = " h" if len(p) > 2 else ""
            items.append(f'<span id="{p[0]}" class="dg-sym{hh}">${p[1]}$</span>')
        elif p.lstrip().startswith("<"):
            items.append(p)
        else:
            items.append(f'<span class="dg-sym">${p}$</span>')
    idt = f' id="{pfx}"' if pfx else ""
    fs = f";font-size:{size}px" if size else ""
    return f'<div{idt} class="dg-row{" h" if hidden else ""}" dir="ltr" style="gap:{gap}px{fs}">{"".join(items)}</div>'


def stack(pfx, layers):
    return f'<div class="dg-stack" id="{pfx}">{"".join(layers)}</div>'


def steps(pfx, E, size=44, gap=34):
    out = []
    for k, (M, tex, rows) in enumerate(E.states):
        P = M[:, :-1]
        tag = f'<span class="dg-op">${tex}$</span>' if tex else '<span class="dg-op"></span>'
        out.append(f'<div id="{pfx}-s{k}" class="dg-layer h">{row(mat(f"{pfx}-s{k}-m", P, size=size, gap=gap), tag, size=size)}</div>')
    return stack(pfx, out)


def plane(pfx, arrows, w=520, h=520, lim=4, hidden=False):
    """arrows: [(id, (x, y), cls, label TeX-free text)] drawn from the origin; ids {pfx}-{id} (hidden)"""
    k = (w / 2 - 30) / lim
    cx, cy = w / 2, h / 2
    o = [f'<svg id="{pfx}" class="dg-plane{" h" if hidden else ""}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
         '<defs>']
    for c in ("a", "b", "c"):
        o.append(f'<marker id="{pfx}-m{c}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" '
                 f'orient="auto"><path d="M0,0 L10,5 L0,10 z" class="dg-ah-{c}"/></marker>')
    o.append('</defs>')
    for t in range(-lim, lim + 1):
        o.append(f'<line class="dg-gl" x1="{cx + t * k}" y1="10" x2="{cx + t * k}" y2="{h - 10}"/>')
        o.append(f'<line class="dg-gl" x1="10" y1="{cy + t * k}" x2="{w - 10}" y2="{cy + t * k}"/>')
    o.append(f'<line class="dg-ax" x1="10" y1="{cy}" x2="{w - 10}" y2="{cy}"/>'
             f'<line class="dg-ax" x1="{cx}" y1="10" x2="{cx}" y2="{h - 10}"/>')
    for arr in arrows:
        aid, (x, y), c, lab = arr[:4]
        dx, dy = arr[4] if len(arr) > 4 else (12, -10)
        X, Y = cx + x * k, cy - y * k
        o.append(f'<g id="{pfx}-{aid}" class="h"><line class="dg-ar-{c}" x1="{cx}" y1="{cy}" x2="{X}" y2="{Y}" '
                 f'marker-end="url(#{pfx}-m{c})"/>'
                 f'<text class="dg-lab dg-lab-{c}" x="{X + dx}" y="{Y + dy}">{lab}</text></g>')
    o.append("</svg>")
    return "".join(o)


def col(*parts):
    """pieces stacked vertically (a dg-col)"""
    return f'<div class="dg-col">{"".join(parts)}</div>'
