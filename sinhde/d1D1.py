# -*- coding: utf-8 -*-
"""Chương 1D1 — Hàm số lượng giác và phương trình lượng giác (lớp 11)."""
import math
from fractions import Fraction
from kmath_sinh import dang, ten_dang, TN, DS, TLN, Lai, L, T, F, tp, ng, to_hop, dap_so, SIN, COS, Can
from ham import DT


# ================================================================ công cụ chung
def pik(k):
    """k·π dạng LaTeX (k hữu tỉ)."""
    k = Fraction(k)
    if k == 0:
        return "0"
    dau = "-" if k < 0 else ""
    k = abs(k)
    if k.denominator == 1:
        return dau + ("" if k == 1 else str(k.numerator)) + "\\pi"
    return dau + "\\dfrac{%s\\pi}{%d}" % ("" if k.numerator == 1 else str(k.numerator), k.denominator)


def do(d):
    return "%s^\\circ" % L(d)


def sin_d(d):
    d = d % 360
    return SIN[d] if d <= 180 else -SIN[360 - d]


def cos_d(d):
    d = d % 360
    return COS[d] if d <= 180 else COS[360 - d]


def tan_d(d):
    c = cos_d(d)
    if c == 0:
        raise Lai()
    s = sin_d(d)
    if s == 0:
        return Fraction(0)
    return s / c


def cong(x, y):
    """Cộng hai giá trị lượng giác chính xác (hữu tỉ hoặc c√r cùng r)."""
    if x == 0:
        return y
    if y == 0:
        return x
    if isinstance(x, Fraction) and isinstance(y, Fraction):
        return x + y
    if isinstance(x, Can) and isinstance(y, Can) and x.r == y.r:
        return Can(x.c + y.c, x.r)
    raise Lai()


GOC_DB = [30, 45, 60, 120, 135, 150, 210, 225, 240, 300, 315, 330]
BO_BA = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29)]
KZ = "$(k\\in\\mathbb{Z})$"

# arcsin, arccos, arctan của các giá trị đặc biệt (đơn vị π)
V_SIN = [(F(0), F(0)), (F(1, 2), F(1, 6)), (Can(F(1, 2), 2), F(1, 4)), (Can(F(1, 2), 3), F(1, 3)), (F(1), F(1, 2))]
V_TAN = [(F(0), F(0)), (Can(F(1, 3), 3), F(1, 6)), (F(1), F(1, 4)), (Can(1, 3), F(1, 3))]


def arc(ham, v):
    for a, g in (V_SIN if ham != "tan" else V_TAN):
        if v == a:
            return g if ham != "cos" else F(1, 2) - g
        if v == -a:
            return -g if ham != "cos" else F(1, 2) + g
    raise Lai()


def ho_nghiem(ham, v):
    """Các họ nghiệm (α, T) theo đơn vị π của ham(u) = v."""
    a = arc(ham, v)
    if ham == "tan":
        return [(a, F(1))]
    if ham == "sin":
        if v == 0:
            return [(F(0), F(1))]
        if abs(float(v)) == 1:
            return [(a, F(2))]
        return [(a, F(2)), (1 - a, F(2))]
    if v == 0:
        return [(F(1, 2), F(1))]
    if abs(float(v)) == 1:
        return [(a, F(2))]
    return [(a, F(2)), (-a, F(2))]


def bien_doi(ho, a=1, b=0):
    """Từ họ của u = a·x + b (b theo đơn vị π) suy ra họ của x."""
    return [((al - b) / a, Tk / abs(a)) for al, Tk in ho]


def chuan(ho):
    ra = []
    for al, Tk in ho:
        al = Fraction(al)
        while al > Tk / 2:
            al -= Tk
        while al <= -Tk / 2:
            al += Tk
        ra.append((al, Fraction(Tk)))
    return sorted(set(ra))


def tap(ho, lo=F(0), hi=F(4)):
    """Tập nghiệm (đơn vị π) trong [lo; hi]."""
    s = set()
    for al, Tk in ho:
        k = math.ceil((lo - al) / Tk)
        while al + k * Tk <= hi:
            s.add(al + k * Tk)
            k += 1
    return frozenset(s)


def chu_ky_tex(Tk):
    Tk = Fraction(Tk)
    p, q = Tk.numerator, Tk.denominator
    tu = "k\\pi" if p == 1 else "k%d\\pi" % p
    return tu if q == 1 else "\\dfrac{%s}{%d}" % (tu, q)


def ho_tex(ho, bien="x"):
    ho = chuan(ho)
    ds, da = [], set()
    for al, Tk in ho:
        if (al, Tk) in da:
            continue
        if al != 0 and (-al, Tk) in ho and -al != al + Tk and -al != al - Tk:
            ds.append("%s=\\pm %s+%s" % (bien, pik(abs(al)), chu_ky_tex(Tk)))
            da.add((-al, Tk))
        elif al == 0:
            ds.append("%s=%s" % (bien, chu_ky_tex(Tk)))
        else:
            ds.append("%s=%s+%s" % (bien, pik(al), chu_ky_tex(Tk)))
        da.add((al, Tk))
    return ", ".join("$" + s + "$" for s in ds) + " " + KZ


def ho_do(ho):
    """Họ nghiệm theo độ: α in độ."""
    ds = []
    for al, Tk in ho:
        al, Tk = al % Tk, Tk
        if al > Tk / 2:
            al -= Tk
        ds.append("$x=%s+k%s$" % (do(al), do(Tk)) if al != 0 else "$x=k%s$" % do(Tk))
    return ", ".join(ds) + " " + KZ


def chon_sai(dung, ds):
    """Lọc phương án nhiễu có tập nghiệm khác đáp án."""
    t0 = tap(dung, F(-4), F(4))
    ra = []
    for h in ds:
        if h and tap(h, F(-4), F(4)) != t0:
            ra.append(ho_tex(h))
    return ra


def ly_thuyet(r, bo):
    de, dung, sai, lg = r.chon(bo)
    return TN(de, dung, r.tron(sai), lg, bao=False)


def ham_tex(ham, u):
    return "\\%s %s" % (ham, u) if len(u) == 1 or u.endswith("x") and not any(c in u for c in "+-") and len(u) <= 3 else "\\%s\\left(%s\\right)" % (ham, u)


def u_tex(a, b):
    """a·x + b·π."""
    s = to_hop([(a, "x")])
    if b != 0:
        p = pik(b)
        s += p if p.startswith("-") else "+" + p
    return s


# ================================================================ BÀI 1 — GÓC LƯỢNG GIÁC
@dang("1D1-1-1", muc="N", loai="tn", ten="Khái niệm góc lượng giác, radian")
def lt_goc(r):
    bo = [
        ("Trên đường tròn bán kính $R$, cung tròn có độ dài bằng $R$ thì có số đo bằng", "$1$ rad",
         ["$1^\\circ$", "$\\pi$ rad", "$180^\\circ$", "$2\\pi$ rad", "$R$ rad", "$\\dfrac{\\pi}{2}$ rad"],
         "Theo định nghĩa, cung có độ dài bằng bán kính có số đo $1$ radian."),
        ("Khẳng định nào sau đây đúng?", "$\\pi\\text{ rad}=180^\\circ$",
         ["$\\pi\\text{ rad}=360^\\circ$", "$1\\text{ rad}=180^\\circ$", "$1^\\circ=\\pi\\text{ rad}$", "$2\\pi\\text{ rad}=180^\\circ$", "$1\\text{ rad}=1^\\circ$",
          "$\\pi\\text{ rad}=90^\\circ$"],
         "Ta có $\\pi\\text{ rad}=180^\\circ$."),
        ("Nếu một góc lượng giác $(Ou,Ov)$ có số đo $\\alpha$ thì mọi góc lượng giác cùng tia đầu $Ou$, tia cuối $Ov$ có số đo là",
         "$\\alpha+k2\\pi$ $(k\\in\\mathbb{Z})$",
         ["$\\alpha+k\\pi$ $(k\\in\\mathbb{Z})$", "$k\\alpha$ $(k\\in\\mathbb{Z})$", "$-\\alpha+k2\\pi$ $(k\\in\\mathbb{Z})$", "$\\alpha+\\dfrac{k\\pi}{2}$ $(k\\in\\mathbb{Z})$",
          "$\\pi-\\alpha+k2\\pi$ $(k\\in\\mathbb{Z})$", "$2k\\alpha$ $(k\\in\\mathbb{Z})$"],
         "Các góc lượng giác cùng tia đầu, tia cuối sai khác nhau một bội của $2\\pi$."),
        ("Trên đường tròn lượng giác, chiều dương là chiều", "ngược chiều quay của kim đồng hồ",
         ["cùng chiều quay của kim đồng hồ", "từ trên xuống dưới", "từ trái sang phải", "từ dưới lên trên", "từ phải sang trái"],
         "Quy ước chiều dương của đường tròn lượng giác là ngược chiều kim đồng hồ."),
        ("Với $\\alpha$ là số đo theo radian và $a$ là số đo theo độ của cùng một góc, ta có", "$\\alpha=\\dfrac{\\pi a}{180}$",
         ["$\\alpha=\\dfrac{180a}{\\pi}$", "$a=\\dfrac{\\pi\\alpha}{180}$", "$\\alpha=\\dfrac{a}{180}$", "$\\alpha=\\pi a$", "$a=\\dfrac{\\alpha}{180}$", "$\\alpha=\\dfrac{a}{\\pi}$"],
         "Vì $180^\\circ=\\pi$ rad nên $\\alpha=\\dfrac{\\pi a}{180}$."),
        ("Đường tròn lượng giác là đường tròn định hướng có tâm tại gốc tọa độ $O$ và bán kính bằng", "$1$",
         ["$2$", "$\\pi$", "$2\\pi$", "$\\dfrac{1}{2}$", "$\\dfrac{\\pi}{2}$"], "Đường tròn lượng giác có bán kính $R=1$."),
        ("Trên đường tròn bán kính $R$, độ dài $l$ của cung có số đo $\\alpha$ rad là", "$l=R\\alpha$",
         ["$l=\\dfrac{\\alpha}{R}$", "$l=\\dfrac{R}{\\alpha}$", "$l=R\\alpha^2$", "$l=\\dfrac{\\pi R\\alpha}{180}$", "$l=2R\\alpha$"], "Độ dài cung: $l=R\\alpha$ ($\\alpha$ tính bằng radian)."),
        ("Số đo theo độ của góc $1$ rad bằng", "$\\left(\\dfrac{180}{\\pi}\\right)^\\circ$",
         ["$\\left(\\dfrac{\\pi}{180}\\right)^\\circ$", "$180^\\circ$", "$\\pi^\\circ$", "$1^\\circ$", "$60^\\circ$"], "$1\\text{ rad}=\\left(\\dfrac{180}{\\pi}\\right)^\\circ\\approx 57^\\circ17'$."),
    ]
    return ly_thuyet(r, bo)


def goc_dep(r, am=True):
    q = r.chon([2, 3, 4, 5, 6, 9, 10, 12, 18])
    while True:
        p = r.so(1, 4 * q - 1)
        if math.gcd(p, q) == 1 and 180 * p % q == 0:
            break
    if am and r.dung(0.3):
        p = -p
    return Fraction(p, q)


@dang("1D1-1-2", muc="N", loai="tn", ten="Đổi độ sang radian")
def doi_do_rad(r):
    k = goc_dep(r)
    d = k * 180
    de = T(r"Góc có số đo $@d$ đổi sang radian là", d=do(d))
    sai = [pik(k * 2), pik(k / 2), L(k), pik(1 / k) if k != 1 and k != -1 else pik(-k)]
    lg = T(r"$@d=@d\cdot\dfrac{\pi}{180}=@k$.", d=do(d), k=pik(k)).replace("^\\circ\\cdot", "\\cdot", 1)
    return TN(de, pik(k), sai, lg)


@dang("1D1-1-2", muc="N", loai="tn", ten="Đổi radian sang độ")
def doi_rad_do(r):
    k = goc_dep(r)
    d = k * 180
    de = T(r"Góc có số đo $@a$ đổi sang độ là", a=pik(k))
    lg = T(r"$@a=@k\cdot 180^\circ=@d$.", a=pik(k), k=L(k) if k.denominator == 1 else "\\left(" + L(k) + "\\right)", d=do(d))
    return TN(de, do(d), [do(d / 2), do(2 * d), do(d + 180), do(-d)], lg)


@dang("1D1-1-2", muc="H", loai="tln", ten="Đổi radian (không có π) sang độ")
def doi_rad_tln(r):
    if r.dung(0.6):
        a = r.chon([F(k, 2) for k in range(1, 13)] + [F(k, 4) for k in (1, 3, 5, 7)] + [F(k, 10) for k in (3, 7, 9, 11, 13)])
        d = float(a) * 180 / math.pi
        n = 1 if d < 100 else 0
        de = T(r"Góc có số đo $@a$ rad bằng bao nhiêu độ? (\textit{làm tròn kết quả đến hàng @h})", a=tp(a) if a.denominator in (2, 4, 10) else a,
               h="phần mười" if n else "đơn vị")
        lg = T(r"$@a\text{ rad}=@a\cdot\dfrac{180^\circ}{\pi}\approx @d^\circ$.", a=tp(a), d=tp(d, n))
        return TLN(de, d, lg, n=n)
    g = r.chon([x for x in range(5, 181, 5) if x % 15 != 0] + [x for x in range(181, 360, 7)])
    v = g * math.pi / 180
    de = T(r"Góc có số đo $@g^\circ$ bằng bao nhiêu radian? (\textit{làm tròn kết quả đến hàng phần trăm})", g=g)
    lg = T(r"$@g^\circ=@g\cdot\dfrac{\pi}{180}\text{ rad}\approx @v$ rad.", g=g, v=tp(v, 2))
    return TLN(de, v, lg, n=2)


@dang("1D1-1-3", muc="N", loai="tn", ten="Góc cùng tia đầu, tia cuối (độ)")
def cung_tia(r):
    a = r.so(-17, 17, khac0=True) * 10 + r.chon([0, 5])
    k = r.so(-3, 3, khac0=True)
    dung = a + 360 * k
    de = T(r"Cho góc lượng giác $(Ou,Ov)$ có số đo $@a$. Góc lượng giác nào sau đây có cùng tia đầu, tia cuối với góc lượng giác trên?", a=do(a))
    sai = [a + 180 * (2 * k + 1), -a + 360 * k, a + 90 + 360 * k, 360 * k - 180 - a]
    lg = T(r"Các góc cùng tia đầu, tia cuối có số đo $@a+k360^\circ$. Với $k=@k$ ta được $@d$.", a=do(a), k=k, d=do(dung))
    return TN(de, do(dung), [do(x) for x in sai], lg)


@dang("1D1-1-3", muc="N", loai="tn", ten="Góc cùng tia đầu, tia cuối (radian)")
def cung_tia_rad(r):
    al = goc_dep(r)
    k = r.so(-2, 2, khac0=True)
    de = T(r"Cho góc lượng giác $(Ou,Ov)$ có số đo $@a$. Góc lượng giác nào sau đây có cùng tia đầu, tia cuối với góc lượng giác $(Ou,Ov)$?", a=pik(al))
    sai = [al + 2 * k + 1, -al + 2 * k, al + k + F(1, 2) if k % 2 else al + 2 * k + F(1, 2), al + F(2 * k + 1, 2)]
    lg = T(r"Các góc cùng tia đầu, tia cuối có số đo $@a+k2\pi$. Với $k=@k$ ta được $@d$.", a=pik(al), k=k, d=pik(al + 2 * k))
    return TN(de, pik(al + 2 * k), [pik(x) for x in sai], lg)


@dang("1D1-1-3", muc="H", loai="tln", ten="Số đo góc trong (−180°; 180°] cùng tia cuối")
def rut_goc(r):
    b = r.so(-17, 18) * 10
    k = r.so(2, 6) * r.chon([1, -1])
    a = b + 360 * k
    de = T(r"Góc lượng giác $(Ou,Ov)$ có số đo $@a$. Tìm số đo $\beta$ (theo độ) của góc lượng giác cùng tia đầu, tia cuối với góc trên, biết $-180^\circ<\beta\le 180^\circ$.", a=do(a))
    lg = T(r"$\beta=@a+k360^\circ$. Vì $-180^\circ<\beta\le 180^\circ$ nên $k=@k$, khi đó $\beta=@b$.", a=do(a), k=-k, b=do(b))
    return TLN(de, b, lg)


@dang("1D1-1-4", muc="N", loai="tn", ten="Độ dài cung tròn (số đo độ)")
def do_dai_cung(r):
    R = r.so(2, 30)
    a = r.chon([30, 36, 40, 45, 60, 72, 90, 120, 135, 150])
    k = Fraction(a, 180) * R
    de = T(r"Trên đường tròn bán kính $R=@R$ cm, cung có số đo $@a$ có độ dài bằng", R=R, a=do(a))
    lg = T(r"Đổi $@a=@p$. Độ dài cung $l=R\alpha=@R\cdot @p=@l$ (cm).", a=do(a), p=pik(Fraction(a, 180)), R=R, l=pik(k))
    cm = lambda s: "$" + s + "$ cm"
    return TN(de, cm(pik(k)), [cm(L(R * a)), cm(pik(k * 2)), cm(pik(k / 2)), cm(pik(Fraction(a, 180) / R))], lg)


@dang("1D1-1-4", muc="H", loai="tln", ten="Độ dài cung tròn (làm tròn)")
def do_dai_cung_tln(r):
    R = r.so(3, 25)
    a = r.chon([20, 25, 35, 40, 50, 70, 80, 100, 110])
    l = R * a * math.pi / 180
    n = 1 if l >= 10 else 2
    de = T(r"Một đường tròn có bán kính $@R$ cm. Tính độ dài (cm) của cung tròn có số đo $@a$ (\textit{làm tròn kết quả đến hàng @h}).", R=R, a=do(a),
           h="phần mười" if n == 1 else "phần trăm")
    lg = T(r"$l=R\cdot\dfrac{\pi a}{180}=@R\cdot\dfrac{@a\pi}{180}\approx @l$ (cm).", R=R, a=a, l=tp(l, n))
    return TLN(de, l, lg, n=n)


@dang("1D1-1-4", muc="H", loai="tn", ten="Số đo cung khi biết độ dài và bán kính")
def so_do_cung(r):
    R = r.so(2, 12)
    l = r.so(1, 30)
    if l == R:
        raise Lai()
    a = Fraction(l, R)
    de = T(r"Trên đường tròn bán kính $@R$ cm, cung tròn có độ dài $@l$ cm có số đo bằng", R=R, l=l)
    lg = T(r"$\alpha=\dfrac{l}{R}=\dfrac{@l}{@R}=@a$ (rad).", l=l, R=R, a=a)
    rd = lambda s: "$" + L(s) + "$ rad"
    return TN(de, rd(a), [rd(1 / a), rd(a * 2), rd(l * R), "$" + L(a) + "^\\circ$"], lg)


def phan_tu(d):
    d = d % 360
    return 1 if d < 90 else 2 if d < 180 else 3 if d < 270 else 4


@dang("1D1-1-5", muc="N", loai="tn", ten="Điểm biểu diễn thuộc góc phần tư nào")
def goc_phan_tu(r):
    k = goc_dep(r)
    d = k * 180
    if d % 90 == 0:
        raise Lai()
    if r.dung(0.5):
        k = k + 2 * r.so(-3, 3, khac0=True)
        d = k * 180
    q = phan_tu(d)
    ten = {1: "I", 2: "II", 3: "III", 4: "IV"}
    de = T(r"Trên đường tròn lượng giác, điểm biểu diễn góc lượng giác có số đo $@a$ thuộc góc phần tư thứ mấy?", a=pik(k))
    lg = T(r"$@a$ có điểm biểu diễn trùng với góc $@b$ nên thuộc góc phần tư thứ @q.", a=pik(k), b=do(d % 360), q=ten[q])
    return TN(de, "Thứ " + ten[q], ["Thứ " + ten[i] for i in (1, 2, 3, 4) if i != q], lg, bao=False)


@dang("1D1-1-5", muc="H", loai="tln", ten="Số điểm biểu diễn các góc trên đường tròn lượng giác")
def so_diem(r):
    n = r.chon([1, 2, 3, 4, 6])
    al = r.chon([F(1, 6), F(1, 4), F(1, 3), F(1, 12), F(1, 5)])
    if r.dung():
        Tk, soD = F(2, n), n
        ck = chu_ky_tex(Tk)
    else:
        Tk, soD = F(1, n), 2 * n
        ck = chu_ky_tex(Tk)
    de = T(r"Trên đường tròn lượng giác, các góc lượng giác có số đo $@a+@c$ $(k\in\mathbb{Z})$ được biểu diễn bởi bao nhiêu điểm?", a=pik(al), c=ck)
    lg = T(r"Chu kì lặp $@t$, mỗi vòng $2\pi$ có $2\pi:@t=@n$ điểm phân biệt.", t=pik(Tk), n=soD)
    return TLN(de, soD, lg)


@dang("1D1-1-6", muc="H", loai="tn", ten="Góc quay của kim đồng hồ")
def kim_dong_ho(r):
    k = r.so(0, 2)
    if k == 0:
        h1 = r.so(1, 11)
        d = r.so(1, 9)
        h2 = (h1 + d - 1) % 12 + 1
        a = -30 * d
        de = T(r"Kim giờ của một chiếc đồng hồ quay từ lúc $@a$ giờ đến lúc $@b$ giờ cùng ngày (quay không quá một vòng). Số đo góc lượng giác mà kim giờ quét được là", a=h1, b=h2)
        lg = T(r"Kim giờ quay $@d$ giờ, mỗi giờ quay $30^\circ$ theo chiều kim đồng hồ (chiều âm) nên góc quét được là $-@d\cdot 30^\circ=@a$.", d=d, a=do(a))
        sai = [do(-a), do(a // 2), do(a - 90), do(-6 * d), pik(Fraction(-a, 360)), do(a + 360)]
    elif k == 1:
        t = r.chon(list(range(5, 120, 5)))
        a = -6 * t
        de = T(r"Kim phút của một chiếc đồng hồ quay trong $@t$ phút. Số đo góc lượng giác mà kim phút quét được là", t=t)
        lg = T(r"Mỗi phút kim phút quay $6^\circ$ theo chiều kim đồng hồ (chiều âm) nên góc quét được là $-@t\cdot 6^\circ=@a$.", t=t, a=do(a))
        sai = [do(-a), do(-a * 2), do(a * 2), do(a - 90), do(Fraction(a, 2)), do(-t)]
    else:
        t = r.chon(list(range(10, 300, 10)))
        a = Fraction(-t, 2)
        de = T(r"Trong $@t$ phút, kim giờ của một chiếc đồng hồ quét được một góc lượng giác có số đo là", t=t)
        lg = T(r"Mỗi phút kim giờ quay $\dfrac{30^\circ}{60}=0{,}5^\circ$ theo chiều âm nên góc quét được là $-@t\cdot 0{,}5^\circ=@a$.", t=t, a=do(a))
        sai = [do(-a), do(-6 * t), do(6 * t), do(a * 2), do(-t), do(a / 2)]
    sai = r.tron(sai)
    return TN(de, do(a), sai, lg)


@dang("1D1-1-6", muc="V", loai="tln", ten="Quãng đường bánh xe lăn")
def banh_xe(r):
    d = r.chon([50, 55, 60, 65, 70, 80])
    n = r.so(5, 30)
    s = n * math.pi * d / 100
    de = T(r"Một bánh xe có đường kính $@d$ cm lăn trên mặt đường. Khi bánh xe quay được $@n$ vòng thì xe đi được quãng đường bao nhiêu mét? (\textit{làm tròn kết quả đến hàng phần mười})", d=d, n=n)
    lg = T(r"Mỗi vòng bánh xe đi được $\pi d=@d\pi$ cm. Quãng đường: $@n\cdot @d\pi$ cm $\approx @s$ m.", d=d, n=n, s=tp(s, 1))
    return TLN(de, s, lg, n=1)


# ================================================================ BÀI 2 — GIÁ TRỊ LƯỢNG GIÁC
@dang("1D1-2-1", muc="N", loai="tn", ten="Các hệ thức lượng giác cơ bản")
def lt_he_thuc(r):
    dung_ = ["$\\sin^2\\alpha+\\cos^2\\alpha=1$", "$1+\\tan^2\\alpha=\\dfrac{1}{\\cos^2\\alpha}$", "$1+\\cot^2\\alpha=\\dfrac{1}{\\sin^2\\alpha}$",
             "$\\tan\\alpha\\cdot\\cot\\alpha=1$", "$\\tan\\alpha=\\dfrac{\\sin\\alpha}{\\cos\\alpha}$"]
    sai_ = ["$\\sin^2\\alpha+\\cos^2\\alpha=2$", "$1+\\tan^2\\alpha=\\dfrac{1}{\\sin^2\\alpha}$", "$1+\\cot^2\\alpha=\\dfrac{1}{\\cos^2\\alpha}$",
            "$\\tan\\alpha+\\cot\\alpha=1$", "$\\sin\\alpha+\\cos\\alpha=1$", "$\\cot\\alpha=\\dfrac{\\sin\\alpha}{\\cos\\alpha}$"]
    if r.dung():
        d = r.chon(dung_)
        de = "Với giả thiết các biểu thức đều có nghĩa, khẳng định nào sau đây đúng?"
        return TN(de, d, r.chon_k(sai_, 3), "Hệ thức đúng là " + d + ".", bao=False)
    s = r.chon(sai_)
    de = "Với giả thiết các biểu thức đều có nghĩa, khẳng định nào sau đây sai?"
    return TN(de, s, r.chon_k(dung_, 3), "Khẳng định sai là " + s + ".", bao=False)


GPT = {1: ("0", "\\dfrac{\\pi}{2}"), 2: ("\\dfrac{\\pi}{2}", "\\pi"), 3: ("\\pi", "\\dfrac{3\\pi}{2}"), 4: ("\\dfrac{3\\pi}{2}", "2\\pi")}
DAU = {1: (1, 1), 2: (1, -1), 3: (-1, -1), 4: (-1, 1)}   # dấu sin, cos


@dang("1D1-2-2", muc="N", loai="tn", ten="Xét dấu giá trị lượng giác")
def xet_dau(r):
    q = r.so(1, 4)
    s, c = DAU[q]
    dau = {"\\sin": s, "\\cos": c, "\\tan": s * c, "\\cot": s * c}
    k = r.chon([0, 0, 1, -1, 2])
    lo, hi = F(q - 1, 2) + 2 * k, F(q, 2) + 2 * k
    a_, b_ = pik(lo), pik(hi)
    hoi_sai = r.dung(0.4)
    ds_dung = ["$%s\\alpha%s 0$" % (f, ">" if dau[f] > 0 else "<") for f in dau]
    ds_sai = ["$%s\\alpha%s 0$" % (f, "<" if dau[f] > 0 else ">") for f in dau]
    if hoi_sai:
        dung, sai = r.chon(ds_sai), r.tron(ds_dung)
    else:
        dung, sai = r.chon(ds_dung), r.tron(ds_sai)
    de = "Cho $" + a_ + "<\\alpha<" + b_ + "$. Khẳng định nào sau đây " + ("sai" if hoi_sai else "đúng") + "?"
    lg = T(r"Với $@a<\alpha<@b$, điểm biểu diễn $\alpha$ thuộc góc phần tư thứ @q nên $\sin\alpha@s 0$, $\cos\alpha@c 0$, $\tan\alpha@t 0$, $\cot\alpha@t 0$.",
           a=a_, b=b_, q=["I", "II", "III", "IV"][q - 1], s=">" if s > 0 else "<", c=">" if c > 0 else "<", t=">" if s * c > 0 else "<")
    return TN(de, dung, sai, lg, bao=False)


def tam_giac_lg(r):
    """sin, cos có tử theo bộ ba Pythagore và góc phần tư."""
    a, b, c = r.chon(BO_BA)
    if r.dung():
        a, b = b, a
    q = r.so(1, 4)
    s, co = DAU[q]
    return F(s * a, c), F(co * b, c), q


@dang("1D1-2-2", muc="H", loai="tn", ten="Tính cos (sin) khi biết sin (cos) và góc phần tư")
def tinh_gt(r):
    sv, cv, q = tam_giac_lg(r)
    if r.dung():
        biet, hoi, bt, ht, kq = "\\sin", "\\cos", sv, "\\cos", cv
    else:
        biet, hoi, bt, ht, kq = "\\cos", "\\sin", cv, "\\sin", sv
    de = T(r"Cho $@f\alpha=@v$ với $@a<\alpha<@b$. Giá trị của $@h\alpha$ bằng", f=biet, v=bt, a=GPT[q][0], b=GPT[q][1], h=hoi)
    lg = T(r"$@h^2\alpha=1-@f^2\alpha=1-@w=@x$. Vì $@a<\alpha<@b$ nên $@h\alpha@s 0$, do đó $@h\alpha=@k$.",
           h=hoi, f=biet, w=L(bt * bt), x=L(1 - bt * bt), a=GPT[q][0], b=GPT[q][1], s=">" if kq > 0 else "<", k=kq)
    return TN(de, kq, [-kq, 1 - abs(bt), bt / kq, kq / bt, -bt], lg)


@dang("1D1-2-2", muc="H", loai="tn", ten="Giá trị biểu thức theo tan α")
def bt_theo_tan(r):
    t = r.chon([F(r.so(-5, 5, khac0=True)), F(r.so(-5, 5, khac0=True), r.chon([2, 3]))])
    m, n, p, q = [r.so(-4, 4, khac0=True) for _ in range(4)]
    if p * t + q == 0 or m * q == n * p:
        raise Lai()
    kq = (m * t + n) / (p * t + q)
    tu = to_hop([(m, "\\sin\\alpha"), (n, "\\cos\\alpha")])
    mau = to_hop([(p, "\\sin\\alpha"), (q, "\\cos\\alpha")])
    de = T(r"Cho $\tan\alpha=@t$. Giá trị của biểu thức $P=\dfrac{@u}{@v}$ bằng", t=t, u=tu, v=mau)
    hs = lambda c: ("+%d" % c) if c > 0 else "%d" % c
    lg = T(r"Chia cả tử và mẫu cho $\cos\alpha\ne 0$: $P=\dfrac{@u}{@v}=@k$.", u=to_hop([(m, "\\tan\\alpha")]) + hs(n),
           v=to_hop([(p, "\\tan\\alpha")]) + hs(q), a=m * t + n, b=p * t + q, k=kq)
    sai = [(m * t - n) / (p * t + q) if p * t + q else 0, (m + n * t) / (p + q * t) if p + q * t else 7, (m * t + n) / (p * t - q) if p * t != q else 5, -kq]
    return TN(de, kq, sai, lg)


@dang("1D1-2-2", muc="N", loai="tn", ten="Giá trị lượng giác của góc đặc biệt")
def gt_dac_biet(r):
    d = r.chon(GOC_DB + [0, 90, 180, 270])
    d += 360 * r.so(-2, 2)
    f = r.chon(["sin", "cos", "tan"])
    try:
        kq = {"sin": sin_d, "cos": cos_d, "tan": tan_d}[f](d)
    except Lai:
        f = "sin"
        kq = sin_d(d)
    de = T(r"Giá trị của $\@f@a$ bằng", f=f, a="\\left(" + pik(Fraction(d, 180)) + "\\right)" if d < 0 else pik(Fraction(d, 180)) if d else "0")
    de = de.replace("\\sin\\dfrac", "\\sin\\dfrac")
    lg = T(r"Góc $@a$ có cùng điểm biểu diễn với góc $@b$ nên giá trị cần tìm là $@k$.", a=pik(Fraction(d, 180)), b=do(d % 360), k=kq)
    sai = [-kq, sin_d(d + 90), cos_d(d + 90), F(1, 2), Can(F(1, 2), 3), Can(F(1, 2), 2), F(0)]
    if f == "tan":
        try:
            sai = [-kq, 1 / kq if kq != 0 else F(1), F(1), Can(1, 3), Can(F(1, 3), 3), -Can(1, 3)]
        except Lai:
            raise Lai()
    sai = [x for x in sai if x != kq]
    return TN(de, kq, sai, lg)


@dang("1D1-2-2", muc="V", loai="ds", ten="Đúng/Sai: giá trị lượng giác khi biết một giá trị")
def ds_gia_tri(r):
    sv, cv, q = tam_giac_lg(r)
    de = T(r"Cho $\cos\alpha=@c$ với $@a<\alpha<@b$.", c=cv, a=GPT[q][0], b=GPT[q][1])
    y = []
    d1 = r.dung()
    y.append((T(r"$\sin\alpha@s 0$", s=">" if (sv > 0) == d1 else "<"), d1, T(r"Góc phần tư thứ @q nên $\sin\alpha@s 0$.", q=["I", "II", "III", "IV"][q - 1], s=">" if sv > 0 else "<")))
    d2 = r.dung()
    y.append((T(r"$\sin\alpha=@v$", v=sv if d2 else -sv), d2, T(r"$\sin^2\alpha=1-\cos^2\alpha=@x$ nên $\sin\alpha=@v$.", x=1 - cv * cv, v=sv)))
    d3 = r.dung()
    tv = sv / cv
    y.append((T(r"$\tan\alpha=@v$", v=tv if d3 else 1 / tv), d3 or tv == 1 / tv, T(r"$\tan\alpha=\dfrac{\sin\alpha}{\cos\alpha}=@v$.", v=tv)))
    d4 = r.dung()
    tong = sv + cv
    y.append((T(r"$\sin\alpha+\cos\alpha=@v$", v=tong if d4 else sv - cv), d4 or tong == sv - cv, T(r"$\sin\alpha+\cos\alpha=@a+@b=@v$.", a=sv, b=ng(cv), v=tong)))
    return DS(de, y)


@dang("1D1-2-3", muc="H", loai="tn", ten="Rút gọn biểu thức lượng giác")
def rut_gon(r):
    a, b = r.so(1, 6), r.so(1, 6)
    kieu = r.chon([0, 1, 2])
    if kieu == 0:
        P = T(r"@a\sin^2x+@a\cos^2x+@b\tan^2x-\dfrac{@b}{\cos^2x}", a="" if a == 1 else a, b="" if b == 1 else b).replace("\\dfrac{}", "\\dfrac{1}")
        kq = a - b
        lg = T(r"$P=@a(\sin^2x+\cos^2x)-@b\left(\dfrac{1}{\cos^2x}-\tan^2x\right)=@a-@b=@k$.", a=a, b=b, k=kq)
        sai = [a + b, b - a, a, a * b]
    elif kieu == 1:
        P = T(r"(\sin x+\cos x)^2+(\sin x-\cos x)^2+@a", a=a)
        kq = 2 + a
        lg = T(r"$P=(1+2\sin x\cos x)+(1-2\sin x\cos x)+@a=@k$.", a=a, k=kq)
        sai = [a, 1 + a, a + 4, "4\\sin x\\cos x+" + L(a)]
    else:
        P = T(r"\dfrac{@a}{1+\tan^2x}+@a\sin^2x+@b", a=a, b=b)
        kq = a + b
        lg = T(r"$P=@a\cos^2x+@a\sin^2x+@b=@a+@b=@k$.", a=a, b=b, k=kq)
        sai = [b, a - b, 2 * a + b, L(a) + "\\cos^2x+" + L(b)]
    de = T(r"Rút gọn biểu thức $P=@P$ (với điều kiện biểu thức có nghĩa), ta được", P=P)
    return TN(de, kq, sai, lg)


@dang("1D1-2-3", muc="H", loai="tn", ten="Biết sin x + cos x, tính sin x cos x")
def tong_sin_cos(r):
    m = r.chon([F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(1, 5), F(2, 5), F(-1, 2), F(-1, 3), F(1, 7)])
    tru = r.dung()
    kq = (m * m - 1) / 2 if not tru else (1 - m * m) / 2
    de = T(r"Cho $\sin x@d\cos x=@m$. Giá trị của $\sin x\cos x$ bằng", d="-" if tru else "+", m=m)
    lg = T(r"Bình phương hai vế: $1@{d}2\sin x\cos x=@n\Rightarrow\sin x\cos x=@k$.", d="-" if tru else "+", n=m * m, k=kq)
    return TN(de, kq, [-kq, m * m - 1, (m * m + 1) / 2, m / 2], lg)


TERM_SC = [
    ("\\sin(\\pi-x)", 1, 0), ("\\cos(\\pi-x)", 0, -1), ("\\sin(\\pi+x)", -1, 0), ("\\cos(\\pi+x)", 0, -1), ("\\sin(-x)", -1, 0), ("\\cos(-x)", 0, 1),
    ("\\sin\\left(\\dfrac{\\pi}{2}-x\\right)", 0, 1), ("\\cos\\left(\\dfrac{\\pi}{2}-x\\right)", 1, 0), ("\\sin\\left(\\dfrac{\\pi}{2}+x\\right)", 0, 1),
    ("\\cos\\left(\\dfrac{\\pi}{2}+x\\right)", -1, 0), ("\\sin(x+2\\pi)", 1, 0), ("\\cos(x-2\\pi)", 0, 1), ("\\sin(x-\\pi)", -1, 0), ("\\cos(x+3\\pi)", 0, -1),
    ("\\sin\\left(\\dfrac{3\\pi}{2}-x\\right)", 0, -1), ("\\cos\\left(\\dfrac{3\\pi}{2}-x\\right)", -1, 0), ("\\sin\\left(x+\\dfrac{5\\pi}{2}\\right)", 0, 1),
]


@dang("1D1-2-4", muc="H", loai="tn", ten="Rút gọn bằng cung liên kết")
def cung_lien_ket(r):
    ts = r.chon_k(TERM_SC, 3)
    hs = [r.chon([1, 1, 2, -1, 3]) for _ in ts]
    a = sum(h * t[1] for h, t in zip(hs, ts))
    b = sum(h * t[2] for h, t in zip(hs, ts))
    if a == 0 and b == 0:
        raise Lai()
    P = to_hop([(h, t[0]) for h, t in zip(hs, ts)])
    dung = to_hop([(a, "\\sin x"), (b, "\\cos x")])
    sai = [to_hop([(-a, "\\sin x"), (b, "\\cos x")]), to_hop([(a, "\\sin x"), (-b, "\\cos x")]), to_hop([(-a, "\\sin x"), (-b, "\\cos x")]),
           to_hop([(b, "\\sin x"), (a, "\\cos x")]), to_hop([(a + 1, "\\sin x"), (b, "\\cos x")])]
    de = T(r"Rút gọn biểu thức $P=@P$, ta được", P=P)
    lg = "Ta có " + ", ".join("$%s=%s$" % (t[0], to_hop([(t[1], "\\sin x"), (t[2], "\\cos x")])) for t in ts) + T(r". Suy ra $P=@d$.", d=dung)
    return TN(de, dung, sai, lg)


@dang("1D1-2-4", muc="H", loai="tn", ten="Giá trị lượng giác góc lớn (quy về góc nhỏ)")
def goc_lon(r):
    d = r.chon(GOC_DB) + 360 * r.so(3, 12)
    f = r.chon(["sin", "cos"])
    kq = sin_d(d) if f == "sin" else cos_d(d)
    k = Fraction(d, 180)
    de = T(r"Giá trị của $\@f\dfrac{@p\pi}{@q}$ bằng", f=f, p=k.numerator, q=k.denominator)
    lg = T(r"$\dfrac{@p\pi}{@q}=@b+@m\cdot 2\pi$ nên giá trị cần tìm bằng $\@f\left(@b\right)=@k$.", p=k.numerator, q=k.denominator, b=pik(k % 2),
           m=(k - k % 2) / 2, f=f, k=kq)
    return TN(de, kq, [-kq, cos_d(d) if f == "sin" else sin_d(d), -(cos_d(d) if f == "sin" else sin_d(d)), F(1, 2), Can(F(1, 2), 2)], lg)


@dang("1D1-2-5", muc="V", loai="tln", ten="Độ cao của cabin vòng quay")
def vong_quay(r):
    R = r.so(10, 40)
    h0 = R + r.so(1, 5)
    Tq = r.chon([12, 15, 20, 24, 30])
    t = r.so(1, Tq - 1)
    h = h0 - R * math.cos(2 * math.pi * t / Tq)
    de = T(r"Một vòng quay có bán kính $@R$ m, tâm cách mặt đất $@h$ m, quay đều mỗi vòng hết $@T$ phút. Độ cao (m) của một cabin sau $t$ phút kể từ lúc ở vị trí thấp nhất là $h(t)=@h-@R\cos\left(\dfrac{2\pi t}{@T}\right)$. Tính độ cao của cabin sau $@t$ phút (\textit{làm tròn kết quả đến hàng phần mười}).",
           R=R, h=h0, T=Tq, t=t)
    lg = T(r"$h(@t)=@h-@R\cos\left(\dfrac{@a\pi}{@T}\right)\approx @k$ (m).", t=t, h=h0, R=R, a=2 * t, T=Tq, k=tp(h, 1))
    return TLN(de, h, lg, n=1)


# ================================================================ BÀI 3 — CÔNG THỨC LƯỢNG GIÁC
@dang("1D1-3-1", muc="N", loai="tn", ten="Công thức cộng, nhân đôi, biến đổi")
def lt_cong_thuc(r):
    dung_ = ["$\\cos(a+b)=\\cos a\\cos b-\\sin a\\sin b$", "$\\cos(a-b)=\\cos a\\cos b+\\sin a\\sin b$", "$\\sin(a+b)=\\sin a\\cos b+\\cos a\\sin b$",
             "$\\sin(a-b)=\\sin a\\cos b-\\cos a\\sin b$", "$\\sin 2a=2\\sin a\\cos a$", "$\\cos 2a=1-2\\sin^2a$", "$\\cos^2a=\\dfrac{1+\\cos 2a}{2}$",
             "$\\cos a+\\cos b=2\\cos\\dfrac{a+b}{2}\\cos\\dfrac{a-b}{2}$", "$\\sin a\\sin b=\\dfrac{1}{2}\\left[\\cos(a-b)-\\cos(a+b)\\right]$"]
    sai_ = ["$\\cos(a+b)=\\cos a\\cos b+\\sin a\\sin b$", "$\\sin(a-b)=\\sin a\\cos b+\\cos a\\sin b$", "$\\sin 2a=2\\sin a$", "$\\cos 2a=2\\sin^2a-1$",
            "$\\sin^2a=\\dfrac{1+\\cos 2a}{2}$", "$\\cos a-\\cos b=2\\sin\\dfrac{a+b}{2}\\sin\\dfrac{a-b}{2}$", "$\\sin(a+b)=\\sin a+\\sin b$",
            "$\\cos a\\cos b=\\dfrac{1}{2}\\left[\\cos(a-b)-\\cos(a+b)\\right]$"]
    if r.dung():
        d = r.chon(dung_)
        return TN("Với mọi $a$, $b$, khẳng định nào sau đây đúng?", d, r.chon_k(sai_, 3), "Công thức đúng là " + d + ".", bao=False)
    s = r.chon(sai_)
    return TN("Với mọi $a$, $b$, khẳng định nào sau đây sai?", s, r.chon_k(dung_, 3), "Khẳng định sai là " + s + ".", bao=False)


@dang("1D1-3-2", muc="H", loai="tn", ten="Công thức cộng với hai góc biết giá trị")
def cong_thuc_cong(r):
    sa, ca, qa = tam_giac_lg(r)
    a2, b2, c2 = r.chon(BO_BA)
    qb = r.chon([1, 4])
    sb, cb = F(DAU[qb][0] * a2, c2), F(b2, c2)
    kieu = r.chon(["sin+", "sin-", "cos+", "cos-"])
    gt = {"sin+": sa * cb + ca * sb, "sin-": sa * cb - ca * sb, "cos+": ca * cb - sa * sb, "cos-": ca * cb + sa * sb}
    kq = gt[kieu]
    ham = "\\sin" if kieu[0] == "s" else "\\cos"
    dau = kieu[3]
    de = T(r"Cho $\sin a=@s$ với $@x<a<@y$ và $\cos b=@c$ với $@z<b<@w$. Giá trị của $@h(a@d b)$ bằng", s=sa, x=GPT[qa][0], y=GPT[qa][1], c=cb,
           z=GPT[qb][0], w=GPT[qb][1], h=ham, d=dau)
    lg = T(r"Ta có $\cos a=@ca$, $\sin b=@sb$. ", ca=ca, sb=sb)
    if ham == "\\sin":
        lg += T(r"$\sin(a@d b)=\sin a\cos b@d\cos a\sin b=@k$.", d=dau, k=kq)
    else:
        lg += T(r"$\cos(a@d b)=\cos a\cos b@e\sin a\sin b=@k$.", d=dau, e="-" if dau == "+" else "+", k=kq)
    sai = [x for k_, x in gt.items() if k_ != kieu] + [-kq, sa * cb + ca * sb + 1]
    return TN(de, kq, sai, lg)


@dang("1D1-3-2", muc="N", loai="tn", ten="Thu gọn cos a cos b ∓ sin a sin b")
def thu_gon_cong(r):
    tong = r.chon([30, 45, 60, 90, 120, 135, 150])
    a = r.so(1, 17) * 5
    b = tong - a
    if b <= 0 or a == b:
        raise Lai()
    kieu = r.chon(["cos", "sin"])
    if kieu == "cos":
        P = T(r"\cos @a\cos @b-\sin @a\sin @b", a=do(a), b=do(b))
        kq = cos_d(tong)
        lg = T(r"$P=\cos(@a+@b)=\cos @t=@k$.", a=do(a), b=do(b), t=do(tong), k=kq)
        sai = [sin_d(tong), cos_d(abs(a - b)) if abs(a - b) in COS else -kq, -kq, F(1)]
    else:
        P = T(r"\sin @a\cos @b+\cos @a\sin @b", a=do(a), b=do(b))
        kq = sin_d(tong)
        lg = T(r"$P=\sin(@a+@b)=\sin @t=@k$.", a=do(a), b=do(b), t=do(tong), k=kq)
        sai = [cos_d(tong), -kq, F(1), F(0)]
    de = T(r"Giá trị của biểu thức $P=@P$ bằng", P=P)
    return TN(de, kq, sai, lg)


@dang("1D1-3-2", muc="H", loai="tln", ten="tan(a + b) khi biết tan a, tan b")
def tan_tong(r):
    t1, t2 = r.so(-5, 5, khac0=True), r.chon([F(r.so(-5, 5, khac0=True)), F(1, r.chon([2, 3, 4]))])
    tru = r.dung()
    t2v = -t2 if tru else t2
    if 1 - t1 * t2v == 0:
        raise Lai()
    kq = (t1 + t2v) / (1 - t1 * t2v)
    de = T(r"Cho $\tan a=@a$ và $\tan b=@b$. Tính $\tan(a@d b)$.", a=t1, b=t2, d="-" if tru else "+")
    if tru:
        lg = T(r"$\tan(a-b)=\dfrac{\tan a-\tan b}{1+\tan a\tan b}=\dfrac{@a-@b}{1+@c\cdot @b}=@k$.", a=t1, c=ng(t1), b=ng(t2), k=kq)
    else:
        lg = T(r"$\tan(a+b)=\dfrac{\tan a+\tan b}{1-\tan a\tan b}=\dfrac{@a+@b}{1-@c\cdot @b}=@k$.", a=t1, c=ng(t1), b=ng(t2), k=kq)
    return TLN(de, kq, lg)


@dang("1D1-3-3", muc="H", loai="tn", ten="sin 2a, cos 2a khi biết sin a (cos a)")
def nhan_doi(r):
    sa, ca, q = tam_giac_lg(r)
    hoi = r.chon(["sin", "cos"])
    if hoi == "sin":
        kq = 2 * sa * ca
        lg = T(r"$\cos a=@c$. $\sin 2a=2\sin a\cos a=2\cdot @s\cdot @c=@k$.", c=ca, s=sa, k=kq).replace("@c", "")
        sai = [-kq, 2 * sa, sa * ca, 1 - 2 * sa * sa]
    else:
        kq = 1 - 2 * sa * sa
        lg = T(r"$\cos 2a=1-2\sin^2a=1-2\cdot @s=@k$.", s=sa * sa, k=kq)
        sai = [-kq, 2 * sa * ca, 1 - sa * sa, 2 * sa * sa]
    de = T(r"Cho $\sin a=@s$ với $@x<a<@y$. Giá trị của $\@h 2a$ bằng", s=sa, x=GPT[q][0], y=GPT[q][1], h=hoi)
    return TN(de, kq, sai, lg)


@dang("1D1-3-3", muc="N", loai="tn", ten="Thu gọn bằng công thức nhân đôi")
def thu_gon_nhan_doi(r):
    g = r.chon([15, 22.5, 30, 45, 60, 67.5, 75])
    hai = int(g * 2)
    kieu = r.chon([0, 1, 2, 3, 4, 5])
    gs = "%s^\\circ" % (tp(g) if not float(g).is_integer() else int(g))
    hs = "%d^\\circ" % hai
    s2, c2 = sin_d(hai), cos_d(hai)
    if kieu == 0:
        P, kq, lg = "2\\sin %s\\cos %s" % (gs, gs), s2, "$P=\\sin %s" % hs
        sai = [c2, -s2, 2 * s2, s2 / 2]
    elif kieu == 1:
        P, kq, lg = "\\cos^2%s-\\sin^2%s" % (gs, gs), c2, "$P=\\cos %s" % hs
        sai = [s2, -c2, F(1), 2 * c2]
    elif kieu == 2:
        P, kq, lg = "1-2\\sin^2%s" % gs, c2, "$P=\\cos %s" % hs
        sai = [s2, -c2, 2 * c2, c2 / 2]
    elif kieu == 3:
        P, kq, lg = "2\\cos^2%s-1" % gs, c2, "$P=\\cos %s" % hs
        sai = [s2, -c2, 2 * c2, c2 / 2]
    elif kieu == 4:
        P, kq, lg = "\\sin %s\\cos %s" % (gs, gs), s2 / 2, "$P=\\dfrac{1}{2}\\sin %s" % hs
        sai = [s2, c2 / 2, -s2 / 2, 2 * s2]
    else:
        if hai == 90:
            raise Lai()
        t2 = tan_d(hai)
        P, kq, lg = "\\dfrac{2\\tan %s}{1-\\tan^2%s}" % (gs, gs), t2, "$P=\\tan %s" % hs
        sai = [-t2, 2 * t2, s2, c2] if t2 != 0 else [F(1), F(-1), s2]
    sai = [x for x in sai if x != kq]
    de = T(r"Giá trị của biểu thức $P=@P$ bằng", P=P)
    return TN(de, kq, r.tron(sai), lg + "=" + L(kq) + "$.")


@dang("1D1-3-3", muc="H", loai="tln", ten="Hạ bậc: tính sin²a, cos²a khi biết cos 2a")
def ha_bac(r):
    c2 = F(r.so(-9, 9), 10)
    hoi = r.chon(["sin", "cos"])
    kq = (1 - c2) / 2 if hoi == "sin" else (1 + c2) / 2
    de = T(r"Cho $\cos 2a=@c$. Tính $\@h^2a$.", c=tp(c2), h=hoi)
    lg = T(r"$\@h^2a=\dfrac{1@d\cos 2a}{2}=\dfrac{1@d@c}{2}=@k$.", h=hoi, d="-" if hoi == "sin" else "+", c=ng(tp(c2)) if c2 < 0 else tp(c2), k=tp(kq))
    return TLN(de, kq, lg)


@dang("1D1-3-4", muc="H", loai="tn", ten="Biến đổi tổng thành tích")
def tong_thanh_tich(r):
    a = r.so(2, 9)
    b = r.so(1, a - 1)
    if (a + b) % 2:
        b = b - 1 if b > 1 else b + 1
    if b <= 0 or b >= a or (a + b) % 2:
        raise Lai()
    u, v = (a + b) // 2, (a - b) // 2
    X = lambda k: "x" if k == 1 else "%dx" % k
    kieu = r.chon(["ss", "sh", "cc", "ch"])
    if kieu == "ss":
        P, dung = "\\sin %s+\\sin %s" % (X(a), X(b)), "2\\sin %s\\cos %s" % (X(u), X(v))
        sai = ["2\\cos %s\\sin %s" % (X(u), X(v)), "2\\sin %s\\sin %s" % (X(u), X(v)), "\\sin %s" % X(a + b)]
    elif kieu == "sh":
        P, dung = "\\sin %s-\\sin %s" % (X(a), X(b)), "2\\cos %s\\sin %s" % (X(u), X(v))
        sai = ["2\\sin %s\\cos %s" % (X(u), X(v)), "-2\\cos %s\\sin %s" % (X(u), X(v)), "\\sin %s" % X(a - b)]
    elif kieu == "cc":
        P, dung = "\\cos %s+\\cos %s" % (X(a), X(b)), "2\\cos %s\\cos %s" % (X(u), X(v))
        sai = ["2\\sin %s\\sin %s" % (X(u), X(v)), "-2\\cos %s\\cos %s" % (X(u), X(v)), "\\cos %s" % X(a + b)]
    else:
        P, dung = "\\cos %s-\\cos %s" % (X(a), X(b)), "-2\\sin %s\\sin %s" % (X(u), X(v))
        sai = ["2\\sin %s\\sin %s" % (X(u), X(v)), "-2\\cos %s\\cos %s" % (X(u), X(v)), "\\cos %s" % X(a - b)]
    de = T(r"Biểu thức $P=@P$ bằng", P=P)
    lg = T(r"Áp dụng công thức biến đổi tổng thành tích: $P=@d$.", d=dung)
    return TN(de, dung, sai, lg)


@dang("1D1-3-4", muc="V", loai="tn", ten="Biến đổi tích thành tổng, tính giá trị")
def tich_thanh_tong(r):
    a, b = r.chon(CAP_TT)
    if r.dung(0.3):
        a, b = b, a
    kieu = r.chon(["cc", "ss", "sc", "cs"])
    h, t = abs(a - b), a + b
    if kieu == "cc":
        kq = cong(cos_d(h), cos_d(t)) / 2
        P = "\\cos %s\\cos %s" % (do(a), do(b))
        lg = T(r"$P=\dfrac{1}{2}\left[\cos @h+\cos @t\right]=@k$.", h=do(h), t=do(t), k=kq)
    elif kieu == "ss":
        kq = cong(cos_d(h), -cos_d(t)) / 2
        P = "\\sin %s\\sin %s" % (do(a), do(b))
        lg = T(r"$P=\dfrac{1}{2}\left[\cos @h-\cos @t\right]=@k$.", h=do(h), t=do(t), k=kq)
    else:
        x, y = (a, b) if kieu == "sc" else (b, a)
        kq = cong(sin_d(x + y), sin_d(x - y)) / 2
        P = "\\sin %s\\cos %s" % (do(x), do(y))
        lg = T(r"$P=\dfrac{1}{2}\left[\sin @t+\sin\left(@h\right)\right]=@k$.", h=do(x - y), t=do(x + y), k=kq)
    de = T(r"Giá trị của biểu thức $P=@P$ bằng", P=P)
    sai = [-kq, kq * 2, kq / 2 if kq != 0 else F(1, 2), F(1, 4), F(1, 2), F(-1, 4)]
    return TN(de, kq, r.tron([x for x in sai if x != kq]), lg)


@dang("1D1-3-5", muc="V", loai="tn", ten="sin 2a, cos 2a, tan 2a theo tan a")
def theo_tan(r):
    t = r.chon([F(r.so(2, 5)), F(-r.so(2, 5)), F(1, r.so(2, 4)), F(-1, r.so(2, 4)), F(2, 3), F(3, 4)])
    hoi = r.chon(["sin", "cos", "tan"])
    v = {"sin": 2 * t / (1 + t * t), "cos": (1 - t * t) / (1 + t * t), "tan": 2 * t / (1 - t * t)}
    ct = {"sin": "\\dfrac{2\\tan a}{1+\\tan^2a}", "cos": "\\dfrac{1-\\tan^2a}{1+\\tan^2a}", "tan": "\\dfrac{2\\tan a}{1-\\tan^2a}"}
    kq = v[hoi]
    de = T(r"Cho $\tan a=@t$. Giá trị của $\@h 2a$ bằng", t=t, h=hoi)
    lg = T(r"$\@h 2a=@c=@k$.", h=hoi, c=ct[hoi], k=kq)
    sai = [x for k_, x in v.items() if k_ != hoi] + [-kq, 2 * t]
    return TN(de, kq, sai, lg)


@dang("1D1-3-5", muc="V", loai="ds", ten="Đúng/Sai: tổng hợp công thức lượng giác")
def ds_cong_thuc(r):
    sa, ca, q = tam_giac_lg(r)
    if q not in (2, 3):
        raise Lai()
    de = T(r"Cho $\cos a=@c$ với $@x<a<@y$.", c=ca, x=GPT[q][0], y=GPT[q][1])
    y = []
    d1 = r.dung()
    y.append((T(r"$\sin a=@v$", v=sa if d1 else -sa), d1, T(r"$\sin a=@v$ (dấu theo góc phần tư).", v=sa)))
    s2 = 2 * sa * ca
    d2 = r.dung()
    y.append((T(r"$\sin 2a=@v$", v=s2 if d2 else -s2), d2, T(r"$\sin 2a=2\sin a\cos a=@v$.", v=s2)))
    c2 = 2 * ca * ca - 1
    d3 = r.dung()
    y.append((T(r"$\cos 2a=@v$", v=c2 if d3 else 1 - 2 * ca * ca + (0 if c2 != 1 - 2 * ca * ca else 1)), d3, T(r"$\cos 2a=2\cos^2a-1=@v$.", v=c2)))
    ta = sa / ca
    v4 = (ta + 1) / (1 - ta)
    d4 = r.dung()
    y.append((T(r"$\tan\left(a+\dfrac{\pi}{4}\right)=@v$", v=v4 if d4 else (ta - 1) / (1 + ta)), d4 or v4 == (ta - 1) / (1 + ta),
              T(r"$\tan a=@t$, $\tan\left(a+\dfrac{\pi}{4}\right)=\dfrac{\tan a+1}{1-\tan a}=@v$.", t=ta, v=v4)))
    return DS(de, y)


@dang("1D1-3-6", muc="V", loai="tn", ten="Nhận dạng tam giác")
def nhan_dang_tg(r):
    LOAI = ["tam giác đều", "tam giác vuông", "tam giác cân", "tam giác tù", "tam giác vuông cân", "tam giác nhọn"]
    DINH = ["vuông tại $A$", "vuông tại $B$", "vuông tại $C$", "cân tại $C$", "cân tại $A$", "đều"]
    bo = [
        ("Tam giác $ABC$ có $\\sin A=2\\sin B\\cos C$. Khi đó tam giác $ABC$ là", "tam giác cân", LOAI,
         "$\\sin A=\\sin(B+C)=\\sin B\\cos C+\\cos B\\sin C$. Từ giả thiết suy ra $\\sin(B-C)=0\\Rightarrow B=C$: tam giác cân."),
        ("Tam giác $ABC$ có $\\cos(A+B)=0$. Khi đó tam giác $ABC$", "vuông tại $C$", DINH, "$\\cos(A+B)=-\\cos C=0\\Rightarrow C=90^\\circ$."),
        ("Tam giác $ABC$ có $\\sin^2A+\\sin^2B+\\sin^2C=2$. Khi đó tam giác $ABC$ là", "tam giác vuông", LOAI,
         "Biến đổi được $\\cos A\\cos B\\cos C=0$ nên tam giác có một góc vuông."),
        ("Tam giác $ABC$ có $\\sin(A-B)=0$ và $\\cos C=\\dfrac{1}{2}$. Khi đó tam giác $ABC$ là", "tam giác đều", LOAI,
         "$A=B$ và $C=60^\\circ$ nên $A=B=C=60^\\circ$."),
        ("Tam giác $ABC$ có $\\cos A+\\cos B=\\sin C$ và $A\\ne B$. Khi đó tam giác $ABC$", "vuông tại $C$", DINH,
         "Biến đổi được $\\cos\\dfrac{A-B}{2}=\\sin\\dfrac{C}{2}\\cdot\\dfrac{\\cos\\frac{A-B}{2}}{\\cos\\frac{C}{2}}$, suy ra $\\tan\\dfrac{C}{2}=1$, $C=90^\\circ$."),
        ("Tam giác $ABC$ có $\\cos A\\cos B-\\sin A\\sin B=0$. Khi đó tam giác $ABC$", "vuông tại $C$", DINH,
         "$\\cos(A+B)=0\\Rightarrow A+B=90^\\circ\\Rightarrow C=90^\\circ$."),
        ("Tam giác $ABC$ có $\\sin A\\cos B+\\cos A\\sin B=1$. Khi đó tam giác $ABC$", "vuông tại $C$", DINH,
         "$\\sin(A+B)=1\\Rightarrow A+B=90^\\circ\\Rightarrow C=90^\\circ$."),
        ("Tam giác $ABC$ có $\\tan A\\tan B=1$. Khi đó tam giác $ABC$", "vuông tại $C$", DINH,
         "$\\tan A=\\cot B=\\tan(90^\\circ-B)\\Rightarrow A+B=90^\\circ\\Rightarrow C=90^\\circ$."),
        ("Tam giác $ABC$ có $\\cos(A-B)=1$. Khi đó tam giác $ABC$", "cân tại $C$", DINH, "$\\cos(A-B)=1\\Rightarrow A=B$ nên tam giác cân tại $C$."),
        ("Tam giác $ABC$ có $\\sin(A-B)=0$ và $\\sin(B-C)=0$. Khi đó tam giác $ABC$ là", "tam giác đều", LOAI, "$A=B$ và $B=C$ nên tam giác đều."),
        ("Tam giác $ABC$ có $\\cos A+\\cos B=2\\sin\\dfrac{C}{2}$. Khi đó tam giác $ABC$", "cân tại $C$", DINH,
         "$\\cos A+\\cos B=2\\cos\\dfrac{A+B}{2}\\cos\\dfrac{A-B}{2}=2\\sin\\dfrac{C}{2}\\cos\\dfrac{A-B}{2}$ nên $\\cos\\dfrac{A-B}{2}=1$, $A=B$."),
        ("Tam giác $ABC$ có $\\sin A+\\sin B=2\\cos\\dfrac{C}{2}$. Khi đó tam giác $ABC$", "cân tại $C$", DINH,
         "$\\sin A+\\sin B=2\\sin\\dfrac{A+B}{2}\\cos\\dfrac{A-B}{2}=2\\cos\\dfrac{C}{2}\\cos\\dfrac{A-B}{2}$ nên $\\cos\\dfrac{A-B}{2}=1$, $A=B$."),
    ]
    de, d, nhieu, lg = r.chon(bo)
    return TN(de, d, r.tron([x for x in nhieu if x != d]), lg, bao=False)


@dang("1D1-3-7", muc="V", loai="tln", ten="Tầm xa của vật ném xiên")
def tam_xa(r):
    v = r.so(8, 25)
    a = r.chon([15, 20, 30, 35, 40, 50, 55, 60])
    g = 9.8
    d = v * v * math.sin(math.radians(2 * a)) / g
    de = T(r"Một vật được ném xiên với vận tốc ban đầu $v_0=@v$ m/s, góc ném $\alpha=@a$ so với phương ngang. Bỏ qua sức cản không khí, tầm xa của vật là $d=\dfrac{v_0^2\sin 2\alpha}{g}$ với $g=9{,}8$ m/s$^2$. Tính tầm xa (m) của vật (\textit{làm tròn kết quả đến hàng phần mười}).",
           v=v, a=do(a))
    lg = T(r"$d=\dfrac{@v^2\cdot\sin @b}{9{,}8}\approx @d$ (m).", v=v, b=do(2 * a), d=tp(d, 1))
    return TLN(de, d, lg, n=1)


# ================================================================ BÀI 4 — HÀM SỐ LƯỢNG GIÁC
@dang("1D1-4-1", muc="N", loai="tn", ten="Tính chất của các hàm số lượng giác")
def lt_ham_lg(r):
    dung_ = ["Hàm số $y=\\sin x$ là hàm số lẻ", "Hàm số $y=\\cos x$ là hàm số chẵn", "Hàm số $y=\\tan x$ tuần hoàn với chu kì $\\pi$",
             "Hàm số $y=\\cos x$ tuần hoàn với chu kì $2\\pi$", "Tập giá trị của hàm số $y=\\sin x$ là $[-1;1]$", "Tập giá trị của hàm số $y=\\tan x$ là $\\mathbb{R}$",
             "Hàm số $y=\\cot x$ có tập xác định là $\\mathbb{R}\\setminus\\{k\\pi\\mid k\\in\\mathbb{Z}\\}$"]
    sai_ = ["Hàm số $y=\\cos x$ là hàm số lẻ", "Hàm số $y=\\sin x$ là hàm số chẵn", "Hàm số $y=\\tan x$ tuần hoàn với chu kì $2\\pi$",
            "Hàm số $y=\\sin x$ tuần hoàn với chu kì $\\pi$", "Tập giá trị của hàm số $y=\\cos x$ là $\\mathbb{R}$", "Hàm số $y=\\tan x$ xác định trên $\\mathbb{R}$",
            "Hàm số $y=\\cot x$ là hàm số chẵn"]
    if r.dung():
        d = r.chon(dung_)
        return TN("Khẳng định nào sau đây đúng?", d, r.chon_k(sai_, 3), d + " là khẳng định đúng.", bao=False)
    s = r.chon(sai_)
    return TN("Khẳng định nào sau đây sai?", s, r.chon_k(dung_, 3), s + " là khẳng định sai.", bao=False)


@dang("1D1-4-2", muc="H", loai="tn", ten="Tập xác định của hàm số lượng giác")
def tap_xac_dinh(r):
    bo = [("\\sin x", [(F(0), F(1))]), ("\\cos x", [(F(1, 2), F(1))]), ("\\sin x-1", [(F(1, 2), F(2))]), ("\\sin x+1", [(F(-1, 2), F(2))]),
          ("\\cos x-1", [(F(0), F(2))]), ("\\cos x+1", [(F(1), F(2))])]
    if r.dung(0.4):
        b = r.chon([F(1, 6), F(1, 4), F(1, 3), F(-1, 6), F(-1, 4), F(-1, 3)])
        if r.dung():
            ham = "y=\\tan\\left(%s\\right)" % u_tex(1, b)
            loai = [(F(1, 2) - b, F(1))]
            ct = "\\cos\\left(%s\\right)\\ne 0" % u_tex(1, b)
        else:
            ham = "y=\\cot\\left(%s\\right)" % u_tex(1, b)
            loai = [(-b, F(1))]
            ct = "\\sin\\left(%s\\right)\\ne 0" % u_tex(1, b)
        sai_ho = [[(F(1, 2) + b, F(1))], [(b, F(1))], [(-b, F(1))], [(F(1, 2) - b, F(2))], [(F(1, 2), F(1))]]
    else:
        mau, loai = r.chon(bo)
        a = r.so(1, 5)
        ham = "y=\\dfrac{%d}{%s}" % (a, mau)
        ct = "%s\\ne 0" % mau
        sai_ho = [h for m, h in bo if m != mau]
    def tx(h):
        h = chuan(h)
        return "$D=\\mathbb{R}\\setminus\\left\\{" + ", ".join(("%s+%s" % (pik(al), chu_ky_tex(Tk)) if al != 0 else chu_ky_tex(Tk)) for al, Tk in h) + "\\mid k\\in\\mathbb{Z}\\right\\}$"
    dung = tx(loai)
    t0 = tap(loai, F(-4), F(4))
    sai = [tx(h) for h in sai_ho if tap(h, F(-4), F(4)) != t0] + ["$D=\\mathbb{R}$"]
    de = T(r"Tập xác định của hàm số $@h$ là", h=ham)
    lg = T(r"Hàm số xác định khi $@c$. Vậy @d.", c=ct, d=dung)
    return TN(de, dung, sai, lg, bao=False)


@dang("1D1-4-3", muc="H", loai="tn", ten="Khoảng đồng biến, nghịch biến của y = sin x, y = cos x")
def don_dieu_lg(r):
    f = r.chon(["sin", "cos"])
    tang = r.dung()
    fn = math.cos if f == "sin" else (lambda x: -math.sin(x))   # đạo hàm
    def don(a, b, tang):
        for i in range(1, 60):
            x = (a + (b - a) * i / 60) * math.pi
            if (fn(x) < -1e-9) if tang else (fn(x) > 1e-9):
                return False
        return True
    ung = []
    for p in range(-8, 9):
        a = F(p, 2)
        for d in (F(1, 2), F(1)):
            ung.append((a, a + d))
    dung = [k for k in ung if k[1] - k[0] == 1 and don(k[0], k[1], tang)]
    sai = [k for k in ung if not don(k[0], k[1], tang)]
    d = r.chon(dung)
    s = r.chon_k(sai, 6)
    tex = lambda k: "$\\left(%s;%s\\right)$" % (pik(k[0]), pik(k[1]))
    de = T(r"Hàm số $y=\@f x$ @t trên khoảng nào sau đây?", f=f, t="đồng biến" if tang else "nghịch biến")
    if f == "sin":
        lg = r"$y=\sin x$ đồng biến trên mỗi khoảng $\left(-\dfrac{\pi}{2}+k2\pi;\dfrac{\pi}{2}+k2\pi\right)$, nghịch biến trên mỗi khoảng $\left(\dfrac{\pi}{2}+k2\pi;\dfrac{3\pi}{2}+k2\pi\right)$."
    else:
        lg = r"$y=\cos x$ đồng biến trên mỗi khoảng $(-\pi+k2\pi;k2\pi)$, nghịch biến trên mỗi khoảng $(k2\pi;\pi+k2\pi)$."
    return TN(de, tex(d), [tex(k) for k in s], lg + " Đối chiếu suy ra khoảng " + tex(d) + ".", bao=False)


@dang("1D1-4-4", muc="H", loai="tn", ten="Xét tính chẵn, lẻ")
def chan_le(r):
    n = r.so(2, 5)
    bo = [("\\sin %dx" % n, "le"), ("\\cos %dx" % n, "chan"), ("\\tan %dx" % n, "le"), ("x\\sin x", "chan"), ("x\\cos x", "le"), ("\\sin^2x", "chan"),
          ("\\sin x+\\cos x", "khong"), ("x^2+\\cos x", "chan"), ("x^3-\\sin x", "le"), ("|\\sin x|", "chan"), ("\\sin %dx\\cos x" % n, "le"),
          ("\\cos x+\\sin^2x", "chan"), ("\\tan x+%d\\sin x" % n, "le"), ("\\sin x-\\cos x", "khong"), ("1+\\sin x", "khong"), ("x+\\cos x", "khong"),
          ("\\cot x", "le"), ("\\cos x\\cdot\\sin^2x", "chan"), ("x^2\\sin x", "le"), ("\\sin x+%d" % n, "khong")]
    hoi = r.chon(["le", "chan"])
    d = r.chon([b for b in bo if b[1] == hoi])
    s = r.chon_k([b for b in bo if b[1] != hoi], 3)
    ten = "lẻ" if hoi == "le" else "chẵn"
    de = T(r"Hàm số nào sau đây là hàm số @t?", t=ten)
    lg = T(r"Với $f(x)=@f$: tập xác định đối xứng và $f(-x)=@g f(x)$ nên $f$ là hàm số @t.", f=d[0], g="-" if hoi == "le" else "", t=ten)
    return TN(de, "y=" + d[0], ["y=" + b[0] for b in s], lg)


@dang("1D1-4-5", muc="N", loai="tn", ten="Chu kì của hàm số lượng giác")
def chu_ky(r):
    a = r.so(1, 6)
    b = r.chon([F(0), F(1, 3), F(-1, 4), F(1, 6)])
    f = r.chon(["sin", "cos", "tan", "cot", "sin2", "cos2"])
    u = u_tex(a, b)
    if f in ("sin", "cos"):
        Tk = F(2, a)
        bt = "\\%s\\left(%s\\right)" % (f, u) if b else "\\%s %s" % (f, u)
        ct = "\\dfrac{2\\pi}{|a|}"
    elif f in ("tan", "cot"):
        Tk = F(1, a)
        bt = "\\%s\\left(%s\\right)" % (f, u) if b else "\\%s %s" % (f, u)
        ct = "\\dfrac{\\pi}{|a|}"
    else:
        Tk = F(1, a)
        bt = "\\%s^2 %s" % (f[:3], to_hop([(a, "x")]))
        ct = "\\dfrac{\\pi}{|a|}"
    c = r.so(-3, 3)
    bt = ("%d" % r.so(2, 4) if r.dung() else "") + bt + ("" if c == 0 else ("+%d" % c if c > 0 else "%d" % c))
    de = T(r"Chu kì tuần hoàn của hàm số $y=@b$ là", b=bt)
    if f in ("sin2", "cos2"):
        lg = T(r"$\@g^2 @{a}x=\dfrac{1@d\cos @{h}x}{2}$ nên chu kì $T=\dfrac{2\pi}{@h}=@t$.", g=f[:3], a="" if a == 1 else a, d="-" if f == "sin2" else "+", h=2 * a, t=pik(Tk))
    else:
        lg = T(r"Hàm số có chu kì $T=@c=@t$.", c=ct, t=pik(Tk))
    return TN(de, pik(Tk), [pik(Tk * 2), pik(Tk / 2), pik(F(2) * a) if F(2) * a != Tk else pik(4), pik(F(a, 2)) if F(a, 2) not in (Tk, Tk * 2, Tk / 2) else pik(3 * Tk)], lg)


@dang("1D1-4-6", muc="H", loai="tn", ten="Tập giá trị của y = a sin(bx + c) + d")
def tap_gia_tri(r):
    a = r.so(-5, 5, khac0=True)
    d = r.so(-5, 5)
    f = r.chon(["sin", "cos"])
    b = r.so(1, 4)
    M, m = abs(a) + d, -abs(a) + d
    bt = to_hop([(a, "\\%s %s" % (f, to_hop([(b, "x")])))]) + ("" if d == 0 else ("+%d" % d if d > 0 else "%d" % d))
    de = T(r"Tập giá trị của hàm số $y=@b$ là", b=bt)
    lg = T(r"Vì $-1\le\@f @{b}x\le 1$ nên $@m\le y\le @M$. Tập giá trị là $[@m;@M]$.", f=f, b="" if b == 1 else b, m=m, M=M)
    return TN(de, "[%s;%s]" % (L(m), L(M)), ["[%s;%s]" % (L(d - b), L(d + b)) if b != abs(a) else "[%s;%s]" % (L(-1), L(1)), "[%s;%s]" % (L(a - 1 + d), L(a + 1 + d)) if abs(a) != 1 else "[0;%s]" % L(M),
                                         "[%s;%s]" % (L(-abs(a)), L(abs(a))) if d else "[%s;%s]" % (L(m - 1), L(M + 1)), "[%s;%s]" % (L(m - 1), L(M - 1)), "[%s;%s]" % (L(d - 1), L(d + 1))], lg)


@dang("1D1-4-6", muc="V", loai="tln", ten="Giá trị lớn nhất, nhỏ nhất của a sin x + b cos x + c")
def max_min(r):
    a, b, c = r.chon(BO_BA)
    a, b = a * r.chon([1, -1]), b * r.chon([1, -1])
    if r.dung():
        a, b = b, a
    d = r.so(-10, 10)
    hoi = r.chon(["M+m", "M-m", "M", "m", "Mm"])
    M, m = d + c, d - c
    v = {"M+m": M + m, "M-m": M - m, "M": M, "m": m, "Mm": M * m}[hoi]
    ten = {"M+m": "M+m", "M-m": "M-m", "M": "M", "m": "m", "Mm": "M\\cdot m"}[hoi]
    bt = to_hop([(a, "\\sin x"), (b, "\\cos x")]) + ("" if d == 0 else ("+%d" % d if d > 0 else "%d" % d))
    de = T(r"Gọi $M$, $m$ lần lượt là giá trị lớn nhất, giá trị nhỏ nhất của hàm số $y=@b$. Tính $@t$.", b=bt, t=ten)
    lg = T(r"$-\sqrt{a^2+b^2}\le a\sin x+b\cos x\le\sqrt{a^2+b^2}$ với $\sqrt{@p+@q}=@c$. Do đó $M=@M$, $m=@m$, suy ra $@t=@v$.",
           p=a * a, q=b * b, c=c, M=M, m=m, t=ten, v=v)
    return TLN(de, v, lg)


def ve_lg(pgf, y0, y1, ychia=()):
    s = ["\\begin{tikzpicture}[scale=0.55,>=stealth,font=\\footnotesize,line join=round,line cap=round]",
         "\\draw[->] (-7,0)--(7.2,0) node[below left]{$x$};",
         "\\draw[->] (0,%g)--(0,%g) node[below left]{$y$};" % (y0, y1),
         "\\draw (0,0) node[below left]{$O$};"]
    for k, nh in ((-2, "-2\\pi"), (-1, "-\\pi"), (1, "\\pi"), (2, "2\\pi")):
        s.append("\\draw (%g,0.08)--(%g,-0.08) node[below]{$%s$};" % (k * math.pi, k * math.pi, nh))
    for y in ychia:
        if y:
            s.append("\\draw[dashed] (-6.6,%g)--(6.6,%g); \\draw (0,%g) node[%s]{$%s$};" % (y, y, y, "above right" if y > 0 else "below right", L(y)))
    s.append("\\draw[thick,smooth,samples=200,domain=-6.6:6.6] plot (\\x,{%s});" % pgf)
    s.append("\\end{tikzpicture}")
    return "\n".join(s)


@dang("1D1-4-7", muc="H", loai="tn", ten="Nhận dạng đồ thị hàm số lượng giác")
def do_thi_lg(r):
    A = r.chon([1, 2, 3, -1, -2])
    c = r.chon([0, 0, 1, -1])
    f = r.chon(["sin", "cos"])
    def ten(A, f, c):
        return "y=" + to_hop([(A, "\\%s x" % f)]) + ("" if c == 0 else ("+%d" % c if c > 0 else "%d" % c))
    pgf = "%d*%s(\\x r)%+d" % (A, f, c)
    hinh = ve_lg(pgf, min(-abs(A) + c, 0) - 0.8, max(abs(A) + c, 0) + 1, (abs(A) + c, -abs(A) + c))
    g = "cos" if f == "sin" else "sin"
    sai = [ten(A, g, c), ten(-A, f, c), ten(-A, g, c), ten(A, f, -c) if c else ten(A + (1 if A > 0 else -1), f, c)]
    de = "Đường cong trong hình bên là đồ thị của hàm số nào sau đây?"
    from ham import canh_hinh
    lg = T(r"Đồ thị có giá trị lớn nhất $@M$, nhỏ nhất $@m$ và đi qua điểm $(0;@y)$ nên là đồ thị hàm số $@t$.", M=abs(A) + c, m=-abs(A) + c,
           y=(A if f == "cos" else 0) + c, t=ten(A, f, c))
    return TN(canh_hinh(de, hinh), ten(A, f, c), sai, lg)


@dang("1D1-4-8", muc="V", loai="tln", ten="Mực nước theo hàm số lượng giác")
def muc_nuoc(r):
    a = r.so(6, 15)
    b = r.so(2, 5)
    hoi_max = r.dung()
    if hoi_max:
        de = T(r"Độ sâu $h$ (m) của mực nước ở một cảng biển vào thời điểm $t$ (giờ) sau nửa đêm được tính bởi $h(t)=@b\cos\left(\dfrac{\pi t}{6}\right)+@a$ với $0\le t<24$. Độ sâu lớn nhất của mực nước là bao nhiêu mét?", a=a, b=b)
        kq = a + b
        lg = T(r"$\cos\left(\dfrac{\pi t}{6}\right)\le 1$ nên $h\le @b+@a=@k$, dấu bằng khi $t=0$ hoặc $t=12$.", a=a, b=b, k=kq)
        return TLN(de, kq, lg)
    t = r.chon([1, 2, 4, 5, 7, 8, 10, 11])
    h = b * math.cos(math.pi * t / 6) + a
    de = T(r"Độ sâu $h$ (m) của mực nước ở một cảng biển vào thời điểm $t$ (giờ) sau nửa đêm được tính bởi $h(t)=@b\cos\left(\dfrac{\pi t}{6}\right)+@a$. Tính độ sâu của mực nước lúc $@t$ giờ sáng (\textit{làm tròn kết quả đến hàng phần mười}).", a=a, b=b, t=t)
    lg = T(r"$h(@t)=@b\cos\dfrac{@t\pi}{6}+@a\approx @k$ (m).", t=t, b=b, a=a, k=tp(h, 1))
    return TLN(de, h, lg, n=1)


# ================================================================ BÀI 5 — PHƯƠNG TRÌNH CƠ BẢN
@dang("1D1-5-1", muc="N", loai="tn", ten="Công thức nghiệm phương trình lượng giác cơ bản")
def lt_pt_co_ban(r):
    k = KZ
    bo = [
        ("Phương trình $\\sin x=\\sin\\alpha$ có các nghiệm là", "$x=\\alpha+k2\\pi$, $x=\\pi-\\alpha+k2\\pi$ " + k,
         ["$x=\\pm\\alpha+k2\\pi$ " + k, "$x=\\alpha+k\\pi$ " + k, "$x=\\alpha+k2\\pi$, $x=-\\alpha+k\\pi$ " + k, "$x=\\alpha+k2\\pi$, $x=-\\alpha+k2\\pi$ " + k,
          "$x=\\alpha+k\\pi$, $x=\\pi-\\alpha+k\\pi$ " + k]),
        ("Phương trình $\\cos x=\\cos\\alpha$ có các nghiệm là", "$x=\\pm\\alpha+k2\\pi$ " + k,
         ["$x=\\alpha+k2\\pi$, $x=\\pi-\\alpha+k2\\pi$ " + k, "$x=\\alpha+k\\pi$ " + k, "$x=\\pm\\alpha+k\\pi$ " + k, "$x=\\alpha+k2\\pi$ " + k,
          "$x=\\pi\\pm\\alpha+k2\\pi$ " + k]),
        ("Phương trình $\\tan x=\\tan\\alpha$ có các nghiệm là", "$x=\\alpha+k\\pi$ " + k,
         ["$x=\\alpha+k2\\pi$ " + k, "$x=\\pm\\alpha+k\\pi$ " + k, "$x=\\pi-\\alpha+k\\pi$ " + k, "$x=-\\alpha+k\\pi$ " + k, "$x=\\alpha+\\dfrac{k\\pi}{2}$ " + k]),
        ("Phương trình $\\cot x=\\cot\\alpha$ có các nghiệm là", "$x=\\alpha+k\\pi$ " + k,
         ["$x=\\alpha+k2\\pi$ " + k, "$x=\\pm\\alpha+k\\pi$ " + k, "$x=\\pi-\\alpha+k2\\pi$ " + k, "$x=-\\alpha+k\\pi$ " + k, "$x=\\dfrac{\\pi}{2}-\\alpha+k\\pi$ " + k]),
        ("Phương trình $\\sin x=m$ có nghiệm khi và chỉ khi", "$-1\\le m\\le 1$", ["$m\\le 1$", "$m\\ge -1$", "$-1<m<1$", "$m\\in\\mathbb{R}$", "$0\\le m\\le 1$"]),
        ("Phương trình $\\cos x=m$ có nghiệm khi và chỉ khi", "$|m|\\le 1$", ["$|m|<1$", "$m\\le 1$", "$m\\ge -1$", "$m\\in\\mathbb{R}$", "$0\\le m\\le 1$"]),
        ("Phương trình $\\tan x=m$ có nghiệm khi và chỉ khi", "$m\\in\\mathbb{R}$", ["$-1\\le m\\le 1$", "$m\\ne 0$", "$m>0$", "$|m|<1$", "$m\\ge 0$"]),
        ("Phương trình nào sau đây vô nghiệm?", "$\\sin x=\\dfrac{3}{2}$", ["$\\cos x=\\dfrac{1}{2}$", "$\\tan x=2$", "$\\cot x=-3$", "$\\sin x=-1$", "$\\tan x=-\\dfrac{3}{2}$"]),
        ("Phương trình nào sau đây vô nghiệm?", "$\\cos x=-\\sqrt{2}$", ["$\\sin x=\\dfrac{\\sqrt{2}}{2}$", "$\\tan x=-\\sqrt{2}$", "$\\cot x=\\sqrt{2}$", "$\\cos x=-1$", "$\\sin x=0$"]),
        ("Phương trình $\\sin x=0$ có các nghiệm là", "$x=k\\pi$ " + k, ["$x=k2\\pi$ " + k, "$x=\\dfrac{\\pi}{2}+k\\pi$ " + k, "$x=\\dfrac{\\pi}{2}+k2\\pi$ " + k, "$x=\\dfrac{k\\pi}{2}$ " + k]),
        ("Phương trình $\\cos x=0$ có các nghiệm là", "$x=\\dfrac{\\pi}{2}+k\\pi$ " + k, ["$x=k\\pi$ " + k, "$x=k2\\pi$ " + k, "$x=\\dfrac{\\pi}{2}+k2\\pi$ " + k, "$x=\\dfrac{k\\pi}{2}$ " + k]),
        ("Phương trình $\\sin x=1$ có các nghiệm là", "$x=\\dfrac{\\pi}{2}+k2\\pi$ " + k, ["$x=\\dfrac{\\pi}{2}+k\\pi$ " + k, "$x=k2\\pi$ " + k, "$x=-\\dfrac{\\pi}{2}+k2\\pi$ " + k, "$x=\\pi+k2\\pi$ " + k]),
        ("Phương trình $\\cos x=-1$ có các nghiệm là", "$x=\\pi+k2\\pi$ " + k, ["$x=k2\\pi$ " + k, "$x=\\pi+k\\pi$ " + k, "$x=-\\dfrac{\\pi}{2}+k2\\pi$ " + k, "$x=\\dfrac{\\pi}{2}+k\\pi$ " + k]),
    ]
    de, d, sai = r.chon(bo)
    return TN(de, d, r.tron(sai), "Theo công thức nghiệm: " + d + ".", bao=False)


@dang("1D1-5-2", muc="H", loai="tln", ten="Số giá trị nguyên của m để phương trình có nghiệm")
def dk_nghiem(r):
    a = r.so(1, 4)
    b = r.so(-6, 6)
    c = r.so(1, 4)
    f = r.chon(["sin", "cos"])
    # c·f(x) = a·m + b  ⇔ -c ≤ am + b ≤ c
    lo, hi = Fraction(-c - b, a), Fraction(c - b, a)
    dem = math.floor(hi) - math.ceil(lo) + 1
    de = T(r"Có bao nhiêu giá trị nguyên của tham số $m$ để phương trình $@p\@f x=@q$ có nghiệm?", p="" if c == 1 else c, f=f, q=to_hop([(a, "m"), (b, "")]).rstrip() if b else to_hop([(a, "m")]))
    de = de.replace("+-", "-")
    lg = T(r"Phương trình có nghiệm khi $-@c\le @q\le @c\Leftrightarrow @l\le m\le @h$. Có $@d$ giá trị nguyên.", c=c, q=to_hop([(a, "m")]) + ("" if b == 0 else ("+%d" % b if b > 0 else "%d" % b)), l=lo, h=hi, d=dem)
    de = T(r"Có bao nhiêu giá trị nguyên của tham số $m$ để phương trình $@p\@f x=@q$ có nghiệm?", p="" if c == 1 else c, f=f, q=to_hop([(a, "m")]) + ("" if b == 0 else ("+%d" % b if b > 0 else "%d" % b)))
    return TLN(de, dem, lg)


VAL = {"sin": [F(1, 2), -F(1, 2), Can(F(1, 2), 2), -Can(F(1, 2), 2), Can(F(1, 2), 3), -Can(F(1, 2), 3), F(1), F(-1), F(0)],
       "cos": [F(1, 2), -F(1, 2), Can(F(1, 2), 2), -Can(F(1, 2), 2), Can(F(1, 2), 3), -Can(F(1, 2), 3), F(1), F(-1), F(0)],
       "tan": [F(1), F(-1), Can(1, 3), -Can(1, 3), Can(F(1, 3), 3), -Can(F(1, 3), 3), F(0)]}


def phuong_an(ham, v, a=1, b=F(0)):
    """Đáp án và nhiễu cho ham(a x + b π) = v."""
    dung = bien_doi(ho_nghiem(ham, v), a, b)
    ds = []
    for h2 in [h for h in ("sin", "cos", "tan") if h != ham]:
        try:
            ds.append(bien_doi(ho_nghiem(h2, v), a, b))
        except Lai:
            pass
    try:
        ds.append(bien_doi(ho_nghiem(ham, -v), a, b))
    except Lai:
        pass
    ds.append([(al, Tk / 2) for al, Tk in dung])
    ds.append(bien_doi(ho_nghiem(ham, v), a, -b))
    ds.append(bien_doi(ho_nghiem(ham, v), 1, b))
    ds.append([(al, Tk * 2) for al, Tk in dung])
    return dung, chon_sai(dung, ds)


@dang("1D1-5-3", muc="N", loai="tn", ten="Giải phương trình sin x = a, cos x = a, tan x = a")
def pt_co_ban(r):
    ham = r.chon(["sin", "cos", "tan"])
    v = r.chon(VAL[ham])
    dung, sai = phuong_an(ham, v)
    de = T(r"Nghiệm của phương trình $\@h x=@v$ là", h=ham, v=v)
    al = arc(ham, v)
    lg = T(r"$\@h x=@v\Leftrightarrow\@h x=\@h@a\Leftrightarrow$ ", h=ham, v=v, a="\\left(" + pik(al) + "\\right)" if al < 0 else (pik(al) if al else " 0")) + ho_tex(dung) + "."
    return TN(de, ho_tex(dung), sai, lg, bao=False)


@dang("1D1-5-3", muc="H", loai="tn", ten="Giải phương trình f(ax + b) = m")
def pt_co_ban_u(r):
    ham = r.chon(["sin", "cos", "tan"])
    v = r.chon([x for x in VAL[ham] if x != 0])
    a = r.so(1, 3)
    b = r.chon([F(1, 6), F(-1, 6), F(1, 4), F(-1, 4), F(1, 3), F(-1, 3)])
    if a == 1 and r.dung():
        a = 2
    dung, sai = phuong_an(ham, v, a, b)
    u = u_tex(a, b)
    de = T(r"Nghiệm của phương trình $\@h\left(@u\right)=@v$ là", h=ham, u=u, v=v)
    goc = ho_nghiem(ham, v)
    lg = T(r"$\@h\left(@u\right)=@v\Leftrightarrow$ ", h=ham, u=u, v=v) + ho_tex(goc, bien=u).replace(" " + KZ, "") + " $\\Leftrightarrow$ " + ho_tex(dung) + "."
    return TN(de, ho_tex(dung), sai, lg, bao=False)


@dang("1D1-5-3", muc="V", loai="tln", ten="Số nghiệm trên một đoạn")
def so_nghiem_doan(r):
    ham = r.chon(["sin", "cos", "tan"])
    v = r.chon(VAL[ham])
    a = r.chon([1, 1, 2, 3])
    ho = bien_doi(ho_nghiem(ham, v), a)
    lo, hi = r.chon([(F(0), F(2)), (F(0), F(1)), (F(-1), F(1)), (F(0), F(3)), (F(-1), F(2)), (F(0), F(4))])
    s = sorted(tap(ho, lo, hi))
    if not s:
        raise Lai()
    u = to_hop([(a, "x")])
    de = T(r"Số nghiệm của phương trình $\@h @u=@v$ trên đoạn $[@l;@m]$ là", h=ham, u=u, v=v, l=pik(lo), m=pik(hi))
    lg = "Các nghiệm: " + ho_tex(ho) + ". Trên đoạn đã cho có các nghiệm " + ", ".join("$" + pik(x) + "$" for x in s) + T(r". Vậy có $@n$ nghiệm.", n=len(s))
    return TLN(de, len(s), lg)


@dang("1D1-5-4", muc="H", loai="tn", ten="Phương trình cơ bản theo độ")
def pt_do(r):
    ham = r.chon(["sin", "cos", "tan"])
    v = r.chon([x for x in VAL[ham] if x != 0])
    b = r.chon([10, 15, 20, 30, 45, 60, -15, -20, -30, -45])
    ho = [(al * 180 - b, Tk * 180) for al, Tk in ho_nghiem(ham, v)]
    ho_sai1 = [(al * 180 + b, Tk * 180) for al, Tk in ho_nghiem(ham, v)]
    ho_sai2 = [(al, Tk / 2) for al, Tk in ho]
    try:
        ho_sai3 = [(al * 180 - b, Tk * 180) for al, Tk in ho_nghiem(ham, -v)]
    except Lai:
        ho_sai3 = [(al * 180 - b + 90, Tk * 180) for al, Tk in ho_nghiem(ham, v)]
    u = "x%s%s" % ("+" if b > 0 else "-", do(abs(b)))
    de = T(r"Nghiệm của phương trình $\@h(@u)=@v$ là", h=ham, u=u, v=v)
    lg = T(r"$\@h(@u)=@v\Leftrightarrow\@h(@u)=\@h @a\Leftrightarrow$ ", h=ham, u=u, v=v, a=do(arc(ham, v) * 180)) + ho_do(ho) + "."
    return TN(de, ho_do(ho), [ho_do(ho_sai1), ho_do(ho_sai2), ho_do(ho_sai3)], lg, bao=False)


@dang("1D1-5-4", muc="H", loai="tln", ten="Nghiệm dương nhỏ nhất (độ)")
def nghiem_duong(r):
    ham = r.chon(["sin", "cos"])
    v = r.chon([x for x in VAL[ham] if x != 0])
    b = r.chon([10, 15, 20, 30, 40, 50, 60, 70, 80, -10, -20, -40])
    ho = [(al * 180 - b, Tk * 180) for al, Tk in ho_nghiem(ham, v)]
    s = sorted(x for x in tap(ho, F(1), F(720)) if x > 0)
    kq = s[0]
    u = "x%s%s" % ("+" if b > 0 else "-", do(abs(b)))
    de = T(r"Tìm nghiệm dương nhỏ nhất (theo đơn vị độ) của phương trình $\@h(@u)=@v$.", h=ham, u=u, v=v)
    lg = "Nghiệm: " + ho_do(ho) + T(r". Nghiệm dương nhỏ nhất là $x=@k$.", k=do(kq))
    return TLN(de, kq, lg)


@dang("1D1-5-5", muc="H", loai="tn", ten="Phương trình đưa về dạng cơ bản")
def dua_ve_co_ban(r):
    ham = r.chon(["sin", "cos", "tan"])
    bang = {F(1, 2): ("2", "-1"), -F(1, 2): ("2", "+1"), Can(F(1, 2), 2): ("\\sqrt{2}", "-1"), -Can(F(1, 2), 2): ("\\sqrt{2}", "+1"),
            Can(F(1, 2), 3): ("2", "-\\sqrt{3}"), -Can(F(1, 2), 3): ("2", "+\\sqrt{3}"), F(1): ("", "-1"), F(-1): ("", "+1"),
            Can(1, 3): ("", "-\\sqrt{3}"), -Can(1, 3): ("", "+\\sqrt{3}"), Can(F(1, 3), 3): ("\\sqrt{3}", "-1"), -Can(F(1, 3), 3): ("\\sqrt{3}", "+1")}
    v = r.chon([x for x in VAL[ham] if x != 0 and x in bang])
    if ham == "tan" and v in (Can(F(1, 2), 2),):
        raise Lai()
    hs, ct = bang[v]
    dung, sai = phuong_an(ham, v)
    de = T(r"Nghiệm của phương trình $@p\@h x@c=0$ là", p=hs, h=ham, c=ct)
    lg = T(r"$@p\@h x@c=0\Leftrightarrow\@h x=@v\Leftrightarrow$ ", p=hs, h=ham, c=ct, v=v) + ho_tex(dung) + "."
    return TN(de, ho_tex(dung), sai, lg, bao=False)


@dang("1D1-5-5", muc="V", loai="tn", ten="Phương trình sin ax = sin bx, cos ax = cos bx")
def sin_bang_sin(r):
    a = r.so(2, 9)
    b = r.so(1, a - 1)
    f = r.chon(["sin", "cos"])
    X = lambda k: "x" if k == 1 else "%dx" % k
    if f == "sin":
        dung = [(F(0), F(2, a - b)), (F(1, a + b), F(2, a + b))]
        sai_ho = [[(F(0), F(2, a + b)), (F(1, a - b), F(2, a - b))], [(F(0), F(1, a - b)), (F(1, a + b), F(1, a + b))], [(F(0), F(2, a - b)), (F(0), F(2, a + b))],
                  [(F(0), F(2, a - b))], [(F(1, a + b), F(2, a + b))]]
        lg = T(r"$\sin @A=\sin @B\Leftrightarrow\left[\begin{aligned}&@A=@B+k2\pi\\&@A=\pi-@B+k2\pi\end{aligned}\right.\Leftrightarrow$ ", A=X(a), B=X(b))
    else:
        dung = [(F(0), F(2, a - b)), (F(0), F(2, a + b))]
        sai_ho = [[(F(0), F(2, a - b)), (F(1, a + b), F(2, a + b))], [(F(0), F(1, a - b)), (F(0), F(1, a + b))], [(F(0), F(2, a + b))], [(F(0), F(2, a - b))],
                  [(F(1, a - b), F(2, a - b)), (F(0), F(2, a + b))]]
        lg = T(r"$\cos @A=\cos @B\Leftrightarrow\left[\begin{aligned}&@A=@B+k2\pi\\&@A=-@B+k2\pi\end{aligned}\right.\Leftrightarrow$ ", A=X(a), B=X(b))
    de = T(r"Nghiệm của phương trình $\@f @A=\@f @B$ là", f=f, A=X(a), B=X(b))

    def tx(h):
        return ", ".join("$x=%s$" % (chu_ky_tex(Tk) if al == 0 else "%s+%s" % (pik(al), chu_ky_tex(Tk))) for al, Tk in h) + " " + KZ
    t0 = tap(dung, F(-4), F(4))
    sai = [tx(h) for h in r.tron(sai_ho) if tap(h, F(-4), F(4)) != t0]
    return TN(de, tx(dung), sai, lg + tx(dung) + ".", bao=False)


@dang("1D1-5-6", muc="V", loai="tln", ten="Thời điểm đạt độ cao cho trước")
def thoi_diem(r):
    c = r.chon([6, 12, 18, 24, 30, 36])
    a = r.so(20, 60)
    b = r.so(5, 15)
    k = r.chon([F(1, 2), F(-1, 2)])
    h = a + b * k
    t = c * (F(1, 6) if k > 0 else F(7, 6))
    de = T(r"Độ cao (m) so với mặt đất của một điểm trên cánh quạt gió sau $t$ giây được cho bởi $h(t)=@a+@b\sin\left(\dfrac{\pi t}{@c}\right)$. Sau ít nhất bao nhiêu giây (kể từ $t=0$) điểm đó ở độ cao $@h$ m?",
           a=a, b=b, c=c, h=tp(h))
    lg = T(r"$h(t)=@h\Leftrightarrow\sin\left(\dfrac{\pi t}{@c}\right)=@k$. Giá trị $t>0$ nhỏ nhất ứng với $\dfrac{\pi t}{@c}=@g$, tức $t=@t$.",
           h=tp(h), c=c, k=k, g=pik(F(1, 6) if k > 0 else F(7, 6)), t=t)
    return TLN(de, t, lg)


# ================================================================ BÀI 6 — PHƯƠNG TRÌNH THƯỜNG GẶP
@dang("1D1-6-1", muc="H", loai="tln", ten="Phương trình bậc hai theo sin x (cos x): số nghiệm")
def bac_hai(r):
    f = r.chon(["sin", "cos"])
    t1 = r.chon([F(1, 2), F(-1, 2), F(1), F(-1), F(0)])
    t2 = r.chon([F(2), F(-2), F(3), F(3, 2), F(-3, 2), F(1, 2), F(-1, 2)])
    if t1 == t2:
        raise Lai()
    p = DT.tu_nghiem([t1, t2])
    m = 1
    for c in p.hs:
        m = m * c.denominator // math.gcd(m, c.denominator)
    p = p * m
    bt = p.tex("\\%s x" % f).replace("\\%s x^2" % f, "\\%s^2x" % f)
    lo, hi = r.chon([(F(0), F(2)), (F(0), F(1)), (F(-1), F(1)), (F(0), F(3))])
    s = set()
    for t in (t1, t2):
        if abs(t) <= 1:
            s |= tap(ho_nghiem(f, t), lo, hi)
    if not s:
        raise Lai()
    de = T(r"Số nghiệm của phương trình $@b=0$ trên đoạn $[@l;@h]$ là", b=bt, l=pik(lo), h=pik(hi))
    lg = T(r"Đặt $t=\@f x$, $-1\le t\le 1$: phương trình trở thành $@p=0\Leftrightarrow t=@a$ hoặc $t=@b$. ", f=f, p=p.tex("t"), a=t1, b=t2)
    lg += "Nhận các giá trị $t\\in[-1;1]$; trên đoạn đã cho có các nghiệm " + ", ".join("$" + pik(x) + "$" for x in sorted(s)) + T(r". Vậy có $@n$ nghiệm.", n=len(s))
    return TLN(de, len(s), lg)


@dang("1D1-6-1", muc="H", loai="tn", ten="Phương trình bậc hai theo sin x (cos x): họ nghiệm")
def bac_hai_tn(r):
    f = r.chon(["sin", "cos"])
    t1 = r.chon([F(1, 2), F(-1, 2), F(1), F(-1)])
    t2 = r.chon([F(2), F(-2), F(3), F(3, 2), F(-3, 2)])
    p = DT.tu_nghiem([t1, t2])
    m = 1
    for c in p.hs:
        m = m * c.denominator // math.gcd(m, c.denominator)
    p = p * m
    bt = p.tex("\\%s x" % f).replace("\\%s x^2" % f, "\\%s^2x" % f)
    dung, sai = phuong_an(f, t1)
    de = T(r"Nghiệm của phương trình $@b=0$ là", b=bt)
    lg = T(r"Đặt $t=\@f x\in[-1;1]$: $@p=0\Leftrightarrow t=@a$ (nhận) hoặc $t=@b$ (loại). Với $\@f x=@a$: ", f=f, p=p.tex("t"), a=t1, b=t2) + ho_tex(dung) + "."
    return TN(de, ho_tex(dung), sai, lg, bao=False)


@dang("1D1-6-2", muc="V", loai="tn", ten="Phương trình đẳng cấp bậc hai")
def dang_cap(r):
    t1 = r.chon([F(1), F(-1)])
    t2 = r.chon([F(2), F(-2), F(3), F(-3), F(1, 2), F(-1, 2), F(1, 3)])
    p = DT.tu_nghiem([t1, t2])
    m = 1
    for c in p.hs:
        m = m * c.denominator // math.gcd(m, c.denominator)
    p = p * m
    c0, b0, a0 = [int(x) for x in p.hs]
    d = r.so(-3, 3)
    a, b, c = a0 + d, b0, c0 + d
    if a == 0 and c == 0:
        raise Lai()
    vt = to_hop([(a, "\\sin^2x"), (b, "\\sin x\\cos x"), (c, "\\cos^2x")])
    de = T(r"Nghiệm của phương trình $@v=@d$ là", v=vt, d=d)
    def tx(ds):
        s = []
        for t in ds:
            if t in (1, -1):
                s.append("$x=%s+k\\pi$" % pik(F(t, 4)))
            else:
                s.append("$x=\\arctan%s+k\\pi$" % ("\\left(" + L(t) + "\\right)" if t < 0 or t.denominator > 1 else " " + L(t)))
        return ", ".join(s) + " " + KZ
    dung = tx([t1, t2])
    sai = [tx([-t1, t2]), tx([t1, -t2]), tx([-t1, -t2]), tx([t1, 1 / t2])]
    lg = T(r"$\cos x=0$ không thỏa mãn. Chia hai vế cho $\cos^2x$ (chú ý $\dfrac{@d}{\cos^2x}=@d\left(1+\tan^2x\right)$): $@p=0\Leftrightarrow\tan x=@a$ hoặc $\tan x=@b$. Vậy ", d=d, p=p.tex("\\tan x").replace("\\tan x^2", "\\tan^2x"), a=t1, b=t2) + dung + "."
    if d == 0:
        lg = lg.replace(" (chú ý $\\dfrac{0}{\\cos^2x}=0\\left(1+\\tan^2x\\right)$)", "")
    return TN(de, dung, sai, lg, bao=False)


CAP = [  # (a, b, R, φ) : a sin x + b cos x = R sin(x + φ)
    ("\\sqrt{3}\\sin x+\\cos x", 2, F(1, 6)), ("\\sqrt{3}\\sin x-\\cos x", 2, F(-1, 6)), ("\\sin x+\\sqrt{3}\\cos x", 2, F(1, 3)),
    ("\\sin x-\\sqrt{3}\\cos x", 2, F(-1, 3)), ("\\sin x+\\cos x", Can(1, 2), F(1, 4)), ("\\sin x-\\cos x", Can(1, 2), F(-1, 4)),
]


@dang("1D1-6-3", muc="V", loai="tn", ten="Phương trình bậc nhất đối với sin x và cos x")
def bac_nhat_sc(r):
    vt, R, phi = r.chon(CAP)
    v = r.chon([F(1, 2), -F(1, 2), Can(F(1, 2), 2), -Can(F(1, 2), 2), Can(F(1, 2), 3), -Can(F(1, 2), 3), F(1), F(-1)])
    c = R * v
    if isinstance(c, Can) and c.r == 6:
        raise Lai()
    dung, sai = phuong_an("sin", v, 1, phi)
    de = T(r"Nghiệm của phương trình $@v=@c$ là", v=vt, c=c)
    lg = T(r"$@v=@c\Leftrightarrow\sin\left(@u\right)=@w\Leftrightarrow$ ", v=vt, c=c, u=u_tex(1, phi), w=v) + ho_tex(dung) + "."
    return TN(de, ho_tex(dung), sai, lg, bao=False)


@dang("1D1-6-4", muc="V", loai="tn", ten="Phương trình đối xứng, phản đối xứng: đặt ẩn phụ")
def doi_xung(r):
    a = r.so(-5, 5, khac0=True)
    b = r.so(-5, 5, khac0=True)
    c = r.so(-5, 5)
    doi = r.dung()
    if doi:
        vt = to_hop([(a, "(\\sin x+\\cos x)"), (b, "\\sin x\\cos x")]) + ("" if c == 0 else "%+d" % c)
        # sin x cos x = (t²-1)/2
        p = DT([2 * c - b, 2 * a, b])
        p_sai = [DT([2 * c + b, 2 * a, -b]), DT([2 * c + b, 2 * a, b]), DT([c - b, a, b])]
        dt = "t=\\sin x+\\cos x"
        ct = "\\sin x\\cos x=\\dfrac{t^2-1}{2}"
    else:
        vt = to_hop([(a, "(\\sin x-\\cos x)"), (b, "\\sin x\\cos x")]) + ("" if c == 0 else "%+d" % c)
        p = DT([2 * c + b, 2 * a, -b])
        p_sai = [DT([2 * c - b, 2 * a, b]), DT([2 * c + b, 2 * a, b]), DT([c + b, a, -b])]
        dt = "t=\\sin x-\\cos x"
        ct = "\\sin x\\cos x=\\dfrac{1-t^2}{2}"
    if p.hs[-1] < 0:
        p = p * -1
        p_sai = [q * -1 if q.hs[-1] < 0 else q for q in p_sai]
    de = T(r"Cho phương trình $@v=0$. Đặt $@d$ $\left(|t|\le\sqrt{2}\right)$, phương trình trở thành", v=vt, d=dt)
    lg = T(r"Ta có $@c$. Thay vào và nhân hai vế với $2$, ta được $@p=0$.", c=ct, p=p.tex("t"))
    return TN(de, p.tex("t") + "=0", [q.tex("t") + "=0" for q in p_sai], lg)


@dang("1D1-6-5", muc="V", loai="tn", ten="Phương trình không mẫu mực (đánh giá)")
def khong_mau_muc(r):
    n = r.chon([4, 6, 8, 10, 12, 100, 2024, 2026, 2028])
    kieu = r.chon([0, 0, 1, 2, 3])
    S = ["$x=k\\pi$ " + KZ, "$x=\\dfrac{\\pi}{4}+\\dfrac{k\\pi}{2}$ " + KZ, "$x=k2\\pi$ " + KZ, "$x=\\dfrac{\\pi}{2}+k\\pi$ " + KZ, "$x=\\dfrac{k\\pi}{2}$ " + KZ,
         "$x=\\dfrac{\\pi}{2}+k2\\pi$ " + KZ, "Phương trình vô nghiệm"]
    if kieu == 0:
        de = T(r"Nghiệm của phương trình $\sin^{@n}x+\cos^{@n}x=1$ là", n=n)
        dung = S[4]
        lg = T(r"$\sin^{@n}x\le\sin^2x$, $\cos^{@n}x\le\cos^2x$ nên vế trái $\le 1$. Dấu bằng khi $\sin x\cos x=0\Leftrightarrow x=\dfrac{k\pi}{2}$.", n=n)
    elif kieu == 1:
        de = T(r"Nghiệm của phương trình $\cos^{@n}x-\sin^{@n}x=1$ là", n=n)
        dung = S[0]
        lg = T(r"$\cos^{@n}x\le 1$ và $\sin^{@n}x\ge 0$ nên vế trái $\le 1$. Dấu bằng khi $\sin x=0$, $\cos^{@n}x=1\Leftrightarrow x=k\pi$.", n=n)
    elif kieu == 2:
        de = T(r"Nghiệm của phương trình $\sin^{@n}x-\cos^{@n}x=1$ là", n=n)
        dung = S[3]
        lg = T(r"$\sin^{@n}x\le 1$ và $\cos^{@n}x\ge 0$ nên vế trái $\le 1$. Dấu bằng khi $\cos x=0\Leftrightarrow x=\dfrac{\pi}{2}+k\pi$.", n=n)
    else:
        a = r.so(2, 9)
        de = T(r"Nghiệm của phương trình $\sin @{a}x+\cos x=2$ thỏa mãn", a=a)
        dung = S[6]
        if True:
            lg = T(r"Vì $\sin @{a}x\le 1$, $\cos x\le 1$ nên phương trình $\Leftrightarrow\sin @{a}x=1$ và $\cos x=1$. Từ $\cos x=1$ có $x=k2\pi$, khi đó $\sin @{a}x=0\ne 1$. Vậy phương trình vô nghiệm.", a=a)
    sai = r.tron([x for x in S if x != dung])
    return TN(de, dung, sai, lg, bao=False)


@dang("1D1-6-6", muc="V", loai="tln", ten="Phương trình chứa ẩn ở mẫu: số nghiệm")
def an_o_mau(r):
    f, g = r.chon([("sin", "cos"), ("cos", "sin")])
    v1 = r.chon([x for x in VAL[f] if abs(float(x)) != 1])
    v2 = r.chon([x for x in VAL[g] if x != 0])
    lo, hi = F(0), r.chon([F(2), F(3), F(4)])
    s1 = tap(ho_nghiem(f, v1), lo, hi)
    s2 = tap(ho_nghiem(g, v2), lo, hi)
    s = sorted(s1 - s2)
    if len(s1 & s2) == 0 and r.dung(0.7):
        raise Lai()
    hs = {F(1, 2): ("2", "-1"), -F(1, 2): ("2", "+1"), Can(F(1, 2), 2): ("\\sqrt{2}", "-1"), -Can(F(1, 2), 2): ("\\sqrt{2}", "+1"),
          Can(F(1, 2), 3): ("2", "-\\sqrt{3}"), -Can(F(1, 2), 3): ("2", "+\\sqrt{3}"), F(1): ("", "-1"), F(-1): ("", "+1"), F(0): ("", "")}
    tu = "%s\\%s x%s" % (hs[v1][0], f, hs[v1][1])
    mau = "%s\\%s x%s" % (hs[v2][0], g, hs[v2][1])
    de = T(r"Số nghiệm của phương trình $\dfrac{@t}{@m}=0$ trên đoạn $[0;@h]$ là", t=tu, m=mau, h=pik(hi))
    lg = T(r"Điều kiện: $\@g x\ne @b$. Phương trình $\Leftrightarrow\@f x=@a$. ", g=g, b=v2, f=f, a=v1)
    lg += "Trên đoạn $[0;%s]$: các nghiệm của tử là " % pik(hi) + ", ".join("$" + pik(x) + "$" for x in sorted(s1))
    lg += ("; loại " + ", ".join("$" + pik(x) + "$" for x in sorted(s1 & s2)) if s1 & s2 else "; không có giá trị nào bị loại") + T(r". Vậy có $@n$ nghiệm.", n=len(s))
    return TLN(de, len(s), lg)


@dang("1D1-6-7", muc="V", loai="tln", ten="Tham số m để a sin x + b cos x = m có nghiệm")
def tham_so_m(r):
    a, b = r.so(1, 8), r.so(1, 8)
    c = r.so(-5, 5)
    R2 = a * a + b * b
    k = math.isqrt(R2)
    dem = 2 * k + 1
    vt = to_hop([(a, "\\sin x"), (r.chon([1, -1]) * b, "\\cos x")])
    de = T(r"Có bao nhiêu giá trị nguyên của tham số $m$ để phương trình $@v=@m$ có nghiệm?", v=vt, m="m" if c == 0 else "m%+d" % c)
    lg = T(r"Phương trình có nghiệm $\Leftrightarrow(@m)^2\le @a^2+@b^2=@R\Leftrightarrow -\sqrt{@R}\le @m\le\sqrt{@R}$. Vì $@k\le\sqrt{@R}<@h$ nên $@m\in\{-@k;\ldots;@k\}$: có $@d$ giá trị nguyên của $m$.",
           m="m" if c == 0 else "m%+d" % c, a=a, b=b, R=R2, k=k, h=k + 1, d=dem)
    if k * k == R2:
        lg = lg.replace(T(r"Vì $@k\le\sqrt{@R}<@h$", k=k, R=R2, h=k + 1), T(r"Vì $\sqrt{@R}=@k$", R=R2, k=k))
    return TLN(de, dem, lg)


@dang("1D1-6-8", muc="V", loai="tln", ten="Số giờ có ánh sáng mặt trời")
def anh_sang(r):
    A = r.so(2, 4)
    B = r.so(10, 13)
    t0 = r.so(60, 100)
    de = T(r"Số giờ có ánh sáng mặt trời của một thành phố vào ngày thứ $t$ của năm (không nhuận) được cho bởi $d(t)=@A\sin\left[\dfrac{\pi}{182}(t-@t)\right]+@B$ với $0<t\le 365$. Vào ngày thứ bao nhiêu trong năm thì thành phố có nhiều giờ ánh sáng mặt trời nhất?",
           A=A, t=t0, B=B)
    kq = t0 + 91
    lg = T(r"$d(t)\le @A+@B$, dấu bằng khi $\dfrac{\pi}{182}(t-@t)=\dfrac{\pi}{2}+k2\pi\Leftrightarrow t=@k+364k$. Vì $0<t\le 365$ nên $t=@k$.", A=A, B=B, t=t0, k=kq)
    return TLN(de, kq, lg)


# ================================================================ tên dạng (theo cây KMath)
for _k, _t in [
    ("1D1-1-1", "Câu hỏi lý thuyết"), ("1D1-1-2", "Chuyển đổi đơn vị độ và radian"), ("1D1-1-3", "Số đo của một góc lượng giác"),
    ("1D1-1-4", "Độ dài của một cung tròn"), ("1D1-1-5", "Đường tròn lượng giác và ứng dụng"), ("1D1-1-6", "Toán thực tế áp dụng góc lượng giác"),
    ("1D1-2-1", "Câu hỏi lý thuyết"), ("1D1-2-2", "Xét dấu giá trị lượng giác. Tính giá trị lượng giác của một góc"),
    ("1D1-2-3", "Biến đổi, rút gọn biểu thức lượng giác"), ("1D1-2-4", "Các góc lượng giác có liên quan đặc biệt"),
    ("1D1-2-5", "Toán thực tế áp dụng giá trị của một góc lượng giác"), ("1D1-3-1", "Câu hỏi lý thuyết"), ("1D1-3-2", "Áp dụng công thức cộng"),
    ("1D1-3-3", "Áp dụng công thức nhân đôi - hạ bậc"), ("1D1-3-4", "Áp dụng công thức biến đổi tích <-> tổng"), ("1D1-3-5", "Kết hợp nhiều công thức lượng giác"),
    ("1D1-3-6", "Nhận dạng tam giác"), ("1D1-3-7", "Toán thực tế áp dụng công thức lượng giác"), ("1D1-4-1", "Câu hỏi lý thuyết"),
    ("1D1-4-2", "Tìm tập xác định"), ("1D1-4-3", "Xét tính đơn điệu"), ("1D1-4-4", "Xét tính chẵn, lẻ"), ("1D1-4-5", "Xét tính tuần hoàn, tìm chu kỳ"),
    ("1D1-4-6", "Tìm tập giá trị và min, max"), ("1D1-4-7", "Bảng biến thiên và đồ thị"), ("1D1-4-8", "Toán thực tế áp dụng hàm số lượng giác"),
    ("1D1-5-1", "Câu hỏi lý thuyết. Khái niệm phương trình tương đương"), ("1D1-5-2", "Điều kiện có nghiệm"), ("1D1-5-3", "Phương trình cơ bản dùng Radian"),
    ("1D1-5-4", "Phương trình cơ bản dùng Độ"), ("1D1-5-5", "Phương trình đưa về dạng cơ bản"), ("1D1-5-6", "Toán thực tế áp dụng phương trình lượng giác"),
    ("1D1-6-1", "Phương trình bậc n theo một hàm số lượng giác"), ("1D1-6-2", "Phương trình đẳng cấp bậc n đối với sinx và cosx"),
    ("1D1-6-3", "Phương trình bậc nhất đối với sinx và cosx"), ("1D1-6-4", "Phương trình đối xứng, phản đối xứng"),
    ("1D1-6-5", "Phương trình lượng giác không mẫu mực"), ("1D1-6-6", "Phương trình lượng giác có chứa ẩn ở mẫu số"),
    ("1D1-6-7", "Phương trình lượng giác có chứa tham số"), ("1D1-6-8", "Toán thực tế áp dụng phương trình lượng giác thường gặp")]:
    ten_dang(_k, _t)


def _cap_tt():
    ds = []
    for a in range(15, 180, 15):
        for b in range(15, a, 15):
            ok = True
            for d in (a - b, a + b):
                for f in (sin_d, cos_d):
                    try:
                        f(d)
                    except KeyError:
                        ok = False
            if ok:
                ds.append((a, b))
    return ds


CAP_TT = _cap_tt()
