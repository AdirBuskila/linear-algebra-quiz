# -*- coding: utf-8 -*-
"""sympy checks of the guided course `matrix_inverse`.  Run: PYTHONUTF8=1 py tools/verify/needhelp/matrix_inverse/check.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _load import Course
import sympy as sp
from sympy import Matrix as M, eye, zeros, Rational as R, MatrixSymbol, symbols

C = Course("matrix_inverse")
rnd = lambda n, seed: sp.randMatrix(n, n, -4, 4, seed=seed)

A23, B34 = sp.ones(2, 3), sp.ones(3, 4)
C.mcq("C01-Q1", {"a": (r"2\times4", (A23*B34).shape == (2, 4)), "b": (r"3\times3", (A23*B34).shape == (3, 3)),
                 "c": (r"4\times2", (A23*B34).shape == (4, 2)), "d": ("לא מוגדרת", False)})
C.numeric("C01-Q2", (M([[1, 2], [3, -1]]) * M([[2, 0], [1, 5]]))[1, 0])
N = M([[0, 1], [0, 0]])
C.mcq("C01-Q3", {"a": (r"0&0\\0&0", N**2 == zeros(2)), "b": (r"0&1\\0&0", N**2 == N), "c": (r"1&0\\0&1", N**2 == eye(2)), "d": (r"0&0\\0&1", N**2 == M([[0, 0], [0, 1]]))})
X, Y = rnd(3, 1), rnd(3, 2); S = (X + Y)**2
C.ok(X*Y != Y*X, "sample non-commuting")
C.mcq("C01-Q4", {"a": ("AB+BA", S == X**2 + X*Y + Y*X + Y**2), "b": ("2AB", S == X**2 + 2*X*Y + Y**2), "c": ("$A^2+B^2$", S == X**2 + Y**2), "d": ("2BA", S == X**2 + 2*Y*X + Y**2)})
C.ok(M([[1, 2], [3, 4]]) * M([[0, 1], [1, 0]]) == M([[2, 1], [4, 3]]), "C01 lesson AB")

C.numeric("C02-Q1", (M([[1, 2], [3, 4]]) * M([[2, 0], [1, 1]])).trace())
P, Q = sp.randMatrix(2, 3, -4, 4, seed=5), sp.randMatrix(3, 4, -4, 4, seed=6)
C.mcq("C02-Q2", {"a": ("B^TA^T", (P*Q).T == Q.T*P.T), "b": ("A^TB^T", False), "c": ("$BA$", False), "d": ("$AB$", False)})
C.ok(P.T.shape[1] != Q.T.shape[0], "A^T B^T undefined in the cited example")
anti = lambda m: m.T == -m
C.mcq("C02-Q3", {"a": (r"0&2\\-2&0", anti(M([[0, 2], [-2, 0]]))), "b": (r"1&2\\-2&1", anti(M([[1, 2], [-2, 1]]))),
                 "c": (r"0&2\\2&0", anti(M([[0, 2], [2, 0]]))), "d": (r"0&-2\\-2&0", anti(M([[0, -2], [-2, 0]])))})

Z = M([[2, 1], [5, 3]]); Zi = Z.inv()
C.mcq("C03-Q1", {"a": (r"3&-1\\-5&2", Zi == M([[3, -1], [-5, 2]])), "b": (r"2&-1\\-5&3", Zi == M([[2, -1], [-5, 3]])),
                 "c": (r"-3&1\\5&-2", Zi == M([[-3, 1], [5, -2]])), "d": (r"\frac12", Zi == M([[R(1, 2), 1], [R(1, 5), R(1, 3)]]))})
A, B = rnd(3, 11), rnd(3, 12); C.ok(A.det() != 0 and B.det() != 0, "samples invertible"); Cc = rnd(3, 13)
C.mcq("C03-Q2", {"a": ("B^{-1}A^{-1}", (A*B).inv() == B.inv()*A.inv()), "b": ("A^{-1}B^{-1}", (A*B).inv() == A.inv()*B.inv()),
                 "c": ("$BA$", (A*B).inv() == B*A), "d": ("A^{-1}+B^{-1}", (A*B).inv() == A.inv() + B.inv())})
Xs = A.inv()*Cc*B.inv(); C.ok(A*Xs*B == Cc, "C03-Q3 solution")
C.mcq("C03-Q3", {"a": ("A^{-1}CB^{-1}", True), "b": ("CA^{-1}B^{-1}", A*(Cc*A.inv()*B.inv())*B == Cc),
                 "c": ("A^{-1}B^{-1}C", A*(A.inv()*B.inv()*Cc)*B == Cc), "d": ("B^{-1}CA^{-1}", A*(B.inv()*Cc*A.inv())*B == Cc)})

# C04-Q1: a matrix satisfying A^2+2A-3I=0, e.g. diag(1,-3) (roots of x^2+2x-3)
D = sp.diag(1, -3); C.ok(D**2 + 2*D - 3*eye(2) == zeros(2), "sample satisfies")
C.mcq("C04-Q1", {"a": (r"$\frac13(A+2I)$", D.inv() == R(1, 3)*(D + 2*eye(2))), "b": (r"-\frac13", D.inv() == -R(1, 3)*(D + 2*eye(2))),
                 "c": ("(A-2I)", D.inv() == R(1, 3)*(D - 2*eye(2))), "d": ("$A+2I$", D.inv() == D + 2*eye(2))})
E = M([[1, 0], [0, 0]]); C.ok(E**2 == E and E.det() == 0, "C04-Q2 example idempotent singular")
C.mcq("C04-Q2", {"a": ("היינו מקבלים", True), "b": ("A^{-1}=A", False), "c": (r"A\neq0", False), "d": ("אי אפשר", False)})

E1 = M([[1, 0, 0], [0, 1, 0], [-2, 0, 1]]); T = rnd(3, 21)
r = T.copy(); r[2, :] = r[2, :] - 2*r[0, :]
C.mcq("C05-Q1", {"a": (r"-2&0&1", E1*T == r), "b": (r"1&0&-2", M([[1, 0, -2], [0, 1, 0], [0, 0, 1]])*T == r),
                 "c": (r"2&0&1", M([[1, 0, 0], [0, 1, 0], [2, 0, 1]])*T == r), "d": (r"-2&0&0", sp.diag(-2, 1, 1)*T == r)})
Ei = M([[1, 0], [3, 1]]).inv()
C.mcq("C05-Q2", {"a": (r"1&0\\-3&1", Ei == M([[1, 0], [-3, 1]])), "b": (r"1&-3\\0&1", Ei == M([[1, -3], [0, 1]])),
                 "c": (r"\frac13", Ei == M([[1, 0], [R(1, 3), 1]])), "d": (r"1&0\\3&1", Ei == M([[1, 0], [3, 1]]))})
Sw = M([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
rows12 = T.copy(); rows12.row_swap(0, 1); cols12 = T.copy(); cols12.col_swap(0, 1); rows13 = T.copy(); rows13.row_swap(0, 2)
C.mcq("C05-Q3", {"a": ("השורה הראשונה והשנייה", Sw*T == rows12), "b": ("העמודה", Sw*T == cols12),
                 "c": ("והשלישית", Sw*T == rows13), "d": ("משחלף", Sw*T == T.T)})
C.ok(T*Sw == cols12, "AE swaps columns")
C.numeric("C05-Q4", sp.diag(1, 5, 1).inv()[1, 1])
C.ok(M([[1, 0, 0], [0, 1, 0], [2, 0, 1]]).inv() == M([[1, 0, 0], [0, 1, 0], [-2, 0, 1]]), "C05 lesson")

A0 = M([[1, 2], [3, 7]]); C.ok(A0.inv() == M([[7, -2], [-3, 1]]), "C06 lesson / Q1 inverse")
aug = A0.row_join(eye(2)); aug[1, :] = aug[1, :] - 3*aug[0, :]; C.ok(list(aug[1, :]) == [0, 1, -3, 1], "C06-Q1 line 2")
aug[0, :] = aug[0, :] - 2*aug[1, :]; C.ok(list(aug[0, :]) == [1, 0, 7, -2], "C06-Q1 line 3")
C.ok(C.q["C06-Q1"]["step"]["type"] == "order", "C06-Q1 order"); C.checked.add("C06-Q1")
Sg = M([[1, 2, 3], [2, 4, 6], [1, 0, 1]]); C.ok(Sg.det() == 0 and Sg.rref()[0][2, :] == zeros(1, 3), "zero row <-> singular sample")
C.mcq("C06-Q2", {"a": ("אינה הפיכה", True), "b": ("מכילה שורת אפסים", False), "c": ("להחליף שורות", False), "d": ("$A=0$", False)})
C.numeric("C06-Q3", M([[1, 0, 0], [2, 1, 0], [0, 0, 1]]).inv()[1, 0])

e1, e2 = M([[1, 0], [-3, 1]]), M([[1, -2], [0, 1]])
C.ok(e2*e1*A0 == eye(2), "E2E1A = I")
C.mcq("C07-Q1", {"a": ("$E_2E_1$", e2*e1 == A0.inv()), "b": ("$E_1E_2$", e1*e2 == A0.inv()),
                 "c": ("E_1^{-1}E_2^{-1}", e1.inv()*e2.inv() == A0.inv()), "d": ("E_2^{-1}E_1^{-1}", e2.inv()*e1.inv() == A0.inv())})
C.mcq("C07-Q2", {"a": ("A=E_1^{-1}E_2^{-1}", e1.inv()*e2.inv() == A0), "b": ("A=E_2^{-1}E_1^{-1}", e2.inv()*e1.inv() == A0),
                 "c": ("A=E_2E_1", e2*e1 == A0), "d": ("A=E_1E_2", e1*e2 == A0)})
C.numeric("C07-Q3", (e2*e1)[0, 0])
C.done("matrix_inverse")
