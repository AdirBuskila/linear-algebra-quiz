# -*- coding: utf-8 -*-
"""Widgets for the kernel_image videos (standard matrices, row reduction, pivot columns, kernel/image bases).

Exact algebra (sympy). Row operations are recorded with the shared, read-only w_param_systems.Elim (it checks every
operation is legal and keeps the solution set); this file only draws.
  pm(M) / colv(v)          TeX of a matrix / column vector (exact entries)
  poly(v, var="x")         TeX of the polynomial with coordinate vector v in (1, x, x^2, ...)
  m22(v)                   TeX of the 2x2 matrix with coordinates v = (a, b, c, d), read row by row
  pivot_cols(M)            pivot columns (0-based) of M, from sympy's rref
  null_basis(M)            the kernel basis the free-variable recipe gives (one vector per free column, that free
                           variable = 1, the other free ones = 0); asserted M v = 0
Stage pieces (HTML with stable ids; class h = starts hidden):
  mat(pfx, M, bar=None, ...)  a matrix as a CSS grid; bar=j draws the vertical line before column j (augmented).
                           Ids: {pfx} block, {pfx}-c-i-j cell ring, {pfx}-row-i row band, {pfx}-col-j column band,
                           {pfx}-pv-i-j pivot ring (only where pivots=[...] asks), op tags {pfx}-op-i
  states(pfx, E, ...)      every state of an Elim stacked in one grid cell; ids {pfx}-s{k}
CSS classes start with ki- (all widget css files are merged into every video of the app).
"""
import sympy as sp
from w_param_systems import ent, Elim  # noqa: F401  (re-exported for the scripts)


def pm(M):
    M = sp.Matrix(M)
    rows = "\\\\".join("&".join(ent(M[i, j]) for j in range(M.cols)) for i in range(M.rows))
    return f"\\begin{{pmatrix}}{rows}\\end{{pmatrix}}"


def colv(v):
    return pm(sp.Matrix(list(v)))


def rowv(v):
    return "(" + ",".join(ent(e) for e in v) + ")"


def poly(v, var="x"):
    out = []
    for k, c in enumerate(v):
        c = sp.Rational(c)
        if c == 0:
            continue
        mon = "" if k == 0 else (var if k == 1 else f"{var}^{k}")
        if k == 0:
            s = ent(abs(c))
        elif abs(c) == 1:
            s = mon
        else:
            s = ent(abs(c)) + mon
        sign = "-" if c < 0 else "+"
        out.append((sign, s))
    if not out:
        return "0"
    first = ("-" if out[0][0] == "-" else "") + out[0][1]
    return first + "".join(sg + s for sg, s in out[1:])


def m22(v):
    return pm(sp.Matrix(2, 2, list(v)))


def pivot_cols(M):
    return list(sp.Matrix(M).rref()[1])


def null_basis(M):
    M = sp.Matrix(M)
    R, piv = M.rref()
    free = [j for j in range(M.cols) if j not in piv]
    out = []
    for f in free:
        v = [0] * M.cols
        v[f] = 1
        for i, p in enumerate(piv):
            v[p] = -R[i, f]
        v = sp.Matrix(v)
        assert M * v == sp.zeros(M.rows, 1)
        out.append(v)
    return out


def mat(pfx, M, bar=None, hidden=False, size=46, pivots=(), ops=None, cls="", head=None, ops_hidden=True, gap=44):
    """M: sympy Matrix or rows of TeX. bar: column index the vertical line stands before (None: plain matrix)."""
    if isinstance(M, sp.MatrixBase):
        rows = [[ent(M[i, j]) for j in range(M.cols)] for i in range(M.rows)]
    else:
        rows = M
    n, m = len(rows), len(rows[0])
    pv = set(map(tuple, pivots))
    g = []
    for j in range(m):
        g.append(f'<i id="{pfx}-col-{j}" class="ki-band h" style="grid-row:1/{n + 1};grid-column:{j + 1}/{j + 2}"></i>')
    for i in range(n):
        g.append(f'<i id="{pfx}-row-{i}" class="ki-band h" style="grid-row:{i + 1}/{i + 2};grid-column:1/{m + 1}"></i>')
    if bar is not None:
        g.append(f'<i class="ki-bar" style="grid-row:1/{n + 1};grid-column:{bar + 1}/{bar + 2}"></i>')
    for i in range(n):
        for j in range(m):
            ring = f'<i id="{pfx}-pv-{i}-{j}" class="ki-pv h"></i>' if (i, j) in pv else ""
            g.append(f'<span class="ki-cell" style="grid-row:{i + 1};grid-column:{j + 1}">'
                     f'<i id="{pfx}-c-{i}-{j}" class="ki-chi h"></i>{ring}<span>${rows[i][j]}$</span></span>')
    for j, h in enumerate(head or ()):
        g.append(f'<span class="ki-head" style="grid-row:1/2;grid-column:{j + 1}/{j + 2}">${h}$</span>')
    tags = ""
    if ops:
        oh = " h" if ops_hidden else ""
        tags = (f'<div class="ki-ops" style="grid-template-rows:repeat({n},1fr)">'
                + "".join(f'<span id="{pfx}-op-{i}" class="ki-op{oh}" style="grid-row:{i + 1}">${ops[i]}$</span>'
                          if i in ops else f'<span style="grid-row:{i + 1}"></span>' for i in range(n))
                + "</div>")
    return (f'<div id="{pfx}" class="ki-matw{" h" if hidden else ""} {cls}" dir="ltr" style="font-size:{size}px;--ki-gap:{gap}px">'
            f'<div class="ki-mat"><div class="ki-grid" style="grid-template-columns:repeat({m},auto);column-gap:{gap}px">'
            f'{"".join(g)}</div></div>{tags}</div>')


def states(pfx, E, bar=None, size=46, pivots_last=(), gap=44, head=None):
    out = []
    for k, (M, tex, rows) in enumerate(E.states):
        ops = {r: tex for r in (rows or ())} if tex else None
        if tex and rows and len(rows) == 2:
            ops = {rows[0]: tex}
        pv = pivots_last if k == len(E.states) - 1 else ()
        out.append(mat(f"{pfx}-s{k}", M, bar=bar, hidden=True, size=size, pivots=pv, ops=ops, cls="ki-layer",
                       ops_hidden=False, gap=gap, head=head))
    return f'<div class="ki-stack" id="{pfx}">{"".join(out)}</div>'
