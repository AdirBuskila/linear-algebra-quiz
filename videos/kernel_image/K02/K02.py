# -*- coding: utf-8 -*-
"""K02 · קואורדינטות ומטריצה סטנדרטית — video script (build: tools/video/vid.py K02).

Source: courses/kernel_image/C02.js (lesson + goal). Exam anchor: 22A-A-Q5d ([F]_E^E from F(2,3)=(7,3),
F(3,5)=(5,2)), an open part (bank key None, no context) that no guided quiz uses. Solved here without transition
matrices (that is K07): write e1, e2 as combinations of (2,3), (3,5) and use linearity, then the columns.
Avoided on purpose: every C02 quiz item (T(a+bx+cx^2+dx^3)=(a+2b, 3c-d, b+d) and its matrix/entries/values, the
coordinates of (3 -1; 0 7), S(A)=(a+b, b-c, 2a+d, c+3d)) and the lesson example (a, a+b+c, b+2c); also the C07
formula item (no [I] product formula on screen). Worked examples are new: T: R2[x]->R^2, T(a+bx+cx^2)=(a-c, 2b+c)
-> (1 0 -1; 0 2 1), T(3+x-2x^2)=(5,0); S: M2x2->R^2, S(A)=(a-d, b+2c) -> (1 0 0 -1; 0 1 2 0), S(2 1; 3 5)=(-3,7).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_kernel_image as w

a, b, c, d = sp.symbols("a b c d")
Tf = lambda v: sp.Matrix([v[0] - v[2], 2 * v[1] + v[2]])
A1 = sp.Matrix.hstack(*[Tf(e) for e in sp.eye(3).columnspace()])
assert A1 == sp.Matrix([[1, 0, -1], [0, 2, 1]])
p = [3, 1, -2]                                            # 3 + x - 2x^2
assert A1 * sp.Matrix(p) == Tf(p) == sp.Matrix([5, 0])

Sf = lambda v: sp.Matrix([v[0] - v[3], v[1] + 2 * v[2]])  # v = (a, b, c, d), read row by row
A2 = sp.Matrix.hstack(*[Sf(e) for e in sp.eye(4).columnspace()])
assert A2 == sp.Matrix([[1, 0, 0, -1], [0, 1, 2, 0]])
m = [2, 1, 3, 5]                                          # (2 1; 3 5)
assert A2 * sp.Matrix(m) == sp.Matrix([-3, 7])
wrong = [2, 3, 1, 5]                                      # read column by column
assert A2 * sp.Matrix(wrong) == sp.Matrix([-3, 5]) != sp.Matrix([-3, 7])

# exam 22A-A-Q5d
Q = BANK["22A-A-Q5d"]
assert Q.get("contextId") is None and Q.get("correctId") is None
u1, u2, f1, f2 = sp.Matrix([2, 3]), sp.Matrix([3, 5]), sp.Matrix([7, 3]), sp.Matrix([5, 2])
al, be = sp.symbols("alpha beta")
s1 = sp.solve(list(al * u1 + be * u2 - sp.Matrix([1, 0])), [al, be])
s2 = sp.solve(list(al * u1 + be * u2 - sp.Matrix([0, 1])), [al, be])
assert (s1[al], s1[be]) == (5, -3) and (s2[al], s2[be]) == (-3, 2)
Fe1 = 5 * f1 - 3 * f2
Fe2 = -3 * f1 + 2 * f2
assert Fe1 == sp.Matrix([20, 9]) and Fe2 == sp.Matrix([-11, -5])
FE = sp.Matrix.hstack(Fe1, Fe2)
assert FE == sp.Matrix([[20, -11], [9, -5]])
assert FE * u1 == f1 and FE * u2 == f2                    # check on the given data
assert "20&-11" in Q["solution"].replace(" ", "")

MA1 = w.mat("m1", A1, size=50, head=["1", "x", "x^2"], hidden=True)
MA2 = w.mat("m2", A2, size=46, head=["E_1", "E_2", "E_3", "E_4"], hidden=True)
MF = w.mat("mf", FE, size=50, hidden=True)

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>נתונה העתקה לינארית $F:\\mathbb{{R}}^2\\to\\mathbb{{R}}^2$ '
        'כך ש-<div dir="ltr" style="text-align:center;margin:6px 0">$F(2,3)=(7,3),\\ \\ F(3,5)=(5,2)$</div>'
        'מצאו את המטריצה המייצגת $[F]_E^E$ (בבסיס הסטנדרטי).</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נהפוך העתקה לינארית למטריצה."),
    P("נלמד לכתוב וקטור קואורדינטות של פולינום ושל מטריצה, לבנות את המטריצה הסטנדרטית, ולחשב איתה."),
    P("ובסוף נמצא מטריצה מתוך שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">K02 · העתקות לינאריות: גרעין ותמונה</div><h1>קואורדינטות ומטריצה סטנדרטית</h1>'
         '<p>לכתוב את המטריצה הסטנדרטית של העתקה ולחשב בעזרתה את ערך ההעתקה.</p>', layout="title")

idea = Scene("idea", "הרעיון", [
    P("מטריצה יודעת לכפול רק עמודות של מספרים. אז כל איבר במרחב הופך לעמודה כזו.", hold=0.2),
    P("פולינום $a+bx+cx^2$ הופך לעמודה $a,b,c$: המקדמים לפי הסדר של $1,x,x^2$.", do=show("i-1"),
      say="פולינום אֵיי ועוד בִּי אִקְס ועוד סִי אִקְס בריבוע, הופך לעמודה אֵיי, בִּי, סִי: המקדמים לפי הסדר של אחת, אִקְס, ואִקְס בריבוע."),
    P("ומטריצה שתיים על שתיים הופכת לעמודה של ארבעה מספרים: קוראים שורה אחרי שורה.", do=show("i-2")),
    P("זה וקטור הקואורדינטות, לפי הבסיס הסטנדרטי.", do=show("i-c1")),
    P("המטריצה הסטנדרטית של $T$ נבנית מעמודות: העמודה ה-$j$ היא $T$ של איבר הבסיס ה-$j$.", do=show("i-c2"),
      say="המטריצה הסטנדרטית של טִי נבנית מעמודות: העמודה ה-גֵ'יי היא טִי של איבר הבסיס ה-גֵ'יי."),
    P("ואז, לכל איבר, הקואורדינטות של $T$ שלו הן המטריצה כפול הקואורדינטות שלו.", do=show("i-3"),
      say="ואז, לכל איבר, הקואורדינטות של טִי שלו, הן המטריצה כפול הקואורדינטות שלו."),
    P("מספר העמודות הוא מימד התחום, ומספר השורות הוא מימד הטווח.", do=show("i-c3"), hold=0.4),
], stage='<div class="ki-col">'
         '<div id="i-1" class="ki-big h">$a+bx+cx^2\\ \\longmapsto\\ \\begin{pmatrix}a\\\\b\\\\c\\end{pmatrix}$</div>'
         '<div id="i-2" class="ki-big h">$\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}\\ \\longmapsto\\ \\begin{pmatrix}a\\\\b\\\\c\\\\d\\end{pmatrix}$</div>'
         '<div id="i-3" class="ki-big h">$[T(v)]=A\\,[v]$</div></div>',
   panel=st.card("i-c1", "plain", "וקטור קואורדינטות לפי הבסיס הסטנדרטי")
         + st.card("i-c2", "rule", "🔑 עמודה $j$ של $A$ = $[T(e_j)]$")
         + st.card("i-c3", "rule", "🔑 עמודות: $\\dim V$. שורות: $\\dim W$"))

ex1 = Scene("ex1", "דוגמה: פולינומים", [
    P("ההעתקה: $T$ של $a+bx+cx^2$ שווה $a-c$, ו-$2b+c$.", do=show("a-0"),
      say="ההעתקה: טִי של אֵיי ועוד בִּי אִקְס ועוד סִי אִקְס בריבוע, שווה אֵיי פחות סִי, ושתיים בִּי ועוד סִי."),
    P("התחום הוא פולינומים ממעלה שתיים, מימד שלוש. הטווח במימד שתיים. אז המטריצה שתיים על שלוש.", do=show("a-c0")),
    P("העמודה הראשונה: $T(1)$. כאן $a=1$ והשאר אפס, אז מקבלים אחת ואפס.", do=show("m1", "m1-col-0"),
      say="העמודה הראשונה: טִי של אחת. כאן אֵיי שווה אחת והשאר אפס, אז מקבלים אחת ואפס."),
    P("העמודה השנייה: $T(x)$, כלומר $b=1$. מקבלים אפס ושתיים.", do=hide("m1-col-0") + show("m1-col-1"),
      say="העמודה השנייה: טִי של אִקְס, כלומר בִּי שווה אחת. מקבלים אפס ושתיים."),
    P("והשלישית: $T(x^2)$, כלומר $c=1$. מקבלים מינוס אחת ואחת.", do=hide("m1-col-1") + show("m1-col-2"),
      say="והשלישית: טִי של אִקְס בריבוע, כלומר סִי שווה אחת. מקבלים מינוס אחת ואחת."),
    P("שימו לב: כל $T$ נכנס כ**עמודה**, לא כשורה.", do=hide("m1-col-2") + show("a-t"),
      say="שימו לב: כל טִי נכנס כעמודה, לא כשורה."),
    P("עכשיו נחשב את $T$ של $3+x-2x^2$. הקואורדינטות: שלוש, אחת, מינוס שתיים.", do=show("a-1"),
      say="עכשיו נחשב את טִי של שלוש ועוד אִקְס פחות שתיים אִקְס בריבוע. הקואורדינטות: שלוש, אחת, מינוס שתיים."),
    P("שורה ראשונה כפול העמודה: שלוש ועוד אפס ועוד שתיים, כלומר חמש.", do=show("m1-row-0")),
    P("שורה שנייה: אפס ועוד שתיים פחות שתיים, כלומר אפס.", do=hide("m1-row-0") + show("m1-row-1", "a-2")),
    P("ובדיקה ישירה בנוסחה: שלוש פחות מינוס שתיים זה חמש, ופעמיים אחת ועוד מינוס שתיים זה אפס.",
      do=hide("m1-row-1") + show("a-ok"), hold=0.4),
], stage=f'<div class="ki-col" style="gap:44px">{MA1}'
         '<div id="a-1" class="ki-mid h">$p=3+x-2x^2\\ \\longmapsto\\ (3,\\,1,\\,-2)$</div>'
         '<div id="a-2" class="ki-mid h">$A\\begin{pmatrix}3\\\\1\\\\-2\\end{pmatrix}=\\begin{pmatrix}5\\\\0\\end{pmatrix}$</div></div>',
   panel='<div id="a-0" class="ki-mid h" style="direction:ltr">$T(a+bx+cx^2)=(a-c,\\ 2b+c)$</div>'
         + st.card("a-c0", "plain", "$\\dim V=3$, $\\dim W=2$: מטריצה $2\\times3$")
         + st.card("a-t", "trap", "⚠️ $T(1), T(x), T(x^2)$ הן <b>עמודות</b>")
         + st.card("a-ok", "rule", "🔑 $T(3+x-2x^2)=(5,0)$"))

ex2 = Scene("ex2", "דוגמה: מטריצות", [
    P("עכשיו התחום הוא מטריצות שתיים על שתיים: $S$ של מטריצה שווה $a-d$, ו-$b+2c$.", do=show("b-0"),
      say="עכשיו התחום הוא מטריצות שתיים על שתיים: אֶס של מטריצה שווה אֵיי פחות דִּי, ובִּי ועוד שתיים סִי."),
    P("הבסיס הסטנדרטי: ארבע מטריצות, עם אחת במקום אחד ואפסים בשאר, לפי סדר הקריאה.", do=show("b-c0")),
    P("אחת במקום של $a$ נותנת אחת ואפס. במקום של $b$: אפס ואחת.", do=show("m2", "m2-col-0", "m2-col-1"),
      say="אחת במקום של אֵיי נותנת אחת ואפס. במקום של בִּי: אפס ואחת."),
    P("במקום של $c$: אפס ושתיים. ובמקום של $d$: מינוס אחת ואפס.", do=hide("m2-col-0", "m2-col-1") + show("m2-col-2", "m2-col-3"),
      say="במקום של סִי: אפס ושתיים. ובמקום של דִּי: מינוס אחת ואפס."),
    P("נפעיל על המטריצה שתיים, אחת, שלוש, חמש. קוראים שורה אחרי שורה: שתיים, אחת, שלוש, חמש.",
      do=hide("m2-col-2", "m2-col-3") + show("b-1")),
    P("מכפילים: שתיים פחות חמש זה מינוס שלוש, ואחת ועוד שש זה שבע.", do=show("b-2", "b-ok")),
    P("המלכודת: לקרוא עמודה אחרי עמודה, שתיים, שלוש, אחת, חמש. אז יוצא מינוס שלוש וחמש. שגוי.", do=show("b-t"),
      hold=0.4),
], stage=f'<div class="ki-col" style="gap:44px">{MA2}'
         '<div id="b-1" class="ki-mid h">$\\begin{pmatrix}2&1\\\\3&5\\end{pmatrix}\\ \\longmapsto\\ (2,\\,1,\\,3,\\,5)$</div>'
         '<div id="b-2" class="ki-mid h">$A\\,(2,1,3,5)^T=(2-5,\\ 1+6)=(-3,\\,7)$</div></div>',
   panel='<div id="b-0" class="ki-mid h" style="direction:ltr">$S\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}=(a-d,\\ b+2c)$</div>'
         + st.card("b-c0", "plain", "$E_1,E_2,E_3,E_4$: אחת במקום $a,b,c,d$")
         + st.card("b-ok", "rule", "🔑 $S\\begin{pmatrix}2&1\\\\3&5\\end{pmatrix}=(-3,7)$")
         + st.card("b-t", "trap", "⚠️ שורה אחרי שורה: $(2,1,3,5)$, לא $(2,3,1,5)$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: $F$ לינארית במישור, ונתון רק $F(2,3)$ ו-$F(3,5)$. מבקשים את המטריצה הסטנדרטית.",
      say="שאלה ממבחן: אֶף לינארית במישור, ונתון רק אֶף של שתיים שלוש, ואֶף של שלוש חמש. מבקשים את המטריצה הסטנדרטית."),
    P("העמודות הן $F(1,0)$ ו-$F(0,1)$, ואותן לא נתנו. אבל לינאריות פותרת את זה.",
      say="העמודות הן אֶף של אחת אפס, ואֶף של אפס אחת, ואותן לא נתנו. אבל לינאריות פותרת את זה."),
    P("כותבים את $(1,0)$ כצירוף של שני הווקטורים הנתונים. פותרים מערכת קטנה: חמש ומינוס שלוש.", do=show("x-1"),
      say="כותבים את אחת אפס כצירוף של שני הווקטורים הנתונים. פותרים מערכת קטנה: חמש ומינוס שלוש."),
    P("בדיקה: עשר פחות תשע זה אחת, וחמש עשרה פחות חמש עשרה זה אפס.", hold=0.2),
    P("ובאותו אופן, $(0,1)$ שווה מינוס שלוש פעמים הראשון, ועוד פעמיים השני.", do=show("x-2"),
      say="ובאותו אופן, אפס אחת שווה מינוס שלוש פעמים הראשון, ועוד פעמיים השני."),
    P("עכשיו מפעילים את $F$ על הצירוף: חמש פעמים שבע ושלוש, פחות שלוש פעמים חמש ושתיים.", do=show("x-3"),
      say="עכשיו מפעילים את אֶף על הצירוף: חמש פעמים שבע ושלוש, פחות שלוש פעמים חמש ושתיים."),
    P("שלושים וחמש פחות חמש עשרה זה עשרים, וחמש עשרה פחות שש זה תשע.", do=show("x-c1")),
    P("ובשנייה: מינוס עשרים ואחת ועוד עשר זה מינוס אחת עשרה, ומינוס תשע ועוד ארבע זה מינוס חמש.", do=show("x-4")),
    P("שמים את שתי התוצאות כעמודות, וזו המטריצה.", do=show("mf", "x-ok")),
    P("בדיקה: המטריצה כפול שתיים שלוש נותנת ארבעים פחות שלושים ושלוש, כלומר שבע, ושמונה עשרה פחות חמש עשרה, שלוש. ✓",
      do=show("x-chk"),
      say="בדיקה: המטריצה כפול שתיים שלוש נותנת ארבעים פחות שלושים ושלוש, כלומר שבע, ושמונה עשרה פחות חמש עשרה, שלוש."),
    P("המלכודת: לשים את שבע שלוש וחמש שתיים כעמודות. אלה תמונות של שתיים שלוש ושלוש חמש, לא של וקטורי הבסיס.",
      do=show("x-t"), hold=0.5),
], stage='<div class="ki-col" style="gap:20px">'
         '<div id="x-1" class="ki-mid h">$(1,0)=5\\,(2,3)-3\\,(3,5)$</div>'
         '<div id="x-2" class="ki-mid h">$(0,1)=-3\\,(2,3)+2\\,(3,5)$</div>'
         '<div id="x-3" class="ki-mid h">$F(1,0)=5\\,(7,3)-3\\,(5,2)=(20,\\,9)$</div>'
         '<div id="x-4" class="ki-mid h">$F(0,1)=-3\\,(7,3)+2\\,(5,2)=(-11,\\,-5)$</div>'
         f'<div class="ki-row"><span id="x-ok" class="ki-mid h">$[F]_E^E=$</span>{MF}</div></div>',
   panel=STEM
         + st.card("x-c1", "rule", "🔑 $F$ לינארית: $F(5u-3v)=5F(u)-3F(v)$")
         + st.card("x-chk", "ex", "בדיקה: $[F]_E^E\\,(2,3)^T=(7,3)$ ✓")
         + st.card("x-t", "trap", "⚠️ $\\begin{pmatrix}7&5\\\\3&2\\end{pmatrix}$ אינה $[F]_E^E$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כל איבר הופך לעמודת קואורדינטות. במטריצה קוראים שורה אחרי שורה.", do=show("r-1")),
    P("העמודה ה-$j$ של המטריצה הסטנדרטית היא $T$ של איבר הבסיס ה-$j$.", do=show("r-2"),
      say="העמודה ה-גֵ'יי של המטריצה הסטנדרטית היא טִי של איבר הבסיס ה-גֵ'יי."),
    P("וכשנתון $T$ על וקטורים אחרים, מפרקים את וקטורי הבסיס לפיהם. נתראה ברמה הבאה.", do=show("r-3"), hold=0.6,
      say="וכשנתון טִי על וקטורים אחרים, מפרקים את וקטורי הבסיס לפיהם. נתראה ברמה הבאה."),
], stage='<div class="ki-col"><div class="ki-big">$[T(v)]=A\\,[v]$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}\\mapsto(a,b,c,d)$")
         + st.card("r-2", "rule", "🔑 עמודה $j$ = $T(e_j)$")
         + st.card("r-3", "trap", "⚠️ תמונות של וקטורים אחרים אינן העמודות"))

VIDEO = Video("K02", "kernel_image", "קואורדינטות ומטריצה סטנדרטית", [title, idea, ex1, ex2, exam, recap],
              bank={"22A-A-Q5d": None})
