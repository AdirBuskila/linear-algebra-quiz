# -*- coding: utf-8 -*-
"""V03 · מכפלה וקטורית במרחב — video script (build: tools/video/vid.py V03).

Source: courses/vectors_complex/C03.js (lesson + goal). Exam anchor: 20A-A-Q1c (for k=2, the plane through (1,1,1)
perpendicular to x-2y+z+5=0 and 2x-y+2z-2=0): an open part that no guided quiz uses. Its traps are the bank's own
pitfalls (taking n1+n2 as the normal; the minus sign of the middle component).
Avoided on purpose: every C03 quiz item ((1,2,0)x(0,1,3); the area of (1,1,0),(1,-1,0); "u x v = 0 means ?";
(u x v).u for (1,2,3),(4,5,6); 20B-A-Q1c, the "no cancellation" proof question, so the video neither states nor
disproves cancellation and never says what u x v = 0 implies for two vectors) and the lesson's (1,2,3)x(4,5,6).
Worked example is new: (2,1,-1) x (1,3,2) = (5,-5,5), checked perpendicular to both, area 5*sqrt3, and the reversed
order giving (-5,5,-5).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_vectors_complex as w

V = sp.Matrix

# ---------------------------------------------------------------- worked example
u, v = V([2, 1, -1]), V([1, 3, 2])
c = w.cross(u, v)
assert c == V([1 * 2 - (-1) * 3, (-1) * 1 - 2 * 2, 2 * 3 - 1 * 1]) == V([5, -5, 5])
assert u.dot(c) == 10 - 5 - 5 == 0 and v.dot(c) == 5 - 15 + 10 == 0
assert c.norm() == 5 * sp.sqrt(3)
assert w.cross(v, u) == -c == V([-5, 5, -5])
assert w.cross(u, u) == V([0, 0, 0])
# the area really is |u||v| sin(theta)
cos = u.dot(v) / (u.norm() * v.norm())
assert sp.simplify(u.norm() * v.norm() * sp.sqrt(1 - cos**2) - c.norm()) == 0

# ---------------------------------------------------------------- exam 20A-A-Q1c
Q = BANK["20A-A-Q1c"]
assert Q["contextId"] == "20A-A-c1" and Q.get("correctId") is None and "(1,1,1)" in Q["question"]
n1, n2 = V([1, -2, 1]), V([2, -1, 2])                  # pi_2 with k=2: 2x - y + 2z - 2 = 0
N = w.cross(n1, n2)
assert N == V([(-2) * 2 - 1 * (-1), 1 * 2 - 1 * 2, 1 * (-1) - (-2) * 2]) == V([-3, 0, 3])
assert N == -3 * V([1, 0, -1])
Nn = V([1, 0, -1])
assert Nn.dot(n1) == 0 and Nn.dot(n2) == 0
x, y, z = sp.symbols("x y z")
plane = sp.expand(Nn.dot(V([x - 1, y - 1, z - 1])))
assert plane == x - z
assert "x-z=0" in Q["solution"].replace(" ", "")
# the trap: n1 + n2 is not perpendicular to n1 (nor to n2)
assert (n1 + n2).dot(n1) != 0 and (n1 + n2).dot(n2) != 0 and (n1 + n2) == V([3, -3, 3])
# the middle-sign trap: (n1_1 n2_3 - n1_3 n2_1) would give 0 here too, but in the example it flips the sign
assert u[0] * v[2] - u[2] * v[0] == 5 and c[1] == -5

# ---------------------------------------------------------------- stage pieces
FORM = (r"\vec u\times\vec v=\left(u_2v_3-u_3v_2,\ \ u_3v_1-u_1v_3,\ \ u_1v_2-u_2v_1\right)")
WX = w.lines("wx", [r"\vec u=(2,1,-1),\quad \vec v=(1,3,2)",
                    r"1\cdot2-(-1)\cdot3=5",
                    r"(-1)\cdot1-2\cdot2=-5",
                    r"2\cdot3-1\cdot1=5",
                    r"\vec u\times\vec v=(5,-5,5)"], size=44, gap=24)
CK = w.lines("ck", [r"(5,-5,5)\cdot(2,1,-1)=10-5-5=0",
                    r"(5,-5,5)\cdot(1,3,2)=5-15+10=0",
                    r"\|(5,-5,5)\|=\sqrt{75}=5\sqrt3",
                    r"\vec v\times\vec u=(-5,5,-5)"], size=44, gap=30)
EX = w.lines("xl", [r"\vec n_1=(1,-2,1),\quad \vec n_2=(2,-1,2)",
                    r"(-2)\cdot2-1\cdot(-1)=-3",
                    r"1\cdot2-1\cdot2=0",
                    r"1\cdot(-1)-(-2)\cdot2=3",
                    r"\vec N=(-3,0,3)=-3\,(1,0,-1)",
                    r"(x-1)-(z-1)=0\ \Rightarrow\ x-z=0"], size=40, gap=22)

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>נתונים המישורים '
        '<div dir="ltr" style="text-align:center;margin:8px 0">$\\pi_1:\\ x-2y+z+5=0$<br>$\\pi_2:\\ kx-y+kz-2=0$</div>'
        'עבור $k=2$ מצאו מישור שמאונך ל-$\\pi_1$ ול-$\\pi_2$ ועובר דרך הנקודה $(1,1,1)$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את המכפלה הווקטורית: פעולה שקיימת רק במרחב, והתוצאה שלה היא וקטור."),
    P("נראה שהיא ניצבת לשני הגורמים, שהאורך שלה הוא שטח, ושהסדר חשוב."),
    P("ובסוף נמצא איתה מישור ממבחן, שמאונך לשני מישורים נתונים.", hold=0.4),
], stage='<div class="kicker">V03 · וקטורים ומספרים מרוכבים</div><h1>מכפלה וקטורית במרחב</h1>'
         '<p>לחשב מכפלה וקטורית, ולהשתמש בה לניצבות ולשטח.</p>',
   layout="title")

calc = Scene("calc", "חישוב", [
    P("המכפלה הווקטורית של שני וקטורים במרחב היא וקטור עם שלושה רכיבים, לפי הנוסחה הזו.", do=show("f-1")),
    P("כל רכיב נבנה משני הרכיבים **האחרים**: הרכיב הראשון משתמש בשני ובשלישי, וכן הלאה.", do=show("f-2")),
    P("נחשב עבור $\\vec u=(2,1,-1)$ ו-$\\vec v=(1,3,2)$.",
      say="נחשב עבור יוּ, שתיים אחת מינוס אחת, ווִי, אחת שלוש שתיים.", do=show("wx-0")),
    P("הרכיב הראשון: אחת כפול שתיים, פחות מינוס אחת כפול שלוש. שתיים ועוד שלוש, חמש.", do=show("wx-1")),
    P("השני: מינוס אחת כפול אחת, פחות שתיים כפול שתיים. מינוס אחת פחות ארבע, מינוס חמש.",
      do=show("wx-2", "f-t")),
    P("השלישי: שתיים כפול שלוש, פחות אחת כפול אחת. שש פחות אחת, חמש.", do=show("wx-3")),
    P("והתוצאה: חמש, מינוס חמש, חמש.", do=show("wx-4"), hold=0.4),
], stage=f'<div class="vc-col">{WX}</div>',
   panel=st.card("f-1", "rule", f"<div dir='ltr' style='font-size:27px'>${FORM}$</div>")
         + st.card("f-2", "plain", "רכיב $1$: מרכיבים $2,3$ · רכיב $2$: מרכיבים $3,1$ · רכיב $3$: מרכיבים $1,2$")
         + st.card("f-t", "trap", "⚠️ ברכיב האמצעי הסדר הוא $u_3v_1-u_1v_3$: קל לטעות בסימן"))

props = Scene("props", "תכונות", [
    P("למה זה שימושי? כי התוצאה **ניצבת** לשני הווקטורים. נבדוק במכפלה סקלרית.", do=show("p-1")),
    P("עם הראשון: עשר פחות חמש פחות חמש, אפס.", do=show("ck-0")),
    P("ועם השני: חמש פחות חמש עשרה ועוד עשר, גם אפס. זו גם בדיקה טובה לחישוב.", do=show("ck-1")),
    P("האורך של המכפלה הווקטורית הוא השטח של המקבילית ששני הווקטורים פורשים.", do=show("p-2")),
    P("כאן: שורש של עשרים וחמש כפול שלוש, כלומר חמש שורש שלוש.", do=show("ck-2")),
    P("והסדר חשוב: אם מחליפים את הסדר, כל הסימנים מתהפכים.", do=show("ck-3", "p-3")),
    P("ומכפלה של וקטור בעצמו היא וקטור האפס: כל רכיב הוא הפרש של שני דברים שווים.", do=show("p-4"),
      hold=0.4),
], stage=f'<div class="vc-col">{CK}</div>',
   panel=st.card("p-1", "rule", "🔑 $\\vec u\\times\\vec v$ ניצב ל-$\\vec u$ ול-$\\vec v$")
         + st.card("p-2", "rule", "🔑 $\\|\\vec u\\times\\vec v\\|$ = שטח המקבילית")
         + st.card("p-3", "trap", "⚠️ $\\vec v\\times\\vec u=-\\left(\\vec u\\times\\vec v\\right)$")
         + st.card("p-4", "plain", "$\\vec u\\times\\vec u=\\vec 0$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: עבור $k=2$, מחפשים מישור שמאונך לשני המישורים, ועובר דרך הנקודה אחת אחת אחת.",
      say="שאלה ממבחן: עבור קֵיי שווה שתיים, מחפשים מישור שמאונך לשני המישורים, ועובר דרך הנקודה אחת אחת אחת."),
    P("הנורמלים, מהמקדמים: אחת מינוס שתיים אחת, ושתיים מינוס אחת שתיים.", do=show("xl-0")),
    P("מישור שמאונך לשני המישורים: הנורמל שלו ניצב לשני הנורמלים. וקטור שניצב לשניים? מכפלה וקטורית.",
      do=show("x-1")),
    P("המלכודת: לחבר את הנורמלים. שלוש מינוס שלוש שלוש לא ניצב לאף אחד מהם.", do=show("x-t1")),
    P("הרכיב הראשון: מינוס שתיים כפול שתיים, פחות אחת כפול מינוס אחת. מינוס ארבע ועוד אחת, מינוס שלוש.",
      do=show("xl-1")),
    P("האמצעי, בסדר הנכון: אחת כפול שתיים, פחות אחת כפול שתיים. אפס.", do=show("xl-2")),
    P("השלישי: אחת כפול מינוס אחת, פחות מינוס שתיים כפול שתיים. מינוס אחת ועוד ארבע, שלוש.", do=show("xl-3")),
    P("יצא מינוס שלוש, אפס, שלוש. מותר לחלק במינוס שלוש: נורמל נוח יותר הוא אחת, אפס, מינוס אחת.",
      do=show("xl-4", "x-2")),
    P("ומשוואת המישור דרך הנקודה: $x$ פחות אחת, פחות $z$ פחות אחת, שווה אפס. כלומר $x-z=0$.",
      say="ומשוואת המישור דרך הנקודה: אִקְס פחות אחת, פחות בסוגריים זֶד פחות אחת, שווה אפס. כלומר אִקְס פחות זֶד שווה אפס.",
      do=show("xl-5")),
    P("בדיקה: מכפלה סקלרית של אחת אפס מינוס אחת עם כל נורמל יוצאת אפס, והנקודה מקיימת אחת פחות אחת, אפס.",
      do=show("x-ok"), hold=0.5),
], stage=f'<div class="vc-col">{EX}</div>',
   panel=STEM
         + st.card("x-1", "rule", "🔑 $\\vec N=\\vec n_1\\times\\vec n_2$")
         + st.card("x-t1", "trap", "⚠️ $\\vec n_1+\\vec n_2$ אינו ניצב לנורמלים")
         + st.card("x-2", "plain", "כל כפולה שונה מאפס של נורמל היא נורמל")
         + st.card("x-ok", "rule", "🔑 $x-z=0$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: המכפלה הווקטורית מוגדרת במרחב, והתוצאה וקטור. כל רכיב בנוי משני הרכיבים האחרים.", do=show("r-1")),
    P("היא ניצבת לשני הגורמים, ולכן היא הכלי למציאת נורמל.", do=show("r-2")),
    P("האורך שלה הוא שטח המקבילית.", do=show("r-3")),
    P("והחלפת הסדר הופכת את הסימן. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=f'<div class="vc-col"><div dir="ltr" style="font-size:34px">${FORM}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 תוצאה: וקטור")
         + st.card("r-2", "rule", "🔑 ניצב לשניהם: נורמל")
         + st.card("r-3", "rule", "🔑 אורך = שטח")
         + st.card("r-4", "trap", "⚠️ הסדר חשוב"))

VIDEO = Video("V03", "vectors_complex", "מכפלה וקטורית במרחב", [title, calc, props, exam, recap],
              bank={"20A-A-Q1c": None})
