# -*- coding: utf-8 -*-
"""V01 · וקטורים: חיבור, כפל בסקלר ואורך — video script (build: tools/video/vid.py V01).

Source: courses/vectors_complex/C01.js (lesson + goal). Exam anchor: 20A-A-Q1a (find k so that the planes
x-2y+z+5=0 and kx-y+kz-2=0 are parallel, and their distance): an open part no guided quiz uses. It is a pure C01
question: "parallel" = one normal is a scalar multiple of the other, and the distance is a length along the UNIT normal.
Its traps are the bank's own pitfalls (comparing only two coefficients; using the distance formula before both planes
have the same normal). Its sibling 20A-A-Q1b (perpendicular, a C02 quiz item) is not touched: no dot product here.
Avoided on purpose: every C01 quiz vector ((2,-1,3),(1,4,-2); (2,-1,2,4); (3,0,-4); (1,2),(3,1)->(7,4); (1,0)+(0,1))
and the lesson's (1,2,-2),(3,0,1). Worked examples are new: u=(3,1), v=(-1,2) in the plane; the unit vector of
(2,-6,3) (length 7); the combination (4,5) = 3(1,2) + (1,-1).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_vectors_complex as w

V = sp.Matrix
R = sp.Rational

# ---------------------------------------------------------------- example 1: operations in R^2
u, v = V([3, 1]), V([-1, 2])
assert u + v == V([2, 3]) and 2 * u == V([6, 2]) and u - v == V([4, -1])
assert u.norm() == sp.sqrt(10) and v.norm() == sp.sqrt(5) and (u + v).norm() == sp.sqrt(13)
assert (u + v).norm() < u.norm() + v.norm()                       # the length of a sum is not the sum of lengths
assert sp.N(u.norm() + v.norm()) > 5.3 and sp.N((u + v).norm()) < 3.7

# ---------------------------------------------------------------- unit vector in R^3
p = V([2, -6, 3])
assert p.norm() == 7 and 4 + 36 + 9 == 49
e = p / 7
assert e == V([R(2, 7), R(-6, 7), R(3, 7)]) and e.norm() == 1

# ---------------------------------------------------------------- example 2: linear combination
a, b = sp.symbols("a b")
sol = sp.solve([a + b - 4, 2 * a - b - 5], [a, b])
assert sol == {a: 3, b: 1}
assert 3 * V([1, 2]) + V([1, -1]) == V([4, 5])

# ---------------------------------------------------------------- exam 20A-A-Q1a
Q = BANK["20A-A-Q1a"]
assert Q["contextId"] == "20A-A-c1" and Q.get("correctId") is None and "מקבילים" in Q["question"]
k, mu = sp.symbols("k mu")
n1, n2 = V([1, -2, 1]), V([k, -1, k])
S = sp.solve(list(n2 - mu * n1), [k, mu], dict=True)
assert S == [{k: R(1, 2), mu: R(1, 2)}]
# the trap: only the first two coordinates (k = mu, -1 = -2 mu) happen to agree here; the full check is all three
assert (n2.subs(k, R(1, 2)) - R(1, 2) * n1) == V([0, 0, 0])
# k=1/2: (1/2)x - y + (1/2)z - 2 = 0, times 2: x-2y+z-4 = 0, i.e. x-2y+z = 4; pi_1: x-2y+z = -5 -> different planes
x, y, z = sp.symbols("x y z")
assert sp.expand(2 * (R(1, 2) * x - y + R(1, 2) * z - 2)) == x - 2 * y + z - 4
assert n1.norm() == sp.sqrt(6)
# moving by n itself changes x-2y+z by 1+4+1 = 6; by the unit normal n/sqrt6 it changes by sqrt6
f = lambda P_: P_[0] - 2 * P_[1] + P_[2]
P0 = V([-5, 0, 0]); assert f(P0) == -5
assert f(P0 + n1) - f(P0) == 6 and sp.simplify(f(P0 + n1 / sp.sqrt(6)) - f(P0)) == sp.sqrt(6)
d = sp.Abs(4 - (-5)) / sp.sqrt(6)
assert sp.simplify(d - 3 * sp.sqrt(6) / 2) == 0
assert "9" in Q["solution"] and "\\sqrt6" in Q["solution"].replace("{", "").replace("}", "")
# the point P0 + d * unit normal really lies on pi_2
assert sp.simplify(f(P0 + d * n1 / sp.sqrt(6)) - 4) == 0

# ---------------------------------------------------------------- stage pieces
PL1 = w.plane("p1", [
    ("arrow", "u", 0, (3, 1), "a", "u"),
    ("arrow", "v", 0, (-1, 2), "b", "v"),
    ("arrow", "v2", (3, 1), (2, 3), "b", ""),
    ("arrow", "s", 0, (2, 3), "c", "u+v"),
    ("arrow", "u2", 0, (6, 2), "a", "2u"),
], lim=7, w=640, h=640, axis_labels=("x", "y"), step=1)
PL2 = w.plane("p2", [
    ("arrow", "e1", 0, (1, 2), "a", "(1,2)"),
    ("arrow", "e2", 0, (1, -1), "b", "(1,-1)"),
    ("arrow", "e3", 0, (3, 6), "a", "3(1,2)"),
    ("arrow", "e4", (3, 6), (4, 5), "b", ""),
    ("pt", "t", (4, 5), "c", "(4,5)"),
], lim=7, w=640, h=640, axis_labels=("x", "y"), step=1, ticks=False)
UN = w.lines("un", ["\\vec p=(2,-6,3)", "\\|\\vec p\\|=\\sqrt{4+36+9}=\\sqrt{49}=7",
                    "\\frac{\\vec p}{\\|\\vec p\\|}=\\left(\\frac27,-\\frac67,\\frac37\\right)",
                    "\\frac{4}{49}+\\frac{36}{49}+\\frac{9}{49}=1"], size=46, gap=34)
EXL = w.lines("xl", ["\\vec n_1=(1,-2,1),\\quad \\vec n_2=(k,-1,k)",
                     "\\vec n_2=\\mu\\,\\vec n_1:\\ \\ k=\\mu,\\ \\ -1=-2\\mu,\\ \\ k=\\mu",
                     "\\mu=\\tfrac12\\ \\Rightarrow\\ k=\\tfrac12",
                     "\\pi_2:\\ x-2y+z=4,\\qquad \\pi_1:\\ x-2y+z=-5",
                     "\\|\\vec n_1\\|=\\sqrt{1+4+1}=\\sqrt6",
                     "d=\\frac{|4-(-5)|}{\\sqrt6}=\\frac{9}{\\sqrt6}=\\frac{3\\sqrt6}{2}"], size=38, gap=26)

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>נתונים המישורים ($k$ פרמטר ממשי):'
        '<div dir="ltr" style="text-align:center;margin:8px 0">$\\pi_1:\\ x-2y+z+5=0$<br>$\\pi_2:\\ kx-y+kz-2=0$</div>'
        'חשבו את $k$ כך שהמישורים יהיו מקבילים, וחשבו את המרחק ביניהם.</div>')

RC = w.lines("rc", [r"\vec u+\vec v=(u_1+v_1,\dots,u_n+v_n)", r"c\vec u=(cu_1,\dots,cu_n)",
                    r"\|\vec u\|=\sqrt{u_1^2+\dots+u_n^2}"], size=44, shown=True, gap=40)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר וקטורים: איך מחברים אותם, איך כופלים בסקלר, ואיך מודדים אורך."),
    P("נבנה וקטור יחידה, ונכתוב וקטור כצירוף של וקטורים אחרים."),
    P("ובסוף נפתור שאלה ממבחן על שני מישורים מקבילים.", hold=0.4),
], stage='<div class="kicker">V01 · וקטורים ומספרים מרוכבים</div><h1>וקטורים: חיבור, כפל בסקלר ואורך</h1>'
         '<p>לחבר וקטורים, לכפול בסקלר, לחשב אורך ווקטור יחידה, ולכתוב וקטור כצירוף לינארי.</p>',
   layout="title")

ops = Scene("ops", "חיבור וכפל בסקלר", [
    P("וקטור במישור הוא זוג סדור של מספרים. נצייר אותו כחץ מהראשית לנקודה.", do=show("p1-u")),
    P("הנה $\\vec u=(3,1)$: שלוש צעדים ימינה וצעד אחד למעלה.",
      say="הנה הווקטור יוּ, שלוש ואחת: שלושה צעדים ימינה וצעד אחד למעלה.", do=show("o-1")),
    P("ו-$\\vec v=(-1,2)$: צעד שמאלה ושני צעדים למעלה.",
      say="ווִי, מינוס אחת ושתיים: צעד שמאלה ושני צעדים למעלה.", do=show("p1-v")),
    P("מחברים רכיב-רכיב: שלוש ועוד מינוס אחת זה שתיים, ואחת ועוד שתיים זה שלוש.", do=show("o-2")),
    P("בציור: שמים את $\\vec v$ בקצה של $\\vec u$, והסכום הוא החץ מהראשית לקצה החדש.",
      say="בציור: שמים את וִי בקצה של יוּ, והסכום הוא החץ מהראשית לקצה החדש.", do=show("p1-v2", "p1-s")),
    P("כפל בסקלר כופל כל רכיב: פעמיים $\\vec u$ זה שש ושתיים. אותו כיוון, אורך כפול.",
      say="כפל בסקלר כופל כל רכיב: פעמיים יוּ זה שש ושתיים. אותו כיוון, אורך כפול.", do=show("p1-u2", "o-3")),
    P("והאורך: שורש סכום הריבועים. האורך של $\\vec u$ הוא שורש עשר, ושל $\\vec v$ שורש חמש.",
      say="והאורך: שורש סכום הריבועים. האורך של יוּ הוא שורש עשר, ושל וִי שורש חמש.", do=show("o-4")),
    P("והסכום, שתיים ושלוש, אורכו שורש שלוש עשרה. בערך שלוש נקודה שש.", do=show("o-5")),
    P("אבל שורש עשר ועוד שורש חמש זה בערך חמש נקודה שלוש. האורך של סכום אינו סכום האורכים.",
      do=show("o-t"), hold=0.4),
], stage=f'<div class="vc-col">{PL1}</div>',
   panel=st.card("o-1", "plain", "$\\vec u=(3,1),\\quad \\vec v=(-1,2)$")
         + st.card("o-2", "ex", "$\\vec u+\\vec v=(3-1,\\ 1+2)=(2,3)$")
         + st.card("o-3", "ex", "$2\\vec u=(6,2)$")
         + st.card("o-4", "rule", "🔑 $\\|\\vec u\\|=\\sqrt{9+1}=\\sqrt{10}$<br>$\\|\\vec v\\|=\\sqrt{1+4}=\\sqrt5$")
         + st.card("o-5", "plain", "$\\|\\vec u+\\vec v\\|=\\sqrt{4+9}=\\sqrt{13}\\approx3.6$")
         + st.card("o-t", "trap", "⚠️ $\\sqrt{10}+\\sqrt5\\approx5.3\\neq\\sqrt{13}$"))

unit = Scene("unit", "וקטור יחידה", [
    P("עכשיו במרחב: הווקטור $\\vec p=(2,-6,3)$.", say="עכשיו במרחב: הווקטור פִּי, שתיים, מינוס שש, שלוש.",
      do=show("un-0")),
    P("האורך: ארבע ועוד שלושים ושש ועוד תשע זה ארבעים ותשע, והשורש הוא שבע.", do=show("un-1")),
    P("**וקטור יחידה** הוא וקטור שאורכו אחת. כדי לקבל אותו בכיוון של $\\vec p$, מחלקים את $\\vec p$ באורך שלו.",
      say="וקטור יחידה הוא וקטור שאורכו אחת. כדי לקבל אותו בכיוון של פִּי, מחלקים את פִּי באורך שלו.",
      do=show("u-1")),
    P("כל רכיב חלקי שבע: שתיים שביעיות, מינוס שש שביעיות, ושלוש שביעיות.", do=show("un-2")),
    P("בדיקה: סכום הריבועים הוא ארבעים ותשע חלקי ארבעים ותשע, כלומר אחת.", do=show("un-3", "u-2")),
    P("המלכודת: לחלק בסכום הרכיבים, או בריבוע האורך. רק חלוקה באורך עצמו נותנת אורך אחת.",
      do=show("u-t"), hold=0.4),
], stage=f'<div class="vc-col">{UN}</div>',
   panel=st.card("u-1", "rule", "🔑 וקטור יחידה: $\\dfrac{\\vec p}{\\|\\vec p\\|}$")
         + st.card("u-2", "ex", "אותו כיוון, אורך $1$")
         + st.card("u-t", "trap", "⚠️ מחלקים באורך, לא בסכום הרכיבים ולא בריבוע האורך"))

comb = Scene("comb", "צירוף לינארי", [
    P("צירוף לינארי של שני וקטורים: כופלים כל אחד בסקלר, ומחברים.", do=show("p2-e1", "p2-e2", "c-1")),
    P("השאלה: האם אפשר לקבל את $(4,5)$ מ-$(1,2)$ ומ-$(1,-1)$?",
      say="השאלה: האם אפשר לקבל את ארבע וחמש, מאחת ושתיים ומאחת ומינוס אחת?", do=show("p2-t")),
    P("מחפשים $a$ ו-$b$. רכיב-רכיב זו מערכת: $a+b=4$, וגם $2a-b=5$.",
      say="מחפשים אֵיי ובִּי. רכיב-רכיב זו מערכת: אֵיי ועוד בִּי שווה ארבע, ופעמיים אֵיי פחות בִּי שווה חמש.",
      do=show("c-2")),
    P("מחברים את שתי המשוואות: שלוש $a$ שווה תשע. לכן $a=3$, ו-$b=1$.",
      say="מחברים את שתי המשוואות: שלוש אֵיי שווה תשע. לכן אֵיי שווה שלוש, ובִּי שווה אחת.", do=show("c-3")),
    P("בציור: שלוש פעמים הווקטור הראשון, ומשם צעד אחד בכיוון השני.", do=show("p2-e3", "p2-e4")),
    P("ובדיקה: שלוש ועוד אחת זה ארבע, ושש פחות אחת זה חמש.", do=show("c-4"), hold=0.4),
], stage=f'<div class="vc-col">{PL2}</div>',
   panel=st.card("c-1", "rule", "🔑 צירוף לינארי: $a\\vec u+b\\vec v$")
         + st.card("c-2", "ex", "$a(1,2)+b(1,-1)=(4,5)$<br>$a+b=4,\\quad 2a-b=5$")
         + st.card("c-3", "plain", "$3a=9\\ \\Rightarrow\\ a=3,\\ b=1$")
         + st.card("c-4", "rule", "🔑 $3(1,2)+(1,-1)=(4,5)$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: שני מישורים, ופרמטר $k$. מתי הם מקבילים, ומה המרחק ביניהם?",
      say="שאלה ממבחן: שני מישורים, ופרמטר קֵיי. מתי הם מקבילים, ומה המרחק ביניהם?"),
    P("המקדמים של $x$, $y$ ו-$z$ במשוואת מישור הם הנורמל שלו: וקטור שניצב למישור.",
      say="המקדמים של אִקְס, וַואי וזֶד במשוואת מישור הם הנורמל שלו: וקטור שניצב למישור.", do=show("xl-0")),
    P("שני מישורים מקבילים כשהנורמלים באותו כיוון: אחד הוא כפולה בסקלר של השני.",
      ),
    P("כותבים: $\\vec n_2=\\mu\\,\\vec n_1$, רכיב-רכיב. שלוש משוואות.",
      say="כותבים: נורמל שתיים שווה מְיוּ כפול נורמל אחת, רכיב-רכיב. שלוש משוואות.", do=show("xl-1")),
    P("מהרכיב האמצעי: $-1=-2\\mu$, לכן $\\mu=\\frac12$. ומכאן גם $k=\\frac12$.",
      say="מהרכיב האמצעי: מינוס אחת שווה מינוס שתיים מְיוּ, לכן מְיוּ שווה חצי. ומכאן קֵיי שווה חצי.",
      do=show("xl-2")),
    P("המלכודת: לבדוק רק שני רכיבים. צריך שכל השלושה יתאימו לאותו $\\mu$, וכאן הם מתאימים.",
      say="המלכודת: לבדוק רק שני רכיבים. צריך שכל השלושה יתאימו לאותו מְיוּ, וכאן הם מתאימים.", do=show("x-t1")),
    P("מציבים $k$ שווה חצי וכופלים בשתיים: $x-2y+z=4$. והמישור הראשון: $x-2y+z=-5$.",
      say="מציבים קֵיי שווה חצי וכופלים בשתיים: אִקְס פחות שתיים וַואי ועוד זֶד שווה ארבע. והמישור הראשון: אותו ביטוי שווה מינוס חמש.",
      do=show("xl-3")),
    P("אותו נורמל ואגף ימין שונה: מישורים מקבילים ושונים. עכשיו המרחק.", do=show("x-t2")),
    P("אם זזים מנקודה בדיוק בווקטור הנורמל, הביטוי משמאל גדל באחת ועוד ארבע ועוד אחת, כלומר בשש."),
    P("אבל אורך הנורמל הוא שורש שש. לכן צעד באורך אחת, בכיוון וקטור היחידה, מגדיל אותו בשורש שש.",
      do=show("xl-4")),
    P("כדי לעבור ממינוס חמש לארבע צריך שינוי של תשע. לכן המרחק הוא תשע חלקי שורש שש.",
      do=show("xl-5")),
    P("ובצמצום: שלושה שורש שש חלקי שתיים. בשביל זה היה חשוב להביא קודם את שני המישורים לאותו נורמל.",
      do=show("x-ok"), hold=0.5),
], stage=f'<div class="vc-col">{EXL}</div>',
   panel=STEM
         + st.card("x-t1", "trap", "⚠️ כל שלושת הרכיבים, עם אותו $\\mu$")
         + st.card("x-t2", "trap", "⚠️ קודם מביאים לאותו נורמל, ורק אז משווים את אגף ימין")
         + st.card("x-ok", "rule", "🔑 $k=\\frac12,\\quad d=\\frac{3\\sqrt6}{2}$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: חיבור וכפל בסקלר עושים רכיב-רכיב.", do=show("r-1")),
    P("האורך הוא שורש סכום הריבועים, ומחלקים בו כדי לקבל וקטור יחידה.", do=show("r-2")),
    P("צירוף לינארי הופך למערכת משוואות, משוואה לכל רכיב.", do=show("r-3")),
    P("והאורך של סכום אינו סכום האורכים. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=f'<div class="vc-col">{RC}</div>',
   panel=st.card("r-1", "rule", "🔑 רכיב-רכיב")
         + st.card("r-2", "rule", "🔑 וקטור יחידה $=\\dfrac{\\vec u}{\\|\\vec u\\|}$")
         + st.card("r-3", "rule", "🔑 צירוף לינארי = מערכת משוואות")
         + st.card("r-4", "trap", "⚠️ $\\|\\vec u+\\vec v\\|\\neq\\|\\vec u\\|+\\|\\vec v\\|$"))

VIDEO = Video("V01", "vectors_complex", "וקטורים: חיבור, כפל בסקלר ואורך", [title, ops, unit, comb, exam, recap],
              bank={"20A-A-Q1a": None})
