# -*- coding: utf-8 -*-
"""Chương 0H9 — Phương pháp toạ độ trong mặt phẳng (Oxy), lớp 10.
Toạ độ vectơ, tích vô hướng, đường thẳng, đường tròn, ba đường conic.
Đề được dựng ngược từ đáp án nguyên/hữu tỉ đẹp (bộ ba Pythagore, điểm nguyên trên đường tròn)."""
import math
from fractions import Fraction
from kmath_sinh import dang, TN, DS, TLN, Lai, L, T, F, tp, can, Can, td, to_hop, ng, dap_so, COS

VT = lambda s: "\\overrightarrow{%s}" % s
BO3 = [(3, 4, 5), (4, 3, 5), (6, 8, 10), (8, 6, 10), (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17), (1, 0, 1), (0, 1, 1)]


def dt(a, b, c):
    """ax+by+c=0 (chuẩn hoá: hệ số đầu dương)."""
    a, b, c = Fraction(a), Fraction(b), Fraction(c)
    if a < 0 or (a == 0 and b < 0):
        a, b, c = -a, -b, -c
    s = to_hop([(a, "x"), (b, "y")])
    if c != 0:
        s += ("+" if c > 0 else "-") + L(abs(c))
    return s + "=0"


def chuan(a, b, c):
    if a < 0 or (a == 0 and b < 0):
        return -a, -b, -c
    return a, b, c


def thay(a, b, c, M):
    """a·x0 + b·y0 + c với dấu đúng."""
    s = "%s\\cdot %s" % (L(a), ng(M[0]))
    s += ("+" if b >= 0 else "-") + "%s\\cdot %s" % (L(abs(b)), ng(M[1]))
    if c:
        s += ("+" if c > 0 else "-") + L(abs(c))
    return s


def gcd3(a, b, c):
    g = math.gcd(math.gcd(abs(int(a)), abs(int(b))), abs(int(c)))
    return chuan(a // g, b // g, c // g) if g else chuan(a, b, c)


def dt_qua(M, n):
    """Đường thẳng qua M có VTPT n → (a, b, c) rút gọn."""
    a, b = n
    c = -(a * M[0] + b * M[1])
    return gcd3(a, b, c)


def hieu(bien, a):
    a = Fraction(a)
    if a == 0:
        return bien
    return "(%s%s%s)" % (bien, "-" if a > 0 else "+", L(abs(a)))


def dtron(a, b, R2):
    return "%s^2+%s^2=%s" % (hieu("x", a), hieu("y", b), L(R2))


def dtron_kt(a, b, c):
    """x^2+y^2-2ax-2by+c=0."""
    s = "x^2+y^2" + to_hop([(-2 * a, "x"), (-2 * b, "y")], dau_cong_dau=True).replace("+0", "")
    if s.endswith("0") and to_hop([(-2 * a, "x"), (-2 * b, "y")]) == "0":
        s = "x^2+y^2"
    c = Fraction(c)
    if c != 0:
        s += ("+" if c > 0 else "-") + L(abs(c))
    return s + "=0"


def vecto(u):
    return "(%s;%s)" % (L(u[0]), L(u[1]))


def nhieu(x):
    ds = []
    for f in (lambda: -x, lambda: x * 2, lambda: x + 1, lambda: x - 1, lambda: x * F(1, 2), lambda: x + 2, lambda: x * 3):
        try:
            v = f()
            if v != x and L(v) not in [L(s) for s in ds]:
                ds.append(v)
        except Exception:
            pass
    return ds


def tn_so(de, x, lg, r, sai=None):
    s = list(sai or []) + r.tron(nhieu(x))
    return TN(de, x, [v for v in s if L(v) != L(x)], lg)


def tln_tron(de, x, lg, n=2):
    try:
        dap_so(x)
        return TLN(de, x, lg)
    except Lai:
        if len(tp(x, n).replace("{,}", ",")) > 4:
            raise Lai()
        return TLN(de.rstrip(".?") + " (\\textit{làm tròn kết quả đến hàng phần %s})." % ("mười" if n == 1 else "trăm"), x, lg + " $\\approx %s$." % tp(x, n), n=n)


def diem_r(r, a=-6, b=6):
    return (r.so(a, b), r.so(a, b))


def tn_vt(de, u, lg, r, them=()):
    sai = [(u[1], u[0]), (-u[0], -u[1]), (u[0], -u[1]), (-u[0], u[1]), (u[0] + 1, u[1]), (u[0], u[1] - 1)] + list(them)
    sai = [vecto(v) for v in sai if tuple(v) != tuple(u)]
    return TN(de, vecto(u), r.tron(sai) if not them else [vecto(v) for v in them if tuple(v) != tuple(u)] + r.tron(sai), lg)


# ================================================================ BÀI 1 — TOẠ ĐỘ CỦA VECTƠ
@dang("0H9-1-1", muc="N", loai="tln", ten="Toạ độ điểm, độ dài đại số trên trục")
def tren_truc(r):
    a, b = r.so(-15, 15), r.so(-15, 15, tru=())
    if a == b:
        raise Lai()
    k = r.chon(["dd", "trung", "dai", "doi"])
    if k == "dd":
        return TLN("Trên trục $x'Ox$ cho hai điểm $A$, $B$ có toạ độ lần lượt là $%d$ và $%d$. Tính độ dài đại số $\\overline{AB}$." % (a, b), b - a,
                   "$\\overline{AB}=x_B-x_A=%d-%s=%d$." % (b, ng(a), b - a))
    if k == "trung":
        if (a + b) % 2:
            raise Lai()
        return TLN("Trên trục $x'Ox$ cho hai điểm $A$, $B$ có toạ độ lần lượt là $%d$ và $%d$. Tìm toạ độ trung điểm $I$ của đoạn $AB$." % (a, b), (a + b) // 2,
                   "$x_I=\\dfrac{x_A+x_B}{2}=\\dfrac{%d+%s}{2}=%d$." % (a, ng(b), (a + b) // 2))
    if k == "dai":
        return TLN("Trên trục $x'Ox$ cho hai điểm $A$, $B$ có toạ độ lần lượt là $%d$ và $%d$. Tính độ dài đoạn thẳng $AB$." % (a, b), abs(b - a),
                   "$AB=|x_B-x_A|=%d$." % abs(b - a))
    return TLN("Trên trục $x'Ox$ cho điểm $A$ có toạ độ $%d$. Tìm toạ độ điểm $B$ sao cho $\\overline{AB}=%d$." % (a, b - a), b, "$x_B=x_A+\\overline{AB}=%d+%s=%d$." % (a, ng(b - a), b))


@dang("0H9-1-2", muc="N", loai="tn", ten="Toạ độ của tổng, hiệu, tích vectơ với số")
def phep_toan(r):
    u, v = diem_r(r, -7, 7), diem_r(r, -7, 7)
    p, q = r.chon([1, 2, 3, -1, -2]), r.chon([1, -1, 2, -2, 3, -3])
    w = (p * u[0] + q * v[0], p * u[1] + q * v[1])
    bt = to_hop([(p, "\\vec u"), (q, "\\vec v")])
    de = "Trong mặt phẳng $Oxy$, cho $\\vec u=%s$ và $\\vec v=%s$. Toạ độ của vectơ $%s$ là" % (vecto(u), vecto(v), bt)
    them = [(p * u[0] - q * v[0], p * u[1] - q * v[1]), (u[0] + v[0], u[1] + v[1]), (p * u[0] + q * v[1], p * u[1] + q * v[0])]
    return tn_vt(de, w, "$%s=%s$." % (bt, vecto(w)), r, them)


@dang("0H9-1-3", muc="N", loai="tn", ten="Toạ độ trung điểm, trọng tâm, đỉnh hình bình hành")
def toa_do_diem(r):
    A, B, C = diem_r(r), diem_r(r), diem_r(r)
    if (B[0] - A[0]) * (C[1] - A[1]) == (B[1] - A[1]) * (C[0] - A[0]):
        raise Lai()
    k = r.chon(["vt", "trung", "tam", "hbh"])
    mo = "Trong mặt phẳng $Oxy$, cho các điểm $A%s$, $B%s$" % (td(A), td(B))
    if k == "vt":
        u = (B[0] - A[0], B[1] - A[1])
        return tn_vt(mo + ". Toạ độ của vectơ $%s$ là" % VT("AB"), u, "$%s=(x_B-x_A;y_B-y_A)=%s$." % (VT("AB"), vecto(u)), r, [(A[0] - B[0], A[1] - B[1]), (A[0] + B[0], A[1] + B[1])])
    if k == "trung":
        I = (F(A[0] + B[0], 2), F(A[1] + B[1], 2))
        return TN(mo + ". Toạ độ trung điểm $I$ của đoạn $AB$ là", td(I), [td((B[0] - A[0], B[1] - A[1])), td((A[0] + B[0], A[1] + B[1])), td((F(B[0] - A[0], 2), F(B[1] - A[1], 2))), td((I[1], I[0]))],
                  "$I\\left(\\dfrac{x_A+x_B}{2};\\dfrac{y_A+y_B}{2}\\right)=%s$." % td(I))
    mo += ", $C%s$" % td(C)
    if k == "tam":
        G = (F(A[0] + B[0] + C[0], 3), F(A[1] + B[1] + C[1], 3))
        return TN(mo + ". Toạ độ trọng tâm $G$ của tam giác $ABC$ là", td(G), [td((A[0] + B[0] + C[0], A[1] + B[1] + C[1])), td((F(A[0] + B[0] + C[0], 2), F(A[1] + B[1] + C[1], 2))), td((G[1], G[0])), td((-G[0], -G[1]))],
                  "$G\\left(\\dfrac{x_A+x_B+x_C}{3};\\dfrac{y_A+y_B+y_C}{3}\\right)=%s$." % td(G))
    D = (A[0] + C[0] - B[0], A[1] + C[1] - B[1])
    return TN(mo + ". Toạ độ điểm $D$ để $ABCD$ là hình bình hành là", td(D), [td((B[0] + C[0] - A[0], B[1] + C[1] - A[1])), td((A[0] + B[0] - C[0], A[1] + B[1] - C[1])), td((-D[0], -D[1])), td((D[1], D[0]))],
              "$ABCD$ là hình bình hành $\\Leftrightarrow %s=%s\\Leftrightarrow D%s$." % (VT("AD"), VT("BC"), td(D)))


@dang("0H9-1-4", muc="H", loai="tln", ten="Hai vectơ cùng phương, ba điểm thẳng hàng")
def cung_phuong(r):
    k = r.dung()
    if k:
        a, b = r.so(-6, 6, khac0=True), r.so(-6, 6, khac0=True)
        t = r.chon([2, 3, -2, -1, F(1, 2), -3])
        c, d = a * t, b * t
        if Fraction(c).denominator != 1 or Fraction(d).denominator != 1:
            raise Lai()
        de = "Trong mặt phẳng $Oxy$, cho $\\vec u=(%d;%d)$ và $\\vec v=(m;%s)$. Tìm $m$ để hai vectơ $\\vec u$, $\\vec v$ cùng phương." % (a, b, L(d))
        return TLN(de, c, "$\\vec u$, $\\vec v$ cùng phương $\\Leftrightarrow \\dfrac{m}{%d}=\\dfrac{%s}{%d}\\Leftrightarrow m=%s$." % (a, L(d), b, L(c)))
    A, u = diem_r(r), (r.so(-4, 4, khac0=True), r.so(-4, 4, khac0=True))
    s, t = r.so(1, 3), r.so(-3, -1)
    B = (A[0] + s * u[0], A[1] + s * u[1])
    C = (A[0] + t * u[0], A[1] + t * u[1])
    de = "Trong mặt phẳng $Oxy$, cho $A%s$, $B%s$ và $C(m;%d)$. Tìm $m$ để ba điểm $A$, $B$, $C$ thẳng hàng." % (td(A), td(B), C[1])
    return TLN(de, C[0], "$%s=%s$, $%s=(m%s;%d)$ cùng phương, suy ra $m=%d$." % (VT("AB"), vecto((B[0] - A[0], B[1] - A[1])), VT("AC"), "-%d" % A[0] if A[0] > 0 else ("+%d" % -A[0] if A[0] else ""), C[1] - A[1], C[0]))


@dang("0H9-1-5", muc="H", loai="tln", ten="Phân tích vectơ theo hai vectơ không cùng phương")
def phan_tich(r):
    a, b = diem_r(r, -5, 5), diem_r(r, -5, 5)
    if a[0] * b[1] - a[1] * b[0] == 0:
        raise Lai()
    x, y = r.so(-4, 4, khac0=True), r.so(-4, 4, khac0=True)
    c = (x * a[0] + y * b[0], x * a[1] + y * b[1])
    hoi = r.chon(["x+y", "x-y", "xy"])
    kq = {"x+y": x + y, "x-y": x - y, "xy": x * y}[hoi]
    de = "Trong mặt phẳng $Oxy$, cho $\\vec a=%s$, $\\vec b=%s$, $\\vec c=%s$. Biết $\\vec c=x\\vec a+y\\vec b$. Tính $%s$." % (vecto(a), vecto(b), vecto(c), hoi.replace("xy", "x\\cdot y"))
    lg = "Giải hệ $\\heva{&%s=%d\\\\&%s=%d}$ được $x=%d$, $y=%d$, nên $%s=%d$." % (to_hop([(a[0], "x"), (b[0], "y")]), c[0], to_hop([(a[1], "x"), (b[1], "y")]), c[1], x, y, hoi.replace("xy", "x\\cdot y"), kq)
    return TLN(de, kq, lg)


@dang("0H9-1-6", muc="V", loai="tln", ten="Toán thực tế: vị trí chuyển động theo vectơ vận tốc")
def chuyen_dong(r):
    A = diem_r(r, -10, 10)
    v = (r.so(-6, 6, khac0=True), r.so(-6, 6, khac0=True))
    t = r.so(2, 5)
    B = (A[0] + t * v[0], A[1] + t * v[1])
    hoi = r.chon(["hoanh", "tung", "kc"])
    de = "Trên màn hình ra-đa (hệ toạ độ $Oxy$, đơn vị km), một tàu xuất phát từ $A%s$ chuyển động thẳng đều với vectơ vận tốc $\\vec v=%s$ (mỗi giờ tàu dịch chuyển theo $\\vec v$). " % (td(A), vecto(v))
    lg = "Sau $%d$ giờ tàu ở vị trí $B$ với $%s=%d\\vec v$, tức $B%s$." % (t, VT("AB"), t, td(B))
    if hoi == "hoanh":
        return TLN(de + "Tìm hoành độ vị trí của tàu sau $%d$ giờ." % t, B[0], lg)
    if hoi == "tung":
        return TLN(de + "Tìm tung độ vị trí của tàu sau $%d$ giờ." % t, B[1], lg)
    d = math.hypot(B[0], B[1])
    return tln_tron(de + "Tính khoảng cách từ tàu đến gốc $O$ sau $%d$ giờ (km)." % t, d, lg + " $OB=\\sqrt{%s^2+%s^2}" % (ng(B[0]), ng(B[1])) + ("=%s$" % L(can(B[0] ** 2 + B[1] ** 2)) if math.isqrt(B[0] ** 2 + B[1] ** 2) ** 2 == B[0] ** 2 + B[1] ** 2 else "$"), 1)


# ================================================================ BÀI 2 — TÍCH VÔ HƯỚNG
@dang("0H9-2-1", muc="N", loai="tn", ten="Tích vô hướng theo toạ độ")
def tich_vh(r):
    u, v = diem_r(r, -7, 7), diem_r(r, -7, 7)
    t = u[0] * v[0] + u[1] * v[1]
    de = "Trong mặt phẳng $Oxy$, cho $\\vec u=%s$ và $\\vec v=%s$. Tích vô hướng $\\vec u\\cdot\\vec v$ bằng" % (vecto(u), vecto(v))
    return tn_so(de, t, "$\\vec u\\cdot\\vec v=%s\\cdot %s+%s\\cdot %s=%d$." % (ng(u[0]), ng(v[0]), ng(u[1]), ng(v[1]), t), r,
                 [u[0] * v[1] + u[1] * v[0], u[0] * v[0] - u[1] * v[1]])


@dang("0H9-2-2", muc="H", loai="tln", ten="Góc giữa hai vectơ theo toạ độ")
def goc_vt(r):
    a, b = r.so(-5, 5), r.so(-5, 5)
    if a == 0 and b == 0:
        raise Lai()
    g = r.chon([0, 45, 90, 135, 180, 45, 135, 90])
    k = r.chon([1, 2, -1]) if g in (0, 180) else r.chon([1, 2])
    rot = {0: (a, b), 45: (a - b, a + b), 90: (-b, a), 135: (-a - b, a - b), 180: (-a, -b)}[g]
    if g in (0, 180):
        k = abs(k) + 1
    v = (k * rot[0], k * rot[1])
    if r.dung():
        v = (rot[0] * k, rot[1] * k)
    de = "Trong mặt phẳng $Oxy$, cho $\\vec u=%s$ và $\\vec v=%s$. Tính số đo góc giữa hai vectơ $\\vec u$, $\\vec v$ (đơn vị: độ)." % (vecto((a, b)), vecto(v))
    t = a * v[0] + b * v[1]
    lg = "$\\cos(\\vec u,\\vec v)=\\dfrac{%d}{\\sqrt{%d}\\cdot\\sqrt{%d}}=%s$, suy ra góc bằng $%d^\\circ$." % (t, a * a + b * b, v[0] ** 2 + v[1] ** 2, L(COS[g]), g)
    return TLN(de, g, lg)


@dang("0H9-2-3", muc="N", loai="tn", ten="Độ dài vectơ, khoảng cách hai điểm")
def do_dai(r):
    A, B = diem_r(r, -8, 8), diem_r(r, -8, 8)
    if A == B:
        raise Lai()
    d2 = (B[0] - A[0]) ** 2 + (B[1] - A[1]) ** 2
    d = can(d2)
    de = "Trong mặt phẳng $Oxy$, cho hai điểm $A%s$ và $B%s$. Độ dài đoạn thẳng $AB$ bằng" % (td(A), td(B))
    sai = [can((B[0] + A[0]) ** 2 + (B[1] + A[1]) ** 2), d2, can(abs(B[0] - A[0]) + abs(B[1] - A[1])) if abs(B[0] - A[0]) + abs(B[1] - A[1]) else 1, abs(B[0] - A[0]) + abs(B[1] - A[1])]
    return TN(de, d, [s for s in sai if L(s) != L(d)] + nhieu(d), "$AB=\\sqrt{(%d)^2+(%d)^2}=%s$." % (B[0] - A[0], B[1] - A[1], L(d)))


@dang("0H9-2-3", muc="H", loai="ds", ten="Đúng/Sai: toạ độ, tích vô hướng trong tam giác")
def ds_tam_giac(r):
    A, B, C = diem_r(r), diem_r(r), diem_r(r)
    if (B[0] - A[0]) * (C[1] - A[1]) == (B[1] - A[1]) * (C[0] - A[0]):
        raise Lai()
    AB, AC = (B[0] - A[0], B[1] - A[1]), (C[0] - A[0], C[1] - A[1])
    t = AB[0] * AC[0] + AB[1] * AC[1]
    G = (F(A[0] + B[0] + C[0], 3), F(A[1] + B[1] + C[1], 3))
    y = []
    tsai = t + r.chon([1, -1, 2]) if r.dung() else t
    y.append(("$%s\\cdot %s=%d$." % (VT("AB"), VT("AC"), tsai), tsai == t, "$%s\\cdot %s=%d$." % (VT("AB"), VT("AC"), t)))
    Gs = G if r.dung() else (G[0], G[1] + 1)
    y.append(("Trọng tâm tam giác $ABC$ là $G%s$." % td(Gs), Gs == G, "$G%s$." % td(G)))
    d2 = AB[0] ** 2 + AB[1] ** 2
    d2s = d2 if r.dung() else d2 + r.chon([1, 2, -1])
    y.append(("$AB=%s$." % L(can(d2s)), d2s == d2, "$AB=\\sqrt{%d}=%s$." % (d2, L(can(d2)))))
    loai = "nhọn" if t > 0 else ("vuông" if t == 0 else "tù")
    loai_s = loai if r.dung() else r.chon([x for x in ("nhọn", "vuông", "tù") if x != loai])
    y.append(("Góc $\\widehat{BAC}$ là góc %s." % loai_s, loai_s == loai, "$\\cos\\widehat{BAC}$ cùng dấu với $%s\\cdot %s=%d$ nên góc $\\widehat{BAC}$ %s." % (VT("AB"), VT("AC"), t, loai)))
    return DS("Trong mặt phẳng $Oxy$, cho tam giác $ABC$ với $A%s$, $B%s$, $C%s$." % (td(A), td(B), td(C)), y)


@dang("0H9-2-4", muc="H", loai="tln", ten="Điều kiện vuông góc")
def vuong_goc(r):
    k = r.dung()
    if k:
        a, b = r.so(-6, 6, khac0=True), r.so(-6, 6, khac0=True)
        m = r.so(-8, 8)
        c = r.so(-6, 6, khac0=True)
        # a*m + b*d = 0 → d = -a m / b
        if (a * m) % b:
            raise Lai()
        d = -a * m // b
        de = "Trong mặt phẳng $Oxy$, cho $\\vec u=(%d;%d)$ và $\\vec v=(m;%d)$. Tìm $m$ để $\\vec u\\perp\\vec v$." % (a, b, d)
        return TLN(de, m, "$\\vec u\\cdot\\vec v=0\\Leftrightarrow %dm%s=0\\Leftrightarrow m=%d$." % (a, "%+d" % (b * d) if b * d else "", m))
    # tam giác vuông tại C, C thuộc Ox
    for _ in range(50):
        x = r.so(-6, 6)
        A = (x + r.so(-5, 5), r.so(1, 6))
        # B = C + t * (-(A-C) rotated) để CA ⊥ CB: chọn B sao cho (A-C)·(B-C)=0
        u = (A[0] - x, A[1])
        s = r.chon([1, -1, 2])
        B = (x - s * u[1], s * u[0])
        if B[1] != 0 and A != B:
            break
    else:
        raise Lai()
    de = "Trong mặt phẳng $Oxy$, cho $A%s$, $B%s$. Biết điểm $C$ thuộc trục $Ox$ sao cho tam giác $ABC$ vuông tại $C$ và hoành độ của $C$ là số nguyên. Tìm hoành độ của $C$." % (td(A), td(B))
    # kiểm tra nghiệm nguyên duy nhất: (A-C)·(B-C)=0 ⇔ c^2 - (xA+xB)c + xA xB + yA yB = 0
    p, q = -(A[0] + B[0]), A[0] * B[0] + A[1] * B[1]
    D = p * p - 4 * q
    ng_ = [z for z in range(-60, 61) if z * z + p * z + q == 0]
    if len(ng_) != 1:
        raise Lai()
    return TLN(de, x, "$C(c;0)$: $%s\\cdot %s=0\\Leftrightarrow c^2%s%s=0$, nghiệm nguyên $c=%d$." % (VT("CA"), VT("CB"), to_hop([(p, "c")], True) if p else "", "%+d" % q if q else "", x))


def tam_ngoai(r):
    """Tâm I nguyên, ba điểm nguyên trên đường tròn bán kính^2 ∈ {25, 50, 65, 100, 169}."""
    R2 = r.chon([25, 50, 65, 100, 169, 25, 10, 5])
    pts = [(x, y) for x in range(-13, 14) for y in range(-13, 14) if x * x + y * y == R2]
    I = diem_r(r, -4, 4)
    for _ in range(30):
        P = r.chon_k(pts, 3)
        a, b, c = P
        if (b[0] - a[0]) * (c[1] - a[1]) != (b[1] - a[1]) * (c[0] - a[0]):
            return I, R2, [(I[0] + p[0], I[1] + p[1]) for p in P]
    raise Lai()


@dang("0H9-2-5", muc="V", loai="tln", ten="Tìm điểm: tâm ngoại tiếp, trực tâm, chân đường cao")
def tim_diem(r):
    I, R2, (A, B, C) = tam_ngoai(r)
    k = r.chon(["tam", "truc", "chan"])
    mo = "Trong mặt phẳng $Oxy$, cho tam giác $ABC$ với $A%s$, $B%s$, $C%s$. " % (td(A), td(B), td(C))
    if k == "tam":
        hoi = r.dung()
        return TLN(mo + "Gọi $I(a;b)$ là tâm đường tròn ngoại tiếp tam giác $ABC$. Tính $%s$." % ("a+b" if hoi else "a-b"), I[0] + I[1] if hoi else I[0] - I[1],
                   "$IA=IB=IC$ cho hệ hai phương trình bậc nhất, giải được $I%s$." % td(I))
    if k == "truc":
        H = (A[0] + B[0] + C[0] - 2 * I[0], A[1] + B[1] + C[1] - 2 * I[1])
        hoi = r.dung()
        return TLN(mo + "Gọi $H(a;b)$ là trực tâm tam giác $ABC$. Tính $%s$." % ("a+b" if hoi else "a-b"), H[0] + H[1] if hoi else H[0] - H[1],
                   "Giải hệ $%s\\cdot %s=0$, $%s\\cdot %s=0$ được $H%s$." % (VT("AH"), VT("BC"), VT("BH"), VT("CA"), td(H)))
    # chân đường cao từ A xuống BC
    u = (C[0] - B[0], C[1] - B[1])
    t = Fraction((A[0] - B[0]) * u[0] + (A[1] - B[1]) * u[1], u[0] ** 2 + u[1] ** 2)
    K = (B[0] + t * u[0], B[1] + t * u[1])
    s = K[0] + K[1]
    if Fraction(s).denominator not in (1, 2, 4, 5):
        raise Lai()
    return TLN(mo + "Gọi $K(a;b)$ là chân đường cao kẻ từ $A$ của tam giác $ABC$. Tính $a+b$.", s,
               "$K$ thuộc $BC$ và $%s\\perp %s$, giải được $K%s$, nên $a+b=%s$." % (VT("AK"), VT("BC"), td(K), L(s)))


@dang("0H9-2-6", muc="V", loai="tln", ten="Cực trị dùng toạ độ")
def cuc_tri(r):
    A = (r.so(-6, 6), r.so(1, 6))
    B = (r.so(-6, 6), r.so(1, 6) * r.chon([1, -1]))
    k = r.chon(["tong_bp", "tong_vt", "tong_dd"])
    if k == "tong_bp":
        # MA^2 + MB^2 nhỏ nhất, M trên Ox → x = (xA+xB)/2
        x = F(A[0] + B[0], 2)
        kq = (x - A[0]) ** 2 + A[1] ** 2 + (x - B[0]) ** 2 + B[1] ** 2
        return TLN("Trong mặt phẳng $Oxy$, cho $A%s$, $B%s$. Điểm $M$ di động trên trục $Ox$. Tìm giá trị nhỏ nhất của $MA^2+MB^2$." % (td(A), td(B)), kq,
                   "$M(x;0)$: $MA^2+MB^2=2x^2%s+%d$ nhỏ nhất khi $x=%s$, giá trị nhỏ nhất bằng $%s$." % (to_hop([(-2 * (A[0] + B[0]), "x")], True) if A[0] + B[0] else "", A[0] ** 2 + A[1] ** 2 + B[0] ** 2 + B[1] ** 2, L(x), L(kq)))
    if k == "tong_vt":
        kq = abs(A[1] + B[1])
        if kq == 0:
            raise Lai()
        return TLN("Trong mặt phẳng $Oxy$, cho $A%s$, $B%s$. Điểm $M$ di động trên trục $Ox$. Tìm giá trị nhỏ nhất của $\\left|%s+%s\\right|$." % (td(A), td(B), VT("MA"), VT("MB")), kq,
                   "$%s+%s=(%s-2x;%d)$ nên độ dài nhỏ nhất bằng $|%d|=%d$ khi $x=%s$." % (VT("MA"), VT("MB"), L(A[0] + B[0]), A[1] + B[1], A[1] + B[1], kq, L(F(A[0] + B[0], 2))))
    # MA + MB nhỏ nhất với A, B khác phía (hoặc phản xạ nếu cùng phía)
    B2 = (B[0], -abs(B[1]))
    kq = math.hypot(B2[0] - A[0], B2[1] - A[1])
    phia = "khác phía" if B[1] < 0 else "cùng phía"
    lg = ("$A$, $B$ %s đối với $Ox$" % phia) + ("" if B[1] < 0 else "; lấy $B'%s$ đối xứng với $B$ qua $Ox$" % td(B2)) + ". $MA+MB\\ge %s=\\sqrt{%d}$" % ("AB" if B[1] < 0 else "AB'", (B2[0] - A[0]) ** 2 + (B2[1] - A[1]) ** 2)
    return tln_tron("Trong mặt phẳng $Oxy$, cho $A%s$, $B%s$. Điểm $M$ di động trên trục $Ox$. Tìm giá trị nhỏ nhất của $MA+MB$." % (td(A), td(B)), kq, lg, 2)


@dang("0H9-2-7", muc="V", loai="tln", ten="Toán thực tế: công của lực theo toạ độ")
def cong_luc(r):
    Fv = (r.so(-20, 20, khac0=True), r.so(-20, 20, khac0=True))
    A, B = diem_r(r, -10, 10), diem_r(r, -10, 10)
    d = (B[0] - A[0], B[1] - A[1])
    W = Fv[0] * d[0] + Fv[1] * d[1]
    if abs(W) > 999 or W == 0:
        raise Lai()
    de = "Trong mặt phẳng $Oxy$ (đơn vị trên các trục là mét), một vật di chuyển thẳng từ $A%s$ đến $B%s$ dưới tác dụng của lực $\\vec F=%s$ (đơn vị: N). Tính công của lực $\\vec F$ (đơn vị: J)." % (td(A), td(B), vecto(Fv))
    return TLN(de, W, "$A_{\\vec F}=\\vec F\\cdot %s=%s\\cdot %s+%s\\cdot %s=%d$ (J)." % (VT("AB"), ng(Fv[0]), ng(d[0]), ng(Fv[1]), ng(d[1]), W))


# ================================================================ BÀI 3 — ĐƯỜNG THẲNG
def dt_ngau(r):
    a, b = r.so(-6, 6), r.so(-6, 6)
    if a == 0 and b == 0:
        raise Lai()
    M = diem_r(r)
    return dt_qua(M, (a, b)), M


@dang("0H9-3-1", muc="N", loai="tn", ten="Vectơ pháp tuyến, chỉ phương, hệ số góc, điểm thuộc đường thẳng")
def yeu_to_dt(r):
    (a, b, c), M = dt_ngau(r)
    pt = dt(a, b, c)
    k = r.chon(["vtpt", "vtcp", "diem", "hsg"])
    mo = "Trong mặt phẳng $Oxy$, cho đường thẳng $d\\colon %s$. " % pt
    if k == "vtpt":
        n = (a, b) if r.dung() else (-a, -b)
        return TN(mo + "Một vectơ pháp tuyến của $d$ là", "\\vec n=" + vecto(n), ["\\vec n=" + vecto(v) for v in [(b, a), (b, -a), (a, -b), (a, c), (-b, a)] if v not in ((a, b), (-a, -b))],
                  "$d$ có vectơ pháp tuyến $(%d;%d)$, mọi vectơ khác $\\vec 0$ cùng phương với nó cũng là vectơ pháp tuyến." % (a, b))
    if k == "vtcp":
        u = (-b, a) if r.dung() else (b, -a)
        return TN(mo + "Một vectơ chỉ phương của $d$ là", "\\vec u=" + vecto(u), ["\\vec u=" + vecto(v) for v in [(a, b), (b, a), (-a, -b), (a, -b) if a * b else (a + 1, b)] if v not in ((-b, a), (b, -a))],
                  "$d$ có vectơ pháp tuyến $(%d;%d)$ nên có vectơ chỉ phương $(%d;%d)$." % (a, b, -b, a))
    if k == "diem":
        sai = []
        for _ in range(40):
            P = (M[0] + r.so(-2, 2), M[1] + r.so(-2, 2))
            if a * P[0] + b * P[1] + c != 0 and td(P) not in sai:
                sai.append(td(P))
        return TN(mo + "Điểm nào sau đây thuộc $d$?", td(M), sai, "Thay toạ độ vào phương trình: $%s=0$." % thay(a, b, c, M))
    if b == 0:
        raise Lai()
    hs = F(-a, b)
    return tn_so(mo + "Hệ số góc của $d$ bằng", hs, "$y=%s x%s$ nên hệ số góc là $%s$." % (L(hs), "" if c == 0 else ("+" if -c * b > 0 else "-") + L(abs(F(-c, b))), L(hs)), r, [F(a, b), F(b, a) if a else 2, F(-b, a) if a else 3])


@dang("0H9-3-2", muc="H", loai="tn", ten="Viết phương trình đường thẳng")
def viet_dt(r):
    k = r.chon(["hai_diem", "song_song", "vuong_goc", "vtpt"])
    A = diem_r(r)
    if k == "hai_diem":
        B = diem_r(r)
        if A == B:
            raise Lai()
        u = (B[0] - A[0], B[1] - A[1])
        n = (-u[1], u[0])
        de = "Trong mặt phẳng $Oxy$, phương trình đường thẳng đi qua hai điểm $A%s$ và $B%s$ là" % (td(A), td(B))
        lg = "$%s=%s$ nên đường thẳng có vectơ pháp tuyến $%s$." % (VT("AB"), vecto(u), vecto(n))
        sai_n = [u, (n[0], -n[1])]
    elif k == "vtpt":
        n = (r.so(-6, 6), r.so(-6, 6))
        if n == (0, 0):
            raise Lai()
        de = "Trong mặt phẳng $Oxy$, phương trình đường thẳng đi qua $A%s$ và có vectơ pháp tuyến $\\vec n=%s$ là" % (td(A), vecto(n))
        lg = "Ta có $%s%s+%s%s=0$." % (L(n[0]), hieu("x", A[0]), ng(n[1]), hieu("y", A[1]))
        sai_n = [(-n[1], n[0]), (n[1], n[0])]
    else:
        (a, b, c), _ = dt_ngau(r)
        n = (a, b) if k == "song_song" else (-b, a)
        de = "Trong mặt phẳng $Oxy$, phương trình đường thẳng đi qua $A%s$ và %s với đường thẳng $\\Delta\\colon %s$ là" % (td(A), "song song" if k == "song_song" else "vuông góc", dt(a, b, c))
        lg = "Đường thẳng cần tìm có vectơ pháp tuyến $%s$." % vecto(n)
        sai_n = [(-b, a) if k == "song_song" else (a, b)]
    a, b, c = dt_qua(A, n)
    if k == "song_song" and gcd3(*dt_qua(A, n)) == gcd3(*dt_qua(A, n)) and False:
        pass
    dung = dt(a, b, c)
    sai = [dt(a, b, -c) if c else dt(a, b, 1)]
    for m in sai_n:
        if m != (0, 0):
            sai.append(dt(*dt_qua(A, m)))
    sai += [dt(a, b, c + 1), dt(b, a, c), dt(a, -b, c)]
    return TN(de, dung, [s for s in sai if s != dung], lg + " Phương trình: $%s$." % dung)


@dang("0H9-3-3", muc="N", loai="tn", ten="Vị trí tương đối của hai đường thẳng")
def vi_tri(r):
    (a, b, c), M = dt_ngau(r)
    k = r.chon(["cat", "ss", "trung", "vg"])
    t = r.chon([1, 2, -1, 3])
    if k == "ss":
        a2, b2, c2 = t * a, t * b, t * c + r.chon([1, 2, -3])
    elif k == "trung":
        a2, b2, c2 = t * a, t * b, t * c
    elif k == "vg":
        a2, b2, c2 = -b * t, a * t, r.so(-9, 9)
    else:
        a2, b2, c2 = r.so(-6, 6), r.so(-6, 6), r.so(-9, 9)
        if a * b2 - a2 * b == 0 or a * a2 + b * b2 == 0:
            raise Lai()
    ten = {"cat": "Cắt nhau nhưng không vuông góc", "ss": "Song song", "trung": "Trùng nhau", "vg": "Vuông góc"}
    de = "Trong mặt phẳng $Oxy$, vị trí tương đối của hai đường thẳng $d_1\\colon %s$ và $d_2\\colon %s$ là" % (dt(a, b, c), dt(a2, b2, c2))
    return TN(de, ten[k], [v for kk, v in ten.items() if kk != k], "So sánh các hệ số: $\\vec n_1=(%d;%d)$, $\\vec n_2=(%d;%d)$, kết luận: %s." % (a, b, a2, b2, ten[k].lower()), bao=False)


@dang("0H9-3-4", muc="H", loai="tln", ten="Góc giữa hai đường thẳng")
def goc_dt(r):
    a, b = r.so(-5, 5), r.so(-5, 5)
    if a == 0 and b == 0:
        raise Lai()
    g = r.chon([45, 90, 45, 0])
    n2 = {45: r.chon([(a - b, a + b), (a + b, b - a)]), 90: (-b, a), 0: (a, b)}[g]
    k = r.chon([1, 2, -1])
    n2 = (k * n2[0], k * n2[1])
    c1, c2 = r.so(-9, 9), r.so(-9, 9)
    if g == 0 and abs(k) == 1 and c1 == k * c2:
        c2 += 1
    de = "Trong mặt phẳng $Oxy$, tính số đo góc giữa hai đường thẳng $d_1\\colon %s$ và $d_2\\colon %s$ (đơn vị: độ)." % (dt(a, b, c1), dt(n2[0], n2[1], c2))
    t = abs(a * n2[0] + b * n2[1])
    return TLN(de, g, "$\\cos(d_1,d_2)=\\dfrac{|%d|}{\\sqrt{%d}\\cdot\\sqrt{%d}}=%s$, suy ra góc bằng $%d^\\circ$." % (t, a * a + b * b, n2[0] ** 2 + n2[1] ** 2, L(COS[g]), g))


@dang("0H9-3-5", muc="H", loai="tn", ten="Khoảng cách từ một điểm đến đường thẳng")
def khoang_cach(r):
    a, b, n = r.chon(BO3)
    a, b = a * r.chon([1, -1]), b * r.chon([1, -1])
    c = r.so(-12, 12)
    a, b, c = chuan(a, b, c)
    M = diem_r(r)
    tu = abs(a * M[0] + b * M[1] + c)
    if tu == 0:
        raise Lai()
    d = F(tu, n)
    de = "Trong mặt phẳng $Oxy$, khoảng cách từ điểm $M%s$ đến đường thẳng $\\Delta\\colon %s$ bằng" % (td(M), dt(a, b, c))
    return tn_so(de, d, "$d(M,\\Delta)=\\dfrac{|%s|}{\\sqrt{%s^2+%s^2}}=%s$." % (thay(a, b, c, M), ng(a), ng(b), L(d)), r,
                 [F(tu, n * n), tu, F(abs(a * M[0] + b * M[1] - c), n) if c else F(tu + 1, n)])


@dang("0H9-3-5", muc="V", loai="tln", ten="Khoảng cách giữa hai đường thẳng song song")
def kc_ss(r):
    a, b, n = r.chon(BO3[:8])
    a, b = a * r.chon([1, -1]), b * r.chon([1, -1])
    c1 = r.so(-15, 15)
    c2 = c1 + r.chon([5, 10, 13, 15, 17, 20, 26, 30]) * r.chon([1, -1])
    if a < 0 or (a == 0 and b < 0):
        a, b, c1, c2 = -a, -b, -c1, -c2
    d = F(abs(c2 - c1), n)
    de = "Trong mặt phẳng $Oxy$, tính khoảng cách giữa hai đường thẳng song song $d_1\\colon %s$ và $d_2\\colon %s$." % (dt(a, b, c1), dt(a, b, c2))
    return tln_tron(de, d, "$d(d_1,d_2)=\\dfrac{|%d-%s|}{\\sqrt{%s^2+%s^2}}=%s$." % (c1, ng(c2), ng(a), ng(b), L(d)))


@dang("0H9-3-6", muc="V", loai="tln", ten="Hình chiếu, điểm đối xứng qua đường thẳng")
def hinh_chieu(r):
    a, b = r.so(-4, 4), r.so(-4, 4)
    if a == 0 and b == 0:
        raise Lai()
    if a < 0 or (a == 0 and b < 0):
        a, b = -a, -b
    H = diem_r(r, -5, 5)
    t = r.chon([1, -1, 2, -2])
    M = (H[0] + t * a, H[1] + t * b)
    c = -(a * H[0] + b * H[1])
    k = r.dung()
    if k:
        hoi = r.dung()
        return TLN("Trong mặt phẳng $Oxy$, cho điểm $M%s$ và đường thẳng $d\\colon %s$. Gọi $H(a;b)$ là hình chiếu vuông góc của $M$ lên $d$. Tính $%s$." % (td(M), dt(a, b, c), "a+b" if hoi else "a-b"),
                   H[0] + H[1] if hoi else H[0] - H[1], "$H=M+t\\vec n$ với $\\vec n=(%d;%d)$, thay vào $d$ được $t=%d$, $H%s$." % (a, b, -t, td(H)))
    N = (2 * H[0] - M[0], 2 * H[1] - M[1])
    hoi = r.dung()
    return TLN("Trong mặt phẳng $Oxy$, cho điểm $M%s$ và đường thẳng $d\\colon %s$. Gọi $M'(a;b)$ là điểm đối xứng với $M$ qua $d$. Tính $%s$." % (td(M), dt(a, b, c), "a+b" if hoi else "a-b"),
               N[0] + N[1] if hoi else N[0] - N[1], "Hình chiếu của $M$ lên $d$ là $H%s$, $H$ là trung điểm $MM'$ nên $M'%s$." % (td(H), td(N)))


@dang("0H9-3-7", muc="V", loai="tn", ten="Đường thẳng trong tam giác (đường cao, trung tuyến)")
def dt_tam_giac(r):
    A, B, C = diem_r(r), diem_r(r), diem_r(r)
    if (B[0] - A[0]) * (C[1] - A[1]) == (B[1] - A[1]) * (C[0] - A[0]):
        raise Lai()
    k = r.chon(["cao", "trung_tuyen", "trung_truc"])
    mo = "Trong mặt phẳng $Oxy$, cho tam giác $ABC$ với $A%s$, $B%s$, $C%s$. " % (td(A), td(B), td(C))
    BC = (C[0] - B[0], C[1] - B[1])
    if k == "cao":
        n, P, ten = BC, A, "đường cao kẻ từ $A$"
        lg = "Đường cao qua $A$ nhận $%s=%s$ làm vectơ pháp tuyến." % (VT("BC"), vecto(BC))
    elif k == "trung_tuyen":
        M = (F(B[0] + C[0], 2), F(B[1] + C[1], 2))
        u = (M[0] - A[0], M[1] - A[1])
        if u == (0, 0):
            raise Lai()
        n = (-u[1] * 2, u[0] * 2)
        n = (int(n[0]), int(n[1]))
        P, ten = A, "đường trung tuyến kẻ từ $A$"
        lg = "Trung điểm $BC$ là $M%s$; đường trung tuyến đi qua $A$ và $M$." % td(M)
    else:
        P = (F(B[0] + C[0], 2), F(B[1] + C[1], 2))
        n, ten = BC, "đường trung trực của cạnh $BC$"
        lg = "Đường trung trực đi qua trung điểm $M%s$ của $BC$ và nhận $%s=%s$ làm vectơ pháp tuyến." % (td(P), VT("BC"), vecto(BC))
    a, b = n
    c = -(a * P[0] + b * P[1])
    if Fraction(c).denominator != 1:
        a, b, c = 2 * a, 2 * b, 2 * c
    a, b, c = gcd3(int(a), int(b), int(c))
    dung = dt(a, b, c)
    sai = [dt(*gcd3(*[int(x) for x in (-b, a, b * A[0] - a * A[1])])), dt(a, b, -c) if c else dt(a, b, 2), dt(a, b, c + r.chon([1, -1, 2])), dt(b, a, c)]
    return TN(mo + "Phương trình %s là" % ten, dung, [s for s in sai if s != dung], lg + " Phương trình: $%s$." % dung)


@dang("0H9-3-7", muc="H", loai="tln", ten="Diện tích tam giác theo toạ độ")
def dien_tich(r):
    A, B, C = diem_r(r), diem_r(r), diem_r(r)
    S2 = abs((B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0]))
    if S2 == 0:
        raise Lai()
    S = F(S2, 2)
    return TLN("Trong mặt phẳng $Oxy$, tính diện tích tam giác $ABC$ với $A%s$, $B%s$, $C%s$." % (td(A), td(B), td(C)), S,
               "$S=\\dfrac12\\,BC\\cdot d(A,BC)=\\dfrac12\\left|(x_B-x_A)(y_C-y_A)-(x_C-x_A)(y_B-y_A)\\right|=%s$." % L(S))


@dang("0H9-3-8", muc="V", loai="tln", ten="Toán thực tế: khoảng cách đến đường thẳng")
def thuc_te_dt(r):
    a, b, n = r.chon(BO3[:8])
    a, b = a * r.chon([1, -1]), b * r.chon([1, -1])
    c = r.so(-40, 40)
    a, b, c = chuan(a, b, c)
    M = diem_r(r, -10, 10)
    tu = abs(a * M[0] + b * M[1] + c)
    if tu == 0:
        raise Lai()
    d = F(tu, n)
    ng_ = r.chon([("Một con đường thẳng có phương trình $%s$ trên bản đồ toạ độ $Oxy$ (đơn vị: km). Một ngôi nhà ở vị trí $M%s$. Người ta làm một đường ống nước thẳng ngắn nhất từ nhà ra con đường. Tính chiều dài đường ống (km).", "Đường ống ngắn nhất là đoạn vuông góc"),
                  ("Trên một hệ toạ độ $Oxy$ (đơn vị: km), một tàu chuyển động theo đường thẳng $%s$. Một hải đăng đặt tại $M%s$. Tính khoảng cách ngắn nhất từ tàu đến hải đăng (km).", "Khoảng cách ngắn nhất là khoảng cách từ $M$ đến đường thẳng")])
    de = ng_[0] % (dt(a, b, c), td(M))
    return tln_tron(de, d, ng_[1] + ": $d=\\dfrac{|%s|}{%d}=%s$." % (thay(a, b, c, M), n, L(d)), 1)


@dang("0H9-3-9", muc="H", loai="tn", ten="Phương trình tham số, chính tắc của đường thẳng")
def tham_so(r):
    M = diem_r(r)
    u = (r.so(-5, 5, khac0=True), r.so(-5, 5, khac0=True))
    ts = "\\heva{&x=%s\\\\&y=%s}" % ((L(M[0]) if M[0] else "") + to_hop([(u[0], "t")], dau_cong_dau=bool(M[0])), (L(M[1]) if M[1] else "") + to_hop([(u[1], "t")], dau_cong_dau=bool(M[1])))
    k = r.chon(["tong_quat", "vtcp", "diem", "chinh_tac"])
    mo = "Trong mặt phẳng $Oxy$, cho đường thẳng $d\\colon %s$ ($t\\in\\mathbb R$). " % ts
    if k == "tong_quat":
        a, b, c = dt_qua(M, (u[1], -u[0]))
        dung = dt(a, b, c)
        sai = [dt(*dt_qua(M, u)), dt(a, b, -c) if c else dt(a, b, 3), dt(*dt_qua((u[0], u[1]), (u[1], -u[0]))), dt(a, -b, c)]
        return TN(mo + "Phương trình tổng quát của $d$ là", dung, [s for s in sai if s != dung], "$d$ đi qua $%s$, vectơ pháp tuyến $(%d;%d)$: $%s$." % (td(M), u[1], -u[0], dung))
    if k == "vtcp":
        return TN(mo + "Một vectơ chỉ phương của $d$ là", "\\vec u=" + vecto(u), ["\\vec u=" + vecto(v) for v in [M, (u[1], -u[0]), (u[1], u[0]), (-u[1], u[0])] if v != u and v != (-u[0], -u[1])],
                  "Hệ số của $t$ cho vectơ chỉ phương $%s$." % vecto(u))
    if k == "diem":
        t = r.chon([-2, -1, 1, 2, 3])
        P = (M[0] + t * u[0], M[1] + t * u[1])
        sai = [td((P[0] + 1, P[1])), td((u[0], u[1])), td((P[1], P[0])) if P[0] != P[1] else td((P[0], P[1] + 2)), td((M[0] - u[0] * t, M[1] + u[1] * t)) if t * u[0] else td((P[0] - 1, P[1]))]
        return TN(mo + "Điểm nào sau đây thuộc $d$?", td(P), [s for s in sai if s != td(P)], "Với $t=%d$ ta được điểm $%s$." % (t, td(P)))
    ct = "\\dfrac{%s}{%d}=\\dfrac{%s}{%d}" % (hieu("x", M[0]).strip("()"), u[0], hieu("y", M[1]).strip("()"), u[1])
    sai = ["\\dfrac{%s}{%d}=\\dfrac{%s}{%d}" % (hieu("x", -M[0]).strip("()"), u[0], hieu("y", -M[1]).strip("()"), u[1]),
           "\\dfrac{%s}{%d}=\\dfrac{%s}{%d}" % (hieu("x", M[0]).strip("()"), u[1], hieu("y", M[1]).strip("()"), u[0]),
           "\\dfrac{%s}{%d}=\\dfrac{%s}{%d}" % (hieu("x", u[0]).strip("()"), M[0] or 1, hieu("y", u[1]).strip("()"), M[1] or 1)]
    return TN(mo + "Phương trình chính tắc của $d$ là", ct, [s for s in sai if s != ct], "$d$ đi qua $%s$ và có vectơ chỉ phương $%s$." % (td(M), vecto(u)))


# ================================================================ BÀI 4 — ĐƯỜNG TRÒN
def tron_ngau(r):
    I = diem_r(r, -6, 6)
    R = r.so(1, 9)
    return I, R


@dang("0H9-4-1", muc="N", loai="tn", ten="Tìm tâm và bán kính đường tròn")
def tam_bk(r):
    I, R = tron_ngau(r)
    kt = r.dung()
    c = I[0] ** 2 + I[1] ** 2 - R * R
    pt = dtron_kt(I[0], I[1], c) if kt else dtron(I[0], I[1], R * R)
    hoi = r.dung()
    de = "Trong mặt phẳng $Oxy$, cho đường tròn $(C)\\colon %s$. %s" % (pt, "Tâm của $(C)$ là" if hoi else "Bán kính của $(C)$ bằng")
    if hoi:
        return TN(de, "I" + td(I), ["I" + td(v) for v in [(-I[0], -I[1]), (I[1], I[0]), (2 * I[0], 2 * I[1]), (-2 * I[0], -2 * I[1])] if v != I], "Tâm $I%s$." % td(I))
    sai = [R * R, 2 * R, R + 1] + ([can(abs(c))] if c and can(abs(c)) != R else [])
    return TN(de, R, [s for s in sai if s != R], "$R=%s$." % ("\\sqrt{a^2+b^2-c}=\\sqrt{%d}=%d" % (R * R, R) if kt else "\\sqrt{%d}=%d" % (R * R, R)))


@dang("0H9-4-1", muc="H", loai="tln", ten="Điều kiện để phương trình là phương trình đường tròn")
def dk_tron(r):
    a, b = r.so(-5, 5), r.so(-5, 5)
    k = r.so(-10, 10)
    # x^2+y^2-2ax-2by+(m+k)=0 là đường tròn ⇔ a^2+b^2-m-k>0 ⇔ m < a^2+b^2-k
    M = a * a + b * b - k
    de = "Trong mặt phẳng $Oxy$, có bao nhiêu giá trị nguyên dương của $m$ để phương trình $x^2+y^2%s+m%s=0$ là phương trình của một đường tròn?" % (
        to_hop([(-2 * a, "x"), (-2 * b, "y")], dau_cong_dau=True) if (a or b) else "", "%+d" % k if k else "")
    so = max(0, M - 1)
    if so == 0 or so > 60:
        raise Lai()
    return TLN(de, so, "Điều kiện $a^2+b^2-c>0\\Leftrightarrow %d-(m%s)>0\\Leftrightarrow m<%d$. Có $%d$ giá trị nguyên dương." % (a * a + b * b, "%+d" % k if k else "", M, so))


@dang("0H9-4-2", muc="H", loai="tn", ten="Viết phương trình đường tròn")
def viet_tron(r):
    k = r.chon(["qua", "dk", "tiep"])
    I = diem_r(r, -6, 6)
    if k == "qua":
        A = (I[0] + r.so(-5, 5), I[1] + r.so(-5, 5))
        if A == I:
            raise Lai()
        R2 = (A[0] - I[0]) ** 2 + (A[1] - I[1]) ** 2
        de = "Trong mặt phẳng $Oxy$, phương trình đường tròn tâm $I%s$ và đi qua điểm $A%s$ là" % (td(I), td(A))
        lg = "$R^2=IA^2=%d$." % R2
    elif k == "dk":
        u = (r.so(-4, 4), r.so(-4, 4))
        if u == (0, 0):
            raise Lai()
        A, B = (I[0] - u[0], I[1] - u[1]), (I[0] + u[0], I[1] + u[1])
        R2 = u[0] ** 2 + u[1] ** 2
        de = "Trong mặt phẳng $Oxy$, phương trình đường tròn đường kính $AB$ với $A%s$, $B%s$ là" % (td(A), td(B))
        lg = "Tâm là trung điểm $I%s$ của $AB$, $R^2=\\dfrac{AB^2}{4}=%d$." % (td(I), R2)
    else:
        a, b, n = r.chon(BO3)
        a, b = a * r.chon([1, -1]), b * r.chon([1, -1])
        h = r.so(1, 4) * n
        c = h - a * I[0] - b * I[1] if r.dung() else -h * 1 - a * I[0] - b * I[1]
        dd = abs(a * I[0] + b * I[1] + c)
        R = F(dd, n)
        R2 = R * R
        de = "Trong mặt phẳng $Oxy$, phương trình đường tròn tâm $I%s$ và tiếp xúc với đường thẳng $\\Delta\\colon %s$ là" % (td(I), dt(a, b, c))
        lg = "$R=d(I,\\Delta)=%s$." % L(R)
    dung = dtron(I[0], I[1], R2)
    sai = [dtron(-I[0], -I[1], R2), dtron(I[0], I[1], can(R2) if can(R2) != R2 else R2 + 1), dtron(I[0], I[1], 2 * R2), dtron(I[1], I[0], R2) if I[0] != I[1] else dtron(I[0], I[1], R2 + 2)]
    return TN(de, dung, [s for s in sai if s != dung], lg + " Phương trình: $%s$." % dung)


@dang("0H9-4-3", muc="H", loai="tn", ten="Phương trình tiếp tuyến của đường tròn")
def tiep_tuyen(r):
    I = diem_r(r, -5, 5)
    p, q, n = r.chon(BO3)
    p, q = p * r.chon([1, -1]), q * r.chon([1, -1])
    M = (I[0] + p, I[1] + q)
    R2 = n * n
    a, b, c = dt_qua(M, (p, q))
    dung = dt(a, b, c)
    sai = [dt(*dt_qua(M, (-q, p))), dt(*dt_qua(I, (p, q))), dt(a, b, -c) if c else dt(a, b, 1), dt(*dt_qua((M[0] + 1, M[1]), (p, q)))]
    de = "Trong mặt phẳng $Oxy$, cho đường tròn $(C)\\colon %s$ và điểm $M%s$ thuộc $(C)$. Phương trình tiếp tuyến của $(C)$ tại $M$ là" % (dtron(I[0], I[1], R2), td(M))
    return TN(de, dung, [s for s in sai if s != dung], "Tiếp tuyến tại $M$ nhận $%s=%s$ làm vectơ pháp tuyến: $%s$." % (VT("IM"), vecto((p, q)), dung))


@dang("0H9-4-4", muc="H", loai="tn", ten="Vị trí tương đối của đường thẳng và đường tròn")
def vi_tri_tron(r):
    I, R = tron_ngau(r)
    a, b, n = r.chon(BO3)
    a, b = a * r.chon([1, -1]), b * r.chon([1, -1])
    k = r.chon(["cat", "tiep", "khong"])
    d = {"cat": r.so(0, max(0, R * n - 1)), "tiep": R * n, "khong": R * n + r.so(1, 2 * n)}[k]
    c = d * r.chon([1, -1]) - a * I[0] - b * I[1]
    ten = {"cat": "Cắt nhau tại hai điểm phân biệt", "tiep": "Tiếp xúc nhau", "khong": "Không có điểm chung"}
    de = "Trong mặt phẳng $Oxy$, vị trí tương đối của đường thẳng $\\Delta\\colon %s$ và đường tròn $(C)\\colon %s$ là" % (dt(a, b, c), dtron(I[0], I[1], R * R))
    sai = [v for kk, v in ten.items() if kk != k] + ["Cắt nhau tại ba điểm"]
    return TN(de, ten[k], sai, "$d(I,\\Delta)=%s$ so với $R=%d$." % (L(F(d, n)), R), bao=False)


@dang("0H9-4-5", muc="V", loai="tln", ten="Dây cung: đường thẳng cắt đường tròn")
def day_cung(r):
    I = diem_r(r, -5, 5)
    a, b, n = r.chon(BO3)
    a, b = a * r.chon([1, -1]), b * r.chon([1, -1])
    h, nua, R = r.chon([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (6, 8, 10), (8, 6, 10), (1, 1, None), (2, 3, None)])
    if R is None:
        R2 = h * h + nua * nua
    else:
        R2 = R * R
    c = h * n * r.chon([1, -1]) - a * I[0] - b * I[1]
    AB = 2 * math.sqrt(R2 - h * h)
    de = "Trong mặt phẳng $Oxy$, đường thẳng $\\Delta\\colon %s$ cắt đường tròn $(C)\\colon %s$ tại hai điểm $A$, $B$. Tính độ dài đoạn $AB$." % (dt(a, b, c), dtron(I[0], I[1], R2))
    return tln_tron(de, AB if R2 - h * h not in (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144) else 2 * math.isqrt(R2 - h * h),
                    "$d(I,\\Delta)=%d$, $AB=2\\sqrt{R^2-d^2}=2\\sqrt{%d-%d}%s$" % (h, R2, h * h, "=%d" % (2 * math.isqrt(R2 - h * h)) if math.isqrt(R2 - h * h) ** 2 == R2 - h * h else ""), 2)


@dang("0H9-4-6", muc="V", loai="tn", ten="Đường tròn ngoại tiếp tam giác")
def ngoai_tiep(r):
    I, R2, (A, B, C) = tam_ngoai(r)
    c = I[0] ** 2 + I[1] ** 2 - R2
    dung = dtron_kt(I[0], I[1], c)
    sai = [dtron_kt(-I[0], -I[1], c), dtron_kt(I[0], I[1], -c) if c else dtron_kt(I[0], I[1], 1), dtron_kt(I[1], I[0], c) if I[0] != I[1] else dtron_kt(I[0], I[1], c + 2), dtron_kt(2 * I[0], 2 * I[1], c) if I != (0, 0) else dtron_kt(1, 1, c)]
    de = "Trong mặt phẳng $Oxy$, phương trình đường tròn đi qua ba điểm $A%s$, $B%s$, $C%s$ là" % (td(A), td(B), td(C))
    return TN(de, dung, [s for s in sai if s != dung], "Gọi $(C)\\colon x^2+y^2-2ax-2by+c=0$, thay toạ độ ba điểm giải được $a=%d$, $b=%d$, $c=%d$." % (I[0], I[1], c))


@dang("0H9-4-7", muc="V", loai="tln", ten="Toán thực tế: vùng phủ sóng, đường tròn")
def phu_song(r):
    I = diem_r(r, -10, 10)
    R = r.so(3, 15)
    a, b, n = r.chon(BO3[:8])
    a, b = a * r.chon([1, -1]), b * r.chon([1, -1])
    h = r.so(0, R - 1)
    c = h * n * r.chon([1, -1]) - a * I[0] - b * I[1]
    L_ = 2 * math.sqrt(R * R - h * h)
    de = "Một trạm phát sóng đặt tại vị trí $I%s$ trên hệ toạ độ $Oxy$ (đơn vị: km), vùng phủ sóng là hình tròn bán kính $%d$ km. Một con đường thẳng có phương trình $%s$. Tính độ dài đoạn đường nằm trong vùng phủ sóng (km)." % (
        td(I), R, dt(a, b, c))
    return tln_tron(de, L_ if math.isqrt(R * R - h * h) ** 2 != R * R - h * h else 2 * math.isqrt(R * R - h * h), "$d(I,\\Delta)=%d$, độ dài $=2\\sqrt{%d^2-%d^2}%s$" % (h, R, h, "=%d" % (2 * math.isqrt(R * R - h * h)) if math.isqrt(R * R - h * h) ** 2 == R * R - h * h else ""), 1)


# ================================================================ BÀI 5 — BA ĐƯỜNG CONIC
ELIP = [(5, 4, 3), (5, 3, 4), (13, 12, 5), (13, 5, 12), (10, 8, 6), (10, 6, 8), (17, 15, 8), (17, 8, 15), (25, 24, 7), (25, 7, 24), (3, 2, None), (4, 2, None), (4, 3, None), (6, 4, None)]
HYP = [(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (6, 8, 10), (8, 6, 10), (8, 15, 17), (2, 1, None), (3, 1, None), (2, 3, None), (1, 2, None)]


def elip(r):
    a, b, c = r.chon(ELIP)
    c = can(a * a - b * b) if c is None else c
    return a, b, c


def hyp(r):
    a, b, c = r.chon(HYP)
    c = can(a * a + b * b) if c is None else c
    return a, b, c


def pt_conic(a2, b2, dau="+"):
    return "\\dfrac{x^2}{%d}%s\\dfrac{y^2}{%d}=1" % (a2, dau, b2)


@dang("0H9-5-1", muc="N", loai="tn", ten="Xác định các yếu tố của elip")
def yeu_to_elip(r):
    a, b, c = elip(r)
    pt = pt_conic(a * a, b * b)
    k = r.chon(["truc_lon", "truc_be", "tieu_cu", "tieu_diem", "dinh"])
    mo = "Trong mặt phẳng $Oxy$, cho elip $(E)\\colon %s$. " % pt
    if k == "truc_lon":
        return TN(mo + "Độ dài trục lớn của $(E)$ bằng", 2 * a, [a, 2 * b, a * a, 2 * c if c != a else b], "$a=%d$ nên độ dài trục lớn $2a=%d$." % (a, 2 * a))
    if k == "truc_be":
        return TN(mo + "Độ dài trục bé của $(E)$ bằng", 2 * b, [b, 2 * a, b * b, 2 * c if 2 * c != 2 * b else a], "$b=%d$ nên độ dài trục bé $2b=%d$." % (b, 2 * b))
    if k == "tieu_cu":
        return TN(mo + "Tiêu cự của $(E)$ bằng", 2 * c, [c, can(a * a + b * b) * 2, 2 * a, 2 * b], "$c=\\sqrt{a^2-b^2}=%s$ nên tiêu cự $2c=%s$." % (L(c), L(2 * c)))
    if k == "tieu_diem":
        return TN(mo + "Một tiêu điểm của $(E)$ là", "F" + td((c, 0)), ["F" + td(v) for v in [(0, c), (a, 0), (can(a * a + b * b), 0), (b, 0)]], "$c=%s$, tiêu điểm $F_1(-%s;0)$, $F_2(%s;0)$." % (L(c), L(c), L(c)))
    return TN(mo + "Một đỉnh của $(E)$ là", "A" + td((-a, 0)) if r.dung() else "B" + td((0, b)), ["A" + td(v) for v in [(-b, 0), (0, a), (c, 0) if c != b else (a * a, 0), (-a * a, 0)]],
              "Các đỉnh: $(\\pm %d;0)$, $(0;\\pm %d)$." % (a, b))


@dang("0H9-5-2", muc="H", loai="tn", ten="Phương trình chính tắc của elip")
def pt_elip(r):
    a, b, c = elip(r)
    k = r.chon(["ab", "ac", "bc", "diem"])
    if k == "ab":
        de = "Trong mặt phẳng $Oxy$, phương trình chính tắc của elip có độ dài trục lớn bằng $%d$ và độ dài trục bé bằng $%d$ là" % (2 * a, 2 * b)
    elif k == "ac":
        de = "Trong mặt phẳng $Oxy$, phương trình chính tắc của elip có độ dài trục lớn bằng $%d$ và tiêu cự bằng $%s$ là" % (2 * a, L(2 * c))
    elif k == "bc":
        de = "Trong mặt phẳng $Oxy$, phương trình chính tắc của elip có một tiêu điểm $F%s$ và độ dài trục bé bằng $%d$ là" % (td((c, 0)), 2 * b)
    else:
        de = "Trong mặt phẳng $Oxy$, phương trình chính tắc của elip đi qua điểm $A%s$ và có một tiêu điểm $F%s$ là" % (td((0, b)), td((c, 0)))
    dung = pt_conic(a * a, b * b)
    sai = [pt_conic(b * b, a * a), pt_conic(4 * a * a, 4 * b * b), pt_conic(a, b), pt_conic(a * a, b * b, "-"), pt_conic(a * a, a * a + b * b)]
    return TN(de, dung, [s for s in sai if s != dung], "$a=%d$, $b=%d$ ($c^2=a^2-b^2$)." % (a, b))


@dang("0H9-5-3", muc="V", loai="tln", ten="Bài toán điểm trên elip")
def diem_elip(r):
    a, b, c = r.chon(ELIP[:10])
    k = r.chon(["tong", "ban_kinh", "con_lai"])
    pt = pt_conic(a * a, b * b)
    if k == "tong":
        return TLN("Trong mặt phẳng $Oxy$, cho elip $(E)\\colon %s$ với hai tiêu điểm $F_1$, $F_2$. Điểm $M$ thuộc $(E)$. Tính $MF_1+MF_2$." % pt, 2 * a, "$MF_1+MF_2=2a=%d$." % (2 * a))
    if k == "con_lai":
        m1 = r.so(a - c + 1, a + c - 1) if a - c + 1 <= a + c - 1 else a
        return TLN("Trong mặt phẳng $Oxy$, cho elip $(E)\\colon %s$ với hai tiêu điểm $F_1$, $F_2$. Điểm $M$ thuộc $(E)$ có $MF_1=%d$. Tính $MF_2$." % (pt, m1), 2 * a - m1, "$MF_2=2a-MF_1=%d-%d=%d$." % (2 * a, m1, 2 * a - m1))
    x = r.chon([q for q in range(-a + 1, a) if (c * q) % a == 0] or [0])
    v = a + F(c * x, a)
    return TLN("Trong mặt phẳng $Oxy$, cho elip $(E)\\colon %s$ với tiêu điểm $F_1(-%d;0)$. Điểm $M$ thuộc $(E)$ có hoành độ bằng $%d$. Tính $MF_1$." % (pt, c, x), v,
               "$MF_1=a+\\dfrac{c}{a}x_M=%d+\\dfrac{%d}{%d}\\cdot %s=%s$." % (a, c, a, ng(x), L(v)))


@dang("0H9-5-4", muc="N", loai="tn", ten="Xác định các yếu tố của hypebol")
def yeu_to_hyp(r):
    a, b, c = hyp(r)
    pt = pt_conic(a * a, b * b, "-")
    k = r.chon(["thuc", "ao", "tieu_cu", "tieu_diem", "dinh"])
    mo = "Trong mặt phẳng $Oxy$, cho hypebol $(H)\\colon %s$. " % pt
    if k == "thuc":
        return TN(mo + "Độ dài trục thực của $(H)$ bằng", 2 * a, [a, 2 * b, a * a, 2 * c], "$a=%d$, độ dài trục thực $2a=%d$." % (a, 2 * a))
    if k == "ao":
        return TN(mo + "Độ dài trục ảo của $(H)$ bằng", 2 * b, [b, 2 * a, b * b, 2 * c], "$b=%d$, độ dài trục ảo $2b=%d$." % (b, 2 * b))
    if k == "tieu_cu":
        sai = [c, 2 * a, 2 * b] + ([2 * can(a * a - b * b)] if a > b else [4 * c])
        return TN(mo + "Tiêu cự của $(H)$ bằng", 2 * c, sai, "$c=\\sqrt{a^2+b^2}=%s$, tiêu cự $2c=%s$." % (L(c), L(2 * c)))
    if k == "tieu_diem":
        return TN(mo + "Một tiêu điểm của $(H)$ là", "F" + td((c, 0)), ["F" + td(v) for v in [(0, c), (a, 0), (b, 0), (0, a)]], "$c=%s$, tiêu điểm $(\\pm %s;0)$." % (L(c), L(c)))
    return TN(mo + "Một đỉnh của $(H)$ là", "A" + td((a, 0)), ["A" + td(v) for v in [(0, b), (b, 0) if b != a else (0, a), (c, 0), (a * a, 0)]], "Các đỉnh $A_1(-%d;0)$, $A_2(%d;0)$." % (a, a))


@dang("0H9-5-5", muc="H", loai="tn", ten="Phương trình chính tắc của hypebol")
def pt_hyp(r):
    a, b, c = hyp(r)
    k = r.chon(["ab", "ac", "tieu"])
    if k == "ab":
        de = "Trong mặt phẳng $Oxy$, phương trình chính tắc của hypebol có độ dài trục thực bằng $%d$ và độ dài trục ảo bằng $%d$ là" % (2 * a, 2 * b)
    elif k == "ac":
        de = "Trong mặt phẳng $Oxy$, phương trình chính tắc của hypebol có độ dài trục thực bằng $%d$ và tiêu cự bằng $%s$ là" % (2 * a, L(2 * c))
    else:
        de = "Trong mặt phẳng $Oxy$, phương trình chính tắc của hypebol có một tiêu điểm $F%s$ và một đỉnh $A%s$ là" % (td((c, 0)), td((a, 0)))
    dung = pt_conic(a * a, b * b, "-")
    sai = [pt_conic(b * b, a * a, "-"), pt_conic(a * a, b * b), pt_conic(4 * a * a, 4 * b * b, "-"), pt_conic(a, b, "-"), pt_conic(a * a, a * a + b * b, "-")]
    return TN(de, dung, [s for s in sai if s != dung], "$a=%d$, $b=%d$ ($c^2=a^2+b^2$)." % (a, b))


@dang("0H9-5-6", muc="V", loai="tln", ten="Bài toán điểm trên hypebol")
def diem_hyp(r):
    a, b, c = r.chon(HYP[:7])
    pt = pt_conic(a * a, b * b, "-")
    k = r.dung()
    if k:
        m1 = r.so(c - a + 1, c - a + 20)
        return TLN("Trong mặt phẳng $Oxy$, cho hypebol $(H)\\colon %s$ với hai tiêu điểm $F_1$, $F_2$. Điểm $M$ thuộc nhánh phải của $(H)$ có $MF_1=%d$. Tính $MF_2$." % (pt, m1 + 2 * a), m1,
                   "$M$ thuộc nhánh phải nên $MF_1-MF_2=2a=%d$, suy ra $MF_2=%d$." % (2 * a, m1))
    return TLN("Trong mặt phẳng $Oxy$, cho hypebol $(H)\\colon %s$ với hai tiêu điểm $F_1$, $F_2$. Điểm $M$ thuộc $(H)$. Tính $|MF_1-MF_2|$." % pt, 2 * a, "$|MF_1-MF_2|=2a=%d$." % (2 * a))


@dang("0H9-5-7", muc="N", loai="tn", ten="Xác định các yếu tố của parabol")
def yeu_to_parabol(r):
    p = r.chon([1, 2, 3, 4, 5, 6, 8, F(1, 2), F(3, 2), F(5, 2)])
    pt = "y^2=" + to_hop([(2 * p, "x")])
    k = r.chon(["tieu", "chuan", "tham_so"])
    mo = "Trong mặt phẳng $Oxy$, cho parabol $(P)\\colon %s$. " % pt
    if k == "tieu":
        return TN(mo + "Tiêu điểm của $(P)$ là", "F" + td((p / 2, 0)), ["F" + td(v) for v in [(p, 0), (0, p / 2), (-p / 2, 0), (2 * p, 0)]], "$2p=%s\\Rightarrow p=%s$, tiêu điểm $F\\left(\\dfrac p2;0\\right)=%s$." % (L(2 * p), L(p), td((p / 2, 0))))
    if k == "chuan":
        return TN(mo + "Đường chuẩn của $(P)$ có phương trình", "x=%s" % L(-p / 2), ["x=%s" % L(v) for v in [p / 2, -p, p, -2 * p]] + ["y=%s" % L(-p / 2)], "Đường chuẩn $\\Delta\\colon x=-\\dfrac p2=%s$." % L(-p / 2))
    return TN(mo + "Tham số tiêu của $(P)$ bằng", p, [2 * p, p / 2, 4 * p, p + 1], "$2p=%s$ nên $p=%s$." % (L(2 * p), L(p)))


@dang("0H9-5-8", muc="H", loai="tn", ten="Phương trình chính tắc của parabol")
def pt_parabol(r):
    p = r.chon([1, 2, 3, 4, 5, 6, 8, 10, F(1, 2), F(3, 2)])
    k = r.chon(["tieu", "chuan", "diem"])
    if k == "tieu":
        de = "Trong mặt phẳng $Oxy$, phương trình chính tắc của parabol có tiêu điểm $F%s$ là" % td((p / 2, 0))
    elif k == "chuan":
        de = "Trong mặt phẳng $Oxy$, phương trình chính tắc của parabol có đường chuẩn $\\Delta\\colon x=%s$ là" % L(-p / 2)
    else:
        y0 = r.chon([2, 4, 6, -2, -4, 3, -3])
        x0 = F(y0 * y0, 2 * p)
        de = "Trong mặt phẳng $Oxy$, phương trình chính tắc của parabol đi qua điểm $M%s$ là" % td((x0, y0))
    dung = "y^2=" + to_hop([(2 * p, "x")])
    sai = ["y^2=" + to_hop([(v, "x")]) for v in [p, 4 * p, p / 2]] + ["x^2=" + to_hop([(2 * p, "y")]), "y^2=" + to_hop([(-2 * p, "x")])]
    return TN(de, dung, [s for s in sai if s != dung], "$p=%s$, phương trình $y^2=2px$: $%s$." % (L(p), dung))


@dang("0H9-5-9", muc="V", loai="tln", ten="Bài toán điểm trên parabol")
def diem_parabol(r):
    p = r.chon([1, 2, 3, 4, 5, 6, 8])
    pt = "y^2=%dx" % (2 * p)
    k = r.dung()
    if k:
        x0 = r.so(1, 20)
        return TLN("Trong mặt phẳng $Oxy$, cho parabol $(P)\\colon %s$ có tiêu điểm $F$. Điểm $M$ thuộc $(P)$ có hoành độ bằng $%d$. Tính $MF$." % (pt, x0), x0 + F(p, 2),
                   "$MF=x_M+\\dfrac p2=%d+%s=%s$." % (x0, L(F(p, 2)), L(x0 + F(p, 2))))
    d = r.so(p, 30)
    if F(d) - F(p, 2) <= 0:
        raise Lai()
    x0 = F(d) - F(p, 2)
    return TLN("Trong mặt phẳng $Oxy$, cho parabol $(P)\\colon %s$ có tiêu điểm $F$. Điểm $M$ thuộc $(P)$ có $MF=%d$. Tìm hoành độ của $M$." % (pt, d), x0,
               "$MF=x_M+\\dfrac p2\\Rightarrow x_M=%d-%s=%s$." % (d, L(F(p, 2)), L(x0)))


@dang("0H9-5-0", muc="V", loai="tln", ten="Toán thực tế: cổng parabol, mái vòm elip, gương parabol")
def thuc_te_conic(r):
    k = r.chon(["cong", "vom", "guong"])
    if k == "cong":
        w = r.chon([6, 8, 10, 12, 16, 20])
        h = r.so(4, 15)
        x = r.so(1, w // 2 - 1)
        # y = h(1 - (2x/w)^2)
        y = h * (1 - F(2 * x, w) ** 2)
        de = "Một cổng có dạng parabol, khoảng cách giữa hai chân cổng là $%d$ m và chiều cao cổng là $%d$ m. Tính chiều cao của cổng tại điểm cách trục đối xứng $%d$ m (m)." % (w, h, x)
        return tln_tron(de, y, "Chọn hệ trục với đỉnh $(0;%d)$, parabol $y=%d-\\dfrac{%d}{%d}x^2$; tại $x=%d$: $y=%s$" % (h, h, 4 * h, w * w, x, L(y)), 2)
    if k == "vom":
        a, b = r.so(5, 20), r.so(3, 12)
        if b >= a:
            raise Lai()
        x = r.so(1, a - 1)
        y = b * math.sqrt(1 - (x / a) ** 2)
        de = "Một mái vòm có mặt cắt là nửa elip, chiều rộng chân vòm là $%d$ m và chiều cao vòm là $%d$ m. Tính chiều cao của vòm tại điểm cách tâm chân vòm $%d$ m (m)." % (2 * a, b, x)
        return tln_tron(de, y, "Elip $\\dfrac{x^2}{%d}+\\dfrac{y^2}{%d}=1$, tại $x=%d$: $y=%d\\sqrt{1-\\dfrac{%d}{%d}}$" % (a * a, b * b, x, b, x * x, a * a), 2)
    d = r.chon([20, 30, 40, 50, 60, 80, 100])
    h = r.chon([5, 8, 10, 12, 15, 20])
    # y^2 = 2px qua (h, d/2) → p = d^2/(8h); tiêu điểm cách đỉnh p/2
    f = F(d * d, 16 * h)
    de = "Một chảo ăng-ten parabol có đường kính miệng chảo $%d$ cm và độ sâu $%d$ cm. Bộ thu tín hiệu đặt tại tiêu điểm. Tính khoảng cách từ đỉnh chảo đến bộ thu (cm)." % (d, h)
    return tln_tron(de, f, "Parabol $y^2=2px$ qua $\\left(%d;%d\\right)$ nên $2p=\\dfrac{%d}{%d}$, khoảng cách $\\dfrac p2=%s$" % (h, d // 2, d * d // 4, h, L(f)), 1)
