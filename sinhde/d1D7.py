# -*- coding: utf-8 -*-
"""Chương 1D7 — Đạo hàm (lớp 11)."""
import math
from fractions import Fraction
from kmath_sinh import dang, ten_dang, TN, DS, TLN, Lai, L, T, F, tp, ng, to_hop, dap_so
from ham import DT


def hs(c):
    return "" if c == 0 else ("+" if c > 0 else "-") + L(abs(Fraction(c)))


def da_thuc(r, bac, lo=-5, hi=5):
    while True:
        h = [r.so(lo, hi) for _ in range(bac + 1)]
        if h[-1] != 0:
            return DT(h)


def pt_tt(k, b):
    """y = kx + b."""
    s = to_hop([(k, "x")]) if k else ""
    return "y=" + (s + hs(b) if s else L(b))


def ly_thuyet(r, bo):
    de, dung, sai, lg = r.chon(bo)
    return TN(de, dung, r.tron(sai), lg, bao=False)


# ================================================================ BÀI 1 — ĐẠO HÀM
@dang("1D7-1-1", muc="N", loai="tn", ten="Định nghĩa đạo hàm tại một điểm")
def dinh_nghia(r):
    bo = [
        ("Cho hàm số $y=f(x)$ xác định trên khoảng $(a;b)$ chứa $x_0$. Đạo hàm của hàm số tại $x_0$ là", "$f'(x_0)=\\lim\\limits_{x\\to x_0}\\dfrac{f(x)-f(x_0)}{x-x_0}$",
         ["$f'(x_0)=\\lim\\limits_{x\\to x_0}\\dfrac{f(x)+f(x_0)}{x-x_0}$", "$f'(x_0)=\\lim\\limits_{x\\to 0}\\dfrac{f(x)-f(x_0)}{x-x_0}$", "$f'(x_0)=\\dfrac{f(x)-f(x_0)}{x-x_0}$",
          "$f'(x_0)=\\lim\\limits_{x\\to x_0}\\dfrac{f(x)-f(x_0)}{x+x_0}$", "$f'(x_0)=\\lim\\limits_{x\\to x_0}\\dfrac{x-x_0}{f(x)-f(x_0)}$"],
         "Theo định nghĩa đạo hàm tại một điểm."),
        ("Với $\\Delta x$ là số gia của biến số tại $x_0$, đạo hàm của hàm số $y=f(x)$ tại $x_0$ là", "$f'(x_0)=\\lim\\limits_{\\Delta x\\to 0}\\dfrac{f(x_0+\\Delta x)-f(x_0)}{\\Delta x}$",
         ["$f'(x_0)=\\lim\\limits_{\\Delta x\\to 0}\\dfrac{f(x_0+\\Delta x)-f(x_0)}{x_0}$", "$f'(x_0)=\\lim\\limits_{\\Delta x\\to 0}\\dfrac{f(\\Delta x)-f(x_0)}{\\Delta x}$",
          "$f'(x_0)=\\lim\\limits_{\\Delta x\\to x_0}\\dfrac{f(x_0+\\Delta x)-f(x_0)}{\\Delta x}$", "$f'(x_0)=\\lim\\limits_{\\Delta x\\to 0}\\dfrac{f(x_0+\\Delta x)+f(x_0)}{\\Delta x}$",
          "$f'(x_0)=\\dfrac{f(x_0+\\Delta x)-f(x_0)}{\\Delta x}$"], "Theo định nghĩa với $\\Delta y=f(x_0+\\Delta x)-f(x_0)$."),
        ("Hệ số góc của tiếp tuyến của đồ thị hàm số $y=f(x)$ tại điểm $M\\left(x_0;f(x_0)\\right)$ là", "$f'(x_0)$",
         ["$f(x_0)$", "$x_0$", "$-f'(x_0)$", "$\\dfrac{1}{f'(x_0)}$", "$f''(x_0)$"], "Ý nghĩa hình học của đạo hàm: hệ số góc tiếp tuyến bằng $f'(x_0)$."),
        ("Phương trình tiếp tuyến của đồ thị hàm số $y=f(x)$ tại điểm $M\\left(x_0;y_0\\right)$ là", "$y=f'(x_0)(x-x_0)+y_0$",
         ["$y=f'(x_0)(x+x_0)+y_0$", "$y=f'(x_0)(x-x_0)-y_0$", "$y=f(x_0)(x-x_0)+y_0$", "$y=f'(x_0)x+y_0$", "$y=f'(x_0)(x_0-x)+y_0$"],
         "Tiếp tuyến tại $M$ có hệ số góc $f'(x_0)$ và đi qua $M$."),
        ("Một chất điểm chuyển động có phương trình $s=s(t)$. Vận tốc tức thời của chất điểm tại thời điểm $t_0$ là", "$v(t_0)=s'(t_0)$",
         ["$v(t_0)=s(t_0)$", "$v(t_0)=\\dfrac{s(t_0)}{t_0}$", "$v(t_0)=s''(t_0)$", "$v(t_0)=t_0\\cdot s(t_0)$", "$v(t_0)=\\dfrac{1}{s'(t_0)}$"],
         "Ý nghĩa vật lí của đạo hàm: $v(t_0)=s'(t_0)$."),
        ("Khẳng định nào sau đây đúng?", "Nếu hàm số $y=f(x)$ có đạo hàm tại $x_0$ thì nó liên tục tại $x_0$",
         ["Nếu hàm số $y=f(x)$ liên tục tại $x_0$ thì nó có đạo hàm tại $x_0$", "Hàm số $y=|x|$ có đạo hàm tại $x=0$", "Mọi hàm số xác định tại $x_0$ đều có đạo hàm tại $x_0$",
          "Nếu $f(x_0)=0$ thì $f'(x_0)=0$", "Hàm số $y=\\sqrt{x}$ có đạo hàm tại $x=0$"],
         "Hàm số có đạo hàm tại $x_0$ thì liên tục tại $x_0$; điều ngược lại không đúng (ví dụ $y=|x|$ tại $0$)."),
    ]
    return ly_thuyet(r, bo)


@dang("1D7-1-1", muc="H", loai="tln", ten="Tính đạo hàm tại điểm bằng định nghĩa")
def dao_ham_dn(r):
    f = da_thuc(r, 2)
    x0 = r.so(-4, 4)
    kq = f.dh()(x0)
    a, b = f.hs[2], f.hs[1]
    de = T(r"Cho hàm số $f(x)=@f$. Dùng định nghĩa, tính $f'(@x)$.", f=f.tex(), x=x0)
    lg = T(r"$\dfrac{f(x)-f(@x)}{x-@y}=\dfrac{@g}{@h}=@q$ (với $x\ne @x$). Suy ra $f'(@x)=\lim\limits_{x\to @x}\left(@q\right)=@k$.",
           x=x0, y=ng(x0), g=(f - f(x0)).tex(), h=DT([-x0, 1]).tex(), q=DT([b + a * x0, a]).tex(), k=kq)
    return TLN(de, kq, lg)


@dang("1D7-1-2", muc="N", loai="tln", ten="Tính số gia của hàm số")
def so_gia(r):
    f = da_thuc(r, 2, -3, 3)
    x0 = r.so(-3, 3)
    dx = r.chon([F(1), F(2), F(1, 2), F(1, 10), F(-1)])
    dy = f(x0 + dx) - f(x0)
    dap_so(dy)
    de = T(r"Tính số gia $\Delta y$ của hàm số $y=@f$ tại $x_0=@x$ ứng với số gia $\Delta x=@d$.", f=f.tex(), x=x0, d=tp(dx) if dx.denominator != 1 else dx)
    lg = T(r"$\Delta y=f(x_0+\Delta x)-f(x_0)=f(@a)-f(@x)=@p-@q=@k$.", a=tp(x0 + dx) if (x0 + dx).denominator != 1 else x0 + dx, x=x0, p=tp(f(x0 + dx)), q=ng(f(x0)), k=tp(dy))
    return TLN(de, dy, lg)


@dang("1D7-1-3", muc="N", loai="tln", ten="Hệ số góc của tiếp tuyến")
def he_so_goc(r):
    f = da_thuc(r, 3, -3, 3)
    x0 = r.so(-3, 3)
    kq = f.dh()(x0)
    dap_so(kq)
    de = T(r"Tính hệ số góc của tiếp tuyến của đồ thị hàm số $y=@f$ tại điểm có hoành độ $x_0=@x$.", f=f.tex(), x=x0)
    lg = T(r"$y'=@d$. Hệ số góc $k=y'(@x)=@k$.", d=f.dh().tex(), x=x0, k=kq)
    return TLN(de, kq, lg)


@dang("1D7-1-4", muc="H", loai="tln", ten="Vận tốc tức thời")
def van_toc(r):
    a, b, c = r.so(1, 3), r.so(-6, 6), r.so(0, 10)
    kieu = r.dung()
    t0 = r.so(1, 6)
    if kieu:
        s = DT([c, b, 0, a])
        ten = "s(t)=%s" % s.tex("t")
    else:
        s = DT([c, b, a])
        ten = "s(t)=%s" % s.tex("t")
    v = s.dh()(t0)
    de = T(r"Một vật chuyển động có phương trình $@s$ ($t$ tính bằng giây, $s$ tính bằng mét). Tính vận tốc tức thời (m/s) của vật tại thời điểm $t=@t$ giây.", s=ten, t=t0)
    lg = T(r"$v(t)=s'(t)=@d$. Do đó $v(@t)=@v$ (m/s).", d=s.dh().tex("t"), t=t0, v=v)
    return TLN(de, v, lg)


@dang("1D7-1-5", muc="V", loai="tln", ten="Thực tế: chi phí biên, tốc độ thay đổi")
def chi_phi_bien(r):
    a = Fraction(r.so(1, 9), 100)
    b = r.so(10, 60)
    c = r.so(200, 900)
    x0 = r.so(5, 50) * 10
    C = DT([c, b, a])
    kq = C.dh()(x0)
    dap_so(kq)
    de = T(r"Tổng chi phí (nghìn đồng) để sản xuất $x$ sản phẩm là $C(x)=@a x^2+@{b}x+@c$. Chi phí biên tại mức sản xuất $x$ là $C'(x)$. Tính chi phí biên khi $x=@x$.", a=tp(a), b=b, c=c, x=x0)
    lg = T(r"$C'(x)=@{d}x+@b$. $C'(@x)=@d\cdot @x+@b=@k$ (nghìn đồng).", d=tp(2 * a), b=b, x=x0, k=tp(kq))
    return TLN(de, kq, lg)


# ================================================================ BÀI 2 — QUY TẮC TÍNH ĐẠO HÀM
@dang("1D7-2-1", muc="N", loai="tn", ten="Đạo hàm của hàm đa thức")
def dh_da_thuc(r):
    f = da_thuc(r, r.chon([3, 4]))
    d = f.dh()
    sai = [DT([0] + [c for c in d.hs[1:]]) + DT([d.hs[0] + 1]) if len(d.hs) > 1 else d + 1, DT([i * c for i, c in enumerate(f.hs)]), DT([c * (i + 1) for i, c in enumerate(f.hs[1:])]) + DT([f.hs[0]]), d * -1 + DT([2 * d.hs[0]])]
    de = T(r"Đạo hàm của hàm số $y=@f$ là", f=f.tex())
    return TN(de, "y'=" + d.tex(), ["y'=" + s.tex() for s in sai], T(r"$y'=@d$.", d=d.tex()))


@dang("1D7-2-1", muc="H", loai="tn", ten="Đạo hàm của hàm phân thức bậc nhất / bậc nhất")
def dh_phan_thuc(r):
    a, b, c, d = r.so(-5, 5, khac0=True), r.so(-6, 6), r.so(1, 4), r.so(-6, 6, khac0=True)
    if a * d - b * c == 0:
        raise Lai()
    tu, mau = DT([b, a]).tex(), DT([d, c]).tex()
    def ra(k):
        return "y'=\\dfrac{%d}{(%s)^2}" % (k, mau) if k >= 0 else "y'=-\\dfrac{%d}{(%s)^2}" % (-k, mau)
    D = a * d - b * c
    de = T(r"Đạo hàm của hàm số $y=\dfrac{@t}{@m}$ là", t=tu, m=mau)
    lg = T(r"$y'=\dfrac{@a\cdot @d-@b\cdot @c}{(@m)^2}=\dfrac{@D}{(@m)^2}$.", a=a, d=ng(d), b=ng(b), c=c, m=mau, D=D)
    return TN(de, ra(D), [ra(-D), ra(a * d + b * c) if a * d + b * c else ra(D + 1), ra(b * c - a * d + 1) if D != -(b * c - a * d + 1) else ra(2 * D), "y'=\\dfrac{%s}{%d}" % (L(a), c)], lg)


@dang("1D7-2-1", muc="H", loai="tn", ten="Đạo hàm hàm hợp: căn, lượng giác, mũ, lôgarít")
def dh_ham_hop(r):
    a, b = r.so(1, 5), r.so(-5, 5)
    u = DT([b, a]).tex()
    kieu = r.chon(["sqrt", "sin", "cos", "exp", "ln", "pow"])
    if kieu == "sqrt":
        u2 = DT([b, 0, a])
        f = "\\sqrt{%s}" % u2.tex()
        d = "\\dfrac{%s}{\\sqrt{%s}}" % (to_hop([(a, "x")]), u2.tex())
        sai = ["\\dfrac{1}{2\\sqrt{%s}}" % u2.tex(), "\\dfrac{%s}{\\sqrt{%s}}" % (to_hop([(2 * a, "x")]), u2.tex()), "\\dfrac{%s}{2\\sqrt{%s}}" % (to_hop([(a, "x")]), u2.tex())]
    elif kieu == "sin":
        f = "\\sin(%s)" % u
        d = "%s\\cos(%s)" % ("" if a == 1 else a, u)
        sai = ["\\cos(%s)" % u if a != 1 else "-\\cos(%s)" % u, "-%s\\cos(%s)" % ("" if a == 1 else a, u), "%s\\sin(%s)" % ("" if a == 1 else a, u)]
    elif kieu == "cos":
        f = "\\cos(%s)" % u
        d = "-%s\\sin(%s)" % ("" if a == 1 else a, u)
        sai = ["%s\\sin(%s)" % ("" if a == 1 else a, u), "-\\sin(%s)" % u if a != 1 else "\\sin(%s)" % u, "-%s\\cos(%s)" % ("" if a == 1 else a, u)]
    elif kieu == "exp":
        f = "e^{%s}" % u
        d = "%se^{%s}" % ("" if a == 1 else a, u)
        sai = ["e^{%s}" % u if a != 1 else "2e^{%s}" % u, "(%s)e^{%s}" % (DT([b - 1, a]).tex(), DT([b - 1, a]).tex()), "%se^{%s}" % (u if True else "", DT([b - 1, a]).tex())]
    elif kieu == "ln":
        f = "\\ln(%s)" % u
        d = "\\dfrac{%d}{%s}" % (a, u)
        sai = ["\\dfrac{1}{%s}" % u if a != 1 else "\\dfrac{2}{%s}" % u, "\\dfrac{%d}{x}" % a, "%d\\ln(%s)" % (a, u)]
    else:
        n = r.so(3, 6)
        f = "(%s)^{%d}" % (u, n)
        d = "%d(%s)^{%d}" % (n * a, u, n - 1)
        sai = ["%d(%s)^{%d}" % (n, u, n - 1) if a != 1 else "%d(%s)^{%d}" % (n + 1, u, n - 1), "%d(%s)^{%d}" % (n * a, u, n), "%d(%s)^{%d}" % ((n - 1) * a, u, n - 1)]
    de = T(r"Đạo hàm của hàm số $y=@f$ là", f=f)
    lg = T(r"Áp dụng công thức đạo hàm hàm hợp với $u=@u$: $y'=@d$.", u=u if kieu != "sqrt" else DT([b, 0, a]).tex(), d=d)
    return TN(de, "y'=" + d, ["y'=" + s for s in sai], lg)


@dang("1D7-2-2", muc="V", loai="tn", ten="Hệ thức giữa y và y'")
def he_thuc_y(r):
    k = r.so(2, 9)
    kieu = r.chon([0, 1, 2, 3, 4, 5])
    if kieu == 0:
        f = "y=e^{%dx}" % k
        dung = "y'-%dy=0" % k
        sai = ["y'+%dy=0" % k, "y'-y=0", "%dy'-y=0" % k, "y'-%dy=0" % (k + 1), "y''-%dy=0" % k]
        lg = T(r"$y'=@{k}e^{@{k}x}=@{k}y$ nên $y'-@{k}y=0$.", k=k)
    elif kieu == 1:
        f = "y=e^{-%dx}" % k
        dung = "y'+%dy=0" % k
        sai = ["y'-%dy=0" % k, "y'+y=0", "%dy'+y=0" % k, "y'+%dy=0" % (k + 1), "y''+%dy=0" % k]
        lg = T(r"$y'=-@{k}e^{-@{k}x}=-@{k}y$ nên $y'+@{k}y=0$.", k=k)
    elif kieu == 2:
        f = "y=\\ln(%dx)" % k
        dung = "xy'=1"
        sai = ["xy'=%d" % k, "y'=x", "xy'=y", "y'=%dx" % k, "xy'=-1"]
        lg = T(r"$y'=\dfrac{@k}{@{k}x}=\dfrac{1}{x}$ nên $xy'=1$.", k=k)
    elif kieu == 3:
        f = "y=x^{%d}" % k
        dung = "xy'-%dy=0" % k
        sai = ["xy'+%dy=0" % k, "y'-%dy=0" % k, "xy'-%dy=0" % (k - 1), "xy'-%dy=0" % (k + 1), "x^2y'-%dy=0" % k]
        lg = T(r"$y'=@{k}x^{@m}$ nên $xy'=@{k}x^{@k}=@{k}y$.", k=k, m=k - 1)
    else:
        if k > 6:
            raise Lai()
        h = "sin" if kieu == 4 else "cos"
        f = "y=\\%s %dx" % (h, k)
        dung = "y''+%dy=0" % (k * k)
        sai = ["y''-%dy=0" % (k * k), "y''+%dy=0" % k, "y'+%dy=0" % (k * k), "y''+y=0", "y''+%dy=0" % (2 * k)]
        lg = T(r"$y''=-@{q}\@h @{k}x=-@{q}y$ nên $y''+@{q}y=0$.", q=k * k, h=h, k=k)
    de = T(r"Cho hàm số $@f$. Hệ thức nào sau đây đúng?", f=f)
    return TN(de, dung, r.tron(sai), lg)


@dang("1D7-2-3", muc="H", loai="tn", ten="Phương trình tiếp tuyến tại một điểm")
def tt_tai_diem(r):
    f = da_thuc(r, 3, -3, 3)
    x0 = r.so(-2, 2)
    y0 = f(x0)
    k = f.dh()(x0)
    b = y0 - k * x0
    de = T(r"Phương trình tiếp tuyến của đồ thị hàm số $y=@f$ tại điểm có hoành độ $x_0=@x$ là", f=f.tex(), x=x0)
    lg = T(r"$y_0=f(@x)=@y$, $y'=@d$, $k=y'(@x)=@k$. Tiếp tuyến: $y=@k(x-@{x1})+@{y1}$, tức $@p$.", x=x0, y=y0, d=f.dh().tex(), k=k, x1=ng(x0), y1=ng(y0), p=pt_tt(k, b))
    lg = lg.replace("(x-0)", "x").replace("+0$", "$")
    sai = [pt_tt(k, y0 + k * x0), pt_tt(-k, b) if k else pt_tt(1, b), pt_tt(k, b + 1), pt_tt(y0, b) if y0 != k else pt_tt(k + 1, b)]
    return TN(de, pt_tt(k, b), sai, lg)


@dang("1D7-2-4", muc="V", loai="tln", ten="Tiếp tuyến biết hệ số góc: số tiếp tuyến, tung độ")
def tt_he_so_goc(r):
    x1, x2 = r.chon_k(range(-3, 4), 2)
    a = r.chon([1, 1, 2])
    # f'(x) = 3a x^2 + ... ; chọn f sao cho f'(x) - k = 3a(x - x1)(x - x2)
    k = r.so(-6, 6)
    fp = DT.tu_nghiem([x1, x2], 3 * a) + k
    f = fp.nh() + r.so(-3, 3)
    if any(c.denominator != 1 for c in f.hs):
        raise Lai()
    m = r.so(-5, 5)
    # loại tiếp tuyến trùng đường y = kx + m
    tts = [(k, f(x) - k * x) for x in (x1, x2)]
    so = sum(1 for kk, bb in tts if bb != m)
    de = T(r"Có bao nhiêu tiếp tuyến của đồ thị hàm số $y=@f$ song song với đường thẳng $@d$?", f=f.tex(), d=pt_tt(k, m))
    lg = T(r"$y'=@g$. Tiếp tuyến song song với đường thẳng đã cho nên $y'(x_0)=@k\Leftrightarrow x_0=@a$ hoặc $x_0=@b$. Các tiếp tuyến: ", g=f.dh().tex(), k=k, a=x1, b=x2)
    lg += ", ".join("$%s$" % pt_tt(kk, bb) for kk, bb in tts) + T(r". Loại tiếp tuyến trùng với đường thẳng đã cho (nếu có), còn $@n$ tiếp tuyến.", n=so)
    return TLN(de, so, lg)


@dang("1D7-2-5", muc="V", loai="tln", ten="Tiếp tuyến đi qua một điểm (parabol)")
def tt_qua_diem(r):
    a = r.so(-4, 4)
    b = a * a - r.so(1, 9)
    c = r.so(-3, 3)
    # y = x^2 + c, A(a; b + c) nằm dưới parabol; t^2 - 2a t + b = 0
    de = T(r"Từ điểm $A(@a;@b)$ kẻ được các tiếp tuyến tới đồ thị hàm số $y=@f$. Tính tổng hệ số góc của các tiếp tuyến đó.", a=a, b=b + c, f="x^2" + hs(c))
    kq = 4 * a
    lg = T(r"Tiếp tuyến tại điểm có hoành độ $t$: $y=2t(x-t)+t^2@c$. Đi qua $A$ nên $@B=2t(@a-t)+t^2@c\Leftrightarrow @Q=0$. Phương trình có hai nghiệm $t_1$, $t_2$ với $t_1+t_2=@h$. Tổng hệ số góc $2t_1+2t_2=@k$.",
           c=hs(c), B=b + c, a=ng(a), h=2 * a, Q=DT([b, -2 * a, 1]).tex("t"), k=kq)
    lg = lg.replace("+-", "-").replace("t^2-0t", "t^2").replace("-0t", "")
    return TLN(de, kq, lg)


@dang("1D7-2-6", muc="H", loai="tn", ten="Giới hạn dạng sin x/x, (eˣ − 1)/x, ln(1 + x)/x")
def gh_dac_biet(r):
    a, b = r.so(1, 9), r.so(1, 9)
    if a == b:
        raise Lai()
    kieu = r.chon(["sin", "tan", "exp", "ln"])
    bt = {"sin": "\\dfrac{\\sin %dx}{%dx}", "tan": "\\dfrac{\\tan %dx}{%dx}", "exp": "\\dfrac{e^{%dx}-1}{%dx}", "ln": "\\dfrac{\\ln(1+%dx)}{%dx}"}[kieu] % (a, b)
    bt = bt.replace("{1x}", "{x}").replace(" 1x", " x").replace("+1x", "+x").replace("{1x", "{x")
    kq = F(a, b)
    de = T(r"Tính $\lim\limits_{x\to 0}@b$.", b=bt)
    lg = T(r"$\lim\limits_{x\to 0}@b=\dfrac{@a}{@c}\cdot\lim\limits_{x\to 0}@u=@k$.", b=bt, a=a, c=b, k=kq,
           u={"sin": "\\dfrac{\\sin t}{t}", "tan": "\\dfrac{\\tan t}{t}", "exp": "\\dfrac{e^t-1}{t}", "ln": "\\dfrac{\\ln(1+t)}{t}"}[kieu]).replace("\\cdot\\lim", "\\cdot\\lim") + " (với $t=%dx$)." % a
    lg = lg.replace("$. (với", "$ (với")
    return TN(de, kq, [F(b, a), F(1), F(0), F(a * b)], lg)


@dang("1D7-2-7", muc="V", loai="tln", ten="Dùng đạo hàm tính tổng các hệ số nhị thức")
def nhi_thuc(r):
    n = r.so(2, 10)
    kieu = r.chon([0, 0, 1, 2, 3])
    if kieu == 0:
        kq = n * 2 ** (n - 1)
        de = T(r"Tính tổng $S=\mathrm{C}_{@n}^1+2\mathrm{C}_{@n}^2+3\mathrm{C}_{@n}^3+\cdots+@n\mathrm{C}_{@n}^{@n}$.", n=n)
        lg = T(r"Đạo hàm hai vế của $(1+x)^{@n}=\sum\limits_{k=0}^{@n}\mathrm{C}_{@n}^kx^k$: $@n(1+x)^{@m}=\sum\limits_{k=1}^{@n}k\mathrm{C}_{@n}^kx^{k-1}$. Thay $x=1$: $S=@n\cdot 2^{@m}=@k$.", n=n, m=n - 1, k=kq)
    elif kieu == 1:
        if n > 7:
            raise Lai()
        kq = n * 3 ** (n - 1)
        de = T(r"Tính tổng $S=\mathrm{C}_{@n}^1+2\cdot 2\mathrm{C}_{@n}^2+3\cdot 2^2\mathrm{C}_{@n}^3+\cdots+@n\cdot 2^{@m}\mathrm{C}_{@n}^{@n}$.", n=n, m=n - 1)
        lg = T(r"Đạo hàm hai vế của $(1+x)^{@n}=\sum\limits_{k=0}^{@n}\mathrm{C}_{@n}^kx^k$ rồi thay $x=2$: $S=@n\cdot 3^{@m}=@k$.", n=n, m=n - 1, k=kq)
    elif kieu == 2:
        if n > 6:
            raise Lai()
        kq = n * 4 ** (n - 1)
        de = T(r"Tính tổng $S=\mathrm{C}_{@n}^1+2\cdot 3\mathrm{C}_{@n}^2+3\cdot 3^2\mathrm{C}_{@n}^3+\cdots+@n\cdot 3^{@m}\mathrm{C}_{@n}^{@n}$.", n=n, m=n - 1)
        lg = T(r"Đạo hàm hai vế của $(1+x)^{@n}=\sum\limits_{k=0}^{@n}\mathrm{C}_{@n}^kx^k$ rồi thay $x=3$: $S=@n\cdot 4^{@m}=@k$.", n=n, m=n - 1, k=kq)
    else:
        kq = 2 ** n + n * 2 ** (n - 1)
        de = T(r"Tính tổng $S=\mathrm{C}_{@n}^0+2\mathrm{C}_{@n}^1+3\mathrm{C}_{@n}^2+\cdots+@p\mathrm{C}_{@n}^{@n}$.", n=n, p=n + 1)
        lg = T(r"Xét $x(1+x)^{@n}=\sum\limits_{k=0}^{@n}\mathrm{C}_{@n}^kx^{k+1}$. Đạo hàm hai vế: $(1+x)^{@n}+@n x(1+x)^{@m}=\sum\limits_{k=0}^{@n}(k+1)\mathrm{C}_{@n}^kx^{k}$. Thay $x=1$: $S=2^{@n}+@n\cdot 2^{@m}=@k$.",
               n=n, m=n - 1, k=kq)
    return TLN(de, kq, lg)


@dang("1D7-2-8", muc="V", loai="tln", ten="Thực tế: vận tốc rơi tự do, tốc độ thay đổi")
def roi_tu_do(r):
    k = r.so(0, 2)
    if k == 0:
        t = r.so(2, 9)
        h = 5 * t * t
        de = T(r"Một vật rơi tự do từ độ cao $@h$ m, quãng đường rơi được sau $t$ giây là $s(t)=5t^2$ (m). Tính vận tốc (m/s) của vật tại thời điểm chạm đất.", h=h)
        lg = T(r"Vật chạm đất khi $5t^2=@h\Leftrightarrow t=@t$ (s). $v(t)=s'(t)=10t$ nên $v(@t)=@v$ (m/s).", h=h, t=t, v=10 * t)
        return TLN(de, 10 * t, lg)
    if k == 1:
        g = r.chon([F(49, 5), 10])
        t0 = r.chon([F(1, 2), 1, F(3, 2), 2, F(5, 2), 3, 4, 5])
        v = g * t0
        de = T(r"Một vật rơi tự do theo phương trình $s(t)=\dfrac{1}{2}gt^2$ (m), với $g=@g$ m/s$^2$. Tính vận tốc tức thời (m/s) của vật tại thời điểm $t=@t$ s.", g=tp(g), t=tp(t0))
        lg = T(r"$v(t)=s'(t)=gt$ nên $v(@t)=@g\cdot @t=@v$ (m/s).", g=tp(g), t=tp(t0), v=tp(v))
        return TLN(de, v, lg)
    a, b, c = r.so(1, 3), r.so(-6, 6), r.so(0, 9)
    t0 = r.so(1, 5)
    hoi = r.chon(["vận tốc", "gia tốc"])
    if hoi == "vận tốc":
        kq = 3 * a * t0 * t0 + 2 * b * t0 + c
        lg = T(r"$v(t)=s'(t)=@d$ nên $v(@t)=@k$ (m/s).", d=DT([c, 2 * b, 3 * a]).tex("t"), t=t0, k=kq)
        dv = "(m/s)"
    else:
        kq = 6 * a * t0 + 2 * b
        lg = T(r"$v(t)=s'(t)=@d$, $a(t)=v'(t)=@e$ nên $a(@t)=@k$ (m/s$^2$).", d=DT([c, 2 * b, 3 * a]).tex("t"), e=DT([2 * b, 6 * a]).tex("t"), t=t0, k=kq)
        dv = "(m/s$^2$)"
    de = T(r"Một chất điểm chuyển động theo phương trình $s(t)=@s$, trong đó $t$ tính bằng giây, $s$ tính bằng mét. Tính @h @v của chất điểm tại thời điểm $t=@t$ s.",
           s=DT([0, c, b, a]).tex("t"), h=hoi, v=dv, t=t0)
    return TLN(de, kq, lg)


# ================================================================ BÀI 3 — ĐẠO HÀM CẤP HAI
@dang("1D7-3-1", muc="N", loai="tln", ten="Tính đạo hàm cấp hai tại một điểm")
def dh_cap2(r):
    f = da_thuc(r, r.chon([3, 4]), -4, 4)
    x0 = r.so(-3, 3)
    kq = f.dh().dh()(x0)
    dap_so(kq)
    de = T(r"Cho hàm số $f(x)=@f$. Tính $f''(@x)$.", f=f.tex(), x=x0)
    lg = T(r"$f'(x)=@a$, $f''(x)=@b$. Do đó $f''(@x)=@k$.", a=f.dh().tex(), b=f.dh().dh().tex(), x=x0, k=kq)
    return TLN(de, kq, lg)


@dang("1D7-3-1", muc="H", loai="tn", ten="Đạo hàm cấp hai của hàm lượng giác, mũ")
def dh_cap2_lg(r):
    k = r.so(2, 5)
    A = r.so(1, 4)
    kieu = r.chon(["sin", "cos", "exp"])
    if kieu == "sin":
        f, d = "%s\\sin %dx" % ("" if A == 1 else A, k), "-%d\\sin %dx" % (A * k * k, k)
        sai = ["%d\\sin %dx" % (A * k * k, k), "-%d\\cos %dx" % (A * k * k, k), "-%d\\sin %dx" % (A * k, k)]
    elif kieu == "cos":
        f, d = "%s\\cos %dx" % ("" if A == 1 else A, k), "-%d\\cos %dx" % (A * k * k, k)
        sai = ["%d\\cos %dx" % (A * k * k, k), "-%d\\sin %dx" % (A * k * k, k), "-%d\\cos %dx" % (A * k, k)]
    else:
        f, d = "%se^{%dx}" % ("" if A == 1 else A, k), "%de^{%dx}" % (A * k * k, k)
        sai = ["%de^{%dx}" % (A * k, k), "%se^{%dx}" % ("" if A == 1 else A, k), "%de^{%dx}" % (A * k * (k - 1), k)]
    de = T(r"Đạo hàm cấp hai của hàm số $y=@f$ là", f=f)
    lg = T(r"Tính $y'$ rồi đạo hàm tiếp, ta được $y''=@d$.", d=d)
    return TN(de, "y''=" + d, ["y''=" + s for s in sai], lg)


@dang("1D7-3-2", muc="V", loai="tn", ten="Hệ thức giữa y, y', y''")
def he_thuc_y2(r):
    k = r.so(2, 5)
    a, b = r.so(1, 4), r.so(-4, 4, khac0=True)
    if r.dung():
        f = "y=" + to_hop([(a, "\\sin %dx" % k), (b, "\\cos %dx" % k)])
        dung = "y''+%dy=0" % (k * k)
        sai = ["y''-%dy=0" % (k * k), "y''+%dy=0" % k, "y''+y=0"]
        lg = T(r"$y''=-@{q}\left(@f\right)=-@{q}y$ nên $y''+@{q}y=0$.", q=k * k, f=to_hop([(a, "\\sin %dx" % k), (b, "\\cos %dx" % k)]))
    else:
        f = "y=" + to_hop([(a, "e^{%dx}" % k), (b, "e^{-%dx}" % k)])
        dung = "y''-%dy=0" % (k * k)
        sai = ["y''+%dy=0" % (k * k), "y''-%dy=0" % k, "y''-%dy'=0" % k]
        lg = T(r"$y''=@{q}\left(@f\right)=@{q}y$ nên $y''-@{q}y=0$.", q=k * k, f=f[2:])
    de = T(r"Cho hàm số $@f$. Hệ thức nào sau đây đúng?", f=f)
    return TN(de, dung, sai, lg)


@dang("1D7-3-3", muc="H", loai="tln", ten="Gia tốc tức thời")
def gia_toc(r):
    a, b, c = r.so(1, 3), r.so(-6, 6), r.so(-10, 10)
    s = DT([0, c, b, a])
    t0 = r.so(1, 6)
    kq = s.dh().dh()(t0)
    de = T(r"Một vật chuyển động có phương trình $s(t)=@s$ ($t$ tính bằng giây, $s$ tính bằng mét). Tính gia tốc (m/s$^2$) của vật tại thời điểm $t=@t$ giây.", s=s.tex("t"), t=t0)
    lg = T(r"$v(t)=s'(t)=@v$, $a(t)=v'(t)=@a$. Do đó $a(@t)=@k$ (m/s$^2$).", v=s.dh().tex("t"), a=s.dh().dh().tex("t"), t=t0, k=kq)
    return TLN(de, kq, lg)


@dang("1D7-3-3", muc="V", loai="ds", ten="Đúng/Sai: vận tốc, gia tốc của chuyển động")
def ds_chuyen_dong(r):
    t1, t2 = sorted(r.chon_k(range(1, 8), 2))
    # v(t) = 3(t - t1)(t - t2)  ⇒ s(t) = t^3 - 3/2(t1+t2)t^2 + 3 t1 t2 t
    if (t1 + t2) % 2:
        raise Lai()
    s = DT([0, 3 * t1 * t2, F(-3 * (t1 + t2), 2), 1])
    de = T(r"Một chất điểm chuyển động có phương trình $s(t)=@s$ ($t$ tính bằng giây, $s$ tính bằng mét, $t\ge 0$).", s=s.tex("t"))
    v, a = s.dh(), s.dh().dh()
    y = []
    tt = r.so(0, 8)
    d1 = r.dung()
    y.append((T(r"Vận tốc của chất điểm tại thời điểm $t=@t$ là $@v$ m/s", t=tt, v=v(tt) if d1 else v(tt) + 3), d1, T(r"$v(t)=@d$, $v(@t)=@v$.", d=v.tex("t"), t=tt, v=v(tt))))
    d2 = r.dung()
    y.append((T(r"Chất điểm dừng lại (vận tốc bằng $0$) tại các thời điểm $t=@a$ và $t=@b$", a=t1 if d2 else t1 + 1, b=t2), d2, T(r"$v(t)=0\Leftrightarrow t=@a$ hoặc $t=@b$.", a=t1, b=t2)))
    tm = Fraction(t1 + t2, 2)
    d3 = r.dung()
    y.append((T(r"Gia tốc của chất điểm bằng $0$ tại thời điểm $t=@t$", t=tm if d3 else tm + 1), d3, T(r"$a(t)=@d=0\Leftrightarrow t=@t$.", d=a.tex("t"), t=tm)))
    tb = t2 + r.so(1, 3)
    d4 = r.dung()
    y.append((T(r"Gia tốc của chất điểm tại thời điểm $t=@t$ là $@g$ m/s$^2$", t=tb, g=a(tb) if d4 else -a(tb)), d4, T(r"$a(@t)=@g$.", t=tb, g=a(tb))))
    return DS(de, y)


for _k, _t in [
    ("1D7-1-1", "Tính đạo hàm bằng định nghĩa"), ("1D7-1-2", "Số gia hàm số, số gia biến số"), ("1D7-1-3", "Ý nghĩa Hình học của đạo hàm"),
    ("1D7-1-4", "Ý nghĩa Vật lý của đạo hàm"), ("1D7-1-5", "Toán thực tế khác áp dụng định nghĩa đạo hàm"), ("1D7-2-1", "Tính đạo hàm"),
    ("1D7-2-2", "Đẳng thức có y và y′"), ("1D7-2-3", "Tiếp tuyến tại một điểm"), ("1D7-2-4", "Tiếp tuyến biết trước hệ số góc"),
    ("1D7-2-5", "Tiếp tuyến chưa biết tiếp điểm và hệ số góc"), ("1D7-2-6", "Giới hạn hàm số lượng giác, hàm số mũ, lôgarít"),
    ("1D7-2-7", "Dùng đạo hàm cho nhị thức Newton"), ("1D7-2-8", "Toán thực tế áp dụng quy tắc đạo hàm"), ("1D7-3-1", "Tính đạo hàm cấp hai"),
    ("1D7-3-2", "Đẳng thức có y và (y′, y′′)"), ("1D7-3-3", "Toán thực tế và Ý nghĩa Vật lý của đạo hàm cấp hai")]:
    ten_dang(_k, _t)
