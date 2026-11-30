# -*- coding: utf-8 -*-
"""B07 · חיתוך ומשפט המימדים — video script (build: tools/video/vid.py B07).

Source: courses/basis_dim/C07.js (goal: W1∩W2 two ways, and the dimension theorem).
Exam anchor: 23A-B-Q4d (basis/dim of U∩W in R3[x], U: p(1)=p'(1), W: p(x)=p(-x), and verify the dimension theorem),
an open part (bank key None) no guided quiz uses. Both spaces are given by conditions, so the video solves it with
method A (all conditions together); the bank solves it by equating combinations; the result is the same,
Sp{x^2+1}, dim 1, 4 = 3 + 2 - 1. Trap (bank pitfall): losing the constant term 2a+b and concluding dim 0.
dim U = 3, dim W = 2 and dim(U+W) = 4 (parts 23A-B-Q4a/b/c, not quiz items) are recalled on the way.
Avoided on purpose: every C07 quiz item (4+3-2, two 3-dim spaces in R^4, {x+y+z=0}∩{x=y} and its vector
(1,1,-2), U=Sp{(1,0,1),(0,1,1)}∩V=Sp{(1,1,0),(0,1,-1)}) and the lesson's {x+y+z=0}∩{y=z}.
Worked examples are new: {x+2y-z=0}∩{x=z} -> y=0, Sp{(1,0,1)}, 2+2-1=3;
Sp{(1,1,0),(0,0,1)}∩Sp{(1,0,1),(0,1,0)} = Sp{(1,1,1)}.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_basis_dim as bd

x, y, z = sp.symbols("x y z")

# ---------------------------------------------------------------- method A
s = sp.solve([x + 2 * y - z, x - z], [y, z], dict=True)[0]
assert s == {y: 0, z: x}
v = sp.Matrix([1, 0, 1])
assert v[0] + 2 * v[1] - v[2] == 0 and v[0] == v[2]
assert sp.Matrix([[1, 2, -1], [1, 0, -1]]).rank() == 2           # two different planes: each dim 2
assert 2 + 2 - 1 == 3                                              # dim(W1+W2) = 3 -> R^3

# ---------------------------------------------------------------- method B
al, be, ga, de = sp.symbols("alpha beta gamma delta")
eqs = list(al * sp.Matrix([1, 1, 0]) + be * sp.Matrix([0, 0, 1]) - ga * sp.Matrix([1, 0, 1]) - de * sp.Matrix([0, 1, 0]))
sB = sp.solve(eqs, [be, ga, de], dict=True)[0]
assert sB == {be: al, ga: al, de: al}
wv = (al * sp.Matrix([1, 1, 0]) + be * sp.Matrix([0, 0, 1])).subs(sB)
assert wv == al * sp.Matrix([1, 1, 1])
assert sp.Matrix([1, 1, 1]) == sp.Matrix([1, 0, 1]) + sp.Matrix([0, 1, 0])

# ---------------------------------------------------------------- exam 23A-B-Q4d
Q = BANK["23A-B-Q4d"]
assert Q["contextId"] == "23A-B-c4" and Q.get("correctId") is None
X = sp.symbols("X")
a, b, c, d = sp.symbols("a b c d")
p = a * X ** 3 + b * X ** 2 + c * X + d
condU = sp.expand(p.subs(X, 1) - sp.diff(p, X).subs(X, 1))
assert condU == -2 * a - b + d                                     # d = 2a + b
condW = sp.Poly(sp.expand(p - p.subs(X, -X)), X).coeffs()
assert set(condW) == {2 * a, 2 * c}                                # a = c = 0
sol = sp.solve([condU, a, c], [a, c, d], dict=True)[0]
assert sol == {a: 0, c: 0, d: b}
assert sp.expand(p.subs(sol) - b * (X ** 2 + 1)) == 0
q = X ** 2 + 1
assert q.subs(X, 1) == sp.diff(q, X).subs(X, 1) == 2 and sp.expand(q - q.subs(X, -X)) == 0
# the dimension theorem: dim U = 3, dim W = 2, dim(U+W) = 4
coeff = lambda f: [sp.Poly(f, X).coeff_monomial(X ** k) for k in range(4)]
Ub = [X ** 3 + 2, X ** 2 + 1, X]
Wb = [X ** 2, sp.Integer(1)]
assert sp.Matrix([coeff(f) for f in Ub]).rank() == 3 and sp.Matrix([coeff(f) for f in Wb]).rank() == 2
assert sp.Matrix([coeff(f) for f in Ub + Wb]).rank() == 4 and 3 + 2 - 1 == 4
assert sp.expand((X ** 3 + 2) - 2 * 1 - X ** 3) == 0               # x^3 = (x^3+2) - 2*1 is in U+W
# the trap: dropping the constant 2a+b would "force" b = 0 and give dim 0
assert "x^2+1" in Q["solution"]

# ---------------------------------------------------------------- stage pieces
FORM = bd.lines("fm", ["\\dim(W_1+W_2)=\\dim W_1+\\dim W_2-\\dim(W_1\\cap W_2)"], size=40, shown=True)
EXA = bd.lines("ea", ["\\{x+2y-z=0\\}\\cap\\{x=z\\}", "x+2y-x=0\\ \\Rightarrow\\ y=0", "(x,0,x)=x(1,0,1)",
                      "\\dim(W_1\\cap W_2)=1", "2+2-1=3"], size=40, gap=24)
EXB = bd.lines("eb", ["\\alpha(1,1,0)+\\beta(0,0,1)=\\gamma(1,0,1)+\\delta(0,1,0)", "(\\alpha,\\alpha,\\beta)=(\\gamma,\\delta,\\gamma)",
                      "\\gamma=\\alpha,\\ \\delta=\\alpha,\\ \\beta=\\alpha", "\\alpha(1,1,0)+\\alpha(0,0,1)=\\alpha(1,1,1)",
                      "W_1\\cap W_2=\\mathrm{Sp}\\{(1,1,1)\\}"], size=38, gap=24)
EXM = bd.lines("x", ["p=ax^3+bx^2+cx+d", "p(1)=p'(1):\\ \\ a+b+c+d=3a+2b+c\\ \\Rightarrow\\ d=2a+b",
                     "p(x)=p(-x):\\ \\ a=c=0", "a=c=0,\\ d=b:\\ \\ p=b(x^2+1)",
                     "U\\cap W=\\mathrm{Sp}\\{x^2+1\\},\\ \\ \\dim=1", "4=3+2-1"], size=36, gap=20)

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>ב-$\\mathbb{{R}}_3[x]$: $U=\\{{p(1)=p\'(1)\\}}$, '
        '$W=\\{p(x)=p(-x)\\}$. מצאו בסיס ומימד של $U\\cap W$, והראו שמשפט המימדים מתקיים.</div>')

title = Scene("title", "", [
    P("בסרטון הזה נמצא את החיתוך של שני תתי-מרחבים."),
    P("נלמד שתי שיטות: כשהמרחבים נתונים בתנאים, וכשהם נתונים כפרישות. ונכיר את משפט המימדים."),
    P("ובסוף נחתוך שני מרחבים של פולינומים, בשאלה ממבחן.", hold=0.4),
], stage='<div class="kicker">B07 · תת-מרחבים, בסיס ומימד</div><h1>חיתוך ומשפט המימדים</h1>'
         '<p>למצוא בסיס ומימד של חיתוך בשתי שיטות, ולהשתמש במשפט המימדים.</p>',
   layout="title")

idea = Scene("idea", "הרעיון", [
    P("החיתוך הוא הוקטורים ששייכים לשני המרחבים יחד. גם הוא תת-מרחב."),
    P("משפט המימדים קושר אותו לסכום: מימד הסכום שווה לסכום המימדים, פחות מימד החיתוך.", do=show("i-0")),
    P("כלומר, החיתוך הוא בדיוק מה שנספר פעמיים כשמחברים את המימדים.", hold=0.2),
    P("שיטה א, כשהמרחבים נתונים בתנאים: לוקחים את כל התנאים יחד, ופותרים כמו ברמה ארבע.", do=show("i-1")),
    P("שיטה ב, כשהם נתונים כפרישות: משווים צירוף מהראשון לצירוף מהשני, ופותרים את המקדמים.", do=show("i-2")),
    P("ובשיטה ב יש צעד שקל לשכוח: מציבים את המקדמים בחזרה, כדי לקבל את הוקטור עצמו.", do=show("i-3"), hold=0.4),
], stage=f'<div class="ps-col">{FORM}</div>',
   panel=st.card("i-0", "rule", "🔑 משפט המימדים")
         + st.card("i-1", "plain", "שיטה א: כל התנאים יחד")
         + st.card("i-2", "plain", "שיטה ב: משווים צירופים")
         + st.card("i-3", "trap", "⚠️ התשובה היא וקטור, לא מקדמים"))

exA = Scene("exa", "שיטה א: תנאים", [
    P("שני מישורים ב-$\\mathbb{R}^3$, כל אחד נתון במשוואה. מחפשים את החיתוך.",
      say="שני מישורים באָר שלוש, כל אחד נתון במשוואה. מחפשים את החיתוך.", do=show("ea-0")),
    P("וקטור בחיתוך מקיים את שתי המשוואות. מציבים $x=z$ במשוואה הראשונה.",
      say="וקטור בחיתוך מקיים את שתי המשוואות. מציבים זֶד שווה אִקְס במשוואה הראשונה."),
    P("ה-$x$ מתקזזים, ונשאר: פעמיים $y$ שווה אפס. כלומר $y=0$.",
      say="האִקְסים מתקזזים, ונשאר: פעמיים וַואי שווה אפס. כלומר וַואי שווה אפס.", do=show("ea-1")),
    P("הוקטור הכללי: $x$, אפס, $x$. משתנה חופשי אחד.",
      say="הוקטור הכללי: אִקְס, אפס, אִקְס. משתנה חופשי אחד.", do=show("ea-2")),
    P("החיתוך הוא ישר, עם הבסיס אחת, אפס, אחת. והמימד אחת.", do=show("ea-3", "a-1")),
    P("ומשפט המימדים: שני מישורים, שתיים ועוד שתיים, פחות אחת. הסכום ממימד שלוש, כלומר כל המרחב.",
      do=show("ea-4", "a-2"), hold=0.4),
], stage=f'<div class="ps-col">{EXA}</div>',
   panel=st.card("a-1", "rule", "🔑 חיתוך: $\\mathrm{Sp}\\{(1,0,1)\\}$")
         + st.card("a-2", "plain", "$\\dim(W_1+W_2)=3$: כל $\\mathbb{R}^3$"))

exB = Scene("exb", "שיטה ב: פרישות", [
    P("עכשיו שני מישורים שנתונים כפרישות. וקטור בחיתוך הוא צירוף של הזוג הראשון, וגם של הזוג השני.",
      do=show("eb-0")),
    P("מחשבים את שני הצדדים, ומשווים רכיב אחר רכיב.", do=show("eb-1")),
    P("ומקבלים שכל המקדמים שווים לאלפא. משתנה חופשי אחד.", do=show("eb-2")),
    P("עכשיו הצעד החשוב: מציבים בחזרה. אלפא כפול הוקטור הראשון, ועוד אלפא כפול השני.", do=show("eb-3", "b-1")),
    P("החיתוך הוא הישר של אחת, אחת, אחת. מימד אחת.", do=show("eb-4", "b-2")),
    P("והמלכודת: לכתוב בתשובה את המקדמים. החיתוך הוא וקטורים במרחב, לא ערכים של אלפא ובטא.",
      do=show("b-t"), hold=0.4),
], stage=f'<div class="ps-col">{EXB}</div>',
   panel=st.card("b-1", "rule", "🔑 מציבים חזרה בצד אחד")
         + st.card("b-2", "plain", "$\\dim(W_1\\cap W_2)=1$")
         + st.card("b-t", "trap", "⚠️ התשובה היא הוקטור $(1,1,1)$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: פולינומים ממעלה שלוש לכל היותר. $U$: הערך באחת שווה לנגזרת באחת. $W$: הפולינומים הזוגיים.",
      say="שאלה ממבחן: פולינומים ממעלה שלוש לכל היותר. יוּ: הערך באחת שווה לנגזרת באחת. דַאבְּלְיוּ: הפולינומים הזוגיים."),
    P("שני המרחבים נתונים בתנאים, אז שיטה א. מתחילים מפולינום כללי.", do=show("x-0")),
    P("התנאי של $U$: $a+b+c+d=3a+2b+c$. מכאן $d=2a+b$.",
      say="התנאי של יוּ: אֵיי ועוד בִּי ועוד סִי ועוד דִּי, שווה לשלוש אֵיי ועוד שתיים בִּי ועוד סִי. מכאן דִּי שווה שתיים אֵיי ועוד בִּי.",
      do=show("x-1")),
    P("התנאי של $W$: הצבת מינוס $x$ הופכת את סימן החזקות האי-זוגיות. לכן $a$ ו-$c$ הם אפס.",
      say="התנאי של דַאבְּלְיוּ: הצבת מינוס אִקְס הופכת את סימן החזקות האי-זוגיות. לכן אֵיי וסִי הם אפס.",
      do=show("x-2")),
    P("עכשיו יחד: $a$ אפס, ולכן $d=b$. הפולינום הוא $b$ כפול $x$ בריבוע ועוד אחת.",
      say="עכשיו יחד: אֵיי אפס, ולכן דִּי שווה בִּי. הפולינום הוא בִּי כפול אִקְס בריבוע ועוד אחת.", do=show("x-3")),
    P("החיתוך נפרש על ידי $x$ בריבוע ועוד אחת, והמימד אחת. בדיקה: הוא זוגי, ובאחת גם הערך וגם הנגזרת הם שתיים.",
      say="החיתוך נפרש על ידי אִקְס בריבוע ועוד אחת, והמימד אחת. בדיקה: הוא זוגי, ובאחת גם הערך וגם הנגזרת הם שתיים.",
      do=show("x-4", "q-1")),
    P("והמלכודת: לשכוח את המקדם החופשי. אז נראה שגם $b$ חייב להיות אפס, ומקבלים חיתוך אפס, בטעות.",
      say="והמלכודת: לשכוח את המקדם החופשי. אז נראה שגם בִּי חייב להיות אפס, ומקבלים חיתוך אפס, בטעות.",
      do=show("q-t")),
    P("ועכשיו משפט המימדים. ל-$U$ תנאי אחד, אז מימד שלוש. ל-$W$ שני תנאים, אז מימד שתיים.",
      say="ועכשיו משפט המימדים. ליוּ תנאי אחד, אז מימד שלוש. לדַאבְּלְיוּ שני תנאים, אז מימד שתיים.", do=show("q-2")),
    P("הסכום מכיל את $x$, את $x$ בריבוע, את אחת, ואת $x$ בשלישית. לכן הוא כל המרחב, ממימד ארבע.",
      say="הסכום מכיל את אִקְס, את אִקְס בריבוע, את אחת, ואת אִקְס בשלישית. לכן הוא כל המרחב, ממימד ארבע."),
    P("ואכן: ארבע שווה שלוש ועוד שתיים, פחות אחת. המשפט מתקיים.", do=show("x-5", "q-3"), hold=0.5),
], stage=f'<div class="ps-col">{EXM}</div>',
   panel=STEM
         + st.card("q-1", "rule", "🔑 $U\\cap W=\\mathrm{Sp}\\{x^2+1\\}$")
         + st.card("q-t", "trap", "⚠️ לא לשכוח את המקדם החופשי $2a+b$")
         + st.card("q-2", "plain", "$\\dim U=3,\\ \\ \\dim W=2,\\ \\ \\dim(U+W)=4$")
         + st.card("q-3", "plain", "✓ $4=3+2-1$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כשהמרחבים בתנאים, פותרים את כל התנאים יחד.", do=show("r-1")),
    P("כשהם פרישות, משווים צירופים, ומציבים את המקדמים בחזרה.", do=show("r-2")),
    P("ומשפט המימדים: הסכום שווה לסכום המימדים פחות החיתוך.", do=show("r-3")),
    P("הוא נותן מימד, לא את הוקטורים עצמם. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=f'<div class="ps-col">{bd.lines("rc", ["\\dim(W_1+W_2)=\\dim W_1+\\dim W_2-\\dim(W_1\\cap W_2)"], size=40, shown=True)}</div>',
   panel=st.card("r-1", "rule", "🔑 תנאים: פותרים יחד")
         + st.card("r-2", "rule", "🔑 פרישות: משווים ומציבים חזרה")
         + st.card("r-3", "plain", "משפט המימדים")
         + st.card("r-4", "trap", "⚠️ המשפט נותן מימד, לא וקטורים"))

VIDEO = Video("B07", "basis_dim", "חיתוך ומשפט המימדים", [title, idea, exA, exB, exam, recap], bank={"23A-B-Q4d": None})
