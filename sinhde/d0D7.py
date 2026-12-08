# -*- coding: utf-8 -*-
"""Chương 0D7 — Bất phương trình bậc hai một ẩn; phương trình quy về phương trình bậc hai (lớp 10)."""
import math
from fractions import Fraction
from kmath_sinh import dang, TN, DS, TLN, Lai, L, T, F, td, tp
from ham import DT, do_thi, canh_hinh, nguyen

INF = "inf"


def kh(a, b, lc=False, rc=False):
    sa = "-\\infty" if a == "-inf" else L(a)
    sb = "+\\infty" if b == "+inf" else L(b)
    return ("[" if lc and a != "-inf" else "(") + sa + ";" + sb + ("]" if rc and b != "+inf" else ")")


def tap_nghiem(a, x1, x2, s):
    """Tập nghiệm của a(x-x1)(x-x2) s 0 (x1<x2); s ∈ >, ≥, <, ≤."""
    duong = (s in (">", "ge")) == (a > 0)
    dong = s in ("ge", "le")
    if duong:
        return kh("-inf", x1, rc=dong) + "\\cup " + kh(x2, "+inf", lc=dong)
    return kh(x1, x2, dong, dong)


DAU = {">": ">", "ge": "\\ge", "<": "<", "le": "\\le"}
NGUOC = {">": "le", "ge": "<", "<": "ge", "le": ">"}


def hai_nghiem(r, a_ds=(1, 1, -1, 2, -1)):
    a = r.chon(list(a_ds))
    x1, x2 = sorted(r.chon_k(range(-6, 7), 2))
    return a, x1, x2, DT.tu_nghiem([x1, x2], a)


def bxd(moc, dau, ten="f(x)", z=None):
    """Bảng xét dấu: moc là các nghiệm, dau là dấu trên từng khoảng; z: ký hiệu tại mốc ('z' hoặc 'd')."""
    z = z or ["z"] * len(moc)
    hang = ", " + " , ".join(sum(([d, zz] for d, zz in zip(dau, z)), [])) + " , " + dau[-1] + " ,"
    return ("\\begin{center}\n\\begin{tikzpicture}[font=\\footnotesize]\n\\tkzTabInit[nocadre=false,lgt=1.5,espcl=2]{$x$/.7,$%s$/.7}{$-\\infty$ , %s , $+\\infty$}\n"
            "\\tkzTabLine{%s}\n\\end{tikzpicture}\n\\end{center}") % (ten, " , ".join("$" + L(m) + "$" for m in moc), hang)


def dem_nguyen(dk, lo=-30, hi=30):
    return [x for x in range(lo, hi + 1) if dk(x)]


# ================================================================ BÀI 1 — DẤU CỦA TAM THỨC BẬC HAI
@dang("0D7-1-1", muc="N", loai="tn", ten="Nhận biết tam thức bậc hai")
def nhan_biet(r):
    a, b, c = r.so(-5, 5, khac0=True), r.so(-6, 6), r.so(-9, 9)
    dung = DT([c, b, a]).tex()
    m = r.so(2, 6)
    sai = ["%dx+%d" % (m, abs(c) + 1), "x^3-%dx^2+%d" % (m, abs(c) + 1), "\\dfrac{1}{x^2}+%dx" % m, "x^2+\\sqrt{x}-%d" % m, "%dx^4+x^2" % m, "x^2+\\dfrac{%d}{x}" % m]
    de = "Biểu thức nào sau đây là tam thức bậc hai (đối với $x$)?"
    return TN(de, "f(x)=" + dung, ["f(x)=" + s for s in r.tron(sai)], "Tam thức bậc hai có dạng $f(x)=ax^2+bx+c$ với $a\\ne 0$.")


@dang("0D7-1-1", muc="N", loai="tln", ten="Biệt thức và hệ số của tam thức bậc hai")
def biet_thuc(r):
    a, b, c = r.so(-5, 5, khac0=True), r.so(-8, 8), r.so(-9, 9)
    f = DT([c, b, a])
    hoi = r.dung()
    if hoi:
        de = T(r"Tính biệt thức $\Delta$ của tam thức bậc hai $f(x)=@f$.", f=f.tex())
        D = b * b - 4 * a * c
        return TLN(de, D, T(r"$\Delta=b^2-4ac=@b^2-4\cdot @a\cdot @c=@d$.", b="(%d)" % b if b < 0 else b, a="(%d)" % a if a < 0 else a, c="(%d)" % c if c < 0 else c, d=D))
    x0 = r.so(-4, 4)
    de = T(r"Cho tam thức bậc hai $f(x)=@f$. Tính $f(@x)$.", f=f.tex(), x=x0)
    return TLN(de, f(x0), T(r"$f(@x)=@k$.", x=x0, k=f(x0)))


@dang("0D7-1-2", muc="H", loai="tn", ten="Dấu của tam thức bậc hai")
def dau_tam_thuc(r):
    if r.dung(0.75):
        a, x1, x2, f = hai_nghiem(r)
        s = r.chon([">", "<"])
        hoi = "dương" if s == ">" else "âm"
        dung = tap_nghiem(a, x1, x2, s)
        sai = [tap_nghiem(a, x1, x2, NGUOC[s]), tap_nghiem(-a, x1, x2, s.replace(">", "ge").replace("<", "le")), kh(-x2, -x1) if (a > 0) != (s == ">") else kh("-inf", -x2) + "\\cup " + kh(-x1, "+inf"),
               kh(x1, x2, True, True)]
        de = T(r"Tam thức bậc hai $f(x)=@f$ nhận giá trị @h khi và chỉ khi", f=f.tex(), h=hoi)
        lg = T(r"$f(x)$ có hai nghiệm $x=@a$, $x=@b$, hệ số $a@{s}0$. Theo định lí về dấu tam thức bậc hai, $f(x)$ @h khi $x\in @d$.", a=x1, b=x2, s=">" if a > 0 else "<", h=hoi, d=dung)
        return TN(de, "x\\in " + dung, ["x\\in " + x for x in sai], lg)
    a = r.chon([1, -1, 2, -2])
    h, k = r.so(-4, 4), r.so(1, 6) * (1 if a > 0 else -1)
    f = DT([a * h * h + k, -2 * a * h, a])
    dung = "f(x)%s0,\\ \\forall x\\in\\mathbb{R}" % (">" if a > 0 else "<")
    sai = ["f(x)%s0,\\ \\forall x\\in\\mathbb{R}" % ("<" if a > 0 else ">"), "f(x)%s0 \\text{ khi } x\\in %s" % (">" if a > 0 else "<", kh(h, "+inf")),
           "f(x)=0 \\text{ khi } x=%s" % L(h), "f(x)\\text{ đổi dấu khi } x \\text{ đi qua } %s" % L(h)]
    de = T(r"Cho tam thức bậc hai $f(x)=@f$. Khẳng định nào sau đây đúng?", f=f.tex())
    lg = T(r"$\Delta=@d<0$, hệ số $a@{s}0$ nên $f(x)$ cùng dấu với $a$ với mọi $x$.", d=f.hs[1] ** 2 - 4 * f.hs[2] * f.hs[0], s=">" if a > 0 else "<")
    return TN(de, dung, sai, lg)


@dang("0D7-1-3", muc="H", loai="tn", ten="Tam thức có bảng xét dấu cho trước")
def tu_bxd(r):
    a, x1, x2, f = hai_nghiem(r, (1, -1, 2, -2))
    dau = ["+", "-", "+"] if a > 0 else ["-", "+", "-"]
    de = "Bảng xét dấu sau là của tam thức bậc hai nào?" + bxd([x1, x2], dau)
    sai = [DT.tu_nghiem([x1, x2], -a), DT.tu_nghiem([-x1, -x2], a), DT.tu_nghiem([-x1, -x2], -a), DT.tu_nghiem([x1, -x2], a) if x2 else DT.tu_nghiem([x1, 1], a)]
    lg = T(r"Tam thức có hai nghiệm $@a$, $@b$ và dương ở ngoài khoảng hai nghiệm khi $a>0$ (âm khi $a<0$). Ta có $a@{s}0$, đó là $f(x)=@f$.", a=x1, b=x2, s=">" if a > 0 else "<", f=f.tex())
    return TN(de, "f(x)=" + f.tex(), ["f(x)=" + g.tex() for g in sai if g.tex() != f.tex()], lg)


@dang("0D7-1-3", muc="H", loai="ds", ten="Đúng/Sai: dấu của tam thức qua đồ thị")
def ds_do_thi(r):
    a, x1, x2, f = hai_nghiem(r, (1, -1))
    h = F(x1 + x2, 2)
    k = f(h)
    if x2 - x1 > 6:
        raise Lai()
    xs = [x1 - 1.3, x2 + 1.3, 0]
    ys = [float(f(x1 - 1.2)), float(f(x2 + 1.2)), float(k), 0]
    hinh = do_thi(f.pgf(), min(xs) - 0.4, max(xs) + 0.4, min(ys) - 0.6, max(ys) + 0.6, diem=[(x1, 0), (x2, 0)], ty_le=0.45, mien=(x1 - 1.2, x2 + 1.2))
    de = canh_hinh("Cho hàm số bậc hai $y=f(x)$ có đồ thị như hình bên.", hinh)
    y = []
    t = r.so(x1 + 1, x2 - 1) if x2 - x1 >= 2 else None
    y.append(("$f(x)>0$ với mọi $x\\in %s$." % kh(x1, x2), a < 0, "Trên khoảng $%s$ đồ thị nằm %s trục hoành." % (kh(x1, x2), "phía trên" if a < 0 else "phía dưới")))
    y.append(("Phương trình $f(x)=0$ có hai nghiệm $x=%s$, $x=%s$." % (L(x1), L(x2)), True, "Đồ thị cắt trục hoành tại hai điểm có hoành độ $%s$ và $%s$." % (L(x1), L(x2))))
    v = x2 + 1
    y.append(("$f(%s)<0$." % L(v), a < 0, "$%s>%s$ nên $f(%s)$ cùng dấu với hệ số $a$, mà $a%s0$." % (L(v), L(x2), L(v), ">" if a > 0 else "<")))
    s = r.dung()
    y.append(("Tập nghiệm của bất phương trình $f(x)\\ge 0$ là $%s$." % (tap_nghiem(a, x1, x2, "ge") if s else tap_nghiem(-a, x1, x2, "ge")), s,
              "Đồ thị nằm phía trên hoặc trên trục hoành khi $x\\in %s$." % tap_nghiem(a, x1, x2, "ge")))
    return DS(de, y)


@dang("0D7-1-4", muc="V", loai="tn", ten="Xét dấu biểu thức dạng tích, thương")
def dau_tich(r):
    x1, x2, x3 = sorted(r.chon_k(range(-6, 7), 3))
    tu = r.chon([[x1, x2], [x1, x3], [x2, x3]])
    mau = [x for x in (x1, x2, x3) if x not in tu][0]
    a = r.chon([1, -1])
    f = "\\dfrac{%s}{%s}" % (DT.tu_nghiem(tu, a).tex(), DT([-mau, 1]).tex())
    # dấu trên các khoảng
    moc = [x1, x2, x3]
    thu = [x1 - 1, F(x1 + x2, 2), F(x2 + x3, 2), x3 + 1]
    dau = ["+" if a * (t - tu[0]) * (t - tu[1]) / (t - mau) > 0 else "-" for t in thu]
    khoang = [("-inf", x1), (x1, x2), (x2, x3), (x3, "+inf")]
    duong = [kh(*k) for k, d in zip(khoang, dau) if d == "+"]
    am = [kh(*k) for k, d in zip(khoang, dau) if d == "-"]
    dung = "\\cup ".join(duong)
    sai = ["\\cup ".join(am), "\\cup ".join(kh(k[0], k[1], k[0] in tu, k[1] in tu) for k, d in zip(khoang, dau) if d == "+").replace("[", "[") + "\\cup\\left\\{%s\\right\\}" % L(mau),
           "\\cup ".join(kh(k[0], k[1], k[0] != "-inf", k[1] != "+inf") for k, d in zip(khoang, dau) if d == "+"), kh(x1, x3)]
    de = T(r"Biểu thức $f(x)=@f$ nhận giá trị dương khi và chỉ khi $x$ thuộc tập hợp nào sau đây?", f=f)
    lg = T(r"Lập bảng xét dấu với các mốc $@a$, $@b$, $@c$:", a=x1, b=x2, c=x3) + bxd(moc, dau, z=["d" if m == mau else "z" for m in moc]) + "Vậy $f(x)>0\\Leftrightarrow x\\in " + dung + "$."
    return TN(de, dung, [s for s in sai if s != dung] + [kh("-inf", x1)], lg)


@dang("0D7-1-5", muc="V", loai="tln", ten="Bài toán thực tế ứng dụng dấu tam thức")
def thuc_te_dau(r):
    x1, x2 = sorted(r.chon_k(range(5, 60), 2))
    if x2 - x1 < 5:
        raise Lai()
    k = r.chon([1, 2])
    # lợi nhuận P(x) = -k(x-x1)(x-x2) (triệu đồng), x: số sản phẩm (chục)
    P = DT.tu_nghiem([x1, x2], -k)
    hoi = r.dung()
    if hoi:
        de = T(r"Lợi nhuận (triệu đồng) khi sản xuất $x$ sản phẩm của một xưởng là $P(x)=@p$. Có bao nhiêu giá trị nguyên của $x$ để xưởng có lãi (tức $P(x)>0$)?", p=P.tex())
        kq = x2 - x1 - 1
        lg = T(r"$P(x)>0\Leftrightarrow @a<x<@b$. Có $@k$ giá trị nguyên.", a=x1, b=x2, k=kq)
    else:
        de = T(r"Lợi nhuận (triệu đồng) khi sản xuất $x$ sản phẩm của một xưởng là $P(x)=@p$. Xưởng không bị lỗ (tức $P(x)\ge 0$) khi số sản phẩm nhiều nhất là bao nhiêu?", p=P.tex())
        kq = x2
        lg = T(r"$P(x)\ge 0\Leftrightarrow @a\le x\le @b$. Vậy nhiều nhất $@b$ sản phẩm.", a=x1, b=x2)
    return TLN(de, kq, lg)


# ================================================================ BÀI 2 — BẤT PHƯƠNG TRÌNH BẬC HAI
@dang("0D7-2-1", muc="N", loai="tn", ten="Tập nghiệm của bất phương trình bậc hai")
def giai_bpt(r):
    a, x1, x2, f = hai_nghiem(r)
    s = r.chon(list(DAU))
    dung = tap_nghiem(a, x1, x2, s)
    sai = [tap_nghiem(a, x1, x2, NGUOC[s]), tap_nghiem(a, x1, x2, {">": "ge", "ge": ">", "<": "le", "le": "<"}[s]), tap_nghiem(a, -x2, -x1, s),
           tap_nghiem(-a, x1, x2, {">": "ge", "ge": ">", "<": "le", "le": "<"}[s])]
    de = T(r"Tập nghiệm của bất phương trình $@f@{s}0$ là", f=f.tex(), s=DAU[s])
    lg = T(r"Tam thức có hai nghiệm $@a$, $@b$; hệ số $a@{c}0$. Vậy tập nghiệm là $S=@d$.", a=x1, b=x2, c=">" if a > 0 else "<", d=dung)
    return TN(de, "S=" + dung, ["S=" + x for x in sai if x != dung], lg)


@dang("0D7-2-1", muc="H", loai="tln", ten="Số nghiệm nguyên của bất phương trình bậc hai")
def dem_nghiem_bpt(r):
    a, x1, x2, f = hai_nghiem(r, (1, -1, 2, -2))
    s = r.chon(["<", "le"]) if a > 0 else r.chon([">", "ge"])
    ds = dem_nguyen(lambda x: {"<": f(x) < 0, "le": f(x) <= 0, ">": f(x) > 0, "ge": f(x) >= 0}[s])
    de = T(r"Bất phương trình $@f@{s}0$ có bao nhiêu nghiệm nguyên?", f=f.tex(), s=DAU[s])
    lg = T(r"Tập nghiệm $S=@d$. Có $@k$ nghiệm nguyên.", d=tap_nghiem(a, x1, x2, s), k=len(ds))
    return TLN(de, len(ds), lg)


@dang("0D7-2-2", muc="H", loai="tn", ten="Giải bất phương trình bậc hai biết đồ thị")
def bpt_do_thi(r):
    a, x1, x2, f = hai_nghiem(r, (1, -1))
    if x2 - x1 > 6:
        raise Lai()
    xs = [x1 - 1.3, x2 + 1.3, 0]
    k = f(F(x1 + x2, 2))
    ys = [float(f(x1 - 1.2)), float(f(x2 + 1.2)), float(k), 0]
    hinh = do_thi(f.pgf(), min(xs) - 0.4, max(xs) + 0.4, min(ys) - 0.6, max(ys) + 0.6, diem=[(x1, 0), (x2, 0)], ty_le=0.45, mien=(x1 - 1.2, x2 + 1.2))
    s = r.chon(list(DAU))
    dung = tap_nghiem(a, x1, x2, s)
    de = canh_hinh(T(r"Cho hàm số bậc hai $y=f(x)$ có đồ thị như hình bên. Tập nghiệm của bất phương trình $f(x)@{s}0$ là", s=DAU[s]), hinh)
    sai = [tap_nghiem(a, x1, x2, NGUOC[s]), tap_nghiem(a, x1, x2, {">": "ge", "ge": ">", "<": "le", "le": "<"}[s]), tap_nghiem(-a, x1, x2, s), kh(x1, x2) if dung != kh(x1, x2) else kh(x1, x2, True, True)]
    lg = T(r"Dựa vào đồ thị: phần đồ thị nằm @v trục hoành ứng với $x\in @d$.", v="phía trên" if s in (">", "ge") else "phía dưới", d=dung)
    return TN(de, "S=" + dung, ["S=" + x for x in sai if x != dung], lg)


@dang("0D7-2-3", muc="V", loai="tln", ten="Bất phương trình dạng tích, thương")
def bpt_thuong(r):
    x1, x2, x3 = sorted(r.chon_k(range(-6, 7), 3))
    mau = r.chon([x1, x2, x3])
    tu = [x for x in (x1, x2, x3) if x != mau]
    s = r.chon(["ge", "le"])
    a = r.chon([1, -1])
    N = 10
    g = lambda x: Fraction(a * (x - tu[0]) * (x - tu[1]), x - mau)
    ds = [x for x in range(-N, N + 1) if x != mau and (g(x) >= 0 if s == "ge" else g(x) <= 0)]
    de = T(r"Bất phương trình $\dfrac{@t}{@m}@{s}0$ có bao nhiêu nghiệm nguyên thuộc đoạn $[-@N;@N]$?", t=DT.tu_nghiem(tu, a).tex(), m=DT([-mau, 1]).tex(), s=DAU[s], N=N)
    lg = T(r"Lập bảng xét dấu vế trái với các mốc $@a$, $@b$, $@c$ (vế trái không xác định tại $x=@m$). Đếm các nghiệm nguyên trong $[-@N;@N]$ được $@k$ nghiệm.", a=x1, b=x2, c=x3, m=mau, N=N, k=len(ds))
    return TLN(de, len(ds), lg)


@dang("0D7-2-4", muc="V", loai="tln", ten="Hệ bất phương trình bậc hai")
def he_bpt(r):
    a, x1, x2, f = hai_nghiem(r, (1,))
    _, y1, y2, g = hai_nghiem(r, (1,))
    s1 = r.chon(["<", "le"])
    s2 = r.chon([">", "ge"])
    ok = lambda x: (f(x) < 0 if s1 == "<" else f(x) <= 0) and (g(x) > 0 if s2 == ">" else g(x) >= 0)
    ds = dem_nguyen(ok)
    if not ds:
        raise Lai()
    hoi = r.dung()
    kq = len(ds) if hoi else sum(ds)
    de = T(r"Cho hệ bất phương trình $\heva{&@f@{a}0\\&@g@{b}0}$. Tính @h.", f=f.tex(), a=DAU[s1], g=g.tex(), b=DAU[s2], h="số nghiệm nguyên của hệ" if hoi else "tổng các nghiệm nguyên của hệ")
    lg = T(r"Bất phương trình thứ nhất: $x\in @p$; thứ hai: $x\in @q$. Các nghiệm nguyên của hệ: $@d$. Vậy @h bằng $@k$.", p=tap_nghiem(1, x1, x2, s1), q=tap_nghiem(1, y1, y2, s2),
           d=";\\ ".join(map(str, ds)), h="số nghiệm nguyên" if hoi else "tổng", k=kq)
    return TLN(de, kq, lg)


@dang("0D7-2-5", muc="V", loai="tln", ten="Bất phương trình chứa căn, chứa dấu giá trị tuyệt đối")
def bpt_can(r):
    kieu = r.dung()
    if kieu:
        _, x1, x2, f = hai_nghiem(r, (-1,))
        g = DT([r.so(-5, 5, khac0=True), 1])
        ds = [x for x in range(-30, 31) if f(x) >= 0 and g(x) != 0]
        de = T(r"Tập xác định của hàm số $y=\sqrt{@f}+\dfrac{1}{@g}$ có bao nhiêu số nguyên?", f=f.tex(), g=g.tex())
        lg = T(r"Điều kiện: $@f\ge 0$ và $@g\ne 0\Leftrightarrow @a\le x\le @b,\ x\ne @c$. Có $@k$ số nguyên.", f=f.tex(), g=g.tex(), a=x1, b=x2, c=-g.hs[0], k=len(ds))
        return TLN(de, len(ds), lg)
    p = r.so(1, 4)
    q = r.so(1, 4)
    # x^2 - (p+q)|x| + pq < 0 ⇔ p<|x|<q (p<q)
    if p == q:
        raise Lai()
    p, q = min(p, q), max(p, q) + 1
    ds = [x for x in range(-20, 21) if x * x - (p + q) * abs(x) + p * q < 0]
    de = T(r"Bất phương trình $x^2-@s|x|+@t<0$ có bao nhiêu nghiệm nguyên?", s=p + q, t=p * q)
    lg = T(r"Đặt $t=|x|\ge 0$: $t^2-@s t+@t<0\Leftrightarrow @p<t<@q$, tức $@p<|x|<@q$. Có $@k$ nghiệm nguyên.", s=p + q, t=p * q, p=p, q=q, k=len(ds))
    return TLN(de, len(ds), lg)


@dang("0D7-2-6", muc="V", loai="tln", ten="Tam thức không đổi dấu, có nghiệm — bài toán tham số")
def tham_so(r):
    kieu = r.chon(["duong", "am", "hai"])
    N = r.so(5, 10)
    p = r.so(1, 3)
    q = r.so(-6, 6)
    # f(x) = x^2 - 2(m - p)x + m + q  →  Δ' = (m-p)^2 - m - q
    D = lambda m: (m - p) ** 2 - m - q
    if kieu == "duong":
        ms = [m for m in range(-N, N + 1) if D(m) < 0]
        yc = "$f(x)>0$ với mọi $x\\in\\mathbb{R}$"
        dk = "\\Delta'<0"
    elif kieu == "hai":
        ms = [m for m in range(-N, N + 1) if D(m) > 0]
        yc = "phương trình $f(x)=0$ có hai nghiệm phân biệt"
        dk = "\\Delta'>0"
    else:
        ms = [m for m in range(-N, N + 1) if D(m) <= 0]
        yc = "$f(x)\\ge 0$ với mọi $x\\in\\mathbb{R}$"
        dk = "\\Delta'\\le 0"
    if not ms or len(ms) == 2 * N + 1:
        raise Lai()
    mp = "m" if p == 0 else "m-%d" % p
    de = T(r"Cho $f(x)=x^2-2(@u)x+m@q$. Có bao nhiêu giá trị nguyên của $m\in[-@N;@N]$ để @y?", u=mp, q=("+%d" % q) if q > 0 else (q if q else ""), N=N, y=yc)
    lg = T(r"$\Delta'=(@u)^2-(m@q)=@d$. Điều kiện: $@k$. Kết hợp $m\in[-@N;@N]$ có $@s$ giá trị nguyên.", u=mp, q=("+%d" % q) if q > 0 else (q if q else ""),
           d=DT([p * p - q, -2 * p - 1, 1]).tex("m"), k=dk, N=N, s=len(ms))
    return TLN(de, len(ms), lg)


@dang("0D7-2-7", muc="V", loai="tln", ten="Bài toán thực tế ứng dụng bất phương trình bậc hai")
def thuc_te_bpt(r):
    t1, t2 = sorted(r.chon_k(range(1, 10), 2))
    a = 5
    H = r.so(1, 12)
    # h(t) = -5(t - t1)(t - t2) + H ≥ H khi t1 ≤ t ≤ t2
    h = DT.tu_nghiem([t1, t2], -a) + H
    de = T(r"Một vật được bắn lên với độ cao (mét) theo thời gian $t$ (giây) là $h(t)=@h$. Trong bao nhiêu giây vật ở độ cao không thấp hơn $@H$ m?", h=h.tex("t"), H=H)
    lg = T(r"$h(t)\ge @H\Leftrightarrow @g\ge 0\Leftrightarrow @a\le t\le @b$. Thời gian là $@b-@a=@k$ (giây).", H=H, g=(h - H).tex("t"), a=t1, b=t2, k=t2 - t1)
    return TLN(de, t2 - t1, lg)


# ================================================================ BÀI 3 — PHƯƠNG TRÌNH QUY VỀ BẬC HAI
@dang("0D7-3-1", muc="H", loai="tln", ten="Phương trình √f(x) = √g(x)")
def can_bang_can(r):
    x1, x2 = r.chon_k(range(-5, 7), 2)
    g = DT([r.so(-6, 6), r.chon([1, 2, -1])])
    f = DT.tu_nghiem([x1, x2]) + g
    ng = [x for x in (x1, x2) if g(x) >= 0]
    if not ng:
        raise Lai()
    hoi = r.dung()
    kq = len(ng) if hoi else sum(ng)
    de = T(r"Tính @h của phương trình $\sqrt{@f}=\sqrt{@g}$.", h="số nghiệm" if hoi else "tổng các nghiệm", f=f.tex(), g=g.tex())
    lg = T(r"Bình phương: $@f=@g\Leftrightarrow @p=0\Leftrightarrow x=@a$ hoặc $x=@b$. Thử lại điều kiện $@g\ge 0$: nghiệm của phương trình là $@d$.", f=f.tex(), g=g.tex(),
           p=(f - g).tex(), a=x1, b=x2, d=";\\ ".join(map(str, ng)))
    return TLN(de, kq, lg + T(r" Vậy @h bằng $@k$.", h="số nghiệm" if hoi else "tổng các nghiệm", k=kq))


@dang("0D7-3-2", muc="H", loai="tln", ten="Phương trình √f(x) = g(x)")
def can_bang_g(r):
    x0 = r.so(-3, 8)
    p, q = r.chon([1, 1, 2]), r.so(-6, 6)
    g = DT([q, p])
    if g(x0) < 0:
        raise Lai()
    x1 = r.so(-6, 8, tru=(x0,))
    # f - g^2 = a(x - x0)(x - x1)
    a = r.chon([1, 2, -1])
    f = g * g + DT.tu_nghiem([x0, x1], a)
    if f.bac < 2:
        raise Lai()
    ng = [x for x in (x0, x1) if g(x) >= 0]
    hoi = r.dung()
    kq = len(ng) if hoi else sum(ng)
    de = T(r"Tính @h của phương trình $\sqrt{@f}=@g$.", h="số nghiệm" if hoi else "tổng các nghiệm", f=f.tex(), g=g.tex())
    lg = T(r"$\Leftrightarrow\heva{&@g\ge 0\\&@f=\left(@g\right)^2}\Leftrightarrow\heva{&@g\ge 0\\&@p=0}$. Phương trình bậc hai có nghiệm $@a$, $@b$; đối chiếu điều kiện được nghiệm $@d$.",
           g=g.tex(), f=f.tex(), p=(f - g * g).tex(), a=x0, b=x1, d=";\\ ".join(map(str, ng)))
    return TLN(de, kq, lg + T(r" Vậy @h bằng $@k$.", h="số nghiệm" if hoi else "tổng các nghiệm", k=kq))


@dang("0D7-3-3", muc="V", loai="tln", ten="Phương trình căn thức chứa tham số")
def can_tham_so(r):
    p = r.so(-4, 4)
    q = r.so(-3, 3, khac0=True)
    if p == 2 * q:
        raise Lai()
    N = r.so(5, 15)
    # √(x^2 + p x + m) = x + q  ⇔ x ≥ -q, (p - 2q)x = q^2 - m
    ms = [m for m in range(-N, N + 1) if Fraction(q * q - m, p - 2 * q) >= -q]
    if not ms or len(ms) == 2 * N + 1:
        raise Lai()
    de = T(r"Có bao nhiêu giá trị nguyên của $m\in[-@N;@N]$ để phương trình $\sqrt{@f+m}=x@q$ có nghiệm?", N=N, f=DT([0, p, 1]).tex(), q=("+%d" % q) if q > 0 else q)
    lg = T(r"Phương trình $\Leftrightarrow\heva{&x\ge @c\\&@{h}x=@t}$, có nghiệm $x=\dfrac{@t}{@h}$ khi $\dfrac{@t}{@h}\ge @c$. Đếm các giá trị nguyên của $m$ được $@k$ giá trị.",
           c=-q, h=p - 2 * q, t="%d-m" % (q * q), k=len(ms))
    return TLN(de, len(ms), lg)


@dang("0D7-3-4", muc="V", loai="tln", ten="Phương trình căn thức dạng khác")
def can_khac(r):
    a, b = r.so(1, 9), r.so(1, 9)
    if r.dung():
        # √(x+a) + √(b-x) = √(a+b) ⇔ x = -a hoặc x = b
        hoi = r.dung()
        kq = b - a if hoi else -a * b
        de = T(r"Gọi $S$ là tập nghiệm của phương trình $\sqrt{x+@a}+\sqrt{@b-x}=\sqrt{@c}$. Tính @h.", a=a, b=b, c=a + b, h="tổng các phần tử của $S$" if hoi else "tích các phần tử của $S$")
        lg = T(r"Điều kiện $-@a\le x\le @b$. Bình phương: $@c+2\sqrt{(x+@a)(@b-x)}=@c\Leftrightarrow (x+@a)(@b-x)=0\Leftrightarrow x=-@a$ hoặc $x=@b$.", a=a, b=b, c=a + b)
        return TLN(de, kq, lg)
    # √(x + a) = x - b  với nghiệm đẹp: chọn x0 > b, a = (x0-b)^2 - x0
    x0 = r.so(b + 1, b + 6)
    aa = (x0 - b) ** 2 - x0
    if aa == 0:
        raise Lai()
    de = T(r"Tìm nghiệm của phương trình $\sqrt{x@a}+@b=x$.", a=("+%d" % aa) if aa > 0 else aa, b=b)
    pt = DT([b * b - aa, -(2 * b + 1), 1])
    goc = [x for x in range(-30, 40) if pt(x) == 0]
    lg = T(r"$\Leftrightarrow\sqrt{x@a}=x-@b\Leftrightarrow\heva{&x\ge @b\\&@p=0}$, nghiệm thoả mãn là $x=@x$.", a=("+%d" % aa) if aa > 0 else aa, b=b, p=pt.tex(), x=x0)
    return TLN(de, x0, lg)


@dang("0D7-3-5", muc="H", loai="tln", ten="Phương trình quy về bậc hai (trùng phương, chứa ẩn ở mẫu)")
def quy_ve_bac2(r):
    if r.dung():
        u, v = r.chon_k([1, 4, 9, 16, 2, 3, -1, -4], 2)
        f = DT([u * v, 0, -(u + v), 0, 1])
        ng = []
        for t in (u, v):
            if t > 0:
                s = math.isqrt(t)
                ng += [s, -s] if s * s == t else ["\\pm\\sqrt{%d}" % t]
        so = sum(2 for t in (u, v) if t > 0)
        hoi = r.dung()
        kq = so if hoi else sum(t for t in (u, v) if t > 0) * 2
        de = T(r"Tính @h của phương trình $@f=0$.", h="số nghiệm thực" if hoi else "tổng bình phương các nghiệm thực", f=f.tex())
        lg = T(r"Đặt $t=x^2\ge 0$: $@g=0\Leftrightarrow t=@a$ hoặc $t=@b$. Nhận các giá trị $t>0$, mỗi giá trị cho hai nghiệm $x$. Vậy @h bằng $@k$.", g=DT([u * v, -(u + v), 1]).tex("t"),
               a=u, b=v, h="số nghiệm" if hoi else "tổng bình phương các nghiệm", k=kq)
        return TLN(de, kq, lg)
    x1, x2 = r.chon_k(range(-5, 7), 2)
    c = r.so(-4, 4, tru=(x1, x2))
    d = r.so(-4, 4, tru=(x1, x2, c))
    # (x - c)(x - d) ... phương trình: (x^2 + px + q)/(x - c) = x - d  ⇔ x^2+px+q = (x-c)(x-d) + (x - x1)(x - x2)·0 ... dùng dạng tổng quát:
    # a/(x - c) + b = ... đơn giản: \dfrac{P(x)}{x-c} = 0 với P có nghiệm x1, x2; một nghiệm bị loại khi trùng c
    if r.dung():
        x2 = c
    P = DT.tu_nghiem([x1, x2])
    ng = [x for x in (x1, x2) if x != c]
    de = T(r"Tính tổng các nghiệm của phương trình $\dfrac{@p}{@m}=0$.", p=P.tex(), m=DT([-c, 1]).tex())
    lg = T(r"Điều kiện $x\ne @c$. Phương trình $\Leftrightarrow @p=0\Leftrightarrow x=@a$ hoặc $x=@b$. Đối chiếu điều kiện, nghiệm là $@d$. Tổng bằng $@k$.", c=c, p=P.tex(), a=x1, b=x2,
           d=";\\ ".join(map(str, ng)), k=sum(ng))
    return TLN(de, sum(ng), lg)


@dang("0D7-3-6", muc="V", loai="tln", ten="Bài toán hình học, thực tế quy về phương trình bậc hai")
def thuc_te_pt(r):
    kieu = r.dung()
    if kieu:
        a, b = r.chon([(3, 4), (5, 12), (6, 8), (8, 15), (9, 12), (7, 24), (12, 16), (20, 21)])
        c = math.isqrt(a * a + b * b)
        k = r.chon([1, 2, 3])
        a, b, c = a * k, b * k, c * k
        if r.dung():
            de = T(r"Một mảnh vườn hình chữ nhật có diện tích $@S$ m$^2$ và độ dài đường chéo $@c$ m. Tính chu vi mảnh vườn (đơn vị: m).", S=a * b, c=c)
            lg = T(r"Gọi hai cạnh là $x$, $y$: $xy=@S$, $x^2+y^2=@q$. Suy ra $(x+y)^2=@q+2\cdot @S=@t$, $x+y=@s$, chu vi $@P$ m.", S=a * b, q=c * c, t=(a + b) ** 2, s=a + b, P=2 * (a + b))
            return TLN(de, 2 * (a + b), lg)
        P = 2 * (a + b)
        de = T(r"Một mảnh vườn hình chữ nhật có chu vi $@P$ m và độ dài đường chéo $@c$ m. Tính diện tích mảnh vườn (đơn vị: m$^2$).", P=P, c=c)
        lg = T(r"Gọi hai cạnh là $x$, $y$: $x+y=@s$, $x^2+y^2=@q$. Suy ra $xy=\dfrac{@s^2-@q}{2}=@k$ (m$^2$).", s=a + b, q=c * c, k=a * b)
        return TLN(de, a * b, lg)
    # quãng đường AB, người đi ngược dòng... dùng bài toán vận tốc: hai xe khởi hành, chênh lệch thời gian
    v = r.so(6, 16) * 5
    d = r.chon([5, 10, 15, 20])
    if (v * (v + d)) % d:
        raise Lai()
    S = v * (v + d) // d
    if S > 9999:
        raise Lai()
    de = T(r"Hai ô tô cùng khởi hành từ $A$ đến $B$ cách nhau $@S$ km. Vận tốc xe thứ nhất lớn hơn xe thứ hai $@d$ km/h nên đến $B$ sớm hơn $1$ giờ. Tính vận tốc xe thứ hai (km/h).", S=S, d=d)
    lg = T(r"Gọi vận tốc xe thứ hai là $x>0$: $\dfrac{@S}{x}-\dfrac{@S}{x+@d}=1\Leftrightarrow x^2+@{d}x-@p=0\Leftrightarrow x=@v$ (nhận) hoặc $x=-@w$ (loại).", S=S, d=d, p=S * d, v=v, w=v + d)
    return TLN(de, v, lg)
