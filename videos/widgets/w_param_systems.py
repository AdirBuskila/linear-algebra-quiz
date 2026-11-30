# -*- coding: utf-8 -*-
"""Widgets for the param_systems videos (augmented matrices, row operations, elimination with a parameter).

Exact algebra (sympy, no floats):
  Elim(rows, nvars)        an augmented matrix that records every row operation; each op is checked to be legal
                           (swap i != j, scale by c != 0, add c*R_j to R_i with i != j) and the solution set is
                           asserted unchanged (same rref of every specialization when there are no symbols)
    .swap(i, j) / .scale(i, c) / .add(i, c, j)   0-based rows; return self; .states = [(Matrix, op TeX or "")]
    .pivots()              [(row, col)] leading entries of the current matrix (needs echelon form)
  ent(x)                   TeX of an exact entry (sympy expr allowed: -a-1, b-4)
  op_tex(kind, ...)        TeX of a row operation in the course spelling: R_2\\to R_2-3R_1, R_1\\leftrightarrow R_2
Stage pieces (HTML with stable ids; class h = starts hidden):
  aug(pfx, M, nvars, ...)  an augmented matrix as a CSS grid with a vertical bar before the right-hand side.
                           Ids: {pfx} block, {pfx}-c-i-j cell ring, {pfx}-row-i row band, {pfx}-col-j column band,
                           {pfx}-pv-i-j pivot ring (only where pivots=[...] asks), {pfx}-op-i op tag next to row i
  states(pfx, E, ...)      every recorded state of an Elim stacked in ONE grid cell (they overlap); ids {pfx}-s{k}.
                           Step k: do=hide(f"{pfx}-s{k-1}") + show(f"{pfx}-s{k}") — the matrix "changes in place".
  eqs(pfx, lines)          a system of equations, one line per equation ({pfx}-k)
  cases(pfx, rows)         a classification table [(condition TeX, verdict html, 'one'|'none'|'inf'|'')], rows {pfx}-k
Row ops with a parameter coefficient (add(2, -(k-1), 0)) get the tag R_3\\to R_3-(k-1)R_1; add/scale accept tex=
to override the tag. Scaling by a parameter is the caller's responsibility (its zeros are separate cases).
CSS classes start with ps- (all widget css files are merged into every video of the app).
"""
import sympy as sp

S = sp.Matrix


def ent(x):
    x = sp.sympify(x)
    if x.free_symbols:
        return sp.latex(sp.expand(x)).replace(" ", "")
    x = sp.Rational(x)
    if x.q == 1:
        return str(x.p)
    return ("-" if x < 0 else "") + f"\\frac{{{abs(x.p)}}}{{{x.q}}}"


def _coef(c):
    """c as a row coefficient: 1 -> '', -1 -> '-', 3 -> '3', 1/2 -> '\\frac12'"""
    c = sp.Rational(c)
    if c == 1:
        return ""
    if c == -1:
        return "-"
    return ent(c)


def _neg(c):
    """True if a parameter coefficient reads better with its minus pulled out: -k, 1-k = -(k-1)"""
    c = sp.expand(c)
    return sp.Poly(c, *sorted(c.free_symbols, key=str)).LC() < 0


def _sym_coef(c):
    """a parameter coefficient in front of a row name: k -> 'k', k-1 -> '(k-1)'"""
    c = sp.expand(c)
    body = sp.latex(c).replace(" ", "")
    return f"({body})" if c.is_Add else body


def op_tex(kind, i, a=None, b=None):
    """rows 0-based in, 1-based out. swap: op_tex('swap', i, j); scale: op_tex('scale', i, c);
    add: op_tex('add', i, c, j) meaning R_i -> R_i + c R_j"""
    R = lambda k: f"R_{k + 1}"
    if kind == "swap":
        return f"{R(i)}\\leftrightarrow {R(a)}"
    if kind == "scale":
        if sp.sympify(a).free_symbols:
            return f"{R(i)}\\to {_sym_coef(a)}{R(i)}"
        return f"{R(i)}\\to {_coef(a)}{R(i)}"
    if sp.sympify(a).free_symbols:                       # a parameter coefficient: R_2\to R_2-(k-1)R_1
        c = sp.sympify(a)
        neg = _neg(c)
        return f"{R(i)}\\to {R(i)}{'-' if neg else '+'}{_sym_coef(-c if neg else c)}{R(b)}"
    c = sp.Rational(a)
    sign = "+" if c > 0 else "-"
    return f"{R(i)}\\to {R(i)}{sign}{_coef(abs(c))}{R(b)}"


class Elim:
    def __init__(self, rows, nvars):
        self.M = S(rows)
        self.n = nvars
        assert self.M.cols == nvars + 1
        self.states = [(self.M.copy(), "", None)]

    def _check(self, new):
        if not (self.M.free_symbols or new.free_symbols):
            assert new.rref()[0] == self.M.rref()[0], "row operation changed the solution set"

    def _push(self, new, tex, rows):
        self._check(new)
        self.M = new
        self.states.append((new.copy(), tex, rows))
        return self

    def swap(self, i, j):
        assert i != j
        N = self.M.copy()
        N.row_swap(i, j)
        return self._push(N, op_tex("swap", i, j), (i, j))

    def scale(self, i, c, tex=None):
        c = sp.sympify(c)
        assert c != 0
        N = self.M.copy()
        N[i, :] = c * N[i, :]
        N = N.applyfunc(sp.expand)
        return self._push(N, tex or op_tex("scale", i, c), (i,))

    def add(self, i, c, j, tex=None):
        assert i != j and c != 0
        N = self.M.copy()
        N[i, :] = N[i, :] + sp.sympify(c) * N[j, :]
        N = N.applyfunc(sp.expand)
        return self._push(N, tex or op_tex("add", i, c, j), (i,))

    def pivots(self):
        out, last = [], -1
        for i in range(self.M.rows):
            nz = [j for j in range(self.n) if self.M[i, j] != 0]
            if not nz:
                assert all(self.M[k, j] == 0 for k in range(i, self.M.rows) for j in range(self.n)), "zero row not at the bottom"
                break
            assert nz[0] > last, "not echelon"
            last = nz[0]
            out.append((i, nz[0]))
        return out


def aug(pfx, M, nvars, hidden=False, size=46, pivots=(), ops=None, cls="", colw=None, ops_hidden=True, head=None):
    """M: sympy Matrix (exact) or rows of TeX strings. pivots: [(i, j)] get a hidden ring {pfx}-pv-i-j.
    ops: {i: TeX} hidden op tag {pfx}-op-i to the right of row i.
    head: [TeX] variable names drawn above the columns (x, y, z), aligned with them."""
    if isinstance(M, sp.MatrixBase):
        rows = [[ent(M[i, j]) for j in range(M.cols)] for i in range(M.rows)]
    else:
        rows = M
    n, m = len(rows), len(rows[0])
    assert m == nvars + 1
    pv = set(map(tuple, pivots))
    tpl = " ".join(["auto"] * m)
    g = []
    for j in range(m):
        gc = j + 1
        g.append(f'<i id="{pfx}-col-{j}" class="ps-band h" style="grid-row:1/{n + 1};grid-column:{gc}/{gc + 1}"></i>')
    for i in range(n):
        g.append(f'<i id="{pfx}-row-{i}" class="ps-band h" style="grid-row:{i + 1}/{i + 2};grid-column:1/{m + 1}"></i>')
    g.append(f'<i class="ps-bar" style="grid-row:1/{n + 1};grid-column:{nvars + 1}/{nvars + 2}"></i>')   # left edge of the rhs column
    for i in range(n):
        for j in range(m):
            gc = j + 1
            ring = f'<i id="{pfx}-pv-{i}-{j}" class="ps-pv h"></i>' if (i, j) in pv else ""
            g.append(f'<span class="ps-cell" style="grid-row:{i + 1};grid-column:{gc}">'
                     f'<i id="{pfx}-c-{i}-{j}" class="ps-chi h"></i>{ring}<span>${rows[i][j]}$</span></span>')
    for j, h in enumerate(head or ()):
        g.append(f'<span class="ps-head" style="grid-row:1/2;grid-column:{j + 1}/{j + 2}">${h}$</span>')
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


def states(pfx, E, size=46, pivots_last=(), shown_first=False, colw=None):
    """all states of an Elim overlapping in one grid cell; state k has id {pfx}-s{k} (all hidden unless shown_first,
    which shows s0). Each state k>0 carries its op tag (visible with the state) next to the changed row: {pfx}-s{k}-op-i."""
    out = []
    for k, (M, tex, rows) in enumerate(E.states):
        ops = {r: tex for r in (rows or ())} if tex else None
        if tex and rows and len(rows) == 2:                     # a swap: one tag on the first row is enough
            ops = {rows[0]: tex}
        pv = pivots_last if k == len(E.states) - 1 else ()
        hid = not (shown_first and k == 0)
        out.append(aug(f"{pfx}-s{k}", M, E.n, hidden=hid, size=size, pivots=pv, ops=ops, cls="ps-layer", colw=colw, ops_hidden=False))
    return f'<div class="ps-stack" id="{pfx}">{"".join(out)}</div>'


def eqs(pfx, lines, size=44, hidden=True):
    """a system of equations, each line its own id {pfx}-k, with a left brace"""
    rows = "".join(f'<div id="{pfx}-{k}" class="ps-eq{" h" if hidden else ""}">${t}$</div>' for k, t in enumerate(lines))
    return f'<div class="ps-sys" id="{pfx}" dir="ltr" style="font-size:{size}px">{rows}</div>'


def cases(pfx, rows, size=34, hidden=True):
    """a classification table, one row per case: rows = [(condition TeX, verdict html, kind)] with kind in
    'one' (unique), 'none' (no solution), 'inf' (infinitely many), '' (neutral). Row k has id {pfx}-k (hidden unless
    hidden=False); the whole block is {pfx}. Plain flow layout (no absolute items)."""
    out = []
    for k, (cond, verdict, kind) in enumerate(rows):
        h = " h" if hidden else ""
        out.append(f'<div id="{pfx}-{k}" class="ps-case{h}"><span class="ps-cond" dir="ltr">${cond}$</span>'
                   f'<span class="ps-verd ps-{kind or "neu"}">{verdict}</span></div>')
    return f'<div id="{pfx}" class="ps-cases" style="font-size:{size}px">{"".join(out)}</div>'
