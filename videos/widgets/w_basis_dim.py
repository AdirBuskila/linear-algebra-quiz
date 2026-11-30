# -*- coding: utf-8 -*-
"""Widgets for the basis_dim videos (subspaces, span, basis, dimension, transition matrices).

Row reduction itself comes from the shared read-only widget w_param_systems (Elim, aug, states). This file only adds:
  pivots(M)                 [(row, col)] leading entries of an echelon matrix, scanning ALL columns (no augmented bar)
  plain(pfx, M, ...)        a matrix without the augmented bar (aug() wrapped in bd-nobar, which hides .ps-bar)
  plain_states(pfx, E, ...) every state of an Elim, without the bar (states() wrapped in bd-nobar)
  tup(v)                    TeX of a tuple (1,2,0)
  col(v) / pmat(M)          TeX of a column vector / a pmatrix
  lines(pfx, items, size)   a column of TeX lines, each with id {pfx}-k (hidden unless shown=True)
  poly(c, var)              TeX of a polynomial from coefficients [c0, c1, ...] (lowest power first)
CSS classes start with bd- (all widget css files are merged into every video of the app).
"""
import sympy as sp
import w_param_systems as ps

ent = ps.ent


def pivots(M):
    out, last = [], -1
    for i in range(M.rows):
        nz = [j for j in range(M.cols) if M[i, j] != 0]
        if not nz:
            assert all(M[k, j] == 0 for k in range(i, M.rows) for j in range(M.cols)), "zero row not at the bottom"
            break
        assert nz[0] > last, "not echelon"
        last = nz[0]
        out.append((i, nz[0]))
    return out


def plain(pfx, M, hidden=False, size=46, pivots=(), head=None, colw=None):
    return f'<div class="bd-nobar">{ps.aug(pfx, M, M.cols - 1, hidden=hidden, size=size, pivots=pivots, head=head, colw=colw)}</div>'


def plain_states(pfx, E, size=46, pivots_last=(), colw=None):
    return f'<div class="bd-nobar">{ps.states(pfx, E, size=size, pivots_last=pivots_last, colw=colw)}</div>'


def tup(v):
    return "(" + ",".join(ent(x) for x in v) + ")"


def col(v):
    return "\\begin{pmatrix}" + "\\\\".join(ent(x) for x in v) + "\\end{pmatrix}"


def pmat(M):
    M = sp.Matrix(M)
    return ("\\begin{pmatrix}" + "\\\\".join("&".join(ent(M[i, j]) for j in range(M.cols)) for i in range(M.rows))
            + "\\end{pmatrix}")


def poly(c, var="x"):
    """[c0, c1, c2] -> 'c0+c1x+c2x^2' (zero terms dropped, lowest power first, like the exams write 1+3x)"""
    out = ""
    for k, a in enumerate(c):
        a = sp.sympify(a)
        if a == 0:
            continue
        mono = "" if k == 0 else (var if k == 1 else f"{var}^{k}")
        if k == 0:
            t = ent(a)
        elif a == 1:
            t = mono
        elif a == -1:
            t = "-" + mono
        else:
            t = ent(a) + mono
        out += t if (not out or t.startswith("-")) else "+" + t
    return out or "0"


def lines(pfx, items, size=40, shown=False, gap=14):
    rows = "".join(f'<div id="{pfx}-{k}" class="bd-ln{"" if shown else " h"}">${t}$</div>' for k, t in enumerate(items))
    return f'<div class="bd-lines" id="{pfx}" dir="ltr" style="font-size:{size}px;gap:{gap}px">{rows}</div>'
