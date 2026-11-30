# -*- coding: utf-8 -*-
"""sympy checks of the guided course `vectors_complex`.  Run: PYTHONUTF8=1 py tools/verify/needhelp/vectors_complex/check.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from _load import Course
import sympy as sp
from sympy import Matrix as M, I, sqrt, Rational as R, pi, symbols, solve, expand, Abs, conjugate, arg, simplify

C = Course("vectors_complex")
u, v = M([2, -1, 3]), M([1, 4, -2])
C.numeric("C01-Q1", (3*u - 2*v)[1])
C.numeric("C01-Q2", M([2, -1, 2, 4]).norm())
w = M([3, 0, -4]); unit = w / w.norm()
C.mcq("C01-Q3", {"a": (r"\frac35", unit == M([R(3,5), 0, -R(4,5)])), "b": ("25", unit == w / 25),
                 "c": (r"\frac13", unit == M([R(1,3), 0, -R(1,4)])), "d": (r"\frac37", unit == w / 7)})
a, b = symbols("a b")
C.numeric("C01-Q4", solve([a + 3*b - 7, 2*a + b - 4], [a, b])[b])
s = (M([1, 0]) + M([0, 1])).norm()
C.mcq("C01-Q5", {"a": (r"\sqrt2", s == sqrt(2)), "b": ("$2$", s == 2), "c": ("$1$", s == 1), "d": ("$0$", s == 0)})

C.numeric("C02-Q1", M([2, -1, 3]).dot(M([1, 4, 2])))
k = symbols("k")
sol = solve(M([k, 2, -1]).dot(M([3, k, 4])), k); C.ok(len(sol) == 1, "C02-Q2 unique"); C.numeric("C02-Q2", sol[0])
x, y = M([1, 1, 0]), M([0, 1, 1]); ang = sp.acos(x.dot(y) / (x.norm() * y.norm()))
C.mcq("C02-Q3", {"a": ("60", ang == pi/3), "b": ("30", ang == pi/6), "c": ("45", ang == pi/4), "d": ("90", ang == pi/2)})
# C02-Q4: cos(theta) has the sign of u.v (norms > 0): negative -> obtuse; check on a sample
s1 = M([1, 0]).dot(M([-1, 1])); th = sp.acos(s1 / (M([1, 0]).norm() * M([-1, 1]).norm()))
C.mcq("C02-Q4", {"a": ("קהה", bool(th > pi/2 and th < pi)), "b": ("חדה", False), "c": ("בדיוק", False), "d": ("אי אפשר", False)})

cr = M([1, 2, 0]).cross(M([0, 1, 3]))
C.mcq("C03-Q1", {"a": ("(6,-3,1)", cr == M([6, -3, 1])), "b": ("(-6,3,-1)", cr == M([-6, 3, -1])),
                 "c": ("(6,3,1)", cr == M([6, 3, 1])), "d": ("(0,2,0)", cr == M([0, 2, 0]))})
C.numeric("C03-Q2", M([1, 1, 0]).cross(M([1, -1, 0])).norm())
p, q = M([1, 0, 0]), M([2, 0, 0]); e1, e2 = M([1, 0, 0]), M([0, 1, 0])
C.mcq("C03-Q3", {"a": ("מקבילים", p.cross(q) == M([0, 0, 0])), "b": ("ניצבים", e1.cross(e2) == M([0, 0, 0])),
                 "c": ("אורך", e1.cross(e2) == M([0, 0, 0])), "d": (r"\cdot", e1.cross(e2) == M([0, 0, 0]))})
uu, vv = M([1, 2, 3]), M([4, 5, 6]); C.ok(uu.cross(vv) == M([-3, 6, -3]), "lesson cross example")
C.numeric("C03-Q4", uu.cross(vv).dot(uu))

z = expand((3 - 2*I) * (1 + 4*I))
C.mcq("C04-Q1", {"a": ("11+10i", z == 11 + 10*I), "b": ("-5+10i", z == -5 + 10*I), "c": ("3-8i", z == 3 - 8*I), "d": ("11-10i", z == 11 - 10*I)})
C.numeric("C04-Q2", sp.im(simplify((2 + I) / (1 - I))))
p = I**2027
C.mcq("C04-Q3", {"a": ("$-i$", p == -I), "b": ("$i$", p == I), "c": ("$-1$", p == -1), "d": ("$1$", p == 1)})
c = conjugate(expand((1 + I)**2))
C.mcq("C04-Q4", {"a": ("$-2i$", c == -2*I), "b": ("$2i$", c == 2*I), "c": ("$2$", c == 2), "d": ("$-2$", c == -2)})
ar, br = symbols("ar br", real=True); zz = ar + I*br
sol = solve([sp.re(expand(zz + 2*conjugate(zz))) - 6, sp.im(expand(zz + 2*conjugate(zz))) + 1], [ar, br], dict=True)
C.ok(len(sol) == 1, "C04-Q5 unique"); C.numeric("C04-Q5", sol[0][ar])
C.ok(simplify((7 - I)/(3 + I)) == 2 - I and expand((2+3*I)*(1-I)) == 5 + I, "C04 lesson examples")

C.numeric("C05-Q1", Abs(expand((3 + 4*I) * (4 - 3*I))))
zb = expand((2 - 3*I) * (2 + 3*I))
C.mcq("C05-Q2", {"a": ("$13$", zb == 13), "b": ("$-5$", zb == -5), "c": ("4+9i", zb == 4 + 9*I), "d": ("13i", zb == 13*I)})
# C05-Q3: |z-(1+i)|=2 -> center (1,1) radius 2: test points
pts = [1 + I + 2, 1 + I + 2*I, 1 + I - 2]
on = lambda c0, r: all(sp.simplify(Abs(t - c0) - r) == 0 for t in pts)
C.mcq("C05-Q3", {"a": ("(1,1)$ ורדיוסו $2", on(1 + I, 2)), "b": ("(-1,-1)", on(-1 - I, 2)), "c": ("ורדיוסו $4", on(1 + I, 4)), "d": ("ישר", False)})
t = 3 + 5*I
C.mcq("C05-Q4", {"a": ("הממשי", conjugate(t) == 3 - 5*I), "b": ("המדומה", conjugate(t) == -3 + 5*I),
                 "c": ("לראשית", conjugate(t) == -t), "d": ("y=x", conjugate(t) == 5 + 3*I)})
C.numeric("C05-Q5", Abs((1 + 2*I) - (4 - 2*I)))
C.ok(Abs(3 - 4*I) == 5 and Abs(expand((1 + I)**4)) == 4, "C05 lesson examples")

zz = symbols("z"); r = set(solve(zz**2 + 4*zz + 13, zz))
C.mcq("C06-Q1", {"a": (r"-2\pm3i", r == {-2 + 3*I, -2 - 3*I}), "b": (r"2\pm3i", r == {2 + 3*I, 2 - 3*I}),
                 "c": (r"-2\pm3$", r == {1, -5}), "d": (r"-4\pm6i", r == {-4 + 6*I, -4 - 6*I})})
sq = lambda cand: expand(cand**2) == 3 + 4*I
C.mcq("C06-Q2", {"a": ("(2+i)", sq(2 + I)), "b": ("(2-i)", sq(2 - I)), "c": ("(1+2i)", sq(1 + 2*I)), "d": (r"\sqrt3", sq(sqrt(3) + 2*I))})
xr, yr = symbols("xr yr", real=True)
sols = solve([xr**2 - yr**2 + 5, 2*xr*yr - 12], [xr, yr], dict=True)
x2 = {s[xr]**2 for s in sols}; C.ok(len(x2) == 1, "C06-Q3 unique x^2"); C.numeric("C06-Q3", x2.pop())
C.ok(expand((4 - 3*I)**2) == 7 - 24*I and set(solve(zz**2 + 2*zz + 2, zz)) == {-1 + I, -1 - I}, "C06 lesson examples")

w = -1 + I
C.ok(Abs(w) == sqrt(2) and arg(w) == 3*pi/4, "C07-Q1 polar")
C.mcq("C07-Q1", {"a": (r"\sqrt2\,\mathrm{cis}\frac{3\pi}{4}", True), "b": (r"-\frac{\pi}{4}", arg(w) == -pi/4),
                 "c": (r"2\,\mathrm{cis}", Abs(w) == 2), "d": (r"\mathrm{cis}\frac{\pi}{4}", arg(w) == pi/4)})
p8 = expand((1 + I)**8)
C.mcq("C07-Q2", {"a": ("$16$", p8 == 16), "b": ("16i", p8 == 16*I), "c": ("$-16$", p8 == -16), "d": ("$8$", p8 == 8)})
C.numeric("C07-Q3", len(set(sp.nroots(sp.Poly(zz**6 - (1 - I), zz), n=30))))
C.numeric("C07-Q4", sp.Abs(sp.nroots(sp.Poly(zz**4 - 16*I, zz))[0]).round(12))
C.ok(set(solve(zz**3 + 8, zz)) == {-2, 1 + sqrt(3)*I, 1 - sqrt(3)*I}, "C07 lesson example z^3=-8")
C.done("vectors_complex")
