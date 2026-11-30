# VIDEO_PLAN: linear-algebra-quiz (need-help courses)

App: `linear-algebra-quiz` (Hebrew linear-algebra exam trainer). One narrated video per guided level, 4-6 min:
title -> idea -> 1-2 worked examples -> one real exam part solved with its trap -> ~20 s recap. Boss level = walkthrough of 2-3 exam parts.
Video id = letter + level number: **P** = param_systems, **B** = basis_dim, **K** = kernel_image, **D** = diagonalization (e.g. B03 = `courses/basis_dim/C03.js`).

Rules recap (full text: `course-factory/docs/video-agent-brief.md`):
- Anchors come from `questions.json`, never one of the 28 `app_config.quiz_ids()`, never a content twin of those or of any level-quiz item. Every anchor below is used once in the whole plan.
- Whole contexts of a forbidden id are avoided, not only the id (e.g. 24A-A-c2 because 24A-A-Q2b is a boss item; 23A-A-c2 is its twin with rows reordered).
- Worked examples use NEW data, not in that course's quizzes (checked against all `courses/*/*.js` text); every number must still be computed/asserted in the script.
- Boss videos never re-solve their own boss bankIds; they walk through the fresh parts listed.

Twins / contexts deliberately avoided: 22B-A-c2, 23A-A-c2 = 24A-A-c2, 25A-A-c2 = 25A-B-c2, 25B-A-c2 (P); 23A-A-c4, 24A-A-c4, 22B-B-c4 (its W1 = p(1)=p(-1) is a B04 quiz item) (B); 22A-A-c51, 23A-A-c5, 24A-A-c5, 25A-A-c5, 25B-A-c5 (K); 22A-A-c3b (= 24A-A-Q3c), 23A-B-Q3c (= 22B-A-Q3c + I), 22B-B-Q1b (= 23B-B-Q1a), 22B-B-Q1d (= 23B-B-Q1d), 22B-B-Q1a (its formula answers D01-Q2), 19A-A-Q3b/c/d and 23A-A-Q1a/b (their statements answer D01-Q5 / D07-Q2,Q3) (D).

## P: param_systems (8 levels, P08 boss)

| video id | level | title | goal (short) | boss? | worked examples planned | exam anchor |
|---|---|---|---|---|---|---|
| P01 | C01 | מטריצה מורחבת ופעולות שורה | augmented matrix, row ops, pivots / free vars | | x-2y=1, 3x+y=10 -> (3,1); y+3z=2, x+y+z=2, 2x+y+2z=5 -> (2,-1,1) with a row swap; echelon (1 3 -1 \| 2; 0 0 2 \| 4): y free | 21A-B-Q2a: echelon form of 2x-y+z=3, x-y+z=2, 3x-y-az=b (swap first; last row (0 0 -a-1 \| b-4)). Written: `videos/param_systems/P01/P01.py`. Shares context 21A-B-c2 with P02's anchor; P01 stops at the echelon form |
| P02 | C02 | דרגה ומשפט הפתרונות | read echelon form: none / unique / infinite | | (a) echelon (1 -1 2 \| 3; 0 2 1 \| 4; 0 0 0 \| 0): r=2<n=3, one free var, infinite; (b) 3 eq in 2 unknowns, echelon (1 2 \| 5; 0 1 \| 2; 0 0 \| 1): contradiction row, no solution | 21A-B-Q2c: solve the system for a=2, b=1 (r=3, unique (1,0,1)) |
| P03 | C03 | פתרון כללי: פרמטר חופשי | write solution set = particular + t * direction | | x+y-z=2, y+2z=5 -> z=t: (-3,5,0)+t(3,-2,1); 4 unknowns x1+2x2-x4=1, x3+3x4=2 -> two free vars s,t (plane) | 19A-A-Q2c: k=1, find all solutions ((0,2,0)+t(-1,0,1)) |
| P04 | C04 | פרמטר ראשון: השורה האחרונה | eliminate with a parameter, find critical value, classify | | x+2y+z=3, 2x+5y+3z=7, x+3y+kz=5 -> last row (0 0 k-2 \| 1): k=2 none, else unique; same LHS with RHS k+2 -> (0 0 k-2 \| k-2): k=2 infinite | 20B-A-Q2b: classify by k (det -4(k-1)(k+1): k=1 none, k=-1 infinite) |
| P05 | C05 | המלכודת: לא מחלקים בפרמטר | never divide by a parameter expression; test its zeros separately | | x+ky=2, kx+4y=4 (det 4-k²): k=2 infinite, k=-2 none, else unique; show the wrong path that divides by k and loses cases | 23A-B-Q2b: every row has factor a; dividing by a loses a=0 (x free, infinite); det -a(3a-1) |
| P06 | C06 | שני פרמטרים: כל המקרים | classify with two parameters, solve each case | | x+y+z=2, x+2y+z=3, 2x+3y+az=b -> last row (0 0 a-2 \| b-5): a≠2 unique, a=2,b=5 infinite (1-t,1,t), a=2,b≠5 none | 22A-B-Q2a: classify by a,b (det (a-5)(a+1)); trap: b matters only at critical a |
| P07 | C07 | מערכת הומוגנית עם פרמטר | homogeneous: trivial only / line / plane by rank | | x+y+2z=0, 2x+3y+5z=0, 3x+4y+az=0: a=7 line t(-1,-1,1), else trivial only; x+2y-z=0, 2x+ay-2z=0: a=4 rank 1 -> plane, else line t(1,0,1) | 21B-B-Q3c: for which k is Ax=b solvable for every b (det -(k-1)³(k+1), k≠±1; link to "Ax=0 trivial only") |
| P08 | C08 | בוס: שאלות מבחן אמיתיות | real exam parameter questions | boss | walkthrough only (no new worked example); short reminder of the three cases | 23B-B-Q2a: unique solution as function of a (det a(a+1)); 23B-B-Q2c: the a with infinitely many, parametric form; 21B-B-Q2b: classify by k (det k(k-3)(k+3)) |

## B: basis_dim (9 levels, B09 boss)

| video id | level | title | goal (short) | boss? | worked examples planned | exam anchor |
|---|---|---|---|---|---|---|
| B01 | C01 | מהו תת-מרחב | subspace test (3 conditions), counterexample when not | | {(x,y,z): x+y=3z} passes all three; {(x,y): y=\|x\|} fails: (1,1)+(-1,1)=(0,2) not in it | 21B-B-Q4d: prove/disprove U={(a+b)(c+d)=0} ⊂ M2x2 is a subspace (no: closure under +) |
| B02 | C02 | פרישה ואי-תלות לינארית | membership in a span; linear independence | | is (3,1,7) in Sp{(1,0,2),(0,1,1)}? yes (3v1+v2), (3,1,5) no; {(1,1,0),(0,1,1),(1,2,1)} dependent (v3=v1+v2), rank 2 | 22B-A-Q4d: is (5,-10,-5) in W1∩W2 (W1 = column space of A, W2 plane): solve for span membership + plug into plane |
| B03 | C03 | בסיס ומימד | recognise a basis; n vectors in dimension n | | {(1,2,0),(0,1,3),(1,0,1)} basis of R³ (det 7); {1-x, x-x², 1-x²} three vectors in R2[x] but dependent (sum of first two = third), so not a basis | 21A-B-Q1d: extend a basis of col(C) (C singular, a=0) to a basis of R³ |
| B04 | C04 | בסיס לתת-מרחב שמוגדר בתנאים | general vector -> split by free vars -> basis | | W={(x,y,z,w): x+y=0, z=2w}: basis (1,-1,0,0),(0,0,2,1), dim 2; {p∈R2[x]: p(2)=0}: basis x-2, x²-4, dim 2 | 19A-A-Q4b: basis and dim of W={b=c, a+b-d=0} ⊂ M2x2 |
| B05 | C05 | בסיס מקבוצה פורשת | basis/dim from a spanning set (row and column methods) | | Sp{(1,1,2),(2,3,5),(1,2,3)}: (2,3,5)=(1,1,2)+(1,2,3), dim 2 (row method); columns of (1 2 1 3; 1 2 0 1; 2 4 1 4): pivots in cols 1,3 -> basis (1,1,2),(1,0,1) from the ORIGINAL matrix | 20A-A-Q2c: basis and dim of the column space of A (3x4, rank 2) |
| B06 | C06 | סכום תתי-מרחבים | basis/dim of W1+W2 from the union of bases | | W1=Sp{(1,0,1),(0,1,0)}, W2=Sp{(1,1,1),(0,0,1)}: union rank 3, W1+W2=R³; in R⁴ W1=Sp{(1,1,0,0),(0,1,1,0)}, W2=Sp{(1,2,1,0),(0,0,0,1)}: dim 3 (not 4) | 21B-B-Q4b: basis/dim of W1+W2 in M2x2 and is it all of M2x2 |
| B07 | C07 | חיתוך ומשפט המימדים | W1∩W2 two ways; dimension theorem | | equations: {x+2y-z=0}∩{x=z} -> y=0, Sp{(1,0,1)}, check 2+2-1=3; spans: Sp{(1,1,0),(0,0,1)}∩Sp{(1,0,1),(0,1,0)} = Sp{(1,1,1)} | 23A-B-Q4d: basis/dim of U∩W in R3[x] (U: p(1)=p'(1), W: even) and verify the dimension theorem |
| B08 | C08 | קואורדינטות ומטריצת מעבר | coordinates, transition matrix, converting | | B=((1,2),(1,3)), v=(4,9) -> [v]_B=(3,1); [I]_C^B for B=((1,0),(1,2)), C=((1,1),(0,1)): columns = C-coords of B vectors -> (1 1; -1 1) | 25A-A-Q5d: transition matrix [I]_C^B for B=((2,2),(0,5)), C=((1,3),(2,7)) |
| B09 | C09 | מבחן גמר: תת-מרחבים, בסיס ומימד | real exam parts: basis/dim, intersection, transition | boss | walkthrough only | 22A-A-Q4c: W1∩W2 of two planes given by normals (1,2,-1),(2,1,-1); 25A-A-Q4a: bases of W1={p(0)=p'(0)=p''(0)}, W2={q'(0)=0} in R3[x]; 25A-B-Q5d: [I]_C^B in R1[x], B=(20+20x, 25+24x), C=(1+3x, 3+10x) |

## K: kernel_image (8 levels, K08 boss)

| video id | level | title | goal (short) | boss? | worked examples planned | exam anchor |
|---|---|---|---|---|---|---|
| K01 | C01 | מהי העתקה לינארית | decide linearity; evaluate T | | T(x,y)=(2x-y, 3y) linear (check both rules), T(2,-1)=(5,-3); T(x,y)=(x+y, 5) not (T(0)≠0); T(x,y)=(x, y+x²) not (T(2v)≠2T(v)) | 21B-B-Q5a: prove T: M2x2 -> R², T(A)=(a+b, d+c) is linear |
| K02 | C02 | קואורדינטות ומטריצה סטנדרטית | write the standard matrix, use it to compute | | T: R2[x]->R², T(a+bx+cx²)=(a-c, 2b+c) -> (1 0 -1; 0 2 1); S: M2x2->R², S(A)=(a-d, b+2c) -> (1 0 0 -1; 0 1 2 0), then S of a concrete matrix | 22A-A-Q5d: [F]_E^E from F(2,3)=(7,3), F(3,5)=(5,2) |
| K03 | C03 | הגרעין | basis/dim of Ker, translate back to polynomials/matrices | | T: R3[x]->R² with matrix (1 0 1 1; 0 1 2 -1): Ker basis -1-2x+x², -1+x+x³, dim 2; T: M2x2->R², T(A)=(a+d, b+c): Ker basis (1 0; 0 -1), (0 1; -1 0) | 19A-A-Q6b: Ker T and its dim for T on R3[x] (basis 2+x², -1+x³) |
| K04 | C04 | התמונה | Im basis from pivot columns of the ORIGINAL matrix | | A=(1 2 1; 2 4 3; 1 2 0): col2=2·col1, pivots 1,3 -> Im basis (1,2,1),(1,3,0); show the trap of taking echelon columns | 23B-B-Q5a: dim/basis of Im T, Ker T for T: R2[x]->R⁴ (T(x²)=10T(1)+T(x)) |
| K05 | C05 | משפט המימדים, חח״ע ועל | rank-nullity; decide/justify 1-1 and onto | | T(x,y,z)=(x+y, y+z): dim Ker 1, dim Im 2 -> onto, not 1-1; dimension-only arguments: R³->R² never 1-1, R²->R³ never onto | 21A-B-Q5d: is T: M2x2 -> R2[x] invertible (rank 2, no by dimensions and by kernel) |
| K06 | C06 | פרמטר: שייכות לתמונה ולגרעין | parameter values for v ∈ Im / ∈ Ker via solvability | | Im T = Sp{(1,1,0),(0,1,2)}: (2,5,k) ∈ Im iff k=6; T(x,y,z)=(x+y-z, 2x+y): (1,k,3) ∈ Ker needs k=2 and k=-2 -> no k | 22A-B-Q5c: for which k is (k,7,10) ∈ Im T (T: R3[t]->R³ given on 1,t,t²,t³) |
| K07 | C07 | מטריצה מייצגת בבסיסים אחרים | [T]_C^B and transition matrices | | T(x,y)=(x+2y, 2x+y), B=C=((1,1),(1,-1)): [T]_B^B=diag(3,-1); same T with B=((1,1),(1,-1)), C=E vs C=((1,0),(1,1)) to show column-by-column coordinates | 22B-A-Q5d: [F]_B^B for F(a+bx)=(a-2b)+(-2a+4b)x, B={1-x,1+x} |
| K08 | C08 | בוס: שאלה 5 מהמבחן | real exam parts: Ker/Im, 1-1/onto, parameter, representing matrix | boss | walkthrough only | 22B-B-Q5b: for which k T: R2[x]->R⁴ is onto / 1-1 (never onto; rank 2 at k=±1); 23A-B-Q5c: p,q with (p,5,-5,q) ∈ Ker T (p=10, q=0); 20A-A-Q5d: [T]_{B2}^{B1} for T(x,y,z)=(x-y,-2x+2y,2z) |

## D: diagonalization (8 levels, D08 boss)

| video id | level | title | goal (short) | boss? | worked examples planned | exam anchor |
|---|---|---|---|---|---|---|
| D01 | C01 | וקטור עצמי וערך עצמי | check Av=λv, read off λ | | A=(2 1; 1 2): (1,1) -> (3,3), λ=3; (1,0) -> (2,1), not an eigenvector; lower-triangular A=(2 0 0; 1 3 0; 0 0 4): (0,1,0) -> λ=3 | original בסגנון מבחן: A=(1 2 2; 2 1 2; 2 2 1); check whether (1,1,1), (1,-1,0), (1,2,0) are eigenvectors and give λ (5, -1, no) |
| D02 | C02 | פולינום אופייני ל-2×2 | eigenvalues of 2x2 from det(A-λI) | | (4 2; 1 3): λ²-7λ+10 -> 2,5 (check trace 7, det 10); (0 1; -2 3): λ²-3λ+2 -> 1,2 | 23A-B-Q1d: prove F^T (2x2) has the same eigenvalues as F (same characteristic polynomial) |
| D03 | C03 | וקטורים עצמיים ומרחב עצמי | eigenvector per eigenvalue; dim of eigenspace | | (5 4; 1 2): λ=6 -> (4,1), λ=1 -> (1,-1); diag(2,2,5): eigenspace of 2 has dim 2 | 20B-A-Q4c: all eigenvalues/eigenvectors of B=(3 1 0; 0 2 0; 1 1 4) (2,3,4) |
| D04 | C04 | ערכים עצמיים של מטריצה 3×3 | expand along a row/column with zeros; check trace & det | | (4 0 1; 2 3 2; 1 0 4): expand by column 2 -> (3-λ)((4-λ)²-1) -> 3,3,5; trace 11, det 45 | 21A-A-Q3c: eigenvalues/eigenvectors of B=(6 0 2; 1 4 0; 0 0 3), expand by row 3 (3,4,6) |
| D05 | C05 | ריבוי אלגברי וגיאומטרי: מתי מלכסנים | alg vs geom multiplicity -> diagonalizable? | | (4 0 1; 2 3 2; 1 0 4): λ=3 alg 2, rank(A-3I)=1 -> geom 2, diagonalizable; (1 1 0; 0 1 1; 0 0 2): λ=1 alg 2 geom 1, not | 23B-B-Q3c: B=(1 2 1; -3 6 1; 0 0 4): λ=4 double, geom 2 -> diagonalizable; check PD=BP |
| D06 | C06 | בניית P ו-D ובדיקה | build P,D, verify AP=PD, powers | | (5 4; 1 2): P=(4 1; 1 -1), D=diag(6,1), verify AP=PD, A³=PD³P⁻¹; column order of P must match D | 21B-B-Q3d: B=(-2 1 -1; 1 2 3; 1 -1 0), eigenvalues -1,0,1 distinct -> diagonalizable, find P,D |
| D07 | C07 | הוכחות קצרות על ערכים ווקטורים עצמיים | short proofs from Av=λv | | if A²=A then λ ∈ {0,1}; if A²=0 then λ=0 (start from Av=λv, v≠0) | 22B-B-Q1c: λ eigenvalue of C with eigenvector u -> λ-s eigenvalue of C-sI, same u |
| D08 | C08 | בוס: שאלות מבחן אמיתיות | real exam diagonalization questions | boss | walkthrough only | 20A-A-Q3c: eigenvalues/vectors of A=(1 1 -1; 1 1 1; 1 1 1) (0,1,2); 20A-A-Q3d: P,D with D=P⁻¹AP for the same A; 25B-A-Q3c: B=(7 0 1; 0 6 0; 1 0 7), λ=6 double geom 2, find P,D, check PD=BP |
