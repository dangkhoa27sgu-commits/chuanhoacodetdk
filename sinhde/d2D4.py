# -*- coding: utf-8 -*-
"""Chương 2D4 — Nguyên hàm, tích phân và ứng dụng."""
import math
from fractions import Fraction
from kmath_sinh import dang, ten_dang, TN, DS, TLN, Lai, L, T, F, tp, ng, to_hop, dap_so
from ham import DT, nguyen


# ================================================================ công cụ riêng
def bao(bt):
    """Bọc ngoặc khi biểu thức có nhiều hạng tử (dấu +/- ở mức ngoài cùng)."""
    sau = 0
    for i, c in enumerate(bt):
        if c in "{(":
            sau += 1
        elif c in "})":
            sau -= 1
        elif c in "+-" and sau == 0 and i > 0:
            return "\\left(" + bt + "\\right)"
    return bt


def chia_x(c, mu=1):
    """Hạng tử có dấu c/x^mu: +\\dfrac{4}{x}, -\\dfrac{1}{x^2}."""
    if c == 0:
        return ""
    return ("+" if c > 0 else "-") + "\\dfrac{%s}{%s}" % (L(abs(Fraction(c))), "x" if mu == 1 else "x^{%d}" % mu)


def ngx(bt, bien="x"):
    return "\\displaystyle\\int %s\\,\\mathrm{d}%s" % (bao(bt), bien)


def tpx(a, b, bt, bien="x"):
    return "\\displaystyle\\int\\limits_{%s}^{%s} %s\\,\\mathrm{d}%s" % (L(a), L(b), bao(bt), bien)


def pik(k):
    """k·π dạng LaTeX."""
    k = Fraction(k)
    if k == 0:
        return "0"
    dau = "-" if k < 0 else ""
    k = abs(k)
    if k.denominator == 1:
        return dau + ("" if k == 1 else str(k.numerator)) + "\\pi"
    return dau + "\\dfrac{%s\\pi}{%d}" % ("" if k.numerator == 1 else str(k.numerator), k.denominator)


def hx(c, bien, dau=True):
    return "" if c == 0 else to_hop([(c, bien)], dau_cong_dau=dau)


def hs(c):
    return "" if c == 0 else ("+" if c > 0 else "-") + L(abs(Fraction(c)))


def cong_C(s):
    return s + "+C"


def da_thuc(r, bac=2, lo=-5, hi=5):
    while True:
        p = DT([r.so(lo, hi) for _ in range(bac + 1)])
        if p.bac == bac:
            return p


def tron(x, n=2):
    """Đáp số làm tròn: số chữ số phù hợp (≤ 4 ký tự)."""
    for k in range(n, -1, -1):
        try:
            dap_so(x, k)
            return k
        except Lai:
            continue
    raise Lai()


# ================================================================ BÀI 1 — NGUYÊN HÀM
@dang("2D4-1-1", muc="N", loai="tn", ten="Tính chất nguyên hàm (lý thuyết)")
def ly_thuyet_ng(r):
    dung_ = [r"$\displaystyle\int kf(x)\,\mathrm{d}x=k\displaystyle\int f(x)\,\mathrm{d}x$ với $k\ne 0$",
             r"$\displaystyle\int\left[f(x)+g(x)\right]\mathrm{d}x=\displaystyle\int f(x)\,\mathrm{d}x+\displaystyle\int g(x)\,\mathrm{d}x$",
             r"$\displaystyle\int f'(x)\,\mathrm{d}x=f(x)+C$",
             r"$\left(\displaystyle\int f(x)\,\mathrm{d}x\right)'=f(x)$"]
    sai_ = [r"$\displaystyle\int f(x)g(x)\,\mathrm{d}x=\displaystyle\int f(x)\,\mathrm{d}x\cdot\displaystyle\int g(x)\,\mathrm{d}x$",
            r"$\displaystyle\int\dfrac{f(x)}{g(x)}\,\mathrm{d}x=\dfrac{\displaystyle\int f(x)\,\mathrm{d}x}{\displaystyle\int g(x)\,\mathrm{d}x}$",
            r"$\displaystyle\int x^{\alpha}\,\mathrm{d}x=\dfrac{x^{\alpha+1}}{\alpha+1}+C$ với mọi $\alpha\in\mathbb{R}$",
            r"$\displaystyle\int f(x)\,\mathrm{d}x=f'(x)+C$",
            r"$\displaystyle\int\cos x\,\mathrm{d}x=-\sin x+C$"]
    if r.dung():
        d = r.chon(dung_)
        de = "Cho $f(x)$, $g(x)$ là các hàm số liên tục trên $\\mathbb{R}$. Khẳng định nào sau đây đúng?"
        lg = "Theo tính chất của nguyên hàm, khẳng định đúng là " + d + ". Các khẳng định còn lại sai (nguyên hàm không có tính chất nhân, chia; công thức $x^\\alpha$ cần $\\alpha\\ne -1$)."
        return TN(de, d, r.chon_k(sai_, 3), lg, bao=False)
    s = r.chon(sai_)
    de = "Cho $f(x)$, $g(x)$ là các hàm số liên tục trên $\\mathbb{R}$. Khẳng định nào sau đây sai?"
    lg = "Khẳng định sai là " + s + ". Các khẳng định còn lại đúng theo định nghĩa và tính chất của nguyên hàm."
    return TN(de, s, r.chon_k(dung_, 3), lg, bao=False)


@dang("2D4-1-1", muc="N", loai="tn", ten="Nguyên hàm của hàm luỹ thừa")
def luy_thua(r):
    n = r.so(2, 9)
    a = r.chon([1, 1, 2, 3, 4, 5])
    if r.dung():
        bt = hx(a, "x^{%d}" % n, False)
        F = Fraction(a, n + 1)
        dung = cong_C(hx(F, "x^{%d}" % (n + 1), False))
        sai = [cong_C(hx(a * n, "x^{%d}" % (n - 1), False)), cong_C(hx(a, "x^{%d}" % (n + 1), False)), cong_C(hx(Fraction(a, n), "x^{%d}" % (n + 1), False)),
               cong_C(hx(Fraction(a, n + 1), "x^{%d}" % n, False))]
        lg = T(r"$@I=@a\dfrac{x^{@m}}{@m}+C=@d$.", I=ngx(bt), a="" if a == 1 else "%d\\cdot" % a, m=n + 1, d=dung)
    else:
        bt = "\\dfrac{%d}{x^{%d}}" % (a, n)
        F = Fraction(-a, n - 1)
        dung = cong_C(hx(F, "\\dfrac{1}{x^{%d}}" % (n - 1), False)) if n > 2 else cong_C(hx(F, "\\dfrac{1}{x}", False))
        dung = dung.replace("\\dfrac{1}{x^{1}}", "\\dfrac{1}{x}")
        sai = [cong_C(hx(-F, "\\dfrac{1}{x^{%d}}" % (n - 1), False)), cong_C(hx(Fraction(-a, n + 1), "\\dfrac{1}{x^{%d}}" % (n + 1), False)),
               cong_C(hx(a, "\\ln|x|", False)), cong_C(hx(-a * n, "\\dfrac{1}{x^{%d}}" % (n + 1), False))]
        sai = [s.replace("\\dfrac{1}{x^{1}}", "\\dfrac{1}{x}") for s in sai]
        lg = T(r"$@I=@a\displaystyle\int x^{-@n}\,\mathrm{d}x=@a\cdot\dfrac{x^{-@m}}{-@m}+C=@d$.", I=ngx(bt), a=a, n=n, m=n - 1, d=dung)
    de = T(r"Họ nguyên hàm của hàm số $f(x)=@f$ là", f=bt)
    return TN(de, dung, sai, lg)


@dang("2D4-1-2", muc="N", loai="tn", ten="Nguyên hàm của hàm đa thức")
def ng_da_thuc(r):
    f = da_thuc(r, r.chon([2, 3]))
    Fh = f.nh()
    dung = cong_C(Fh.tex())
    sai = [cong_C(f.dh().tex()), cong_C(DT([0] + f.hs).tex()), cong_C(DT([0] + [c / (i + 2) for i, c in enumerate(f.hs)]).tex()), f.dh().tex()]
    de = T(r"Họ tất cả các nguyên hàm của hàm số $f(x)=@f$ là", f=f.tex())
    lg = T(r"$@I=@d$.", I=ngx(f.tex()), d=dung)
    return TN(de, dung, sai, lg)


@dang("2D4-1-2", muc="H", loai="tn", ten="Nguyên hàm của hàm phân thức đơn giản")
def ng_phan_thuc(r):
    if r.dung():
        p, q = r.so(-5, 5, khac0=True), r.so(-6, 6, khac0=True)
        m = r.so(1, 4)
        u = DT([q, p]).tex()
        f = "\\dfrac{%d}{%s}" % (m, u)
        k = Fraction(m, p)
        dung = cong_C(hx(k, "\\ln\\left|%s\\right|" % u, False))
        sai = [cong_C(hx(m, "\\ln\\left|%s\\right|" % u, False)), cong_C(hx(m * p, "\\ln\\left|%s\\right|" % u, False)),
               cong_C(("-" if m * p > 0 else "") + "\\dfrac{%d}{\\left(%s\\right)^2}" % (abs(m * p), u)), cong_C(hx(-k, "\\ln\\left|%s\\right|" % u, False))]
        lg = T(r"Áp dụng $\displaystyle\int\dfrac{\mathrm{d}x}{ax+b}=\dfrac{1}{a}\ln\left|ax+b\right|+C$: $@I=@d$.", I=ngx(f), d=dung)
    else:
        a, b = r.so(1, 6), r.so(-5, 5, khac0=True)
        f = "%s%s" % (hx(a, "x", False), chia_x(b))
        dung = cong_C(hx(Fraction(a, 2), "x^2", False) + hx(b, "\\ln|x|"))
        sai = [cong_C(hx(Fraction(a, 2), "x^2", False) + chia_x(-b, 2)), cong_C(hx(a, "x^2", False) + hx(b, "\\ln|x|")),
               cong_C(hx(Fraction(a, 2), "x^2", False) + hx(b, "\\ln x")), cong_C(L(a) + chia_x(-b, 2))]
        lg = T(r"Trên mỗi khoảng $(-\infty;0)$, $(0;+\infty)$: $@I=@d$.", I=ngx(f), d=dung)
    de = T(r"Họ nguyên hàm của hàm số $f(x)=@f$ là", f=f)
    return TN(de, dung, sai, lg)


@dang("2D4-1-2", muc="H", loai="tln", ten="Nguyên hàm thoả điều kiện cho trước")
def ng_dieu_kien(r):
    Fh = DT([0] + [r.so(-4, 4) for _ in range(3)])
    if Fh.bac < 2:
        raise Lai()
    f = Fh.dh()
    x0, y0 = r.so(-2, 2), r.so(-9, 9)
    C = y0 - Fh(x0)
    x1 = r.so(-3, 3, tru=(x0,))
    kq = Fh(x1) + C
    de = T(r"Biết $F(x)$ là một nguyên hàm của hàm số $f(x)=@f$ và $F(@x)=@y$. Tính $F(@z)$.", f=f.tex(), x=x0, y=y0, z=x1)
    lg = T(r"$F(x)=@F+C$. Vì $F(@x)=@y$ nên $C=@C$. Vậy $F(@z)=@k$.", F=Fh.tex(), x=x0, y=y0, C=C, z=x1, k=kq)
    return TLN(de, kq, lg)


@dang("2D4-1-3", muc="N", loai="tn", ten="Nguyên hàm của hàm lượng giác cơ bản")
def ng_luong_giac(r):
    a, b = r.so(-5, 5, khac0=True), r.so(-5, 5, khac0=True)
    kieu = r.chon([0, 0, 1, 2])
    if kieu == 0:
        f = hx(a, "\\sin x", False) + hx(b, "\\cos x")
        dung = cong_C(hx(-a, "\\cos x", False) + hx(b, "\\sin x"))
        sai = [cong_C(hx(a, "\\cos x", False) + hx(b, "\\sin x")), cong_C(hx(a, "\\cos x", False) + hx(-b, "\\sin x")), cong_C(hx(-a, "\\cos x", False) + hx(-b, "\\sin x"))]
        lg = T(r"$@I=@d$ (vì $\displaystyle\int\sin x\,\mathrm{d}x=-\cos x+C$, $\displaystyle\int\cos x\,\mathrm{d}x=\sin x+C$).", I=ngx(f), d=dung)
    elif kieu == 1:
        k = r.so(2, 6)
        ham = r.chon(["\\sin", "\\cos"])
        f = "%s %dx" % (ham, k)
        if ham == "\\sin":
            dung = cong_C("-\\dfrac{1}{%d}\\cos %dx" % (k, k))
            sai = [cong_C("\\dfrac{1}{%d}\\cos %dx" % (k, k)), cong_C("-%d\\cos %dx" % (k, k)), cong_C("-\\cos %dx" % k)]
        else:
            dung = cong_C("\\dfrac{1}{%d}\\sin %dx" % (k, k))
            sai = [cong_C("-\\dfrac{1}{%d}\\sin %dx" % (k, k)), cong_C("%d\\sin %dx" % (k, k)), cong_C("\\sin %dx" % k)]
        lg = T(r"$@I=@d$.", I=ngx(f), d=dung)
    else:
        ham = r.chon(["\\dfrac{1}{\\cos^2x}", "\\dfrac{1}{\\sin^2x}"])
        if "cos" in ham:
            dung, sai = cong_C("\\tan x"), [cong_C("-\\tan x"), cong_C("\\cot x"), cong_C("-\\cot x")]
        else:
            dung, sai = cong_C("-\\cot x"), [cong_C("\\cot x"), cong_C("\\tan x"), cong_C("-\\tan x")]
        f = ham
        lg = T(r"Theo bảng nguyên hàm: $@I=@d$.", I=ngx(f), d=dung)
    de = T(r"Họ nguyên hàm của hàm số $f(x)=@f$ là", f=f)
    return TN(de, dung, sai, lg)


@dang("2D4-1-3", muc="H", loai="tln", ten="Nguyên hàm lượng giác thoả điều kiện")
def ng_luong_giac_dk(r):
    a, b, c0 = r.so(-5, 5, khac0=True), r.so(-5, 5, khac0=True), r.so(-6, 6)
    C = c0 + a
    kq = b + C
    f = hx(a, "\\sin x", False) + hx(b, "\\cos x")
    de = T(r"Biết $F(x)$ là một nguyên hàm của hàm số $f(x)=@f$ và $F(0)=@c$. Tính $F\left(\dfrac{\pi}{2}\right)$.", f=f, c=c0)
    lg = T(r"$F(x)=@F+C$. $F(0)=@m+C=@c\Rightarrow C=@C$.\\ $F\left(\dfrac{\pi}{2}\right)=@b+@n=@k$.",
           F=hx(-a, "\\cos x", False) + hx(b, "\\sin x"), m=-a, c=c0, C=C, b=b, n=ng(C), k=kq)
    return TLN(de, kq, lg)


@dang("2D4-1-4", muc="N", loai="tn", ten="Nguyên hàm của hàm mũ")
def ng_mu(r):
    if r.dung():
        k, m = r.so(-4, 4, khac0=True), r.so(-3, 3)
        if k == 1:
            raise Lai()
        u = DT([m, k]).tex()
        f = "e^{%s}" % u
        dung = cong_C(hx(Fraction(1, k), f, False))
        sai = [cong_C(hx(k, f, False)), cong_C(f), cong_C(hx(Fraction(1, k + 1), "e^{%s}" % DT([m, k]).tex(), False) if k != -1 else "-e^{%s}" % u)]
        sai.append(cong_C(hx(Fraction(-1, k), f, False)))
        lg = T(r"$\displaystyle\int e^{ax+b}\,\mathrm{d}x=\dfrac{1}{a}e^{ax+b}+C$ nên $@I=@d$.", I=ngx(f), d=dung)
    else:
        a = r.chon([2, 3, 5, 7, 10])
        f = "%d^x" % a
        dung = cong_C("\\dfrac{%d^x}{\\ln %d}" % (a, a))
        sai = [cong_C("%d^x\\ln %d" % (a, a)), cong_C("\\dfrac{%d^{x+1}}{x+1}" % a), cong_C("x\\cdot %d^{x-1}" % a)]
        lg = T(r"$\displaystyle\int a^x\,\mathrm{d}x=\dfrac{a^x}{\ln a}+C$ nên $@I=@d$.", I=ngx(f), d=dung)
    de = T(r"Họ nguyên hàm của hàm số $f(x)=@f$ là", f=f)
    return TN(de, dung, sai, lg)


@dang("2D4-1-4", muc="H", loai="tln", ten="Tìm hệ số của nguyên hàm dạng (ax+b)e^x")
def ng_mu_he_so(r):
    p, q = r.so(-5, 5, khac0=True), r.so(-6, 6)
    a, b = p, q - p
    hoi, kq = r.chon([("a+b", a + b), ("a-b", a - b), ("2a+b", 2 * a + b), ("ab", a * b)])
    de = T(r"Biết $F(x)=(ax+b)e^x$ là một nguyên hàm của hàm số $f(x)=\left(@f\right)e^x$. Tính $@h$.", f=DT([q, p]).tex(), h=hoi)
    lg = T(r"$F'(x)=ae^x+(ax+b)e^x=(ax+a+b)e^x$. Đồng nhất với $f(x)$: $a=@p$, $a+b=@q$ nên $b=@b$. Vậy $@h=@k$.", p=p, q=q, b=b, h=hoi, k=kq)
    return TLN(de, kq, lg)


@dang("2D4-1-5", muc="H", loai="tn", ten="Nguyên hàm bằng phương pháp đổi biến")
def ng_doi_bien(r):
    kieu = r.chon([0, 1, 2])
    if kieu == 0:
        k, n = r.so(1, 5), r.so(2, 5)
        f = "x\\left(x^2+%d\\right)^{%d}" % (k, n)
        u = "\\left(x^2+%d\\right)^{%d}" % (k, n + 1)
        dung = cong_C("\\dfrac{%s}{%d}" % (u, 2 * (n + 1)))
        sai = [cong_C("\\dfrac{%s}{%d}" % (u, n + 1)), cong_C("\\dfrac{%s}{%d}" % (u, 2 * n)), cong_C("\\dfrac{x^2%s}{%d}" % (u, 2 * (n + 1)))]
        lg = T(r"Đặt $t=x^2+@k\Rightarrow \mathrm{d}t=2x\,\mathrm{d}x$. Khi đó $@I=\dfrac{1}{2}\displaystyle\int t^{@n}\,\mathrm{d}t=\dfrac{t^{@m}}{@h}+C=@d$.",
               k=k, I=ngx(f), n=n, m=n + 1, h=2 * (n + 1), d=dung)
    elif kieu == 1:
        n = r.so(2, 6)
        f = "\\sin^{%d}x\\cos x" % n
        dung = cong_C("\\dfrac{\\sin^{%d}x}{%d}" % (n + 1, n + 1))
        sai = [cong_C("-\\dfrac{\\sin^{%d}x}{%d}" % (n + 1, n + 1)), cong_C("\\dfrac{\\cos^{%d}x}{%d}" % (n + 1, n + 1)), cong_C("\\dfrac{\\sin^{%d}x}{%d}" % (n + 1, n))]
        lg = T(r"Đặt $t=\sin x\Rightarrow \mathrm{d}t=\cos x\,\mathrm{d}x$. $@I=\displaystyle\int t^{@n}\,\mathrm{d}t=\dfrac{t^{@m}}{@m}+C=@d$.", I=ngx(f), n=n, m=n + 1, d=dung)
    else:
        a, b = r.so(1, 4), r.so(1, 9)
        u = DT([b, 0, a]).tex()
        f = "\\dfrac{%s}{%s}" % (hx(2 * a, "x", False), u)
        dung = cong_C("\\ln\\left(%s\\right)" % u)
        sai = [cong_C("\\dfrac{1}{%s}" % u), cong_C("-\\ln\\left(%s\\right)" % u), cong_C("%s\\ln\\left(%s\\right)" % (hx(2 * a, "x", False), u))]
        lg = T(r"Đặt $t=@u\Rightarrow \mathrm{d}t=@a\,\mathrm{d}x$. $@I=\displaystyle\int\dfrac{\mathrm{d}t}{t}=\ln|t|+C=@d$ (vì $@u>0$).", u=u, a=hx(2 * a, "x", False), I=ngx(f), d=dung)
    de = T(r"Họ nguyên hàm của hàm số $f(x)=@f$ là", f=f)
    return TN(de, dung, sai, lg)


@dang("2D4-1-6", muc="V", loai="tln", ten="Thực tế: tìm đại lượng từ tốc độ thay đổi")
def ng_thuc_te(r):
    if r.dung():
        p, q, v0 = r.so(1, 3), r.so(0, 6), r.so(0, 20)
        Tt = r.so(2, 10)
        kq = p * Tt * Tt + q * Tt + v0
        de = T(r"Một vật chuyển động có gia tốc $a(t)=@a$ (m/s$^2$), với $t$ (giây) là thời gian tính từ lúc bắt đầu tăng tốc. Biết vận tốc ban đầu của vật là $@v$ m/s. Tính vận tốc của vật tại thời điểm $t=@T$ giây (đơn vị: m/s).",
               a=DT([q, 2 * p]).tex("t"), v=v0, T=Tt)
        lg = T(r"$v(t)=\displaystyle\int a(t)\,\mathrm{d}t=@F+C$; $v(0)=@v\Rightarrow C=@v$.\\ $v(@T)=@k$ (m/s).", F=DT([0, q, p]).tex("t"), v=v0, T=Tt, k=kq)
        return TLN(de, kq, lg)
    a, b, c, V0 = r.so(0, 1), r.so(1, 5), r.so(1, 20), r.chon([0, 50, 100, 200])
    Tt = r.so(3, 10)
    R = DT([c, 2 * b, 3 * a])
    V = DT([V0, c, b, a])
    kq = V(Tt)
    try:
        dap_so(kq)
    except Lai:
        raise
    de = T(r"Nước được bơm vào một bể với tốc độ $r(t)=@R$ (lít/phút), $t$ tính bằng phút. Ban đầu bể chứa $@V$ lít nước. Hỏi sau $@T$ phút bể chứa bao nhiêu lít nước?", R=R.tex("t"), V=V0, T=Tt)
    lg = T(r"Lượng nước $V(t)=\displaystyle\int r(t)\,\mathrm{d}t=@F+C$, $V(0)=@V\Rightarrow C=@V$.\\ $V(@T)=@k$ (lít).", F=DT([0, c, b, a]).tex("t"), V=V0, T=Tt, k=kq)
    return TLN(de, kq, lg)


# ================================================================ BÀI 2 — TÍCH PHÂN
@dang("2D4-2-1", muc="N", loai="tn", ten="Tính chất tích phân")
def tinh_chat_tp(r):
    a, b, c = sorted(r.chon_k(range(-3, 8), 3))
    m, n = r.so(-9, 9, khac0=True), r.so(-9, 9, khac0=True)
    kieu = r.chon([0, 1, 2])
    if kieu == 0:
        de = T(r"Biết $\displaystyle\int\limits_{@a}^{@b} f(x)\,\mathrm{d}x=@m$ và $\displaystyle\int\limits_{@b}^{@c} f(x)\,\mathrm{d}x=@n$. Tính $\displaystyle\int\limits_{@a}^{@c} f(x)\,\mathrm{d}x$.", a=a, b=b, c=c, m=m, n=n)
        kq, sai = m + n, [m - n, n - m, m * n, -m - n]
        lg = T(r"$\displaystyle\int\limits_{@a}^{@c} f(x)\,\mathrm{d}x=\displaystyle\int\limits_{@a}^{@b} f(x)\,\mathrm{d}x+\displaystyle\int\limits_{@b}^{@c} f(x)\,\mathrm{d}x=@m+@nn=@k$.", a=a, b=b, c=c, m=m, nn=ng(n), k=m + n)
    elif kieu == 1:
        de = T(r"Biết $\displaystyle\int\limits_{@a}^{@b} f(x)\,\mathrm{d}x=@m$. Tính $\displaystyle\int\limits_{@b}^{@a} f(x)\,\mathrm{d}x$.", a=a, b=b, m=m)
        kq, sai = -m, [m, 0, 2 * m, Fraction(1, m)]
        lg = T(r"$\displaystyle\int\limits_{@b}^{@a} f(x)\,\mathrm{d}x=-\displaystyle\int\limits_{@a}^{@b} f(x)\,\mathrm{d}x=@k$.", a=a, b=b, k=-m)
    else:
        k = r.so(2, 5)
        de = T(r"Biết $\displaystyle\int\limits_{@a}^{@b} f(x)\,\mathrm{d}x=@m$. Tính $\displaystyle\int\limits_{@a}^{@b} @k f(x)\,\mathrm{d}x$.", a=a, b=b, m=m, k=k)
        kq, sai = k * m, [m, m + k, Fraction(m, k), k * m + (b - a)]
        lg = T(r"$\displaystyle\int\limits_{@a}^{@b} @k f(x)\,\mathrm{d}x=@k\displaystyle\int\limits_{@a}^{@b} f(x)\,\mathrm{d}x=@k\cdot @mm=@q$.", a=a, b=b, k=k, mm=ng(m), q=k * m)
    return TN(de, kq, sai, lg)


@dang("2D4-2-1", muc="H", loai="tln", ten="Tích phân của tổ hợp tuyến tính")
def to_hop_tp(r):
    a = r.so(-2, 2)
    b = a + r.so(1, 4)
    m, n = r.so(-6, 6, khac0=True), r.so(-6, 6, khac0=True)
    p, q, c = r.so(-4, 4, khac0=True), r.so(-4, 4, khac0=True), r.so(-5, 5)
    kq = p * m + q * n + c * (b - a)
    bt = hx(p, "f(x)", False) + hx(q, "g(x)") + hs(c)
    de = T(r"Biết $\displaystyle\int\limits_{@a}^{@b} f(x)\,\mathrm{d}x=@m$ và $\displaystyle\int\limits_{@a}^{@b} g(x)\,\mathrm{d}x=@n$. Tính $@I$.", a=a, b=b, m=m, n=n, I=tpx(a, b, bt))
    lg = T(r"$@I=@p\cdot @mm@q\cdot @nn@c=@k$.", I=tpx(a, b, bt), p=p, mm=ng(m), q=hs(q) if abs(q) != 1 else ("+" if q > 0 else "-") + "1", nn=ng(n),
           c=("+" if c >= 0 else "-") + L(abs(c)) + "\\cdot" + ng(b - a) if c else "", k=kq)
    return TLN(de, kq, lg)


@dang("2D4-2-2", muc="N", loai="tn", ten="Tích phân hàm đa thức")
def tp_da_thuc(r):
    f = da_thuc(r, r.chon([1, 2, 3]), -4, 4)
    a = r.so(-2, 1)
    b = a + r.so(1, 3)
    Fh = f.nh()
    kq = Fh(b) - Fh(a)
    sai = [Fh(a) - Fh(b), Fh(b) + Fh(a), f(b) - f(a), Fh(b)]
    de = T(r"Tích phân $@I$ bằng", I=tpx(a, b, f.tex()))
    lg = T(r"$@I=\left.\left(@F\right)\right|_{@a}^{@b}=@u-@v=@k$.", I=tpx(a, b, f.tex()), F=Fh.tex(), a=a, b=b, u=Fh(b), v=ng(Fh(a)), k=kq)
    return TN(de, kq, sai, lg)


@dang("2D4-2-2", muc="H", loai="tln", ten="Tích phân hàm phân thức dạng a + b ln c")
def tp_phan_thuc(r):
    c, d = 2 * r.so(-3, 3, khac0=True), r.so(-5, 5, khac0=True)
    k = r.chon([2, 3])
    pa = Fraction(c, 2) * (k * k - 1)
    bt = hx(c, "x", False) + chia_x(d)
    hoi, kq = r.chon([("a+b", pa + d), ("a-b", pa - d), ("a+2b", pa + 2 * d)])
    de = T(r"Biết $@I=a+b\ln @k$ với $a$, $b$ là các số nguyên. Tính $@h$.", I=tpx(1, k, bt), k=k, h=hoi)
    lg = T(r"$@I=\left.\left(@F\right)\right|_{1}^{@k}=@p@q\ln @k$. Suy ra $a=@p$, $b=@d$ và $@h=@kq$.",
           I=tpx(1, k, bt), F=hx(Fraction(c, 2), "x^2", False) + hx(d, "\\ln|x|"), k=k, p=pa, q=hs(d) if abs(d) != 1 else ("+" if d > 0 else "-"), d=d, h=hoi, kq=kq)
    return TLN(de, kq, lg)


@dang("2D4-2-3", muc="N", loai="tn", ten="Tích phân hàm lượng giác")
def tp_luong_giac(r):
    a, b = r.so(-5, 5, khac0=True), r.so(-5, 5, khac0=True)
    bt = hx(a, "\\sin x", False) + hx(b, "\\cos x")
    kq = a + b
    de = T(r"Tích phân $@I$ bằng", I=tpx(0, "\\frac{\\pi}{2}", bt))
    lg = T(r"$@I=\left.\left(@F\right)\right|_{0}^{\frac{\pi}{2}}=@b-(@m)=@k$.", I=tpx(0, "\\frac{\\pi}{2}", bt), F=hx(-a, "\\cos x", False) + hx(b, "\\sin x"), b=b, m=-a, k=kq)
    return TN(de, kq, [a - b, b - a, -a - b, a, b], lg)


@dang("2D4-2-3", muc="H", loai="tln", ten="Tích phân lượng giác dạng mπ + n")
def tp_luong_giac_pi(r):
    a, b = 2 * r.so(1, 5) * r.chon([1, -1]), r.so(-6, 6, khac0=True)
    ham = r.chon(["\\cos x", "\\sin x"])
    bt = L(a) + hx(b, ham)
    n_ = b
    m_ = Fraction(a, 2)
    hoi, kq = r.chon([("m+n", m_ + n_), ("m-n", m_ - n_), ("2m+n", 2 * m_ + n_)])
    de = T(r"Biết $@I=m\pi+n$ với $m$, $n$ là các số nguyên. Tính $@h$.", I=tpx(0, "\\frac{\\pi}{2}", bt), h=hoi)
    F = hx(a, "x", False) + (hx(b, "\\sin x") if ham == "\\cos x" else hx(-b, "\\cos x"))
    lg = T(r"$@I=\left.\left(@F\right)\right|_{0}^{\frac{\pi}{2}}=@p+@n$. Suy ra $m=@m$, $n=@nn$ và $@h=@k$.",
           I=tpx(0, "\\frac{\\pi}{2}", bt), F=F, p=pik(m_), n=ng(n_), m=m_, nn=n_, h=hoi, k=kq)
    return TLN(de, kq, lg)


@dang("2D4-2-4", muc="N", loai="tn", ten="Tích phân hàm mũ")
def tp_mu(r):
    kieu = r.chon([0, 0, 1, 2])
    if kieu == 2:
        a = r.so(2, 9)
        c = r.chon([1, 2, 3])
        I = tpx(0, "\\ln %d" % a, "e^{x}" if c == 1 else "%de^{x}" % c)
        kq = c * (a - 1)
        de = T(r"Tích phân $@I$ bằng", I=I)
        lg = T(r"$@I=\left.@{c}e^x\right|_{0}^{\ln @a}=@c\left(@a-1\right)=@k$.", I=I, c="" if c == 1 else c, a=a, k=kq)
        return TN(de, kq, r.tron([c * a, c * (a + 1), a - 1 + c, c * (a - 2), kq + 1, a]), lg)
    k = r.so(1, 5)
    m = r.chon([1, 1, 2])
    km = k * m
    am = kieu == 1
    mu = ("-" if am else "") + ("x" if k == 1 else "%dx" % k)
    ek = "e" if km == 1 else "e^{%d}" % km
    if am:
        ek = "e^{-1}" if km == 1 else "e^{-%d}" % km
        dung = "1-%s" % ek if k == 1 else "\\dfrac{1-%s}{%d}" % (ek, k)
        sai = ["%s-1" % ek, "1-%s" % ek if k > 1 else "e-1", "\\dfrac{%s-1}{%d}" % (ek, k + 1), "%d\\left(1-%s\\right)" % (k + 1, ek), "1+%s" % ek, "\\dfrac{1+%s}{%d}" % (ek, k + 1)]
    else:
        dung = "%s-1" % ek if k == 1 else "\\dfrac{%s-1}{%d}" % (ek, k)
        sai = [ek + "-1" if k > 1 else "e^{%d}-1" % (km + 1), "%d\\left(%s-1\\right)" % (k + 1, ek), "\\dfrac{%s}{%d}" % (ek, k), "\\dfrac{%s+1}{%d}" % (ek, k),
               "%s+1" % ek, "\\dfrac{%s-1}{%d}" % (ek, k + 1)]
    I = tpx(0, m, "e^{%s}" % mu)
    de = T(r"Tích phân $@I$ bằng", I=I)
    ng_ = "-%d" % k if am else str(k)
    lg = T(r"$@I=\left.\dfrac{e^{@u}}{@n}\right|_{0}^{@m}=@d$.", I=I, u=mu, n=ng_, m=m, d=dung)
    return TN(de, dung, r.tron(sai), lg)


@dang("2D4-2-4", muc="H", loai="tln", ten="Tích phân hàm mũ dạng p + q ln a")
def tp_mu_ln(r):
    a, b = r.so(2, 9), r.so(-6, 6, khac0=True)
    pa, qb = a - 1, b
    hoi, kq = r.chon([("p+q", pa + qb), ("p-q", pa - qb), ("pq", pa * qb)])
    bt = "e^x" + hs(b)
    de = T(r"Biết $@I=p+q\ln @a$ với $p$, $q$ là các số nguyên. Tính $@h$.", I=tpx(0, "\\ln %d" % a, bt), a=a, h=hoi)
    lg = T(r"$@I=\left.\left(e^x@bx\right)\right|_{0}^{\ln @a}=@a@bl-1=@p@q\ln @a$. Suy ra $p=@p$, $q=@qq$ và $@h=@k$.",
           I=tpx(0, "\\ln %d" % a, bt), bx=hx(b, "x"), a=a, bl=hx(b, "\\ln %d" % a), p=pa, q=hs(qb) if abs(qb) != 1 else ("+" if qb > 0 else "-"), qq=qb, h=hoi, k=kq)
    return TLN(de, kq, lg)


@dang("2D4-2-5", muc="H", loai="tln", ten="Đổi biến: tích phân của f(kx)")
def tp_f_kx(r):
    k, c = r.so(2, 4), r.so(1, 3)
    m = k * r.so(-8, 8, khac0=True)
    de = T(r"Cho $\displaystyle\int\limits_{0}^{@b} f(x)\,\mathrm{d}x=@m$. Tính $\displaystyle\int\limits_{0}^{@c} f(@k x)\,\mathrm{d}x$.", b=k * c, m=m, c=c, k=k)
    lg = T(r"Đặt $t=@k x\Rightarrow \mathrm{d}t=@k\,\mathrm{d}x$; $x=0\Rightarrow t=0$, $x=@c\Rightarrow t=@b$.\\ $\displaystyle\int\limits_{0}^{@c} f(@k x)\,\mathrm{d}x=\dfrac{1}{@k}\displaystyle\int\limits_{0}^{@b} f(t)\,\mathrm{d}t=\dfrac{@m}{@k}=@q$.",
           k=k, c=c, b=k * c, m=m, q=Fraction(m, k))
    return TLN(de, Fraction(m, k), lg)


@dang("2D4-2-5", muc="V", loai="tln", ten="Tích phân đổi biến (ln, luỹ thừa)")
def tp_doi_bien(r):
    kieu = r.chon([0, 1, 2])
    if kieu == 0:
        c = r.chon([1, 1, 2, 3, 4, 5])
        a = r.so(1, 12)
        if (a * a) % c:
            raise Lai()
        kq = (a * a + c) // c
        f = "\\dfrac{2x}{x^2+%d}" % c
        de = T(r"Biết $@I=\ln b$. Tìm $b$.", I=tpx(0, a, f))
        lg = T(r"Đặt $t=x^2+@c\Rightarrow \mathrm{d}t=2x\,\mathrm{d}x$; $x=0\Rightarrow t=@c$, $x=@a\Rightarrow t=@s$.\\ $@I=\displaystyle\int\limits_{@c}^{@s}\dfrac{\mathrm{d}t}{t}=\ln\dfrac{@s}{@c}=\ln @k$. Vậy $b=@k$.",
               a=a, c=c, s=a * a + c, k=kq, I=tpx(0, a, f))
        return TLN(de, kq, lg)
    if kieu == 1:
        n = r.so(1, 4)
        u = r.chon([1, 1, 2, 3])
        t1 = u * u + 1
        v = Fraction(t1 ** (n + 1) - 1, 2 * (n + 1))
        f = "x\\left(x^2+1\\right)^{%d}" % n if n > 1 else "x\\left(x^2+1\\right)"
        lam = not nguyen(v * 100)
        de = T(r"Tính tích phân $@I$@lt.", I=tpx(0, u, f), lt=" (\\textit{làm tròn kết quả đến hàng phần trăm})" if lam else "")
        lg = T(r"Đặt $t=x^2+1\Rightarrow \mathrm{d}t=2x\,\mathrm{d}x$; $x=0\Rightarrow t=1$, $x=@u\Rightarrow t=@s$.\\ $@I=\dfrac{1}{2}\displaystyle\int\limits_{1}^{@s} t^{@n}\,\mathrm{d}t=\left.\dfrac{t^{@m}}{@h}\right|_{1}^{@s}=@v@g$.",
               I=tpx(0, u, f), u=u, s=t1, n=n, m=n + 1, h=2 * (n + 1), v=v, g=("\\approx " + tp(v, 2)) if lam else "")
        return TLN(de, v, lg, n=2 if lam else None)
    m = r.so(1, 3)
    n = r.so(1, 3)
    v = Fraction(m ** (n + 1), n + 1)
    f = "\\dfrac{\\ln x}{x}" if n == 1 else "\\dfrac{\\ln^{%d}x}{x}" % n
    lam = not nguyen(v * 100)
    up = "e" if m == 1 else "e^{%d}" % m
    de = T(r"Tính tích phân $@I$@lt.", I=tpx(1, up, f), lt=" (\\textit{làm tròn kết quả đến hàng phần trăm})" if lam else "")
    lg = T(r"Đặt $t=\ln x\Rightarrow \mathrm{d}t=\dfrac{\mathrm{d}x}{x}$; $x=1\Rightarrow t=0$, $x=@e\Rightarrow t=@m$.\\ $@I=\displaystyle\int\limits_{0}^{@m} t^{@n}\,\mathrm{d}t=\left.\dfrac{t^{@p}}{@p}\right|_{0}^{@m}=@v@g$.",
           I=tpx(1, up, f), e=up, m=m, n=n, p=n + 1, v=v, g=("\\approx " + tp(v, 2)) if lam else "")
    return TLN(de, v, lg, n=2 if lam else None)


@dang("2D4-2-6", muc="V", loai="tln", ten="Thực tế: quãng đường từ vận tốc")
def tp_thuc_te(r):
    if r.dung():
        k = r.chon([2, 4, 5, 6, 8, 10, 12])
        Tt = r.so(2, 6)
        v0 = k * Tt
        s = Fraction(k * Tt * Tt, 2)
        de = T(r"Một ô tô đang chạy với vận tốc $@v$ m/s thì người lái đạp phanh; từ thời điểm đó, ô tô chuyển động chậm dần đều với vận tốc $v(t)=-@k t+@v$ (m/s), trong đó $t$ là thời gian (giây) tính từ lúc đạp phanh. Hỏi từ lúc đạp phanh đến khi dừng hẳn, ô tô còn di chuyển bao nhiêu mét?",
               v=v0, k=k)
        lg = T(r"Ô tô dừng khi $v(t)=0\Leftrightarrow t=@T$.\\ Quãng đường $s=\displaystyle\int\limits_{0}^{@T}\left(-@k t+@v\right)\mathrm{d}t=\left.\left(-\dfrac{@k}{2}t^2+@v t\right)\right|_{0}^{@T}=@s$ (m).", T=Tt, k=k, v=v0, s=s)
        return TLN(de, s, lg)
    a, b = r.so(1, 3), r.so(0, 8)
    t1 = r.so(0, 3)
    t2 = t1 + r.so(2, 5)
    v = DT([b, 0, 3 * a])
    s = v.tp(t1, t2)
    de = T(r"Một vật chuyển động với vận tốc $v(t)=@v$ (m/s), $t$ tính bằng giây. Tính quãng đường vật đi được từ thời điểm $t=@a$ s đến thời điểm $t=@b$ s (đơn vị: mét).", v=v.tex("t"), a=t1, b=t2)
    lg = T(r"$s=\displaystyle\int\limits_{@a}^{@b}\left(@v\right)\mathrm{d}t=\left.\left(@F\right)\right|_{@a}^{@b}=@s$ (m).", a=t1, b=t2, v=v.tex("t"), F=v.nh().tex("t"), s=s)
    return TLN(de, s, lg)


# ================================================================ BÀI 3 — ỨNG DỤNG
@dang("2D4-3-1", muc="N", loai="tn", ten="Công thức diện tích hình phẳng")
def ct_dien_tich(r):
    I = lambda bt, a="a", b="b", bien="x": "\\displaystyle\\int\\limits_{%s}^{%s}%s\\,\\mathrm{d}%s" % (a, b, bt, bien)
    bo = [
        ("Cho hai hàm số $y=f(x)$, $y=g(x)$ liên tục trên đoạn $[a;b]$. Diện tích $S$ của hình phẳng giới hạn bởi đồ thị hai hàm số đó và hai đường thẳng $x=a$, $x=b$ được tính theo công thức",
         "S=" + I("\\left|f(x)-g(x)\\right|"),
         ["S=" + I("\\left[f(x)-g(x)\\right]"), "S=\\pi" + I("\\left[f(x)-g(x)\\right]^2"), "S=" + I("\\left|f(x)+g(x)\\right|"), "S=\\left|" + I("f(x)") + "\\right|-\\left|" + I("g(x)") + "\\right|",
          "S=\\pi" + I("\\left|f(x)-g(x)\\right|")]),
        ("Cho hàm số $y=f(x)$ liên tục trên đoạn $[a;b]$. Diện tích $S$ của hình phẳng giới hạn bởi đồ thị hàm số $y=f(x)$, trục hoành và hai đường thẳng $x=a$, $x=b$ ($a<b$) được tính theo công thức",
         "S=" + I("\\left|f(x)\\right|"),
         ["S=" + I("f(x)"), "S=\\pi" + I("f^2(x)"), "S=" + I("\\left|f(x)\\right|", "b", "a"), "S=\\pi" + I("\\left|f(x)\\right|"), "S=" + I("f^2(x)")]),
        ("Cho hàm số $y=f(x)$ liên tục và nhận giá trị âm trên đoạn $[a;b]$. Diện tích $S$ của hình phẳng giới hạn bởi đồ thị hàm số $y=f(x)$, trục hoành và hai đường thẳng $x=a$, $x=b$ là",
         "S=-" + I("f(x)"), ["S=" + I("f(x)"), "S=\\pi" + I("f^2(x)"), "S=-\\pi" + I("f(x)"), "S=" + I("f^2(x)"), "S=-" + I("f(x)", "b", "a")]),
        ("Cho hàm số $x=g(y)$ liên tục trên đoạn $[c;d]$. Diện tích $S$ của hình phẳng giới hạn bởi đồ thị $x=g(y)$, trục tung và hai đường thẳng $y=c$, $y=d$ ($c<d$) được tính theo công thức",
         "S=" + I("\\left|g(y)\\right|", "c", "d", "y"),
         ["S=" + I("g(y)", "c", "d", "y"), "S=\\pi" + I("g^2(y)", "c", "d", "y"), "S=" + I("\\left|g(y)\\right|", "c", "d", "x"), "S=" + I("\\left|g(x)\\right|", "c", "d"),
          "S=\\pi" + I("\\left|g(y)\\right|", "c", "d", "y")]),
        ("Cho hàm số $y=f(x)$ liên tục trên $[a;b]$, $f(x)\\ge 0$ trên $[a;c]$ và $f(x)\\le 0$ trên $[c;b]$ ($a<c<b$). Diện tích hình phẳng giới hạn bởi đồ thị $y=f(x)$, trục hoành, $x=a$, $x=b$ là",
         "S=" + I("f(x)", "a", "c") + "-" + I("f(x)", "c", "b"),
         ["S=" + I("f(x)", "a", "c") + "+" + I("f(x)", "c", "b"), "S=" + I("f(x)", "a", "b"), "S=-" + I("f(x)", "a", "c") + "+" + I("f(x)", "c", "b"),
          "S=" + I("f(x)", "c", "a") + "-" + I("f(x)", "c", "b"), "S=\\pi" + I("f^2(x)", "a", "b")]),
    ]
    de, dung, sai = r.chon(bo)
    lg = T(r"Theo công thức tính diện tích hình phẳng: $@d$.", d=dung)
    return TN(de, dung, r.tron(sai), lg)


def _parabol_cat(r):
    """f - g = ±(x-p)(x-q): trả (f, g, p, q)."""
    p = r.so(-3, 2)
    q = p + r.chon([1, 2, 3, 3, 4])
    s = r.chon([1, -1])
    h = DT.tu_nghiem([p, q], -s)     # f - g, dương trên (p;q) khi s=1
    g = DT([r.so(-4, 4), r.so(-3, 3)]) if r.dung(0.7) else DT([0])
    return h + g, g, p, q


@dang("2D4-3-1", muc="H", loai="tn", ten="Diện tích hình phẳng giới hạn bởi parabol và đường thẳng")
def dien_tich(r):
    f, g, p, q = _parabol_cat(r)
    d = q - p
    S = Fraction(d ** 3, 6)
    if g.hs == [0]:
        de = T(r"Diện tích hình phẳng giới hạn bởi đồ thị hàm số $y=@f$ và trục hoành bằng", f=f.tex())
    else:
        de = T(r"Diện tích hình phẳng giới hạn bởi đồ thị hàm số $y=@f$ và đường thẳng $y=@g$ bằng", f=f.tex(), g=g.tex())
    h = f - g
    lg = T(r"Phương trình hoành độ giao điểm: $@h=0\Leftrightarrow x=@p\vee x=@q$.\\ $S=\displaystyle\int\limits_{@p}^{@q}\left|@h\right|\mathrm{d}x=\left|\left.\left(@H\right)\right|_{@p}^{@q}\right|=@S$.",
           h=h.tex(), p=p, q=q, H=h.nh().tex(), S=S)
    tich = (h * h).tp(p, q)
    return TN(de, S, [-S, 2 * S, S * 3 / 2 if S * 3 / 2 != S else S + 1, pik(tich)], lg)


@dang("2D4-3-1", muc="H", loai="tln", ten="Diện tích hình phẳng (đường cong bậc ba, trả lời ngắn)")
def dien_tich_bac3(r):
    goc = sorted(r.chon_k(range(-2, 3), 3))
    s = r.chon([1, -1])
    h = DT.tu_nghiem(goc, s)
    g = DT([r.so(-3, 3), r.so(-3, 3)])
    f = h + g
    H = h.nh()
    S = abs(H(goc[1]) - H(goc[0])) + abs(H(goc[2]) - H(goc[1]))
    try:
        dap_so(S)
        n = None
    except Lai:
        n = tron(S, 2)
    de = T(r"Tính diện tích hình phẳng giới hạn bởi đồ thị hàm số $y=@f$ và đường thẳng $y=@g$@lt.", f=f.tex(), g=g.tex(),
           lt="" if n is None else r" (\textit{làm tròn kết quả đến hàng phần trăm})")
    lg = T(r"Phương trình hoành độ giao điểm: $@h=0\Leftrightarrow x=@a\vee x=@b\vee x=@c$.\\ $S=\left|\displaystyle\int\limits_{@a}^{@b}\left(@h\right)\mathrm{d}x\right|+\left|\displaystyle\int\limits_{@b}^{@c}\left(@h\right)\mathrm{d}x\right|=@u+@v=@S@g$.",
           h=h.tex(), a=goc[0], b=goc[1], c=goc[2], u=abs(H(goc[1]) - H(goc[0])), v=abs(H(goc[2]) - H(goc[1])), S=S, g="" if n is None else "\\approx " + tp(S, n))
    return TLN(de, S, lg, n=n)


@dang("2D4-3-2", muc="V", loai="tln", ten="Thực tế: cổng parabol, chi phí theo diện tích")
def cong_parabol(r):
    w, h = r.chon([4, 6, 8, 10, 12]), r.chon([3, 4, 5, 6, 9])
    S = Fraction(2 * w * h, 3)
    gia = r.chon([0, 0, 1, 2, 3])
    if gia:
        don = r.chon([120, 150, 200, 250, 300])
        tong = S * don / 1000
        de = T(r"Một cổng chào có dạng parabol, khoảng cách giữa hai chân cổng là $@w$ m và chiều cao của cổng là $@h$ m. Người ta dán kín mặt trước của cổng bằng tấm bạt có giá $@d$ nghìn đồng/m$^2$. Tính chi phí dán bạt (đơn vị: triệu đồng, \textit{làm tròn kết quả đến hàng phần trăm}).",
               w=w, h=h, d=don)
        lg = T(r"Chọn hệ trục với gốc tại trung điểm hai chân cổng, parabol $y=-@kx^2+@h$. Diện tích $S=\displaystyle\int\limits_{-@a}^{@a}\left(-@kx^2+@h\right)\mathrm{d}x=\dfrac{2}{3}\cdot @w\cdot @h=@S$ (m$^2$).\\ Chi phí: $@S\cdot @d=@t$ nghìn đồng $\approx @x$ triệu đồng.",
               h=h, kx=hx(Fraction(h, (w // 2) ** 2), "x^2", False), a=w // 2, w=w, S=S, d=don, t=S * don, x=tp(tong, 2))
        return TLN(de, tong, lg, n=tron(tong, 2))
    de = T(r"Một cổng chào có dạng parabol, khoảng cách giữa hai chân cổng là $@w$ m và chiều cao của cổng là $@h$ m. Tính diện tích mặt trước của cổng (đơn vị: m$^2$@lt).",
           w=w, h=h, lt="" if nguyen(S) else r", \textit{làm tròn kết quả đến hàng phần mười}")
    lg = T(r"Chọn hệ trục với gốc tại trung điểm hai chân cổng, parabol $y=-@kx^2+@h$.\\ $S=\displaystyle\int\limits_{-@a}^{@a}\left(-@kx^2+@h\right)\mathrm{d}x=\dfrac{2}{3}\cdot @w\cdot @h=@S$ (m$^2$).",
           h=h, kx=hx(Fraction(h, (w // 2) ** 2), "x^2", False), a=w // 2, w=w, S=S)
    return TLN(de, S, lg, n=None if nguyen(S) else 1)


@dang("2D4-3-2", muc="V", loai="tln", ten="Thực tế: mảnh vườn hình elip")
def vuon_elip(r):
    a, b = r.so(4, 12), r.so(2, 8)
    if b >= a:
        raise Lai()
    S = math.pi * a * b
    de = T(r"Một mảnh vườn hình elip có độ dài trục lớn bằng $@A$ m và độ dài trục nhỏ bằng $@B$ m. Tính diện tích mảnh vườn (đơn vị: m$^2$, \textit{làm tròn kết quả đến hàng phần mười}).", A=2 * a, B=2 * b)
    n = tron(S, 1)
    lg = T(r"Chọn hệ trục để elip có phương trình $\dfrac{x^2}{@a2}+\dfrac{y^2}{@b2}=1$. Diện tích $S=4\displaystyle\int\limits_{0}^{@a}@ba\sqrt{@a2-x^2}\,\mathrm{d}x=\pi ab=@p\approx @x$ (m$^2$).",
           a2=a * a, b2=b * b, a=a, ba=Fraction(b, a), p=pik(a * b), x=tp(S, n))
    if n != 1:
        de = de.replace("hàng phần mười", "hàng đơn vị")
    return TLN(de, S, lg, n=n)


@dang("2D4-3-3", muc="N", loai="tn", ten="Công thức thể tích khối tròn xoay")
def ct_the_tich(r):
    I = lambda bt, a="a", b="b", bien="x": "\\displaystyle\\int\\limits_{%s}^{%s}%s\\,\\mathrm{d}%s" % (a, b, bt, bien)
    bo = [
        ("Cho hàm số $y=f(x)$ liên tục trên đoạn $[a;b]$. Gọi $D$ là hình phẳng giới hạn bởi đồ thị hàm số $y=f(x)$, trục hoành và hai đường thẳng $x=a$, $x=b$ ($a<b$). Thể tích khối tròn xoay tạo thành khi quay $D$ quanh trục hoành được tính theo công thức",
         "V=\\pi" + I("f^2(x)"), ["V=" + I("f^2(x)"), "V=\\pi" + I("f(x)"), "V=\\pi^2" + I("f^2(x)"), "V=2\\pi" + I("f^2(x)"), "V=\\pi" + I("\\left|f(x)\\right|")]),
        ("Cho hai hàm số $y=f(x)$, $y=g(x)$ liên tục trên $[a;b]$ và $0\\le g(x)\\le f(x)$ với mọi $x\\in[a;b]$. Thể tích khối tròn xoay tạo thành khi quay hình phẳng giới hạn bởi hai đồ thị và hai đường thẳng $x=a$, $x=b$ quanh trục hoành là",
         "V=\\pi" + I("\\left[f^2(x)-g^2(x)\\right]"),
         ["V=\\pi" + I("\\left[f(x)-g(x)\\right]^2"), "V=" + I("\\left[f^2(x)-g^2(x)\\right]"), "V=\\pi" + I("\\left[f(x)-g(x)\\right]"), "V=\\pi" + I("\\left[f^2(x)+g^2(x)\\right]"),
          "V=\\pi^2" + I("\\left[f^2(x)-g^2(x)\\right]")]),
        ("Cho hàm số $x=g(y)$ liên tục trên đoạn $[c;d]$. Thể tích khối tròn xoay tạo thành khi quay hình phẳng giới hạn bởi đồ thị $x=g(y)$, trục tung và hai đường thẳng $y=c$, $y=d$ quanh trục tung là",
         "V=\\pi" + I("g^2(y)", "c", "d", "y"),
         ["V=" + I("g^2(y)", "c", "d", "y"), "V=\\pi" + I("g(y)", "c", "d", "y"), "V=\\pi" + I("g^2(x)", "c", "d"), "V=2\\pi" + I("g^2(y)", "c", "d", "y"),
          "V=\\pi^2" + I("g(y)", "c", "d", "y")]),
        ("Một vật thể nằm giữa hai mặt phẳng $x=a$, $x=b$; thiết diện của vật thể khi cắt bởi mặt phẳng vuông góc với trục $Ox$ tại điểm có hoành độ $x$ có diện tích $S(x)$ liên tục trên $[a;b]$. Thể tích vật thể là",
         "V=" + I("S(x)"), ["V=\\pi" + I("S(x)"), "V=\\pi" + I("S^2(x)"), "V=" + I("S^2(x)"), "V=\\dfrac{1}{3}" + I("S(x)"), "V=2\\pi" + I("S(x)")]),
    ]
    de, dung, sai = r.chon(bo)
    lg = T(r"Theo công thức tính thể tích: $@d$.", d=dung)
    return TN(de, dung, r.tron(sai), lg)


@dang("2D4-3-3", muc="H", loai="tn", ten="Thể tích khối tròn xoay quanh trục Ox")
def the_tich_tron_xoay(r):
    kieu = r.chon([0, 1, 2])
    if kieu == 0:
        k, a = r.so(1, 4), r.so(1, 4)
        f = "\\sqrt{x}" if k == 1 else "\\sqrt{%dx}" % k
        V = Fraction(k * a * a, 2)
        de = T(r"Cho hình phẳng giới hạn bởi đồ thị hàm số $y=@f$, trục hoành và đường thẳng $x=@a$. Thể tích khối tròn xoay tạo thành khi quay hình phẳng đó quanh trục $Ox$ bằng", f=f, a=a)
        lg = T(r"$V=\pi\displaystyle\int\limits_{0}^{@a}@g\,\mathrm{d}x=@V$.", a=a, g=hx(k, "x", False), V=pik(V))
        sai = [pik(Fraction(k * a * a * 2, 3)), L(V), pik(V * 2), pik(Fraction(k * a * a, 3))]
    elif kieu == 1:
        a = r.so(1, 3)
        V = Fraction(a ** 5, 5)
        de = T(r"Cho hình phẳng giới hạn bởi đồ thị hàm số $y=x^2$, trục hoành và hai đường thẳng $x=0$, $x=@a$. Thể tích khối tròn xoay tạo thành khi quay hình phẳng đó quanh trục $Ox$ bằng", a=a)
        lg = T(r"$V=\pi\displaystyle\int\limits_{0}^{@a}x^4\,\mathrm{d}x=@V$.", a=a, V=pik(V))
        sai = [pik(Fraction(a ** 3, 3)), L(V), pik(Fraction(a ** 5, 4)), L(Fraction(a ** 3, 3))]
    else:
        m = r.so(1, 3)
        h = DT([0, 2 * m, -1])    # y = 2mx - x^2, cắt Ox tại 0 và 2m
        V = (h * h).tp(0, 2 * m)
        de = T(r"Cho hình phẳng giới hạn bởi đồ thị hàm số $y=@f$ và trục hoành. Thể tích khối tròn xoay tạo thành khi quay hình phẳng đó quanh trục $Ox$ bằng", f=h.tex())
        lg = T(r"Hoành độ giao điểm với $Ox$: $x=0$, $x=@b$. $V=\pi\displaystyle\int\limits_{0}^{@b}\left(@f\right)^2\mathrm{d}x=@V$.", b=2 * m, f=h.tex(), V=pik(V))
        sai = [pik(h.tp(0, 2 * m)), L(V), pik(V * 2), L(h.tp(0, 2 * m))]
    return TN(de, pik(V), sai, lg)


@dang("2D4-3-4", muc="H", loai="tln", ten="Thể tích vật thể khi biết diện tích thiết diện S(x)")
def the_tich_S(r):
    a = r.so(0, 2)
    b = a + r.so(1, 3)
    kieu = r.chon([0, 1, 2])
    if kieu == 0:
        k = r.so(1, 4)
        S = DT([0, 0, k * k])
        mo = T(r"hình vuông có cạnh bằng $@c$", c=hx(k, "x", False))
    elif kieu == 1:
        k, m = r.so(1, 3), r.so(1, 4)
        S = DT([0, k * m])
        mo = T(r"hình chữ nhật có hai kích thước là $@c$ và $@m$", c=hx(k, "x", False), m=m)
    else:
        k = r.so(1, 3)
        S = DT([0, 0, Fraction(k * k, 2)])
        mo = T(r"tam giác vuông cân có cạnh góc vuông bằng $@c$", c=hx(k, "x", False))
    V = S.tp(a, b)
    n = None
    try:
        dap_so(V)
    except Lai:
        n = tron(V, 2)
    de = T(r"Tính thể tích vật thể nằm giữa hai mặt phẳng $x=@a$ và $x=@b$, biết rằng thiết diện của vật thể bị cắt bởi mặt phẳng vuông góc với trục $Ox$ tại điểm có hoành độ $x$ ($@a\le x\le @b$) là @m@lt.",
           a=a, b=b, m=mo, lt="" if n is None else r" (\textit{làm tròn kết quả đến hàng phần trăm})")
    lg = T(r"Diện tích thiết diện $S(x)=@S$. $V=\displaystyle\int\limits_{@a}^{@b} S(x)\,\mathrm{d}x=@V@g$.", S=S.tex(), a=a, b=b, V=V, g="" if n is None else "\\approx " + tp(V, n))
    return TLN(de, V, lg, n=n)


@dang("2D4-3-5", muc="V", loai="tln", ten="Thực tế: thể tích bồn chứa, chiếc ly (tròn xoay)")
def the_tich_thuc_te(r):
    if r.dung():
        k, h = r.so(1, 4), r.so(4, 12)
        V = math.pi * k * h * h / 2
        de = T(r"Một bồn chứa có dạng khối tròn xoay tạo thành khi quay hình phẳng giới hạn bởi đường cong $y=@f$, trục hoành và đường thẳng $x=@h$ quanh trục $Ox$ (đơn vị trên các trục là dm). Tính thể tích bồn chứa (đơn vị: lít, \textit{làm tròn kết quả đến hàng đơn vị}).",
               f="\\sqrt{x}" if k == 1 else "\\sqrt{%dx}" % k, h=h)
        lg = T(r"$V=\pi\displaystyle\int\limits_{0}^{@h}@g\,\mathrm{d}x=@p\approx @x$ (dm$^3$) $=@x$ lít.", h=h, g=hx(k, "x", False), p=pik(Fraction(k * h * h, 2)), x=tp(V, 0))
        return TLN(de, V, lg, n=0)
    r1, r2, h = r.so(2, 4), r.so(4, 6), r.so(8, 14)
    if r2 <= r1:
        raise Lai()
    V = math.pi * h * (r1 * r1 + r1 * r2 + r2 * r2) / 3
    de = T(r"Một chiếc ly có dạng hình nón cụt với bán kính đáy dưới $@a$ cm, bán kính miệng ly $@b$ cm và chiều cao $@h$ cm. Coi chiếc ly là khối tròn xoay sinh ra khi quay đoạn thẳng nối $(0;@a)$ và $(@h;@b)$ quanh trục $Ox$. Tính thể tích chiếc ly (đơn vị: cm$^3$, \textit{làm tròn kết quả đến hàng đơn vị}).",
           a=r1, b=r2, h=h)
    lg = T(r"Đường sinh $y=\dfrac{@d}{@h}x+@a$. $V=\pi\displaystyle\int\limits_{0}^{@h}\left(\dfrac{@d}{@h}x+@a\right)^2\mathrm{d}x=\dfrac{\pi\cdot @h\left(@a^2+@a\cdot @b+@b^2\right)}{3}\approx @x$ (cm$^3$).",
           d=r2 - r1, h=h, a=r1, b=r2, x=tp(V, 0))
    return TLN(de, V, lg, n=0)


for _k, _t in [("2D4-1-1", "Công thức lý thuyết nguyên hàm"), ("2D4-1-2", "Nguyên hàm cơ bản đa thức, phân thức"), ("2D4-1-3", "Nguyên hàm hàm lượng giác"),
               ("2D4-1-4", "Nguyên hàm hàm mũ, luỹ thừa"), ("2D4-1-5", "Phương pháp đổi biến số"), ("2D4-1-6", "Toán thực tế áp dụng nguyên hàm"),
               ("2D4-2-1", "Tính chất tích phân"), ("2D4-2-2", "Tích phân đa thức, phân thức"), ("2D4-2-3", "Tích phân hàm lượng giác"),
               ("2D4-2-4", "Tích phân hàm mũ, luỹ thừa"), ("2D4-2-5", "Tích phân đổi biến số"), ("2D4-2-6", "Toán thực tế áp dụng tích phân"),
               ("2D4-3-1", "Diện tích hình phẳng"), ("2D4-3-2", "Thực tế sử dụng diện tích hình phẳng"), ("2D4-3-3", "Thể tích khối tròn xoay"),
               ("2D4-3-4", "Thể tích tính theo mặt cắt S(x)"), ("2D4-3-5", "Thực tế ứng dụng thể tích")]:
    ten_dang(_k, _t)
