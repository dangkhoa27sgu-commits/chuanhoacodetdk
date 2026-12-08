# -*- coding: utf-8 -*-
"""Chương 2D1 — Ứng dụng đạo hàm để khảo sát hàm số."""
import math
from fractions import Fraction
from kmath_sinh import dang, ten_dang, TN, DS, TLN, Lai, L, T, F, can, tp, ng, td, to_hop, dap_so
from ham import DT, nguyen, bbt, bbt_da_thuc, do_thi, canh_hinh

INF = ("-inf", "+inf")


# ================================================================ công cụ riêng
def vc(x):
    return "-\\infty" if x == "-inf" else "+\\infty" if x == "+inf" else L(x)


def kh(a, b):
    """Khoảng (a;b), a/b có thể là '-inf'/'+inf'."""
    return "(%s;%s)" % (vc(a), vc(b))


def _so(x):
    return -1e18 if x == "-inf" else 1e18 if x == "+inf" else float(x)


def kh_y(a, b):
    """Khoảng ghép từ hai giá trị (sắp tăng) — dùng làm nhiễu 'lấy nhầm giá trị y'."""
    a, b = sorted([a, b], key=_so)
    return kh(a, b)


def ys(f):
    return "y=" + f.tex()


def phan_thuc(a, b, c, d):
    return "\\dfrac{%s}{%s}" % (DT([b, a]).tex(), DT([d, c]).tex())


def duong_thang(k, b):
    return "y=" + DT([b, k]).tex()


def bac3(r, a=None, gan=False, lo=-3, hi=1):
    """f' = 3a(x-p)(x-q), p<q cùng tính chẵn lẻ ⇒ f hệ số nguyên. gan=True: q=p+2 (vẽ hình đẹp)."""
    a = a if a is not None else r.chon([1, -1])
    p = r.so(lo, hi)
    q = p + (2 if gan else 2 * r.so(1, 2))
    f = DT.tu_nghiem([p, q], 3 * a).nh() + r.so(-3, 3)
    return f, p, q, a


def cd_ct(p, q, a):
    """(x_CĐ, x_CT) của hàm bậc ba."""
    return (p, q) if a > 0 else (q, p)


def trung_phuong(r, a=None, k=None):
    a = a if a is not None else r.chon([1, -1])
    k = k or r.chon([1, 1, 2])
    c = r.so(-3, 3)
    return DT([c, 0, -2 * a * k * k, 0, a]), [-k, 0, k], a


def moc_gia_tri(f, nghiem):
    a = f.hs[-1]
    trai = "+inf" if (f.bac % 2 == 0) == (a > 0) else "-inf"
    phai = "+inf" if a > 0 else "-inf"
    return [trai] + [f(x) for x in nghiem] + [phai]


def dau_f(f, nghiem):
    fp = f.dh()
    moc = [nghiem[0] - 1] + [Fraction(nghiem[i] + nghiem[i + 1], 2) for i in range(len(nghiem) - 1)] + [nghiem[-1] + 1]
    return ["+" if fp(m) > 0 else "-" for m in moc]


def so_nghiem_ngang(Y, t):
    """Số nghiệm của f(x)=t khi biết dãy giá trị tại các mốc (kể cả ±inf), f đơn điệu trên mỗi khúc."""
    n = 0
    for i in range(len(Y) - 1):
        lo, hi = sorted([_so(Y[i]), _so(Y[i + 1])])
        if lo < t < hi:
            n += 1
    n += sum(1 for y in Y[1:-1] if y == t)
    return n


def giai_dh(f, nghiem):
    """Đoạn lời giải: y'=...; y'=0 ⇔ x=..."""
    return T(r"Ta có $y'=@d$; $y'=0\Leftrightarrow @n$.", d=f.dh().tex(), n=" \\vee ".join("x=" + L(x) for x in nghiem))


def ve_bac(f, nghiem, ty_le=0.55, ten=""):
    """Đồ thị đa thức (bậc 3/4) có đánh dấu các điểm cực trị."""
    xs = [float(x) for x in nghiem]
    lo, hi = min(xs + [0]) - 1.6, max(xs + [0]) + 1.6
    mau = [lo + (hi - lo) * i / 200 for i in range(201)]
    gt = [float(f(Fraction(x).limit_denominator(1000))) for x in mau]
    vy = [float(f(x)) for x in nghiem]
    y0 = min(vy + [0]) - 1.2
    y1 = max(vy + [0]) + 1.2
    mien = (lo + 0.15, hi - 0.15)
    return do_thi(f.pgf(), round(lo, 2), round(hi, 2), round(y0, 2), round(y1, 2), diem=[(x, f(x)) for x in nghiem if x != 0 or f(x) != 0],
                  ten=ten, ty_le=ty_le, mien=mien)


def ve_hyperbol(a, b, d, ty_le=0.55):
    """Đồ thị y=(ax+b)/(x+d) kèm hai tiệm cận nét đứt."""
    x0, y0 = -d, a
    X0, X1 = min(x0 - 3.5, -1), max(x0 + 3.5, 1)
    Y0, Y1 = min(y0 - 3.5, -1), max(y0 + 3.5, 1)
    s = ["\\begin{tikzpicture}[scale=%s,>=stealth,font=\\footnotesize,line join=round,line cap=round]" % ty_le,
         "\\draw[->] (%g,0)--(%g,0) node[below left]{$x$};" % (X0, X1),
         "\\draw[->] (0,%g)--(0,%g) node[below left]{$y$};" % (Y0, Y1),
         "\\draw (0,0) node[below left]{$O$};"]
    if x0 != 0:
        s.append("\\draw[dashed] (%g,%g)--(%g,%g);" % (x0, Y0, x0, Y1))
        s.append("\\draw (%g,0) node[%s]{$%s$};" % (x0, "below left" if y0 > 0 else "above left", L(x0)))
    if y0 != 0:
        s.append("\\draw[dashed] (%g,%g)--(%g,%g);" % (X0, y0, X1, y0))
        s.append("\\draw (0,%g) node[%s]{$%s$};" % (y0, "above left" if x0 > 0 else "above right", L(y0)))
    s.append("\\begin{scope}\\clip (%g,%g) rectangle (%g,%g);" % (X0, Y0, X1, Y1))
    bt = "(%g*\\x%+g)/(\\x%+g)" % (a, b, d)
    s.append("\\draw[thick,smooth,samples=100,domain=%g:%g] plot (\\x,{%s});" % (X0, x0 - 0.2, bt))
    s.append("\\draw[thick,smooth,samples=100,domain=%g:%g] plot (\\x,{%s});" % (x0 + 0.2, X1, bt))
    s.append("\\end{scope}")
    s.append("\\end{tikzpicture}")
    return "\n".join(s)


def xet_khoang(f, nghiem, u, v):
    """+1 nếu f đồng biến trên (u;v), -1 nếu nghịch biến, 0 nếu không đơn điệu."""
    if any(_so(u) < x < _so(v) for x in nghiem):
        return 0
    if u == "-inf" and v == "+inf":
        m = 0
    elif u == "-inf":
        m = Fraction(v) - 1
    elif v == "+inf":
        m = Fraction(u) + 1
    else:
        m = (Fraction(u) + Fraction(v)) / 2
    return 1 if f.dh()(m) > 0 else -1


def nhieu_khoang(r, marks, dau, Y, muon):
    """Đáp án + nhiễu cho câu 'đồng biến/nghịch biến trên khoảng nào'."""
    ks = [(marks[i], marks[i + 1]) for i in range(len(marks) - 1)]
    dung = [k for k, d in zip(ks, dau) if d == muon]
    if not dung:
        raise Lai()
    i = r.chon([ks.index(k) for k in dung])
    k = ks[i]
    sai = [x for x, d in zip(ks, dau) if d != muon]
    sai.append(tuple(sorted([Y[i], Y[i + 1]], key=_so)))
    sai += [(marks[j], marks[j + 2]) for j in range(len(marks) - 2)]
    sai.append(("-inf", "+inf"))
    # bỏ nhiễu vô tình cũng đúng (nằm trọn trong một khoảng có dấu cần tìm)
    sai = [x for x in sai if not any(_so(u) <= _so(x[0]) and _so(x[1]) <= _so(v) for u, v in dung)]
    sai = [kh(*x) for x in sai]
    return kh(*k), r.tron(sai[:2]) + sai[2:]


def lech(r, x, buoc=(-2, -1, 1, 2)):
    return x + r.chon(buoc)


# ================================================================ BÀI 1 — ĐƠN ĐIỆU
@dang("2D1-1-1", muc="N", loai="tn", ten="Khoảng đơn điệu của hàm bậc ba")
def don_dieu_bac3(r):
    f, p, q, a = bac3(r)
    muon = r.chon("+-")
    dau = dau_f(f, [p, q])
    dung, sai = nhieu_khoang(r, ["-inf", p, q, "+inf"], dau, moc_gia_tri(f, [p, q]), muon)
    de = T(r"Hàm số $@f$ @v trên khoảng nào dưới đây?", f=ys(f), v="đồng biến" if muon == "+" else "nghịch biến")
    lg = giai_dh(f, [p, q]) + "\n" + bbt_da_thuc(f, [p, q], "y", "y'")[0] + "\n" + T(r"Vậy hàm số @v trên khoảng $@k$.", v="đồng biến" if muon == "+" else "nghịch biến", k=dung)
    return TN(de, dung, sai, lg)


@dang("2D1-1-1", muc="H", loai="tn", ten="Khoảng đơn điệu của hàm trùng phương")
def don_dieu_trung_phuong(r):
    f, ng_, a = trung_phuong(r)
    muon = r.chon("+-")
    dau = dau_f(f, ng_)
    dung, sai = nhieu_khoang(r, ["-inf"] + ng_ + ["+inf"], dau, moc_gia_tri(f, ng_), muon)
    de = T(r"Hàm số $@f$ @v trên khoảng nào dưới đây?", f=ys(f), v="đồng biến" if muon == "+" else "nghịch biến")
    lg = giai_dh(f, ng_) + "\n" + bbt_da_thuc(f, ng_, "y", "y'")[0] + "\n" + T(r"Vậy hàm số @v trên khoảng $@k$.", v="đồng biến" if muon == "+" else "nghịch biến", k=dung)
    return TN(de, dung, sai, lg)


@dang("2D1-1-1", muc="H", loai="tn", ten="Tính đơn điệu của hàm phân thức bậc nhất")
def don_dieu_phan_thuc(r):
    a, b = r.so(-4, 4, khac0=True), r.so(-6, 6)
    d = r.so(-4, 4, khac0=True)
    D = a * d - b
    if D == 0:
        raise Lai()
    hai = T(r"các khoảng $@u$ và $@v$", u=kh("-inf", -d), v=kh(-d, "+inf"))
    pa = {"db": "Hàm số đồng biến trên " + hai, "nb": "Hàm số nghịch biến trên " + hai,
          "dbR": T(r"Hàm số đồng biến trên $\mathbb{R}\setminus\{@x\}$", x=-d), "nbR": T(r"Hàm số nghịch biến trên $\mathbb{R}$")}
    dung = pa["db"] if D > 0 else pa["nb"]
    sai = [pa[k] for k in ("nb", "db", "dbR", "nbR") if pa[k] != dung]
    de = T(r"Cho hàm số $y=@f$. Khẳng định nào sau đây đúng?", f=phan_thuc(a, b, 1, d))
    lg = T(r"Tập xác định $D=\mathbb{R}\setminus\{@x\}$. Ta có $y'=\dfrac{@D}{@m^2}$ @s $0$ với mọi $x\ne @x$. Do đó @k.",
           x=-d, D=D, m="(" + DT([d, 1]).tex() + ")", s=">" if D > 0 else "<", k=dung[0].lower() + dung[1:])
    return TN(de, dung, sai, lg, bao=False)


@dang("2D1-1-1", muc="V", loai="ds", ten="Đúng/Sai: khảo sát tính đơn điệu hàm bậc ba")
def ds_don_dieu(r):
    f, p, q, a = bac3(r)
    fp = f.dh()
    y = []
    if r.dung():
        y.append((T(r"$f'(x)=@d$", d=fp.tex()), True, T(r"$f'(x)=@d$.", d=fp.tex())))
    else:
        sai = DT([fp.hs[0], -fp.hs[1], fp.hs[2]]) if fp.hs[1] != 0 else DT([-fp.hs[0], fp.hs[1], fp.hs[2]])
        y.append((T(r"$f'(x)=@d$", d=sai.tex()), False, T(r"$f'(x)=@d$.", d=fp.tex())))
    marks = ["-inf", p, q, "+inf"]
    for u, v in r.chon_k([("-inf", p), (p, q), (q, "+inf"), (p - 1, p + 1), (q, q + 2), ("-inf", q)], 2):
        muon = r.chon([1, -1])
        x = xet_khoang(f, [p, q], u, v)
        nd = T(r"Hàm số @v trên khoảng $@k$", v="đồng biến" if muon > 0 else "nghịch biến", k=kh(u, v))
        if x == 0:
            gt = T(r"Trên $@k$, $f'(x)$ đổi dấu nên hàm số không đơn điệu trên khoảng này.", k=kh(u, v))
        else:
            gt = T(r"$f'(x)@s 0$ với mọi $x\in @k$ nên hàm số @v trên khoảng này.", s=">" if x > 0 else "<", k=kh(u, v), v="đồng biến" if x > 0 else "nghịch biến")
        y.append((nd, x == muon, gt))
    x1, x2 = q + 1, q + 2
    so = r.chon(["<", ">"])
    dung = (f(x1) < f(x2)) == (so == "<")
    y.append((T(r"$f(@a)@s f(@b)$", a=x1, b=x2, s=so), dung,
              T(r"Hàm số @v trên $@k$ nên $f(@a)@s f(@b)$ (cụ thể $f(@a)=@u$, $f(@b)=@w$).", v="đồng biến" if a > 0 else "nghịch biến", k=kh(q, "+inf"),
                a=x1, b=x2, s="<" if f(x1) < f(x2) else ">", u=f(x1), w=f(x2))))
    if len({c for c, _, _ in y}) < 4:
        raise Lai()
    de = T(r"Cho hàm số $f(x)=@f$.", f=f.tex())
    return DS(de, y, giai_dh(f, [p, q]).replace("y'", "f'(x)") + "\n" + bbt_da_thuc(f, [p, q])[0])


@dang("2D1-1-2", muc="N", loai="tn", ten="Khoảng đơn điệu dựa vào bảng biến thiên")
def don_dieu_bbt(r):
    if r.dung(0.6):
        f, p, q, a = bac3(r)
        ng_ = [p, q]
    else:
        f, ng_, a = trung_phuong(r)
    muon = r.chon("+-")
    bang, dau = bbt_da_thuc(f, ng_)
    dung, sai = nhieu_khoang(r, ["-inf"] + ng_ + ["+inf"], dau, moc_gia_tri(f, ng_), muon)
    de = "Cho hàm số $y=f(x)$ có bảng biến thiên như sau\n" + bang + "\n" + T(r"Hàm số đã cho @v trên khoảng nào dưới đây?", v="đồng biến" if muon == "+" else "nghịch biến")
    lg = T(r"Dựa vào bảng biến thiên, $f'(x)@s 0$ trên khoảng $@k$ nên hàm số @v trên khoảng $@k$. Chú ý: khoảng đơn điệu được đọc ở hàng $x$, không phải hàng $f(x)$.",
           s=">" if muon == "+" else "<", k=dung, v="đồng biến" if muon == "+" else "nghịch biến")
    return TN(de, dung, sai, lg)


@dang("2D1-1-2", muc="H", loai="tn", ten="Khoảng đơn điệu dựa vào đồ thị")
def don_dieu_do_thi(r):
    f, p, q, a = bac3(r, gan=True, lo=-2, hi=0)
    muon = r.chon("+-")
    dung, sai = nhieu_khoang(r, ["-inf", p, q, "+inf"], dau_f(f, [p, q]), moc_gia_tri(f, [p, q]), muon)
    de = canh_hinh(T(r"Cho hàm số bậc ba $y=f(x)$ có đồ thị là đường cong trong hình bên. Hàm số đã cho @v trên khoảng nào dưới đây?",
                     v="đồng biến" if muon == "+" else "nghịch biến"), ve_bac(f, [p, q]))
    lg = T(r"Từ đồ thị, trên khoảng $@k$ đồ thị đi @h từ trái sang phải nên hàm số @v trên khoảng đó.",
           k=dung, h="lên" if muon == "+" else "xuống", v="đồng biến" if muon == "+" else "nghịch biến")
    return TN(de, dung, sai, lg)


@dang("2D1-1-3", muc="H", loai="tln", ten="Số giá trị nguyên của m để hàm bậc ba đơn điệu trên R")
def m_don_dieu_R(r):
    k = r.so(1, 40)
    s = math.isqrt(k)
    kieu = r.chon([0, 1, 2])
    c = r.so(-5, 5)
    if kieu == 0:
        f = T(r"y=\dfrac{1}{3}x^3-mx^2@k@c", k=hx(k, "x"), c=_hs(c))
        fp, vb = "x^2-2mx+@k", "đồng biến"
    elif kieu == 1:
        f = T(r"y=-\dfrac{1}{3}x^3+mx^2@k@c", k=hx(-k, "x"), c=_hs(c))
        fp, vb = "-x^2+2mx-@k", "nghịch biến"
    else:
        f = T(r"y=x^3-3mx^2+@k x@c", k=3 * k, c=_hs(c))
        fp, vb = "3\\left(x^2-2mx+@k\\right)", "đồng biến"
    f = f
    dem = 2 * s + 1
    de = T(r"Có bao nhiêu giá trị nguyên của tham số $m$ để hàm số $@f$ @v trên $\mathbb{R}$?", f=f, v=vb)
    lg = T(r"$y'=@fp$. Hàm số @v trên $\mathbb{R}$ khi và chỉ khi $\Delta'=m^2-@k\le 0\Leftrightarrow -\sqrt{@k}\le m\le \sqrt{@k}$.\\ Các giá trị nguyên: $m\in\{-@s;\ldots;@s\}$, có $@d$ giá trị.",
           fp=T(fp, k=k), v=vb, k=k, s=s, d=dem).replace("{-0;\\ldots;0}", "{0}")
    return TLN(de, dem, lg)


def _hs(c):
    """Hằng số cộng vào cuối biểu thức: +3, -2, ''."""
    return "" if c == 0 else ("+%d" % c if c > 0 else "%d" % c)


def hx(c, bien, dau=True):
    """Hạng tử có dấu: +3x, -x, '' (c=0). dau=False: không thêm '+' ở đầu."""
    return "" if c == 0 else to_hop([(c, bien)], dau_cong_dau=dau)


@dang("2D1-1-3", muc="V", loai="tln", ten="Tìm m để hàm phân thức đơn điệu trên khoảng")
def m_don_dieu_phan_thuc(r):
    b = r.so(-6, 6)
    k = r.so(-5, 5)
    Lm = r.chon([10, 10, 20])
    db = r.dung()
    ok = [m for m in range(-Lm, Lm + 1) if ((m - b > 0) if db else (m - b < 0)) and -m <= k]
    if not ok:
        raise Lai()
    de = T(r"Có bao nhiêu giá trị nguyên của tham số $m\in[-@L;@L]$ để hàm số $y=\dfrac{@t}{x+m}$ @v trên khoảng $@kk$?",
           L=Lm, t=DT([b, 1]).tex(), v="đồng biến" if db else "nghịch biến", kk=kh(k, "+inf"))
    lg = T(r"Điều kiện $x\ne -m$; $y'=\dfrac{m@b}{(x+m)^2}$. Hàm số @v trên $@kk$ khi và chỉ khi $\heva{&m@b @s 0\\&-m\notin @kk}\Leftrightarrow\heva{&m @s @c\\&m\ge @mk}$.\\ Kết hợp $m\in[-@L;@L]$, $m$ nguyên: có $@n$ giá trị.",
           b=_hs(-b), v="đồng biến" if db else "nghịch biến", kk=kh(k, "+inf"), s=">" if db else "<", c=b, mk=-k, L=Lm, n=len(ok))
    return TLN(de, len(ok), lg)


@dang("2D1-1-4", muc="V", loai="tln", ten="Dùng tính đơn điệu giải bất phương trình")
def bpt_don_dieu(r):
    k, c = r.so(1, 6), r.so(-5, 5)
    p = r.chon([2, 3, -1, -2])
    q, t = r.so(-6, 6), r.so(-6, 6)
    so = r.chon(["\\le", "\\ge", "<", ">"])
    u, v = DT([q, p]), DT([t, 1])
    ss = {"\\le": lambda a, b: a <= b, "\\ge": lambda a, b: a >= b, "<": lambda a, b: a < b, ">": lambda a, b: a > b}[so]
    dem = sum(1 for x in range(-10, 11) if ss(u(x), v(x)))
    if dem in (0, 21):
        raise Lai()
    de = T(r"Cho hàm số $f(x)=x^3@k@c$. Có bao nhiêu số nguyên $x\in[-10;10]$ thoả mãn $f\left(@u\right)@s f\left(@v\right)$?",
           k=hx(k, "x"), c=_hs(c), u=u.tex(), v=v.tex(), s=so)
    lg = T(r"$f'(x)=3x^2+@k>0$ với mọi $x$ nên $f$ đồng biến trên $\mathbb{R}$. Do đó bất phương trình $\Leftrightarrow @u @s @v$.\\ Đếm các số nguyên $x\in[-10;10]$ thoả mãn, được $@n$ số.",
           k=k, u=u.tex(), v=v.tex(), s=so, n=dem)
    return TLN(de, dem, lg)


@dang("2D1-1-5", muc="V", loai="tln", ten="Thực tế: khoảng thời gian đại lượng tăng")
def thuc_te_don_dieu(r):
    if r.dung():
        k, a = r.so(2, 9), r.chon([10, 20, 30, 40, 50])
        de = T(r"Nồng độ thuốc trong máu của một bệnh nhân sau $t$ giờ tiêm được cho bởi $C(t)=\dfrac{@a t}{t^2+@k2}$ (mg/l), $t\ge 0$. Sau bao nhiêu giờ kể từ lúc tiêm thì nồng độ thuốc bắt đầu giảm?",
               a=a, k2=k * k)
        lg = T(r"$C'(t)=\dfrac{@a\left(@k2-t^2\right)}{\left(t^2+@k2\right)^2}$; $C'(t)>0\Leftrightarrow 0\le t<@k$ và $C'(t)<0$ khi $t>@k$.\\ Vậy nồng độ thuốc tăng trên $(0;@k)$ và bắt đầu giảm sau $@k$ giờ.",
               a=a, k2=k * k, k=k)
        return TLN(de, k, lg)
    k, c = r.so(3, 15), r.chon([100, 200, 500, 1000])
    de = T(r"Số lượng vi khuẩn trong một môi trường nuôi cấy sau $t$ giờ là $N(t)=@c+@b t^2-t^3$ ($0\le t\le @T$). Biết $N(t)$ tăng trên khoảng $(0;a)$ và giảm trên khoảng $(a;@T)$. Tìm $a$.",
           c=c, b=3 * k, T=3 * k)
    lg = T(r"$N'(t)=@b t-3t^2=3t(@k2-t)$; $N'(t)>0\Leftrightarrow 0<t<@k2$. Vậy $a=@k2$.", b=6 * k, k2=2 * k)
    return TLN(de, 2 * k, lg)


# ================================================================ BÀI 2 — CỰC TRỊ
@dang("2D1-2-1", muc="N", loai="tn", ten="Điểm cực trị, giá trị cực trị của hàm bậc ba")
def cuc_tri_bac3(r):
    f, p, q, a = bac3(r)
    xd, xt = cd_ct(p, q, a)
    kieu = r.chon([0, 1, 2, 3])
    if kieu == 0:
        hoi, dung, sai = "Điểm cực đại của hàm số là", "x=%d" % xd, ["x=%d" % xt, "x=" + L(f(xd)), "x=%d" % -xd, "x=" + L(f(xt))]
    elif kieu == 1:
        hoi, dung, sai = "Điểm cực tiểu của hàm số là", "x=%d" % xt, ["x=%d" % xd, "x=" + L(f(xt)), "x=%d" % -xt, "x=" + L(f(xd))]
    elif kieu == 2:
        hoi, dung, sai = "Giá trị cực đại của hàm số là", L(f(xd)), [L(f(xt)), L(xd), L(-f(xd)), L(xt)]
    else:
        hoi, dung, sai = "Giá trị cực tiểu của hàm số là", L(f(xt)), [L(f(xd)), L(xt), L(-f(xt)), L(xd)]
    de = T(r"Cho hàm số $@f$. @h", f=ys(f), h=hoi)
    lg = giai_dh(f, [p, q]) + "\n" + bbt_da_thuc(f, [p, q], "y", "y'")[0] + "\n" + T(
        r"Hàm số đạt cực đại tại $x=@a$, $y_{\text{CĐ}}=@b$; đạt cực tiểu tại $x=@c$, $y_{\text{CT}}=@d$.", a=xd, b=f(xd), c=xt, d=f(xt))
    return TN(de, dung, sai, lg)


@dang("2D1-2-1", muc="H", loai="tln", ten="Tính biểu thức của các giá trị cực trị")
def gia_tri_cuc_tri(r):
    f, p, q, a = bac3(r, a=r.chon([1, -1, 2]), lo=-3, hi=1)
    xd, xt = cd_ct(p, q, a)
    kieu = r.chon([0, 1, 2])
    bt, kq = [("y_{\\text{CĐ}}-y_{\\text{CT}}", f(xd) - f(xt)), ("y_{\\text{CĐ}}+y_{\\text{CT}}", f(xd) + f(xt)), ("2y_{\\text{CĐ}}-y_{\\text{CT}}", 2 * f(xd) - f(xt))][kieu]
    de = T(r"Cho hàm số $@f$ có giá trị cực đại $y_{\text{CĐ}}$ và giá trị cực tiểu $y_{\text{CT}}$. Tính $@b$.", f=ys(f), b=bt)
    lg = giai_dh(f, [p, q]) + "\n" + T(r"Lập bảng biến thiên: $y_{\text{CĐ}}=y(@a)=@b$, $y_{\text{CT}}=y(@c)=@d$. Vậy $@e=@k$.", a=xd, b=f(xd), c=xt, d=f(xt), e=bt, k=kq)
    return TLN(de, kq, lg)


@dang("2D1-2-1", muc="H", loai="tn", ten="Số điểm cực trị khi biết f'(x) dạng tích")
def so_cuc_tri_fp(r):
    goc = sorted(r.chon_k(range(-4, 5), 3))
    mu = [r.chon([1, 1, 2, 3, 4]) for _ in goc]
    if r.dung(0.3):
        goc, mu = goc[:2], mu[:2]
    thua = []
    for x, m in zip(goc, mu):
        s = "x" if x == 0 else "(" + DT([-x, 1]).tex() + ")"
        thua.append(s + ("" if m == 1 else "^%d" % m))
    dem = sum(1 for m in mu if m % 2)
    de = T(r"Cho hàm số $f(x)$ có đạo hàm $f'(x)=@t$ với mọi $x\in\mathbb{R}$. Số điểm cực trị của hàm số đã cho là", t="".join(thua))
    lg = T(r"$f'(x)=0$ có các nghiệm @n. $f'(x)$ chỉ đổi dấu khi đi qua nghiệm bội lẻ, nên hàm số có $@d$ điểm cực trị.",
           n=", ".join("$x=%d$ (bội $%d$)" % (x, m) for x, m in zip(goc, mu)), d=dem)
    return TN(de, dem, [x for x in [len(goc), dem + 1, dem - 1, len(goc) - 1, 0, 1, 2, 3, 4] if x >= 0 and x != dem], lg)


@dang("2D1-2-1", muc="V", loai="ds", ten="Đúng/Sai: cực trị hàm bậc ba")
def ds_cuc_tri(r):
    f, p, q, a = bac3(r)
    xd, xt = cd_ct(p, q, a)
    y = []
    d1 = r.dung()
    y.append((T(r"Hàm số đạt cực đại tại $x=@x$", x=xd if d1 else xt), d1, T(r"Hàm số đạt cực đại tại $x=@x$.", x=xd)))
    d2 = r.dung()
    gt = f(xt) if d2 else lech(r, f(xt))
    y.append((T(r"Giá trị cực tiểu của hàm số bằng $@g$", g=gt), d2, T(r"$y_{\text{CT}}=f(@x)=@g$.", x=xt, g=f(xt))))
    tich = f(p) * f(q)
    hai_phia = tich < 0
    if r.dung():
        y.append(("Hai điểm cực trị của đồ thị hàm số nằm về hai phía của trục hoành", hai_phia,
                  T(r"$y_{\text{CĐ}}\cdot y_{\text{CT}}=@a\cdot @b @s 0$.", a=ng(f(xd)), b=ng(f(xt)), s="<" if tich < 0 else (">" if tich > 0 else "="))))
    else:
        tong = p + q
        d3 = r.dung()
        y.append((T(r"Tổng hai điểm cực trị của hàm số bằng $@t$", t=tong if d3 else tong + r.chon([1, -1, 2])), d3, T(r"$x_1+x_2=@p+@q=@t$.", p=p, q=ng(q), t=tong)))
    # đường thẳng qua hai điểm cực trị: hệ số góc
    kg = Fraction(f(q) - f(p), q - p)
    d4 = r.dung()
    y.append((T(r"Đường thẳng đi qua hai điểm cực trị của đồ thị có hệ số góc bằng $@k$", k=kg if d4 else -kg if kg != 0 else 1), d4,
              T(r"Hai điểm cực trị $A(@p;@fp)$, $B(@q;@fq)$, hệ số góc $k=\dfrac{@fq-@n}{@q-@m}=@k$.", p=p, fp=f(p), q=q, fq=f(q), n=ng(f(p)), m=ng(p), k=kg)))
    if not d4 and kg == 0:
        raise Lai()
    de = T(r"Cho hàm số $f(x)=@f$.", f=f.tex())
    return DS(de, y, giai_dh(f, [p, q]).replace("y'", "f'(x)") + "\n" + bbt_da_thuc(f, [p, q])[0])


@dang("2D1-2-2", muc="N", loai="tn", ten="Cực trị dựa vào bảng biến thiên")
def cuc_tri_bbt(r):
    if r.dung(0.6):
        f, p, q, a = bac3(r)
        ng_ = [p, q]
    else:
        f, ng_, a = trung_phuong(r)
    bang, dau = bbt_da_thuc(f, ng_)
    cd = [x for i, x in enumerate(ng_) if dau[i] == "+" and dau[i + 1] == "-"]
    ct = [x for i, x in enumerate(ng_) if dau[i] == "-" and dau[i + 1] == "+"]
    kieu = r.chon([0, 1, 2])
    if kieu == 0:
        x = r.chon(cd)
        hoi, dung = "Giá trị cực đại của hàm số đã cho bằng", L(f(x))
        sai = [L(x)] + [L(f(t)) for t in ct] + [L(t) for t in ct] + [L(-f(x))]
    elif kieu == 1:
        x = r.chon(ct)
        hoi, dung = "Hàm số đã cho đạt cực tiểu tại", "x=" + L(x)
        sai = ["x=" + L(f(x))] + ["x=" + L(t) for t in cd] + ["x=" + L(f(t)) for t in cd] + ["x=" + L(-x)]
    else:
        x = r.chon(ct)
        hoi, dung = "Điểm cực tiểu của đồ thị hàm số đã cho là", td(x, f(x))
        sai = [td(f(x), x)] + [td(t, f(t)) for t in cd] + [td(x, -f(x)), td(-x, f(x))]
    de = "Cho hàm số $y=f(x)$ có bảng biến thiên như sau\n" + bang + "\n" + hoi
    lg = T(r"Dựa vào bảng biến thiên: hàm số đạt cực đại tại @a và đạt cực tiểu tại @b.",
           a=", ".join("$x=%s$ ($y_{\\text{CĐ}}=%s$)" % (L(t), L(f(t))) for t in cd), b=", ".join("$x=%s$ ($y_{\\text{CT}}=%s$)" % (L(t), L(f(t))) for t in ct))
    return TN(de, dung, sai, lg)


@dang("2D1-2-2", muc="H", loai="tn", ten="Cực trị dựa vào đồ thị")
def cuc_tri_do_thi(r):
    f, p, q, a = bac3(r, gan=True, lo=-2, hi=0)
    xd, xt = cd_ct(p, q, a)
    if r.dung():
        hoi, dung, sai = "Điểm cực đại của đồ thị hàm số là", td(xd, f(xd)), [td(f(xd), xd), td(xt, f(xt)), td(xd, f(xt)), td(xt, f(xd))]
    else:
        hoi, dung, sai = "Giá trị cực tiểu của hàm số là", L(f(xt)), [L(xt), L(f(xd)), L(xd), L(-f(xt))]
    de = canh_hinh("Cho hàm số bậc ba $y=f(x)$ có đồ thị như hình bên. " + hoi, ve_bac(f, [p, q]))
    lg = T(r"Từ đồ thị: hàm số đạt cực đại tại $x=@a$, $y_{\text{CĐ}}=@b$; đạt cực tiểu tại $x=@c$, $y_{\text{CT}}=@d$.", a=xd, b=f(xd), c=xt, d=f(xt))
    return TN(de, dung, sai, lg)


@dang("2D1-2-3", muc="H", loai="tn", ten="Tìm m để hàm bậc ba đạt cực trị tại x0")
def m_cuc_tri_x0(r):
    k = r.so(1, 3)
    x0 = r.so(-3, 3)
    c = r.so(-5, 5)
    ct = r.dung()
    m = x0 - k if ct else x0 + k
    m2 = x0 + k if ct else x0 - k
    de = T(r"Tìm giá trị thực của tham số $m$ để hàm số $y=\dfrac{1}{3}x^3-mx^2+\left(m^2-@k2\right)x@c$ đạt cực @v tại $x=@x$.",
           k2=k * k, c=_hs(c), v="tiểu" if ct else "đại", x=x0)
    dung = "$m=%d$" % m
    sai = ["$m=%d$" % m2, "$m=%d$ hoặc $m=%d$" % (min(m, m2), max(m, m2)), "$m=%d$" % -m, "$m=%d$" % -m2]
    lg = T(r"$y'=x^2-2mx+m^2-@k2$, $y''=2x-2m$.\\ $y'(@x)=0\Leftrightarrow (@x-m)^2=@k2\Leftrightarrow m=@a$ hoặc $m=@b$.\\ Hàm số đạt cực @v tại $x=@x$ cần thêm $y''(@x)=@h(@x-m)@s 0$, chỉ $m=@m$ thoả mãn.",
           k2=k * k, x=x0, a=x0 - k, b=x0 + k, v="tiểu" if ct else "đại", h=2, s=">" if ct else "<", m=m)
    lg = lg.replace("@", "")
    return TN(de, dung, sai, lg, bao=False)


@dang("2D1-2-4", muc="H", loai="tln", ten="Số m nguyên để hàm bậc ba có / không có cực trị")
def m_bac3_cuc_tri(r):
    k = r.so(1, 30)
    c = r.so(-5, 5)
    co = r.dung()
    Lm = r.chon([10, 10, 20])
    ok = [m for m in range(-Lm, Lm + 1) if (m * m > k) == co]
    if not ok:
        raise Lai()
    de = T(r"Có bao nhiêu giá trị nguyên của tham số $m\in[-@L;@L]$ để hàm số $y=x^3-3mx^2+@k x@c$ @v?",
           L=Lm, k=3 * k, c=_hs(c), v="có hai điểm cực trị" if co else "không có cực trị")
    lg = T(r"$y'=3\left(x^2-2mx+@k\right)$. Hàm số @v khi và chỉ khi $\Delta'=m^2-@k @s 0$.\\ Kết hợp $m\in[-@L;@L]$ nguyên: có $@n$ giá trị.",
           k=k, v="có hai cực trị" if co else "không có cực trị", s=">" if co else "\\le", L=Lm, n=len(ok))
    return TLN(de, len(ok), lg)


@dang("2D1-2-4", muc="V", loai="tln", ten="Cực trị bậc ba thoả hệ thức Vi-ét")
def cuc_tri_vieta(r):
    p = r.so(-3, 3, khac0=True)
    j = r.so(-8, p * p - 1)
    m = 3 * j
    S = 4 * p * p - 2 * j
    c = r.so(-5, 5)
    de = T(r"Biết hàm số $y=x^3@b x^2+mx@c$ có hai điểm cực trị $x_1$, $x_2$ thoả mãn $x_1^2+x_2^2=@S$. Giá trị của $m$ bằng",
           b=_hs(-3 * p), c=_hs(c), S=S)
    lg = T(r"$y'=3x^2@b x+m$. Có hai cực trị $\Leftrightarrow \Delta'=@p2-3m>0\Leftrightarrow m<@g$.\\ Vi-ét: $x_1+x_2=@s$, $x_1x_2=\dfrac{m}{3}$, nên $x_1^2+x_2^2=@s2-\dfrac{2m}{3}=@S\Leftrightarrow m=@m$ (thoả mãn).",
           b=_hs(-6 * p), p2=9 * p * p, g=3 * p * p, s=2 * p, s2=4 * p * p, S=S, m=m)
    return TLN(de, m, lg)


def so_ct_tp(a, b):
    if a == 0:
        return 1 if b != 0 else 0
    return 3 if a * b < 0 else 1


@dang("2D1-2-5", muc="H", loai="tln", ten="Số m nguyên để hàm trùng phương có 3 (hoặc 1) cực trị")
def m_trung_phuong(r):
    k = r.so(-6, 6)
    c = r.so(-5, 5)
    Lm = r.chon([10, 10, 20])
    kieu = r.dung()
    ba = r.dung()
    if kieu:
        bt = T(r"y=x^4-2(m@k)x^2@c", k=_hs(-k), c=_hs(c)).replace("(m)", "m")
        hs = lambda m: (1, -2 * (m - k))
    else:
        bt = T(r"y=(m@k)x^4+2x^2@c", k=_hs(-k), c=_hs(c)).replace("(m)", "m")
        hs = lambda m: (m - k, 2)
    ok = [m for m in range(-Lm, Lm + 1) if (so_ct_tp(*hs(m)) == 3) == ba]
    if not ok:
        raise Lai()
    de = T(r"Có bao nhiêu giá trị nguyên của tham số $m\in[-@L;@L]$ để hàm số $@f$ có @v?", L=Lm, f=bt, v="ba điểm cực trị" if ba else "đúng một điểm cực trị")
    lg = T(r"Hàm số $y=ax^4+bx^2+c$ có ba điểm cực trị $\Leftrightarrow ab<0$; có đúng một điểm cực trị $\Leftrightarrow ab\ge 0$ và $a^2+b^2>0$.\\ Áp dụng với $a=@a$, $b=@b$ và $m\in[-@L;@L]$ nguyên: có $@n$ giá trị.",
           a="1" if kieu else DT([-k, 1]).tex("m"), b=DT([2 * k, -2]).tex("m") if kieu else "2", L=Lm, n=len(ok))
    return TLN(de, len(ok), lg)


@dang("2D1-2-5", muc="V", loai="tln", ten="Ba điểm cực trị tạo tam giác đặc biệt")
def tam_giac_cuc_tri(r):
    c = r.so(-5, 5)
    kieu = r.chon([0, 1, 2])
    if kieu == 0:
        m = r.chon([2, 3])
        a = m ** 3
        de = T(r"Tìm giá trị của tham số $m$ để đồ thị hàm số $y=@a x^4-2mx^2@c$ có ba điểm cực trị tạo thành một tam giác vuông cân.", a=a, c=_hs(c))
        lg = T(r"$y'=4x\left(@a x^2-m\right)$; có ba cực trị $\Leftrightarrow m>0$. Ba điểm cực trị $A(0;@c)$, $B\left(-\sqrt{\tfrac{m}{@a}};@c-\tfrac{m^2}{@a}\right)$, $C\left(\sqrt{\tfrac{m}{@a}};@c-\tfrac{m^2}{@a}\right)$.\\ Tam giác $ABC$ cân tại $A$; vuông cân $\Leftrightarrow \dfrac{m^2}{@a}=\sqrt{\dfrac{m}{@a}}\Leftrightarrow m^3=@a\Leftrightarrow m=@m$.",
               a=a, c=c, m=m)
    elif kieu == 1:
        m = r.chon([3, 6])
        a = m ** 3 // 3
        de = T(r"Tìm giá trị của tham số $m$ để đồ thị hàm số $y=@a x^4-2mx^2@c$ có ba điểm cực trị tạo thành một tam giác đều.", a=a, c=_hs(c))
        lg = T(r"$y'=4x\left(@a x^2-m\right)$; có ba cực trị $\Leftrightarrow m>0$. Ba điểm cực trị $A(0;@c)$, $B,C\left(\pm\sqrt{\tfrac{m}{@a}};@c-\tfrac{m^2}{@a}\right)$.\\ Tam giác đều $\Leftrightarrow \dfrac{m^2}{@a}=\sqrt{3}\cdot\sqrt{\dfrac{m}{@a}}\Leftrightarrow m^3=@b\Leftrightarrow m=@m$.",
               a=a, c=c, b=3 * a, m=m)
    else:
        s = r.chon([1, 2, 3])
        m = s * s
        de = T(r"Tìm giá trị của tham số $m$ để đồ thị hàm số $y=x^4-2mx^2@c$ có ba điểm cực trị tạo thành một tam giác có diện tích bằng $@S$.", c=_hs(c), S=s ** 5)
        lg = T(r"$y'=4x\left(x^2-m\right)$; có ba cực trị $\Leftrightarrow m>0$. Ba điểm cực trị $A(0;@c)$, $B,C\left(\pm\sqrt{m};@c-m^2\right)$.\\ $S_{ABC}=\dfrac{1}{2}\cdot 2\sqrt{m}\cdot m^2=m^2\sqrt{m}=@S\Leftrightarrow m=@m$.", c=c, S=s ** 5, m=m)
    return TLN(de, m, lg)


@dang("2D1-2-6", muc="H", loai="tn", ten="Cực trị hàm phân thức bậc hai trên bậc nhất")
def cuc_tri_phan_thuc(r):
    rr, s, p = r.so(-3, 3), r.so(1, 3), r.so(-4, 4)
    q = s * s
    B, C = p - rr, q - p * rr
    xd, xt = rr - s, rr + s
    yd, yt = xd + p + Fraction(q, xd - rr), xt + p + Fraction(q, xt - rr)
    f = "\\dfrac{%s}{%s}" % (DT([C, B, 1]).tex(), DT([-rr, 1]).tex())
    if r.dung():
        hoi, dung, sai = "Hàm số đạt cực đại tại", "x=%d" % xd, ["x=%d" % xt, "x=%d" % rr, "x=%d" % -xd, "x=" + L(yd)]
    else:
        hoi, dung, sai = "Giá trị cực tiểu của hàm số bằng", L(yt), [L(yd), L(xt), L(-yt), L(yt + 1)]
    de = T(r"Cho hàm số $y=@f$. @h", f=f, h=hoi)
    lg = T(r"Tập xác định $D=\mathbb{R}\setminus\{@r\}$. Viết $y=@g+\dfrac{@q}{@m}$, $y'=1-\dfrac{@q}{\left(@m\right)^2}=0\Leftrightarrow x=@a\vee x=@b$.\\ Lập bảng biến thiên: hàm số đạt cực đại tại $x=@a$, $y_{\text{CĐ}}=@c$; đạt cực tiểu tại $x=@b$, $y_{\text{CT}}=@d$.",
           r=rr, g=DT([p, 1]).tex(), q=q, m=DT([-rr, 1]).tex(), a=xd, b=xt, c=yd, d=yt)
    return TN(de, dung, sai, lg)


@dang("2D1-2-7", muc="V", loai="tln", ten="Thực tế: lợi nhuận đạt cực đại")
def thuc_te_cuc_tri(r):
    p = r.so(1, 4)
    q = p + 2 * r.so(1, 3)
    P0 = DT.tu_nghiem([p, q], -3).nh()
    c = -P0(p) + r.chon([10, 20, 30, 50])     # lợi nhuận dương trên cả miền quanh hai cực trị
    P = P0 + c
    hoi_x = r.dung()
    kq = q if hoi_x else P(q)
    try:
        dap_so(kq)
    except Lai:
        hoi_x, kq = True, q
    de = T(r"Một xưởng sản xuất mỗi ngày $x$ tấn sản phẩm ($0<x<@M$) thì lợi nhuận thu được là $P(x)=@P$ (triệu đồng). @h",
           M=q + 3, P=P.tex(), h="Mỗi ngày xưởng cần sản xuất bao nhiêu tấn sản phẩm để lợi nhuận đạt cực đại?" if hoi_x else "Tính giá trị cực đại của lợi nhuận (triệu đồng).")
    lg = T(r"$P'(x)=@d=-3(x-@p)(x-@q)$. $P'(x)$ đổi dấu từ $+$ sang $-$ khi đi qua $x=@q$ nên $P$ đạt cực đại tại $x=@q$, $P(@q)=@v$.",
           d=P.dh().tex(), p=p, q=q, v=P(q))
    return TLN(de, kq, lg)


# ================================================================ BÀI 3 — GTLN, GTNN
def _doan(r, f, ng_):
    """Chọn đoạn [u;v] chứa ít nhất một điểm tới hạn."""
    x = r.chon(ng_)
    u = x - r.so(1, 2)
    v = x + r.so(1, 2)
    diem = [u, v] + [t for t in ng_ if u < t < v]
    return u, v, diem


@dang("2D1-3-1", muc="N", loai="tn", ten="GTLN, GTNN của hàm đa thức trên đoạn")
def gtln_doan(r):
    if r.dung(0.6):
        f, p, q, a = bac3(r)
        ng_ = [p, q]
    else:
        f, ng_, a = trung_phuong(r)
    u, v, diem = _doan(r, f, ng_)
    lon = r.dung()
    gt = {x: f(x) for x in diem}
    kq = max(gt.values()) if lon else min(gt.values())
    sai = [g for g in gt.values() if g != kq] + [f(t) for t in ng_ if not u < t < v] + [-kq, kq + 1]
    de = T(r"Giá trị @v của hàm số $f(x)=@f$ trên đoạn $[@u;@w]$ bằng", v="lớn nhất" if lon else "nhỏ nhất", f=f.tex(), u=u, w=v)
    lg = T(r"$f'(x)=@d$; trên $(@u;@w)$, $f'(x)=0\Leftrightarrow @n$.\\ Ta có @g. Vậy $\displaystyle\@{m}_{[@u;@w]}f(x)=@k$.",
           d=f.dh().tex(), u=u, w=v, n=" \\vee ".join("x=" + L(t) for t in diem[2:]), g=", ".join("$f(%s)=%s$" % (L(x), L(y)) for x, y in sorted(gt.items())),
           m="max" if lon else "min", k=kq)
    return TN(de, kq, sai, lg)


@dang("2D1-3-1", muc="H", loai="tln", ten="Tổng/hiệu GTLN và GTNN trên đoạn")
def tong_gtln_gtnn(r):
    if r.dung(0.6):
        f, p, q, a = bac3(r)
        ng_ = [p, q]
    else:
        f, ng_, a = trung_phuong(r)
    u, v, diem = _doan(r, f, ng_)
    gt = {x: f(x) for x in diem}
    M, m = max(gt.values()), min(gt.values())
    bt, kq = r.chon([("M+m", M + m), ("M-m", M - m), ("2M+m", 2 * M + m), ("M\\cdot m", M * m)])
    de = T(r"Gọi $M$, $m$ lần lượt là giá trị lớn nhất và giá trị nhỏ nhất của hàm số $y=@f$ trên đoạn $[@u;@w]$. Tính $@b$.", f=f.tex(), u=u, w=v, b=bt)
    lg = T(r"$y'=@d$; trên $(@u;@w)$, $y'=0\Leftrightarrow @n$. Ta có @g.\\ Suy ra $M=@M$, $m=@m$ và $@b=@k$.",
           d=f.dh().tex(), u=u, w=v, n=" \\vee ".join("x=" + L(t) for t in diem[2:]), g=", ".join("$y(%s)=%s$" % (L(x), L(y)) for x, y in sorted(gt.items())), M=M, m=m, b=bt, k=kq)
    return TLN(de, kq, lg)


@dang("2D1-3-1", muc="H", loai="tn", ten="GTLN, GTNN của hàm phân thức bậc nhất trên đoạn")
def gtln_phan_thuc(r):
    a, b, d = r.so(-3, 3, khac0=True), r.so(-6, 6), r.so(-3, 3, khac0=True)
    D = a * d - b
    if D == 0:
        raise Lai()
    u = r.so(-d + 1, -d + 3) if r.dung() else r.so(-d - 5, -d - 3)
    v = u + r.so(1, 3)
    if u <= -d <= v:
        raise Lai()
    g = lambda x: Fraction(a * x + b, x + d)
    lon = r.dung()
    kq = max(g(u), g(v)) if lon else min(g(u), g(v))
    khac = min(g(u), g(v)) if lon else max(g(u), g(v))
    de = T(r"Giá trị @v của hàm số $y=@f$ trên đoạn $[@u;@w]$ bằng", v="lớn nhất" if lon else "nhỏ nhất", f=phan_thuc(a, b, 1, d), u=u, w=v)
    lg = T(r"$y'=\dfrac{@D}{(@m)^2}@s 0$ với mọi $x\in[@u;@w]$ nên hàm số @h trên đoạn này.\\ $y(@u)=@a$, $y(@w)=@b$. Vậy giá trị @v bằng $@k$.",
           D=D, m=DT([d, 1]).tex(), s=">" if D > 0 else "<", u=u, w=v, h="đồng biến" if D > 0 else "nghịch biến", a=g(u), b=g(v), v="lớn nhất" if lon else "nhỏ nhất", k=kq)
    return TN(de, kq, [khac, a, -kq, g(u + v) if u + v != -d else kq + 1, kq + 1], lg)


@dang("2D1-3-1", muc="V", loai="ds", ten="Đúng/Sai: GTLN, GTNN trên đoạn")
def ds_gtln(r):
    f, p, q, a = bac3(r)
    u, v = p - r.so(1, 2), q + r.so(0, 2)
    diem = [u, v] + [t for t in (p, q) if u < t < v]
    gt = {x: f(x) for x in diem}
    M, m = max(gt.values()), min(gt.values())
    xM = [x for x in diem if gt[x] == M][0]
    y = []
    d1 = r.dung()
    sp, sq = (-p, -q) if {-p, -q} != {p, q} else (p + 1, q + 1)
    y.append((T(r"$f'(x)=0$ có hai nghiệm $x=@p$, $x=@q$", p=p if d1 else sp, q=q if d1 else sq), d1,
              T(r"$f'(x)=@d=0\Leftrightarrow x=@p\vee x=@q$.", d=f.dh().tex(), p=p, q=q)))
    d2 = r.dung()
    y.append((T(r"Giá trị lớn nhất của hàm số trên $[@u;@w]$ bằng $@M$", u=u, w=v, M=M if d2 else M + r.chon([1, 2, -1])), d2,
              T(r"@g nên $\max=@M$.", g=", ".join("$f(%s)=%s$" % (L(x), L(y_)) for x, y_ in sorted(gt.items())), M=M)))
    d3 = r.dung()
    y.append((T(r"Hàm số đạt giá trị lớn nhất trên $[@u;@w]$ tại $x=@x$", u=u, w=v, x=xM if d3 else r.chon([x for x in diem if x != xM])), d3,
              T(r"$f(@x)=@M$ là giá trị lớn nhất.", x=xM, M=M)))
    d4 = r.dung()
    y.append((T(r"$M+m=@k$, với $M$, $m$ là GTLN, GTNN của hàm số trên $[@u;@w]$", u=u, w=v, k=M + m if d4 else M + m + r.chon([1, -1, 2])), d4,
              T(r"$M=@M$, $m=@m$ nên $M+m=@k$.", M=M, m=m, k=M + m)))
    if len(set(gt.values())) < len(gt):
        raise Lai()
    return DS(T(r"Cho hàm số $f(x)=@f$ xét trên đoạn $[@u;@w]$.", f=f.tex(), u=u, w=v), y)


@dang("2D1-3-2", muc="H", loai="tn", ten="GTLN, GTNN trên khoảng")
def gtnn_khoang(r):
    kieu = r.chon([0, 0, 1, 2])
    if kieu == 0:
        a, x0 = r.so(1, 5), r.so(1, 6)
        b = a * x0 * x0
        am = r.dung(0.3)
        ax = "x" if a == 1 else "%dx" % a
        de = T(r"Giá trị @v của hàm số $y=@A+\dfrac{@b}{x}$ trên khoảng $@kk$ bằng", v="lớn nhất" if am else "nhỏ nhất", A=ax, b=b, kk=kh("-inf", 0) if am else kh(0, "+inf"))
        kq = -2 * a * x0 if am else 2 * a * x0
        lg = T(r"$y'=@a-\dfrac{@b}{x^2}=0\Leftrightarrow x=\pm @x$. Trên khoảng $@kk$, lập bảng biến thiên: hàm số đạt giá trị @v tại $x=@t$ và bằng $@g$.",
               a=a, b=b, x=x0, kk=kh("-inf", 0) if am else kh(0, "+inf"), v="lớn nhất" if am else "nhỏ nhất", t=-x0 if am else x0, g=kq)
        return TN(de, kq, r.tron([-kq, b + a, x0, a * x0, 0, kq + a, b]), lg)
    if kieu == 1:
        k = r.so(1, 5)
        c = r.so(-9, 9)
        de = T(r"Giá trị nhỏ nhất của hàm số $y=x^2+\dfrac{@b}{x}@c$ trên khoảng $(0;+\infty)$ bằng", b=2 * k ** 3, c="" if c == 0 else ("+%d" % c if c > 0 else "%d" % c))
        kq = 3 * k * k + c
        lg = T(r"$y'=2x-\dfrac{@b}{x^2}=\dfrac{2\left(x^3-@q\right)}{x^2}=0\Leftrightarrow x=@k$. Lập bảng biến thiên trên $(0;+\infty)$: $\min y=y(@k)=@g$.", b=2 * k ** 3, q=k ** 3, k=k, g=kq)
        return TN(de, kq, r.tron([k * k + 2 * k ** 3 + c, 2 * k * k + c, k, kq + 1, 3 * k * k, kq - 1]), lg)
    m = r.so(-5, 5)
    t = r.so(1, 6)
    b = t * t
    de = T(r"Giá trị nhỏ nhất của hàm số $y=x+\dfrac{@b}{@d}$ trên khoảng $@kk$ bằng", b=b, d=DT([-m, 1]).tex(), kk=kh(m, "+inf"))
    kq = m + 2 * t
    lg = T(r"$y'=1-\dfrac{@b}{@D^2}=0\Leftrightarrow x=@x$ (trên khoảng $@kk$). Lập bảng biến thiên: $\min y=y(@x)=@g$.",
           b=b, D="\\left(" + DT([-m, 1]).tex() + "\\right)", x=m + t, kk=kh(m, "+inf"), g=kq)
    return TN(de, kq, r.tron([m + t, 2 * t, kq + 1, m + b, 2 * t - m, kq - 1]), lg)


@dang("2D1-3-3", muc="V", loai="tln", ten="GTLN, GTNN dùng bất đẳng thức Cô-si")
def bdt_co_si(r):
    a = r.chon([1, 2, 3, 4])
    if r.dung():
        S = 2 * a * r.so(1, 10)
        kq = Fraction(S * S, 4 * a)
        de = T(r"Cho hai số thực dương $x$, $y$ thoả mãn $x@ay=@S$. Giá trị lớn nhất của biểu thức $P=xy$ bằng", ay=hx(a, "y"), S=S)
        lg = T(r"Theo bất đẳng thức Cô-si: $@S=x@ay\ge 2\sqrt{@axy}$ nên $xy\le\dfrac{@S2}{@a4}=@k$.\\ Dấu bằng khi $x=@by=@h$. Vậy $\max P=@k$.",
               S=S, ay=hx(a, "y"), axy=hx(a, "xy", False), by=hx(a, "y", False), S2=S * S, a4=4 * a, k=kq, h=S // 2)
        return TLN(de, kq, lg)
    t = r.so(1, 8)
    P = t * t * a
    ax = hx(a, "x", False)
    de = T(r"Cho hai số thực dương $x$, $y$ thoả mãn $xy=@P$. Giá trị nhỏ nhất của biểu thức $Q=@ax+y$ bằng", P=P, ax=ax)
    lg = T(r"Theo bất đẳng thức Cô-si: $Q=@ax+y\ge 2\sqrt{@axy}=2\sqrt{@aP}=@k$.\\ Dấu bằng khi $@ax=y=@h$. Vậy $\min Q=@k$.", ax=ax, axy=hx(a, "xy", False), aP=a * P, k=2 * a * t, h=a * t)
    return TLN(de, 2 * a * t, lg)


@dang("2D1-3-4", muc="V", loai="tln", ten="Tìm m để phương trình / bất phương trình có nghiệm trên đoạn")
def m_co_nghiem_doan(r):
    f, p, q, a = bac3(r)
    u, v, diem = _doan(r, f, [p, q])
    gt = [f(x) for x in diem]
    M, m = max(gt), min(gt)
    if r.dung():
        kq = M - m + 1
        de = T(r"Có bao nhiêu giá trị nguyên của tham số $m$ để phương trình $@f=m$ có nghiệm thuộc đoạn $[@u;@w]$?", f=f.tex(), u=u, w=v)
        lg = T(r"Xét $f(x)=@f$ trên $[@u;@w]$: @g nên $\min f=@m$, $\max f=@M$.\\ Phương trình có nghiệm trên đoạn $\Leftrightarrow @m\le m\le @M$, có $@k$ giá trị nguyên.",
               f=f.tex(), u=u, w=v, g=", ".join("$f(%s)=%s$" % (L(x), L(f(x))) for x in sorted(diem)), m=m, M=M, k=kq)
        return TLN(de, kq, lg)
    Lm = 20
    kq = sum(1 for t in range(-Lm, Lm + 1) if t <= m)
    if kq < 2 or kq == 2 * Lm + 1:
        raise Lai()
    de = T(r"Có bao nhiêu giá trị nguyên của tham số $m\in[-@L;@L]$ để bất phương trình $@f\ge m$ nghiệm đúng với mọi $x\in[@u;@w]$?", L=Lm, f=f.tex(), u=u, w=v)
    lg = T(r"Bất phương trình nghiệm đúng với mọi $x\in[@u;@w]$ $\Leftrightarrow m\le\displaystyle\min_{[@u;@w]}f(x)$. Ta có @g nên $\min f=@m$.\\ Vậy $-@L\le m\le @m$, có $@k$ giá trị nguyên.",
           u=u, w=v, g=", ".join("$f(%s)=%s$" % (L(x), L(f(x))) for x in sorted(diem)), m=m, L=Lm, k=kq)
    return TLN(de, kq, lg)


@dang("2D1-3-5", muc="V", loai="tln", ten="GTLN, GTNN biểu thức hai biến (đặt ẩn phụ)")
def nhieu_bien(r):
    s = r.chon([2, 4, 6])
    tmax = Fraction(s * s, 4)
    if r.dung():
        k = r.chon([0, 1, 3, 4, 5])
        P = lambda t: s * s + (k - 2) * t
        lon = r.dung()
        kq = max(P(0), P(tmax)) if lon else min(P(0), P(tmax))
        de = T(r"Cho hai số thực không âm $x$, $y$ thoả mãn $x+y=@s$. Giá trị @v của biểu thức $P=x^2+y^2@k$ bằng", s=s, v="lớn nhất" if lon else "nhỏ nhất", k=hx(k, "xy"))
        lg = T(r"Đặt $t=xy$, ta có $0\le t\le\dfrac{(x+y)^2}{4}=@T$. Khi đó $P=(x+y)^2-2xy@k=@s2@h$, là hàm bậc nhất của $t$ trên $[0;@T]$.\\ $P(0)=@a$, $P(@T)=@b$. Vậy giá trị @v bằng $@c$.",
               T=tmax, k=hx(k, "xy"), s2=s * s, h=hx(k - 2, "t"), a=P(0), b=P(tmax), v="lớn nhất" if lon else "nhỏ nhất", c=kq)
        return TLN(de, kq, lg)
    P = lambda t: t * t - 2 * t + s * s + 1
    lon = r.dung()
    cands = [0, tmax] + ([1] if 0 < 1 < tmax else [])
    kq = max(P(t) for t in cands) if lon else min(P(t) for t in cands)
    de = T(r"Cho hai số thực không âm $x$, $y$ thoả mãn $x+y=@s$. Giá trị @v của biểu thức $P=\left(x^2+1\right)\left(y^2+1\right)$ bằng", s=s, v="lớn nhất" if lon else "nhỏ nhất")
    lg = T(r"$P=x^2y^2+x^2+y^2+1=t^2-2t+@c$ với $t=xy\in[0;@T]$.\\ Xét $g(t)=t^2-2t+@c$ trên $[0;@T]$: $g'(t)=2t-2$; @g. Vậy giá trị @v bằng $@k$.",
           c=s * s + 1, T=tmax, g=", ".join("$g(%s)=%s$" % (L(t), L(P(t))) for t in sorted(set(cands))), v="lớn nhất" if lon else "nhỏ nhất", k=kq)
    return TLN(de, kq, lg)


# hộp từ tấm bìa chữ nhật a×b, cắt hình vuông cạnh x ở 4 góc, x nguyên
_HOP = [(a, b, x) for a in range(3, 61) for b in range(a, 61) for x in [Fraction((a + b) - math.isqrt(a * a - a * b + b * b), 6)]
        if math.isqrt(a * a - a * b + b * b) ** 2 == a * a - a * b + b * b and x.denominator == 1 and 0 < x < Fraction(a, 2) and a != b]


@dang("2D1-3-6", muc="V", loai="tln", ten="Thực tế: hộp không nắp thể tích lớn nhất")
def hop_khong_nap(r):
    if r.dung():
        k = r.so(1, 5)
        a = 6 * k
        hoi_x = r.dung()
        de = T(r"Từ một tấm bìa hình vuông cạnh $@a$ cm, người ta cắt bỏ bốn hình vuông bằng nhau ở bốn góc rồi gập lại thành một chiếc hộp không nắp. @h",
               a=a, h="Cạnh hình vuông bị cắt bằng bao nhiêu cm để thể tích hộp lớn nhất?" if hoi_x else "Thể tích lớn nhất của chiếc hộp bằng bao nhiêu cm$^3$?")
        lg = T(r"Gọi cạnh hình vuông cắt là $x$ ($0<x<@h$). $V(x)=x(@a-2x)^2$, $V'(x)=(@a-2x)(@a-6x)=0\Leftrightarrow x=@k$ (trên khoảng xét).\\ Lập bảng biến thiên: $V$ lớn nhất tại $x=@k$, $V_{\max}=@V$ cm$^3$.",
               h=a // 2, a=a, k=k, V=16 * k ** 3)
        return TLN(de, k if hoi_x else 16 * k ** 3, lg)
    a, b, x = r.chon(_HOP)
    V = x * (a - 2 * x) * (b - 2 * x)
    de = T(r"Từ một tấm tôn hình chữ nhật kích thước $@a$ cm $\times$ $@b$ cm, người ta cắt bỏ bốn hình vuông bằng nhau ở bốn góc rồi gò thành một chiếc thùng không nắp. Cạnh hình vuông bị cắt bằng bao nhiêu cm thì thể tích thùng lớn nhất?", a=a, b=b)
    lg = T(r"$V(x)=x(@a-2x)(@b-2x)$, $0<x<@h$. $V'(x)=12x^2-@c x+@d=0$ có nghiệm $x=@x$ thuộc khoảng xét và $V'$ đổi dấu từ $+$ sang $-$ tại đó.\\ Vậy $x=@x$ cm (khi đó $V=@V$ cm$^3$).",
           a=a, b=b, h=Fraction(a, 2), c=4 * (a + b), d=a * b, x=x, V=V)
    return TLN(de, x, lg)


@dang("2D1-3-6", muc="V", loai="tln", ten="Thực tế: rào đất, vận tốc lớn nhất")
def thuc_te_gtln(r):
    if r.dung():
        k = r.so(5, 60)
        Lr = 4 * k
        hoi_s = r.dung(0.7)
        de = T(r"Một người có $@L$ m lưới muốn rào một mảnh vườn hình chữ nhật dọc theo bờ sông (cạnh giáp bờ sông không cần rào). @h",
               L=Lr, h="Diện tích lớn nhất của mảnh vườn rào được bằng bao nhiêu m$^2$?" if hoi_s else "Cạnh vuông góc với bờ sông dài bao nhiêu mét thì diện tích mảnh vườn lớn nhất?")
        lg = T(r"Gọi cạnh vuông góc với bờ sông là $x$ (m), cạnh song song là $@L-2x$. $S(x)=x(@L-2x)$, $S'(x)=@L-4x=0\Leftrightarrow x=@k$.\\ $S_{\max}=S(@k)=@S$ m$^2$.",
               L=Lr, k=k, S=2 * k * k)
        return TLN(de, 2 * k * k if hoi_s else k, lg)
    p, q = r.so(2, 8), r.so(1, 30)
    Tm = p + r.so(2, 5)
    de = T(r"Một vật chuyển động theo quy luật $s(t)=-\dfrac{1}{3}t^3+@a t^2@q$, với $t$ (giây) là thời gian tính từ lúc bắt đầu chuyển động và $s$ (mét) là quãng đường đi được. Trong $@T$ giây đầu tiên, vận tốc lớn nhất của vật bằng bao nhiêu m/s?",
           a=p, q=hx(q, "t"), T=Tm)
    lg = T(r"$v(t)=s'(t)=-t^2+@b t+@q$, $v'(t)=-2t+@b=0\Leftrightarrow t=@p\in[0;@T]$.\\ $v(0)=@q$, $v(@p)=@v$, $v(@T)=@w$. Vậy vận tốc lớn nhất là $@v$ m/s.",
           b=2 * p, q=q, p=p, T=Tm, v=p * p + q, w=-Tm * Tm + 2 * p * Tm + q)
    return TLN(de, p * p + q, lg)


# ================================================================ BÀI 4 — TIỆM CẬN
@dang("2D1-4-1", muc="N", loai="tn", ten="Tiệm cận đứng, tiệm cận ngang của hàm phân thức bậc nhất")
def tiem_can(r):
    c = r.chon([1, 1, 2, -1])
    a, b, d = r.so(-5, 5, khac0=True), r.so(-6, 6), r.so(-5, 5, khac0=True)
    if a * d == b * c:
        raise Lai()
    xd, yn = Fraction(-d, c), Fraction(a, c)
    if r.dung():
        hoi, dung, sai = "Tiệm cận đứng của đồ thị hàm số", "x=" + L(xd), ["x=" + L(-xd), "y=" + L(yn), "x=" + L(yn), "y=" + L(xd)]
    else:
        hoi, dung, sai = "Tiệm cận ngang của đồ thị hàm số", "y=" + L(yn), ["y=" + L(-yn), "x=" + L(xd), "y=" + L(Fraction(b, d)), "y=" + L(xd), "x=" + L(yn)]
    de = T(r"@h $y=@f$ là đường thẳng", h=hoi, f=phan_thuc(a, b, c, d))
    lg = T(r"$\displaystyle\lim_{x\to\pm\infty}y=@y$ nên tiệm cận ngang là $y=@y$; $\displaystyle\lim_{x\to\left(@x\right)^{+}}y=\pm\infty$ nên tiệm cận đứng là $x=@x$.", y=yn, x=xd)
    return TN(de, dung, sai, lg)


@dang("2D1-4-1", muc="H", loai="tln", ten="Đếm số đường tiệm cận của hàm phân thức")
def so_tiem_can(r):
    r1, r2 = r.so(-4, 4), r.so(-4, 4)
    vo_nghiem = r.dung(0.15)
    mau = DT([r.so(1, 5), 0, 1]) if vo_nghiem else DT.tu_nghiem([r1, r2])
    bac_tu = r.chon([1, 1, 2, 2, 0])
    if bac_tu == 0:
        tu = DT([r.so(1, 5) * r.chon([1, -1])])
        goc_tu = []
    else:
        goc_tu = [r.chon([r1, r2, r.so(-4, 4)]) for _ in range(bac_tu)]
        tu = DT.tu_nghiem(goc_tu)
    # TCĐ: nghiệm của mẫu không bị triệt tiêu hết
    tcd = set()
    if not vo_nghiem:
        for x in {r1, r2}:
            bm = [r1, r2].count(x)
            bt = goc_tu.count(x)
            if bm > bt:
                tcd.add(x)
    tcn = 1 if tu.bac <= mau.bac else 0
    if not vo_nghiem and len(goc_tu) == 2 and sorted(goc_tu) == sorted([r1, r2]):
        raise Lai()
    kq = len(tcd) + tcn
    de = T(r"Tổng số đường tiệm cận đứng và tiệm cận ngang của đồ thị hàm số $y=\dfrac{@t}{@m}$ là", t=tu.tex(), m=mau.tex())
    ct = []
    if tcn:
        ct.append("$\\displaystyle\\lim_{x\\to\\pm\\infty}y=%s$ nên có một tiệm cận ngang $y=%s$" % (L(tu.hs[-1] if tu.bac == mau.bac else 0), L(tu.hs[-1] if tu.bac == mau.bac else 0)))
    if vo_nghiem:
        ct.append("mẫu số $%s>0$ với mọi $x$ nên không có tiệm cận đứng" % mau.tex())
    else:
        ct.append("mẫu số có nghiệm %s; sau khi rút gọn, các tiệm cận đứng là %s" % (
            ", ".join("$x=%d$" % x for x in sorted({r1, r2})), ", ".join("$x=%d$" % x for x in sorted(tcd)) or "không có"))
    lg = "Ta có " + "; ".join(ct) + T(r". Vậy đồ thị có $@k$ đường tiệm cận đứng và ngang.", k=kq)
    return TLN(de, kq, lg)


@dang("2D1-4-1", muc="V", loai="ds", ten="Đúng/Sai: tiệm cận và đồ thị hàm phân thức")
def ds_tiem_can(r):
    a, b, d = r.so(-4, 4, khac0=True), r.so(-6, 6), r.so(-4, 4, khac0=True)
    D = a * d - b
    if D == 0:
        raise Lai()
    y = []
    d1 = r.dung()
    y.append((T(r"Đồ thị hàm số có tiệm cận đứng là đường thẳng $x=@x$", x=-d if d1 else d), d1, T(r"$\displaystyle\lim_{x\to @n^{\pm}}y=\pm\infty$ nên tiệm cận đứng là $x=@x$.", n=ng(-d), x=-d)))
    d2 = r.dung()
    y.append((T(r"Đồ thị hàm số có tiệm cận ngang là đường thẳng $y=@y$", y=a if d2 else Fraction(b, d)), d2 or Fraction(b, d) == a, T(r"$\displaystyle\lim_{x\to\pm\infty}y=@y$ nên tiệm cận ngang là $y=@y$.", y=a)))
    d3 = r.dung()
    I = (-d, a)
    y.append((T(r"Giao điểm hai đường tiệm cận nằm trên đường thẳng $y=@k$", k=to_hop([(Fraction(a, -d) if d3 else Fraction(-a, -d), "x")])),
              d3, T(r"Giao điểm hai tiệm cận là $I(@x;@y)$.", x=-d, y=a)))
    d4 = r.dung()
    y.append((T(r"Hàm số @v trên mỗi khoảng xác định", v=("đồng biến" if D > 0 else "nghịch biến") if d4 else ("nghịch biến" if D > 0 else "đồng biến")), d4,
              T(r"$y'=\dfrac{@D}{(@m)^2}@s 0$.", D=D, m=DT([d, 1]).tex(), s=">" if D > 0 else "<")))
    return DS(T(r"Cho hàm số $y=@f$.", f=phan_thuc(a, b, 1, d)), y)


@dang("2D1-4-2", muc="H", loai="tln", ten="Tìm tham số khi biết các đường tiệm cận")
def tiem_can_tham_so(r):
    m, n = r.so(-5, 5, khac0=True), r.so(-5, 5, khac0=True)
    b = r.so(-6, 6)
    if m * n == b:
        raise Lai()
    hoi, kq = r.chon([("m+n", m + n), ("m-n", m - n), ("2m+n", 2 * m + n), ("m\\cdot n", m * n)])
    de = T(r"Biết đồ thị hàm số $y=\dfrac{mx@b}{x+n}$ có tiệm cận đứng là đường thẳng $x=@x$ và tiệm cận ngang là đường thẳng $y=@y$. Tính $@h$.", b=_hs(b), x=-n, y=m, h=hoi)
    lg = T(r"Tiệm cận đứng $x=-n=@x\Rightarrow n=@n$; tiệm cận ngang $y=m=@m$. (Khi đó $mn\ne @b$ nên hàm số không suy biến.) Vậy $@h=@k$.", x=-n, n=n, m=m, b=b, h=hoi, k=kq)
    return TLN(de, kq, lg)


@dang("2D1-4-2", muc="V", loai="tln", ten="Số m nguyên để đồ thị có hai tiệm cận đứng")
def hai_tcd(r):
    p, s = r.so(-4, 4), r.so(-3, 3)
    Lm = r.chon([10, 20])
    ok = [m for m in range(-Lm, Lm + 1) if s * s - m > 0 and p * p - 2 * s * p + m != 0]
    if not ok or len(ok) == 2 * Lm + 1:
        raise Lai()
    de = T(r"Có bao nhiêu giá trị nguyên của tham số $m\in[-@L;@L]$ để đồ thị hàm số $y=\dfrac{@t}{x^2@b+m}$ có hai đường tiệm cận đứng?",
           L=Lm, t=DT([-p, 1]).tex(), b=hx(-2 * s, "x"))
    loai = p * p - 2 * s * p
    kl = T(r"\heva{&m<@s2\\&m\ne @r}", s2=s * s, r=-loai) if -loai < s * s else T(r"m<@s2", s2=s * s)
    lg = T(r"Đồ thị có hai tiệm cận đứng $\Leftrightarrow$ phương trình $x^2@b+m=0$ có hai nghiệm phân biệt khác $@p$ $\Leftrightarrow\heva{&\Delta'=@s2-m>0\\&@q+m\ne 0}\Leftrightarrow @kl$.\\ Kết hợp $m\in[-@L;@L]$ nguyên: có $@n$ giá trị.",
           b=hx(-2 * s, "x"), p=p, s2=s * s, q=L(loai) if loai else "", kl=kl, L=Lm, n=len(ok)).replace("&+m", "&m")
    return TLN(de, len(ok), lg)


@dang("2D1-4-3", muc="H", loai="tln", ten="Giao điểm hai tiệm cận và bài toán liên quan")
def giao_tiem_can(r):
    a, b, d = r.so(-5, 5, khac0=True), r.so(-6, 6), r.so(-5, 5, khac0=True)
    if a * d == b:
        raise Lai()
    I = (-d, a)
    kieu = r.chon([0, 1, 2])
    f = phan_thuc(a, b, 1, d)
    if kieu == 0:
        de = T(r"Hai đường tiệm cận của đồ thị hàm số $y=@f$ cùng với hai trục toạ độ tạo thành một hình chữ nhật. Tính diện tích hình chữ nhật đó.", f=f)
        kq = abs(d * a)
        lg = T(r"Tiệm cận đứng $x=@x$, tiệm cận ngang $y=@y$. Hình chữ nhật có hai cạnh $@u$ và $@v$ nên diện tích bằng $@k$.", x=-d, y=a, u=abs(d), v=abs(a), k=kq)
    elif kieu == 1:
        de = T(r"Giao điểm hai đường tiệm cận của đồ thị hàm số $y=@f$ nằm trên đường thẳng $y=x+m$. Tìm $m$.", f=f)
        kq = a + d
        lg = T(r"Giao điểm hai tiệm cận là $I(@x;@y)$. $I$ thuộc đường thẳng $y=x+m\Leftrightarrow @y=@x+m\Leftrightarrow m=@k$.", x=-d, y=a, k=kq)
    else:
        de = T(r"Gọi $I(x_0;y_0)$ là giao điểm hai đường tiệm cận của đồ thị hàm số $y=@f$. Tính $x_0^2+y_0^2$.", f=f)
        kq = a * a + d * d
        lg = T(r"$I(@x;@y)$ nên $x_0^2+y_0^2=@k$.", x=-d, y=a, k=kq)
    return TLN(de, kq, lg)


@dang("2D1-4-4", muc="V", loai="tln", ten="Thực tế: giá trị giới hạn (tiệm cận ngang)")
def thuc_te_tiem_can(r):
    if r.dung():
        V, c, k = r.chon([500, 1000, 2000, 5000]), r.chon([10, 20, 25, 30, 40]), r.chon([5, 10, 20, 25, 50])
        hoi = r.dung()
        de = T(r"Một bể chứa $@V$ lít nước ngọt. Người ta bơm nước muối có nồng độ $@c$ gam/lít vào bể với tốc độ $@k$ lít/phút. Nồng độ muối trong bể sau $t$ phút là $C(t)=\dfrac{@ck t}{@V+@k t}$ (gam/lít). @h",
               V=V, c=c, k=k, ck=c * k, h="Khi $t$ ngày càng lớn, nồng độ muối trong bể tiến gần đến giá trị nào (gam/lít)?" if hoi else "Sau bao nhiêu phút thì nồng độ muối trong bể bằng một nửa giới hạn đó (biết nồng độ dần tiến tới $@c$ gam/lít)?".replace("@c", str(c)))
        if hoi:
            lg = T(r"$\displaystyle\lim_{t\to+\infty}C(t)=\lim_{t\to+\infty}\dfrac{@ck}{\frac{@V}{t}+@k}=@c$. Đồ thị $C(t)$ có tiệm cận ngang $C=@c$.", ck=c * k, V=V, k=k, c=c)
            return TLN(de, c, lg)
        t = V // k
        lg = T(r"$C(t)=\dfrac{@c}{2}\Leftrightarrow 2\cdot @ck t=@c(@V+@k t)\Leftrightarrow @k t=@V\Leftrightarrow t=@t$ phút.", c=c, ck=c * k, V=V, k=k, t=t)
        try:
            dap_so(t)
        except Lai:
            raise
        return TLN(de, t, lg)
    a, b = r.chon([2, 3, 5, 8, 12, 15, 20]), r.chon([100, 200, 500, 1000])
    de = T(r"Chi phí để sản xuất $x$ sản phẩm là $C(x)=@a x+@b$ (nghìn đồng). Chi phí trung bình cho mỗi sản phẩm là $\overline{C}(x)=\dfrac{C(x)}{x}$. Khi số sản phẩm tăng lên rất lớn, chi phí trung bình tiến gần đến bao nhiêu nghìn đồng?",
           a=a, b=b)
    lg = T(r"$\overline{C}(x)=@a+\dfrac{@b}{x}$, $\displaystyle\lim_{x\to+\infty}\overline{C}(x)=@a$ (đồ thị có tiệm cận ngang $y=@a$).", a=a, b=b)
    return TLN(de, a, lg)


# ================================================================ BÀI 5 — KHẢO SÁT, ĐỒ THỊ
@dang("2D1-5-1", muc="N", loai="tn", ten="Nhận dạng đồ thị hàm bậc ba")
def nhan_dang_bac3(r):
    f, p, q, a = bac3(r, gan=True, lo=-2, hi=0)
    g1 = f * -1
    g2 = DT([c * (-1) ** i for i, c in enumerate(f.hs)])
    g3 = f + r.chon([2, -2, 3])
    de = canh_hinh("Đường cong trong hình bên là đồ thị của hàm số nào dưới đây?", ve_bac(f, [p, q]))
    lg = T(r"Đồ thị đi qua các điểm cực trị $(@p;@a)$, $(@q;@b)$ và có nhánh bên phải đi @h nên hệ số của $x^3$ @s. Kiểm tra chỉ có hàm số $@f$ thoả mãn.",
           p=p, a=f(p), q=q, b=f(q), h="lên" if a > 0 else "xuống", s="dương" if a > 0 else "âm", f=ys(f))
    return TN(de, ys(f), [ys(g1), ys(g2), ys(g3)], lg)


@dang("2D1-5-1", muc="H", loai="tn", ten="Nhận dạng đồ thị hàm trùng phương")
def nhan_dang_trung_phuong(r):
    a = r.chon([1, -1])
    c = r.so(-2, 2)
    f = DT([c, 0, -2 * a, 0, a])
    g = [DT([c, 0, 2 * a, 0, -a]), DT([c, 0, 2 * a, 0, a]), DT([c + r.chon([1, -1, 2]), 0, -2 * a, 0, a]), DT([c, 0, -4 * a, 0, a])]
    de = canh_hinh("Đường cong trong hình bên là đồ thị của hàm số nào dưới đây?", ve_bac(f, [-1, 0, 1]))
    lg = T(r"Đồ thị có ba điểm cực trị $(-1;@a)$, $(0;@c)$, $(1;@a)$ và hai nhánh hướng @h. Chỉ có hàm số $@f$ thoả mãn.", a=f(1), c=c, h="lên" if a > 0 else "xuống", f=ys(f))
    return TN(de, ys(f), [ys(x) for x in g], lg)


@dang("2D1-5-1", muc="H", loai="tn", ten="Nhận dạng đồ thị hàm phân thức bậc nhất")
def nhan_dang_phan_thuc(r):
    a, d = r.so(-2, 2, khac0=True), r.so(-2, 2, khac0=True)
    b = r.so(-5, 5)
    if a * d == b:
        raise Lai()
    b2 = 2 * a * d - b
    sai = [phan_thuc(a, b2, 1, d), phan_thuc(a, b, 1, -d), phan_thuc(-a, b if -a * d != b else b + 1, 1, d)]
    de = canh_hinh("Đường cong trong hình bên là đồ thị của hàm số nào dưới đây?", ve_hyperbol(a, b, d))
    D = a * d - b
    lg = T(r"Đồ thị có tiệm cận đứng $x=@x$, tiệm cận ngang $y=@y$ và hàm số @v trên mỗi khoảng xác định ($y'@s 0$). Chỉ có hàm số $y=@f$ thoả mãn (có $y'=\dfrac{@D}{(@m)^2}$).",
           x=-d, y=a, v="đồng biến" if D > 0 else "nghịch biến", s=">" if D > 0 else "<", f=phan_thuc(a, b, 1, d), D=D, m=DT([d, 1]).tex())
    return TN(de, "y=" + phan_thuc(a, b, 1, d), ["y=" + s for s in sai], lg)


@dang("2D1-5-2", muc="H", loai="tn", ten="Phép tịnh tiến đồ thị")
def tinh_tien(r):
    k, h = r.so(-5, 5, khac0=True), r.so(-5, 5, khac0=True)
    if r.dung():
        de = T(r"Đồ thị hàm số $y=f\left(@u\right)@h$ là ảnh của đồ thị hàm số $y=f(x)$ qua phép tịnh tiến theo vectơ nào dưới đây?", u=DT([-k, 1]).tex(), h=_hs(h))
        dung = T(r"\overrightarrow{v}=(@k;@h)", k=k, h=h)
        sai = [T(r"\overrightarrow{v}=(@k;@h)", k=-k, h=h), T(r"\overrightarrow{v}=(@k;@h)", k=k, h=-h), T(r"\overrightarrow{v}=(@k;@h)", k=-k, h=-h)]
        lg = T(r"Thay $x$ bởi $x@m$ là tịnh tiến sang @a $@ak$ đơn vị; cộng thêm $@h$ là tịnh tiến @b $@bh$ đơn vị. Vậy vectơ tịnh tiến là $(@k;@h)$.",
               m=_hs(-k), a="phải" if k > 0 else "trái", ak=abs(k), h=h, b="lên trên" if h > 0 else "xuống dưới", bh=abs(h), k=k)
        return TN(de, dung, sai, lg)
    hs = ["Tịnh tiến lên trên $%d$ đơn vị", "Tịnh tiến xuống dưới $%d$ đơn vị", "Tịnh tiến sang trái $%d$ đơn vị", "Tịnh tiến sang phải $%d$ đơn vị"]
    a = abs(k)
    kieu = r.chon([0, 1, 2, 3])
    bt = ["y=f(x)+%d" % a, "y=f(x)-%d" % a, "y=f(x+%d)" % a, "y=f(x-%d)" % a][kieu]
    de = T(r"Để nhận được đồ thị hàm số $@b$ từ đồ thị hàm số $y=f(x)$, ta thực hiện phép biến đổi nào sau đây?", b=bt)
    lg = T(r"Đồ thị $@b$ nhận được từ đồ thị $y=f(x)$ bằng cách @c.", b=bt, c=(hs[kieu] % a)[0].lower() + (hs[kieu] % a)[1:])
    return TN(de, hs[kieu] % a, [hs[i] % a for i in range(4) if i != kieu], lg, bao=False)


@dang("2D1-5-2", muc="V", loai="tln", ten="Số cực trị của y=|f(x)|, y=f(|x|) từ BBT")
def cuc_tri_tri_tuyet_doi(r):
    f, p, q, a = bac3(r)
    if f(p) == 0 or f(q) == 0:
        raise Lai()
    bang, dau = bbt_da_thuc(f, [p, q])
    Y = moc_gia_tri(f, [p, q])
    if r.dung():
        nghiem = so_nghiem_ngang(Y, 0)
        kq = 2 + nghiem
        de = "Cho hàm số bậc ba $y=f(x)$ có bảng biến thiên như sau\n" + bang + "\nSố điểm cực trị của hàm số $y=\\left|f(x)\\right|$ là"
        lg = T(r"Hàm số $y=f(x)$ có $2$ điểm cực trị, phương trình $f(x)=0$ có $@n$ nghiệm đơn (đồ thị cắt trục hoành $@n$ lần). Số điểm cực trị của $y=|f(x)|$ bằng $2+@n=@k$.", n=nghiem, k=kq)
        return TLN(de, kq, lg)
    duong = sum(1 for x in (p, q) if x > 0)
    kq = 2 * duong + 1
    de = "Cho hàm số bậc ba $y=f(x)$ có bảng biến thiên như sau\n" + bang + "\nSố điểm cực trị của hàm số $y=f\\left(|x|\\right)$ là"
    lg = T(r"Hàm số $y=f(x)$ có $@d$ điểm cực trị dương. Đồ thị $y=f(|x|)$ gồm phần đồ thị $y=f(x)$ với $x\ge 0$ và phần đối xứng của nó qua $Oy$, nên số điểm cực trị bằng $2\cdot @d+1=@k$.", d=duong, k=kq)
    return TLN(de, kq, lg)


@dang("2D1-5-3", muc="H", loai="tn", ten="Số nghiệm phương trình dựa vào BBT")
def so_nghiem_bbt(r):
    if r.dung(0.6):
        f, p, q, a = bac3(r)
        ng_ = [p, q]
    else:
        f, ng_, a = trung_phuong(r)
    bang, dau = bbt_da_thuc(f, ng_)
    Y = moc_gia_tri(f, ng_)
    k = r.chon([1, 2, 3, -1, -2])
    vals = sorted({f(x) for x in ng_})
    t = r.chon([vals[0] - 1, vals[-1] + 1, (vals[0] + vals[-1]) / 2] + vals) if len(vals) > 1 else r.chon([vals[0] - 1, vals[0], vals[0] + 1])
    h = -k * t
    if not nguyen(h):
        raise Lai()
    kq = so_nghiem_ngang(Y, t)
    pt = (("" if k == 1 else "-" if k == -1 else str(k)) + "f(x)" + _hs(int(h)) + "=0")
    de = "Cho hàm số $y=f(x)$ có bảng biến thiên như sau\n" + bang + "\n" + T(r"Số nghiệm thực của phương trình $@p$ là", p=pt)
    lg = T(r"$@p\Leftrightarrow f(x)=@t$. Số nghiệm bằng số giao điểm của đồ thị $y=f(x)$ với đường thẳng $y=@t$. Dựa vào bảng biến thiên, phương trình có $@k$ nghiệm.", p=pt, t=t, k=kq)
    return TN(de, kq, [x for x in [0, 1, 2, 3, 4] if x != kq], lg)


@dang("2D1-5-3", muc="V", loai="tln", ten="Tìm m để f(x)=m có số nghiệm cho trước")
def m_so_nghiem(r):
    if r.dung():
        f, p, q, a = bac3(r, a=r.chon([1, -1, 2, -2]))
        lo, hi = sorted([f(p), f(q)])
        can_ = "ba nghiệm thực phân biệt"
    else:
        f, ng_, a = trung_phuong(r, k=r.chon([1, 2]))
        lo, hi = sorted([f(0), f(ng_[0])])
        can_ = "bốn nghiệm thực phân biệt"
    k = r.chon([1, 1, 2])
    kq = k * (hi - lo) - 1
    if kq <= 0:
        raise Lai()
    ve = "f(x)=m" if k == 1 else "2f(x)-m=0"
    de = T(r"Cho hàm số $f(x)=@f$. Có bao nhiêu giá trị nguyên của tham số $m$ để phương trình $@v$ có @c?", f=f.tex(), v=ve, c=can_)
    lg = T(r"Lập bảng biến thiên của $f(x)$: các giá trị cực trị là $@a$ và $@b$.\\ Phương trình $\Leftrightarrow f(x)=@m$ có @c $\Leftrightarrow @a<@m<@b@e$, có $@k$ giá trị nguyên.",
           f=f.tex(), a=lo, b=hi, m="m" if k == 1 else "\\dfrac{m}{2}", c=can_, e="" if k == 1 else T(r"\Leftrightarrow @A<m<@B", A=k * lo, B=k * hi), k=kq)
    return TLN(de, kq, lg)


@dang("2D1-5-4", muc="H", loai="tln", ten="Toạ độ giao điểm của đường thẳng và đồ thị bậc ba")
def giao_diem(r):
    goc = r.chon_k(range(-3, 4), 3)
    kep = r.dung(0.25)
    if kep:
        goc[1] = goc[0]
    k, c = r.so(-4, 4), r.so(-4, 4)
    f = DT.tu_nghiem(goc) + DT([c, k])
    kieu = 0 if kep else r.chon([0, 1, 2])
    pb = sorted(set(goc))
    if kieu == 0:
        hoi, kq = "Số giao điểm của đường thẳng $d$ và đồ thị $(C)$ là", len(pb)
    elif kieu == 1:
        hoi, kq = "Đường thẳng $d$ cắt $(C)$ tại ba điểm phân biệt có hoành độ $x_1$, $x_2$, $x_3$. Tính $x_1^2+x_2^2+x_3^2$.", sum(x * x for x in goc)
    else:
        hoi, kq = "Đường thẳng $d$ cắt $(C)$ tại ba điểm phân biệt có tung độ $y_1$, $y_2$, $y_3$. Tính $y_1+y_2+y_3$.", sum(k * x + c for x in goc)
    de = T(r"Cho đồ thị $(C):y=@f$ và đường thẳng $d:@d$. @h", f=f.tex(), d=duong_thang(k, c), h=hoi)
    lg = T(r"Phương trình hoành độ giao điểm: $@f=@g\Leftrightarrow @h=0\Leftrightarrow @n$.\\ @k",
           f=f.tex(), g=DT([c, k]).tex(), h=DT.tu_nghiem(goc).tex(), n=" \\vee ".join("x=%d" % x for x in pb),
           k=T(r"Vậy kết quả là $@v$.", v=kq))
    return TLN(de, kq, lg)


@dang("2D1-5-5", muc="H", loai="tn", ten="Đọc đồ thị của f'(x)")
def do_thi_dao_ham(r):
    goc = sorted(r.chon_k([-2, -1, 0, 1, 2], r.chon([2, 3])))
    kep = len(goc) == 3 and r.dung(0.3)
    mu = [1] * len(goc)
    if kep:
        mu[r.chon(range(3))] = 2
    a = r.chon([1, -1])
    fp = DT([a])
    for x, m in zip(goc, mu):
        for _ in range(m):
            fp = fp * DT([-x, 1])
    # thu nhỏ trục tung khi vẽ
    mau = [goc[0] - 1.3 + (goc[-1] - goc[0] + 2.6) * i / 100 for i in range(101)]
    vmax = max(abs(float(fp(Fraction(x).limit_denominator(1000)))) for x in mau)
    sc = 2.5 / max(vmax, 1)
    hinh = do_thi((fp * Fraction(sc).limit_denominator(100)).pgf(), round(min(goc[0], 0) - 1.6, 2), round(max(goc[-1], 0) + 1.6, 2), -3, 3, diem=[(x, 0) for x in goc], ten="y=f'(x)", ty_le=0.6,
                  mien=(goc[0] - 1.3, goc[-1] + 1.3))
    marks = ["-inf"] + goc + ["+inf"]
    dau = []
    for i in range(len(marks) - 1):
        u, v = marks[i], marks[i + 1]
        m = (Fraction(v) - 1) if u == "-inf" else (Fraction(u) + 1) if v == "+inf" else (Fraction(u) + Fraction(v)) / 2
        dau.append("+" if fp(m) > 0 else "-")
    kieu = r.chon([0, 0, 1])
    if kieu == 0:
        muon = r.chon("+-")
        dung = [(marks[i], marks[i + 1]) for i in range(len(dau)) if dau[i] == muon]
        if not dung:
            raise Lai()
        k = r.chon(dung)
        sai = [kh(marks[i], marks[i + 1]) for i in range(len(dau)) if dau[i] != muon] + [kh(marks[j], marks[j + 2]) for j in range(len(marks) - 2)] + [kh(-3, -2), kh(2, 3)]
        sai = [s for s in sai if s != kh(*k)]
        # loại nhiễu vô tình đúng
        sai = [s for s in sai if not _con_cua(s, dung)]
        de = canh_hinh(T(r"Cho hàm số $y=f(x)$ có đạo hàm liên tục trên $\mathbb{R}$. Hàm số $y=f'(x)$ có đồ thị như hình bên. Hàm số $y=f(x)$ @v trên khoảng nào dưới đây?", v="đồng biến" if muon == "+" else "nghịch biến"), hinh)
        lg = T(r"Hàm số $f$ @v khi $f'(x)@s 0$, tức là phần đồ thị $y=f'(x)$ nằm @p trục hoành. Từ hình vẽ, $f'(x)@s 0$ trên $@k$.",
               v="đồng biến" if muon == "+" else "nghịch biến", s=">" if muon == "+" else "<", p="phía trên" if muon == "+" else "phía dưới", k=kh(*k))
        return TN(de, kh(*k), sai, lg)
    dem = sum(1 for i in range(len(dau) - 1) if dau[i] != dau[i + 1])
    de = canh_hinh("Cho hàm số $y=f(x)$ có đạo hàm liên tục trên $\\mathbb{R}$. Hàm số $y=f'(x)$ có đồ thị như hình bên. Số điểm cực trị của hàm số $y=f(x)$ là", hinh)
    lg = T(r"Số điểm cực trị của $f$ bằng số lần đồ thị $y=f'(x)$ cắt (và đổi dấu qua) trục hoành. Đồ thị cắt trục hoành tại $@n$ điểm@t nên hàm số có $@k$ điểm cực trị.",
           n=len(goc), t=", trong đó có một điểm chỉ tiếp xúc (không đổi dấu)" if kep else "", k=dem)
    return TN(de, dem, [x for x in [0, 1, 2, 3, 4] if x != dem], lg)


def _con_cua(s, dung):
    """Khoảng s (chuỗi) có phải là tập con của một khoảng đúng không (khi đó nhiễu cũng đúng)."""
    for u, v in dung:
        for a in range(-3, 4):
            for b in range(a + 1, 4):
                if kh(a, b) == s and _so(u) <= a and b <= _so(v):
                    return True
    return False


@dang("2D1-5-6", muc="H", loai="tn", ten="Phương trình tiếp tuyến tại điểm")
def tiep_tuyen(r):
    f, p, q, a = bac3(r, a=r.chon([1, -1]))
    x0 = r.so(-2, 3)
    k, y0 = f.dh()(x0), f(x0)
    b = y0 - k * x0
    if k == 0:
        raise Lai()
    dung = duong_thang(k, b)
    sai = [duong_thang(k, y0 + k * x0), duong_thang(-k, y0 - (-k) * x0), duong_thang(y0, k - y0 * x0), duong_thang(k, y0)]
    de = T(r"Phương trình tiếp tuyến của đồ thị hàm số $@f$ tại điểm có hoành độ $x_0=@x$ là", f=ys(f), x=x0)
    dang_dt = to_hop([(k, "x" if x0 == 0 else "(" + DT([-x0, 1]).tex() + ")")]) + _hs(y0) if nguyen(y0) else ""
    lg = T(r"$y'=@d$, $y'(@x)=@k$, $y(@x)=@y$. Tiếp tuyến: $y=@e\Leftrightarrow @t$.",
           d=f.dh().tex(), x=x0, k=k, y=y0, e=dang_dt, t=dung)
    return TN(de, dung, sai, lg)


@dang("2D1-5-6", muc="V", loai="tln", ten="Tiếp tuyến: tung độ giao với Oy, số tiếp tuyến song song")
def tiep_tuyen_tln(r):
    if r.dung():
        f, p, q, a = bac3(r)
        x0 = r.so(-3, 3, khac0=True)
        k, y0 = f.dh()(x0), f(x0)
        b = y0 - k * x0
        de = T(r"Tiếp tuyến của đồ thị hàm số $@f$ tại điểm có hoành độ $x_0=@x$ cắt trục tung tại điểm có tung độ bằng bao nhiêu?", f=ys(f), x=x0)
        lg = T(r"$y'(@x)=@k$, $y(@x)=@y$. Tiếp tuyến: $@t$. Cho $x=0$ được $y=@b$.", x=x0, k=k, y=y0, t=duong_thang(k, b), b=b)
        return TLN(de, b, lg)
    a = r.chon([1, -1])
    u = r.so(-3, 2)
    v = u + 2 * r.so(0, 2)
    k = r.so(-6, 6)
    D = r.so(-4, 4)
    fp = DT.tu_nghiem([u, v], 3 * a) + k
    f = fp.nh() + D
    tt = sorted({u, v})
    bs = {x: f(x) - k * x for x in tt}
    if r.dung(0.5):
        e = bs[r.chon(tt)]
    else:
        e = r.so(-9, 9)
    kq = sum(1 for x in tt if bs[x] != e)
    de = T(r"Có bao nhiêu tiếp tuyến của đồ thị hàm số $@f$ song song với đường thẳng $@d$?", f=ys(f), d=duong_thang(k, e))
    lg = T(r"Tiếp tuyến song song với $d$ có hệ số góc $@k$: $y'=@k\Leftrightarrow @p=0\Leftrightarrow @n$.\\ @c Vậy có $@q$ tiếp tuyến thoả mãn.",
           k=k, p=DT.tu_nghiem([u, v], 3 * a).tex(), n=" \\vee ".join("x=%d" % x for x in tt),
           c=" ".join(T(r"Tại $x=@x$: tiếp tuyến $@t$@g.", x=x, t=duong_thang(k, bs[x]), g=" (trùng $d$, loại)" if bs[x] == e else "") for x in tt), q=kq)
    return TLN(de, kq, lg)


@dang("2D1-5-7", muc="H", loai="tn", ten="Tâm đối xứng của đồ thị")
def tam_doi_xung(r):
    if r.dung():
        x0, y0 = r.so(-3, 3), r.so(-4, 4)
        a = r.chon([1, -1, 2])
        m = r.so(-4, 4)
        f = DT([-x0, 1]) * DT([-x0, 1]) * DT([-x0, 1]) * a + DT([-x0, 1]) * m + y0
        de = T(r"Tâm đối xứng của đồ thị hàm số $@f$ là điểm", f=ys(f))
        lg = T(r"$y''=@d=0\Leftrightarrow x=@x$, $y(@x)=@y$. Đồ thị hàm bậc ba nhận điểm uốn $I(@x;@y)$ làm tâm đối xứng.", d=f.dh().dh().tex(), x=x0, y=y0)
        return TN(de, "I" + td(x0, y0), ["I" + td(-x0, y0), "I" + td(y0, x0), "I" + td(x0, -y0), "I" + td(x0, f(0)), "I" + td(0, f(0))], lg)
    a, b, d = r.so(-4, 4, khac0=True), r.so(-6, 6), r.so(-4, 4, khac0=True)
    if a * d == b:
        raise Lai()
    de = T(r"Tâm đối xứng của đồ thị hàm số $y=@f$ là điểm", f=phan_thuc(a, b, 1, d))
    lg = T(r"Đồ thị có tiệm cận đứng $x=@x$, tiệm cận ngang $y=@y$; tâm đối xứng là giao điểm hai tiệm cận $I(@x;@y)$.", x=-d, y=a)
    return TN(de, "I" + td(-d, a), ["I" + td(d, a), "I" + td(a, -d), "I" + td(-d, -a), "I" + td(d, -a)], lg)


@dang("2D1-5-7", muc="V", loai="tln", ten="Số điểm có toạ độ nguyên trên đồ thị")
def diem_nguyen(r):
    a, d = r.so(-4, 4), r.so(-5, 5)
    N = r.chon([2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24, 30]) * r.chon([1, -1])
    b = N + a * d
    uoc = [k for k in range(1, abs(N) + 1) if N % k == 0]
    kq = 2 * len(uoc)
    de = T(r"Đồ thị hàm số $y=@f$ có bao nhiêu điểm có hoành độ và tung độ đều là số nguyên?", f=phan_thuc(a, b, 1, d) if a != 0 else "\\dfrac{%s}{%s}" % (L(b), DT([d, 1]).tex()))
    lg = T(r"$y=@a\dfrac{@N}{@m}$. Điểm có toạ độ nguyên $\Leftrightarrow @m$ là ước của $@N$. $@N$ có $@k$ ước nguyên ($@u$) nên có $@k$ điểm.",
           a=(L(a) + "+") if a else "", N=N, m=DT([d, 1]).tex(), k=kq, u=", ".join("\\pm %d" % x for x in uoc)).replace("+\\dfrac{-", "-\\dfrac{")
    return TLN(de, kq, lg)


@dang("2D1-5-8", muc="V", loai="tln", ten="Thực tế: tốc độ thay đổi lớn nhất")
def thuc_te_khao_sat(r):
    k = r.so(5, 25)
    hoi_ngay = r.dung()
    de = T(r"Sau khi phát hiện một bệnh dịch, các chuyên gia ước tính số người nhiễm bệnh tính từ ngày xuất hiện bệnh nhân đầu tiên đến ngày thứ $t$ là $f(t)=@a t^2-t^3$ ($0\le t\le @T$). Xem $f'(t)$ là tốc độ truyền bệnh (người/ngày) tại thời điểm $t$. @h",
           a=3 * k, T=3 * k, h="Tốc độ truyền bệnh lớn nhất vào ngày thứ bao nhiêu?" if hoi_ngay else "Tốc độ truyền bệnh lớn nhất bằng bao nhiêu người/ngày?")
    lg = T(r"$f'(t)=@b t-3t^2$, $f''(t)=@b-6t=0\Leftrightarrow t=@k$. Lập bảng biến thiên của $f'(t)$ trên $[0;@T]$: $f'(t)$ lớn nhất tại $t=@k$, bằng $@v$.",
           b=6 * k, k=k, T=3 * k, v=3 * k * k)
    return TLN(de, k if hoi_ngay else 3 * k * k, lg)


# tên dạng
for _k, _t in [("2D1-1-1", "Xét tính đơn điệu của hàm số cho bởi công thức"), ("2D1-1-2", "Xét tính đơn điệu dựa vào bảng biến thiên, đồ thị"),
               ("2D1-1-3", "Tìm tham số m để hàm số đơn điệu"), ("2D1-1-4", "Ứng dụng tính đơn điệu giải phương trình, bất phương trình"),
               ("2D1-1-5", "Toán thực tế ứng dụng sự đồng biến nghịch biến"), ("2D1-2-1", "Tìm cực trị của hàm số cho bởi công thức"),
               ("2D1-2-2", "Tìm cực trị dựa vào BBT, đồ thị"), ("2D1-2-3", "Tìm m để hàm số đạt cực trị tại x0"),
               ("2D1-2-4", "Cực trị hàm bậc ba có tham số"), ("2D1-2-5", "Cực trị hàm trùng phương có tham số"),
               ("2D1-2-6", "Cực trị các hàm số khác"), ("2D1-2-7", "Toán thực tế ứng dụng cực trị"),
               ("2D1-3-1", "GTLN, GTNN trên đoạn"), ("2D1-3-2", "GTLN, GTNN trên khoảng"), ("2D1-3-3", "Sử dụng bất đẳng thức cổ điển"),
               ("2D1-3-4", "Ứng dụng GTLN, GTNN vào phương trình, bất phương trình"), ("2D1-3-5", "GTLN, GTNN hàm nhiều biến"),
               ("2D1-3-6", "Toán thực tế ứng dụng GTLN, GTNN"), ("2D1-4-1", "Xác định các đường tiệm cận"),
               ("2D1-4-2", "Tiệm cận của hàm số có tham số"), ("2D1-4-3", "Bài toán liên quan đồ thị và tiệm cận"),
               ("2D1-4-4", "Toán thực tế ứng dụng tiệm cận"), ("2D1-5-1", "Nhận dạng đồ thị"), ("2D1-5-2", "Các phép biến đổi đồ thị"),
               ("2D1-5-3", "Biện luận số nghiệm dựa vào đồ thị, BBT"), ("2D1-5-4", "Sự tương giao của hai đồ thị"),
               ("2D1-5-5", "Đồ thị của hàm đạo hàm"), ("2D1-5-6", "Phương trình tiếp tuyến"), ("2D1-5-7", "Điểm đặc biệt của đồ thị"),
               ("2D1-5-8", "Toán thực tế ứng dụng khảo sát hàm số")]:
    ten_dang(_k, _t)
