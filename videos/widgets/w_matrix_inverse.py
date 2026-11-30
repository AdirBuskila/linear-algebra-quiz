# -*- coding: utf-8 -*-
"""Helpers for the matrix_inverse videos (elementary matrices, (A|I) elimination). No CSS of its own: the stage pieces
come from w_param_systems (aug / states, class ps-) and w_diagonalization (mat / row / stack, class dg-).

Exact algebra (sympy):
  elem(n, op)              the elementary matrix of a row operation, built by doing the operation on I.
                           op = ("swap", i, j) | ("scale", i, c) | ("add", i, c, j)  (0-based; add = R_i -> R_i + c R_j)
  inv_op(op)               the inverse operation
  apply(M, op)             the row operation done on M directly (to check that elem(n, op) * M does the same)
  inverse_run(A, ops)      runs the ops on (A|I) with w_param_systems.Elim (each op checked), asserts the left half
                           ends as I, that A * A^{-1} = I, and that E_k ... E_1 = A^{-1}. Returns (Elim, A^{-1}, [E_1..E_k])
  prod(Ms)                 M_1 M_2 ... M_k
"""
import functools
import sympy as sp
import w_param_systems as ps

S = sp.Matrix


def apply(M, op):
    M = S(M).copy()
    if op[0] == "swap":
        assert op[1] != op[2]
        M.row_swap(op[1], op[2])
    elif op[0] == "scale":
        assert sp.sympify(op[2]) != 0
        M[op[1], :] = sp.sympify(op[2]) * M[op[1], :]
    else:
        i, c, j = op[1:]
        assert i != j
        M[i, :] = M[i, :] + sp.sympify(c) * M[j, :]
    return M.applyfunc(sp.expand)


def elem(n, op):
    return apply(sp.eye(n), op)


def inv_op(op):
    if op[0] == "swap":
        return op
    if op[0] == "scale":
        return ("scale", op[1], 1 / sp.sympify(op[2]))
    return ("add", op[1], -sp.sympify(op[2]), op[3])


def prod(Ms):
    return functools.reduce(lambda a, b: a * b, [S(m) for m in Ms])


def inverse_run(A, ops):
    A = S(A)
    n = A.rows
    E = ElimAI(A.row_join(sp.eye(n)).tolist(), n)
    for op in ops:
        getattr(E, op[0])(*op[1:])
    assert E.M[:, :n] == sp.eye(n), "left half is not I"
    Ainv = E.M[:, n:]
    assert A * Ainv == sp.eye(n) and Ainv * A == sp.eye(n)
    Es = [elem(n, op) for op in ops]
    assert prod(list(reversed(Es))) == Ainv                       # A^{-1} = E_k ... E_1
    assert prod([elem(n, inv_op(op)) for op in ops]) == A         # A = E_1^{-1} ... E_k^{-1}
    for op, Ei in zip(ops, Es):
        assert Ei * elem(n, inv_op(op)) == sp.eye(n)
    return E, Ainv, Es


# ---------------------------------------------------------------- (A|I): several right-hand columns
class ElimAI(ps.Elim):
    """w_param_systems.Elim for a matrix with any number of columns right of the bar ((A|I) has n of them)"""
    def __init__(self, rows, nvars):
        self.M = S(rows)
        self.n = nvars
        assert self.M.cols > nvars
        self.states = [(self.M.copy(), "", None)]


def aug(pfx, M, nvars, hidden=False, size=46, ops=None, cls="", colw=None, ops_hidden=True):
    """w_param_systems.aug for (A|I): the bar stands before column nvars, any number of columns after it.
    Ids as there: {pfx}, {pfx}-c-i-j, {pfx}-row-i, {pfx}-col-j, {pfx}-op-i."""
    rows = [[ps.ent(M[i, j]) for j in range(M.cols)] for i in range(M.rows)]
    n, m = len(rows), len(rows[0])
    tpl = " ".join(["auto"] * m)
    g = []
    for j in range(m):
        g.append(f'<i id="{pfx}-col-{j}" class="ps-band h" style="grid-row:1/{n + 1};grid-column:{j + 1}/{j + 2}"></i>')
    for i in range(n):
        g.append(f'<i id="{pfx}-row-{i}" class="ps-band h" style="grid-row:{i + 1}/{i + 2};grid-column:1/{m + 1}"></i>')
    g.append(f'<i class="ps-bar" style="grid-row:1/{n + 1};grid-column:{nvars + 1}/{nvars + 2}"></i>')
    for i in range(n):
        for j in range(m):
            g.append(f'<span class="ps-cell" style="grid-row:{i + 1};grid-column:{j + 1}">'
                     f'<i id="{pfx}-c-{i}-{j}" class="ps-chi h"></i><span>${rows[i][j]}$</span></span>')
    tags = ""
    if ops:
        oh = " h" if ops_hidden else ""
        tags = (f'<div class="ps-ops" style="grid-template-rows:repeat({n},1fr)">'
                + "".join(f'<span id="{pfx}-op-{i}" class="ps-op{oh}" style="grid-row:{i + 1}">${ops[i]}$</span>'
                          if i in ops else f'<span style="grid-row:{i + 1}"></span>' for i in range(n))
                + "</div>")
    cw = f";column-gap:{colw}px;--ps-gap:{colw}px" if colw else ""
    return (f'<div id="{pfx}" class="ps-matw{" h" if hidden else ""} {cls}" dir="ltr" style="font-size:{size}px">'
            f'<div class="ps-mat"><div class="ps-grid" style="grid-template-columns:{tpl}{cw}">{"".join(g)}</div></div>'
            f'{tags}</div>')


def states(pfx, E, size=46, colw=None):
    """every state of an ElimAI stacked in one grid cell, ids {pfx}-s{k} (all hidden), op tag next to the changed row"""
    out = []
    for k, (M, tex, rows) in enumerate(E.states):
        ops = {r: tex for r in (rows or ())} if tex else None
        if tex and rows and len(rows) == 2:
            ops = {rows[0]: tex}
        out.append(aug(f"{pfx}-s{k}", M, E.n, hidden=True, size=size, ops=ops, cls="ps-layer", colw=colw, ops_hidden=False))
    return f'<div class="ps-stack" id="{pfx}">{"".join(out)}</div>'


def arrow(label_tex, id_=None, hidden=False):
    """a long arrow with a row-operation label above it (TeX xrightarrow does not stretch in the renderer)"""
    idt = f' id="{id_}"' if id_ else ""
    return (f'<span{idt} class="dg-sym{" h" if hidden else ""}" style="display:inline-flex;flex-direction:column;'
            f'align-items:center;line-height:1.1"><span style="font-size:.6em">${label_tex}$</span>'
            '<span>$\\longrightarrow$</span></span>')
