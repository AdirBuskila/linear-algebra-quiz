# -*- coding: utf-8 -*-
"""Helpers for the determinants videos (T01..T08). No CSS of its own: the stage pieces are w_diagonalization's
mat / row / col (class dg-; kind="d" draws determinant bars).

Exact algebra (sympy):
  sub(M, i, j)             M with row i and column j deleted (0-based)
  minor(M, i, j)           det sub(M, i, j)
  cof(M, i, j)             (-1)^(i+j) minor(M, i, j)
  expand_row(M, i)         [(a_ij, sign, minor)] for row i; asserts sum a_ij*sign*minor == det M
  expand_col(M, j)         the same along column j
  sgn(i, j)                "+" or "-" (the checkerboard)
Stage pieces:
  signs(pfx, n, ...)       the n x n checkerboard of signs as a dg matrix (ids as in dg.mat)
"""
import sympy as sp
import w_diagonalization as dg

S = sp.Matrix


def sub(M, i, j):
    M = S(M)
    return M.minor_submatrix(i, j)


def minor(M, i, j):
    return sp.expand(sub(M, i, j).det())


def cof(M, i, j):
    return (-1) ** (i + j) * minor(M, i, j)


def sgn(i, j):
    return "+" if (i + j) % 2 == 0 else "-"


def expand_row(M, i):
    M = S(M)
    out = [(M[i, j], (-1) ** (i + j), minor(M, i, j)) for j in range(M.cols)]
    assert sp.expand(sum(a * s * m for a, s, m in out) - M.det()) == 0
    return out


def expand_col(M, j):
    M = S(M)
    out = [(M[i, j], (-1) ** (i + j), minor(M, i, j)) for i in range(M.rows)]
    assert sp.expand(sum(a * s * m for a, s, m in out) - M.det()) == 0
    return out


def signs(pfx, n, size=40, hidden=False, gap=30):
    return dg.mat(pfx, [[sgn(i, j) for j in range(n)] for i in range(n)], size=size, hidden=hidden, gap=gap, tex=True)
