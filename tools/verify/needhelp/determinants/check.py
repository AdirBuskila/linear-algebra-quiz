# -*- coding: utf-8 -*-
"""sympy checks of the guided course `determinants`.  Run: PYTHONUTF8=1 py tools/verify/needhelp/determinants/check.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _load import Course
import sympy as sp
from sympy import Matrix as M, eye, zeros, Rational as R, symbols, solve, factor

C = Course("determinants")
rnd = lambda n, seed: sp.randMatrix(n, n, -4, 4, seed=seed)

# lesson example + C01
L = M([[1, 2, 3], [0, 4, 5], [1, 0, 6]]); C.ok(L.det() == 22, "C01 lesson example")
C.numeric("C01-Q1", M([[3, -2], [4, 5]]).det())
C.numeric("C01-Q2", M([[2, 1, 0], [1, 3, 1], [0, 1, 4]]).det())
A = rnd(3, 3)
C.mcq("C01-Q3", {"a": ("C_{23}=-M_{23}", A.cofactor(1, 2) == -A.minor(1, 2)), "b": ("C_{23}=M_{23}$", A.cofactor(1, 2) == A.minor(1, 2)),
                 "c": ("M_{32}", A.cofactor(1, 2) == A.minor(2, 1)), "d": ("a_{23}M_{23}", A.cofactor(1, 2) == A[1, 2] * A.minor(1, 2))})
C.numeric("C01-Q4", M([[1, 2, 3], [4, 5, 6], [7, 8, 10]]).minor(0, 1))
s = C.q["C01-Q5"]["step"]; C.ok(s["type"] == "findbug" and s["bugIndex"] == 1, "C01-Q5 findbug index")
C.ok(1*(4*6 - 5*0) + 2*(0*6 - 5*1) + 3*(0*0 - 4*1) == 2 != L.det(), "C01-Q5 buggy line gives 2, true det 22")
C.ok(24 - 10 - 12 == 2, "C01-Q5 later lines follow the bug"); C.checked.add("C01-Q5")

C.ok(M([[1, 5, 2], [0, 3, 0], [4, 7, 1]]).det() == -21, "C02 lesson example")
C.numeric("C02-Q1", M([[2, 7, -1], [0, -3, 4], [0, 0, 5]]).det())
C.numeric("C02-Q2", M([[2, 9, 1], [0, 0, 3], [1, 4, 2]]).det())
C.numeric("C02-Q3", M([[1, 2, 0, 3], [0, 2, 0, 1], [4, 1, 5, 2], [0, 0, 0, 2]]).det())
Z = rnd(3, 4); Z[:, 1] = zeros(3, 1)
C.mcq("C02-Q4", {"a": (r"\det A=0", Z.det() == 0), "b": (r"\det A=1", Z.det() == 1), "c": ("אי אפשר", False), "d": ("מכפלת האלכסון", False)})

C.ok(M([[0, 2, 4], [1, 1, 1], [2, 3, 5]]).det() == -2, "C03 lesson example")
X = M([[2, 0, 0], [0, 2, 0], [0, 0, 1]]); C.ok(X.det() == 4, "sample det 4")
Xs = X.copy(); Xs.row_swap(0, 2)
C.mcq("C03-Q1", {"a": ("$-4$", Xs.det() == -4), "b": ("$4$", Xs.det() == 4), "c": ("$0$", Xs.det() == 0), "d": ("frac14", Xs.det() == R(1, 4))})
C.numeric("C03-Q2", (2 * sp.diag(3, 1, 1, 1)).det())
Y = sp.diag(5, 1, 1); Y[1, :] = Y[1, :] + 7 * Y[0, :]; Y[2, :] = 2 * Y[2, :]
C.numeric("C03-Q3", Y.det())
P = M([[1, 2, 3], [2, 4, 6], [5, 1, 7]]); d = P.det()
C.mcq("C03-Q4", {"a": ("$0$", d == 0), "b": ("$-2$", d == -2), "c": ("$14$", d == 14), "d": ("$2$", d == 2)})
C.numeric("C03-Q5", M([[1, 2, 1], [2, 5, 3], [1, 4, 4]]).det())

# C04
A3, B3 = sp.diag(2, 1, 1), sp.diag(-1, 1, 1)
C.ok((2 * A3.inv() * B3.T * A3**2).det() == -16, "C04 lesson example")
C.numeric("C04-Q1", (A3**2 * B3.inv()).det())
I2 = eye(2)
C.ok((I2 + I2).det() == 4 and (I2 + (-I2)).det() == 0 and (-I2).det() == 1, "C04-Q2 two examples differ")
C.mcq("C04-Q2", {"a": ("לא נקבעת", True), "b": ("=2$", False), "c": ("=1$", False), "d": ("=4$", False)})

a, k = symbols("a k")
r = set(solve(M([[a, 2], [2, a]]).det(), a)); C.ok(r == {2, -2}, "C05-Q1 roots")
C.mcq("C05-Q1", {"a": (r"a\neq\pm2", r == {2, -2}), "b": (r"a\neq2$", r == {2}), "c": (r"a\neq0", r == {0}), "d": (r"a=\pm2", False)})
r = solve(M([[1, 2, 0], [0, 1, k], [1, 0, 2]]).det(), k); C.ok(len(r) == 1, "C05-Q2 unique"); C.numeric("C05-Q2", r[0])
C.ok(factor(M([[1, 1, 1], [1, a, 1], [1, 1, a]]).det()) == (a - 1)**2, "C05 lesson example")

Q = M([[4, 1], [2, 3]]); adj = Q.adjugate()
C.mcq("C06-Q1", {"a": (r"3&-1\\-2&4", adj == M([[3, -1], [-2, 4]])), "b": (r"3&-2\\-1&4", adj == M([[3, -2], [-1, 4]])),
                 "c": (r"\frac{3}{10}", adj == Q.inv()), "d": (r"3&1\\2&4", adj == M([[3, 1], [2, 4]]))})
G = M([[2, 1, 0], [1, 1, 0], [0, 0, 1]]); C.ok(G.det() == 1 and G.inv() == M([[1, -1, 0], [-1, 2, 0], [0, 0, 1]]) and G.inv()[0, 1] == -1, "C06 lesson + Q2 check line")
C.numeric("C06-Q2", G.inv()[1, 1])
H = rnd(3, 9)
C.mcq("C06-Q3", {"a": ("$C_{31}$", H.adjugate()[0, 2] == H.cofactor(2, 0)), "b": ("$C_{13}$", H.adjugate()[0, 2] == H.cofactor(0, 2)),
                 "c": ("M_{31}", False), "d": ("a_{31}", H.adjugate()[0, 2] == H[2, 0])})
C.ok(H.adjugate()[0, 2] != H.cofactor(0, 2), "sample distinguishes C31 from C13")
C.numeric("C06-Q4", sp.diag(3, 1, 1).adjugate().det())

C.ok((-eye(3)).det() == -1, "C07 det(-I3)")
C.mcq("C07-Q1", {"a": ("(\\det A)^2=-1", True), "b": ("A=-I", ((-eye(3))**2) == -eye(3)), "c": ("אנטי-סימטרית", False), "d": (r"\det A=0", False)})
C.done("determinants")
