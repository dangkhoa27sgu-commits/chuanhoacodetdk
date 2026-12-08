# -*- coding: utf-8 -*-
"""Chương 0D3 — Hàm số bậc hai và đồ thị (lớp 10)."""
import math
from fractions import Fraction
from kmath_sinh import dang, TN, DS, TLN, Lai, L, T, F, td, tp, to_hop
from ham import DT, do_thi, canh_hinh, nguyen, bbt


def P2(a, b, c):
    return DT([c, b, a])


def tg(x):
    """tuple toạ độ đẹp."""
    return td(x)


def kh(a, b, lc=False, rc=False):
    sa = "-\\infty" if a == "-inf" else L(a)
    sb = "+\\infty" if b == "+inf" else L(b)
    return ("[" if lc else "(") + sa + ";" + sb + ("]" if rc else ")")


# ================================================================ BÀI 1 — HÀM SỐ VÀ ĐỒ THỊ
@dang("0D3-1-1", muc="N", loai="tn", ten="Quan hệ nào xác định một hàm số")
def xac_dinh_hs(r):
    xs = r.chon_k(range(-3, 8), 4)
    tot = [(x, r.so(-5, 9)) for x in xs]
    sai = []
    for _ in range(3):
        b = [(x, r.so(-5, 9)) for x in r.chon_k(range(-3, 8), 3)]
        x = b[r.so(0, 2)][0]
        y = r.so(-5, 9)
        if (x, y) in b:
            y += 10
        b.append((x, y))
        sai.append(r.tron(b))
    f = lambda ds: "\\left\\{" + ";".join(td(p) for p in ds) + "\\right\\}"
    de = "Tập hợp các cặp số $(x;y)$ nào sau đây xác định $y$ là một hàm số của $x$?"
    lg = "Mỗi giá trị của $x$ chỉ tương ứng với đúng một giá trị của $y$ ở tập hợp $" + f(tot) + "$; các tập hợp còn lại có một giá trị $x$ ứng với hai giá trị $y$."
    return TN(de, f(tot), [f(s) for s in sai], lg)


@dang("0D3-1-1", muc="N", loai="tln", ten="Giá trị của hàm số cho bởi bảng")
def hs_bang(r):
    xs = sorted(r.chon_k(range(-4, 9), 5))
    ys = [r.so(-6, 12) for _ in xs]
    i, j = r.chon_k(range(5), 2)
    bang = "\\begin{center}\\begin{tabular}{|c|" + "c|" * 5 + "}\\hline $x$ & " + " & ".join("$%d$" % x for x in xs) + "\\\\\\hline $y=f(x)$ & " + " & ".join("$%d$" % y for y in ys) + "\\\\\\hline\\end{tabular}\\end{center}"
    k = r.so(2, 3)
    de = T(r"Cho hàm số $y=f(x)$ được cho bởi bảng sau@b Tính $@{k}f(@x)-f(@y)$.", b=bang, k=k, x=xs[i], y=xs[j])
    kq = k * ys[i] - ys[j]
    lg = T(r"$f(@x)=@a$, $f(@y)=@c$ nên $@{k}f(@x)-f(@y)=@k\cdot @{a2}-@{c2}=@q$.", x=xs[i], a=ys[i], y=xs[j], c=ys[j], k=k, a2="(%d)" % ys[i] if ys[i] < 0 else ys[i],
           c2="(%d)" % ys[j] if ys[j] < 0 else ys[j], q=kq)
    return TLN(de, kq, lg)


def txd(r):
    """(biểu thức, D dạng tex, mô tả lời giải)."""
    k = r.so(0, 5)
    a = r.so(-6, 6, khac0=True)
    b = r.so(-6, 6, tru=(a,))
    d1 = DT([-a, 1]).tex()
    if k == 0:
        return "\\dfrac{%s}{%s}" % (DT([r.so(-5, 5, khac0=True), r.so(1, 4)]).tex(), d1), "\\mathbb{R}\\setminus\\left\\{%s\\right\\}" % L(a), "Điều kiện: $%s\\ne 0\\Leftrightarrow x\\ne %s$." % (d1, L(a))
    if k == 1:
        return "\\sqrt{%s}" % d1, "[%s;+\\infty)" % L(a), "Điều kiện: $%s\\ge 0\\Leftrightarrow x\\ge %s$." % (d1, L(a))
    if k == 2:
        d2 = DT([a, -1]).tex()
        return "\\sqrt{%s}" % d2, "(-\\infty;%s]" % L(a), "Điều kiện: $%s\\ge 0\\Leftrightarrow x\\le %s$." % (d2, L(a))
    if k == 3:
        return "\\dfrac{%d}{\\sqrt{%s}}" % (r.so(1, 9), d1), "(%s;+\\infty)" % L(a), "Điều kiện: $%s>0\\Leftrightarrow x>%s$." % (d1, L(a))
    if k == 4:
        m = abs(a)
        return "\\dfrac{%d}{x^2-%d}" % (r.so(1, 9), m * m), "\\mathbb{R}\\setminus\\left\\{-%d;%d\\right\\}" % (m, m), "Điều kiện: $x^2-%d\\ne 0\\Leftrightarrow x\\ne\\pm %d$." % (m * m, m)
    if a > b:
        a, b = b, a
    d1, d2 = DT([-a, 1]).tex(), DT([-b, 1]).tex()
    return "\\sqrt{%s}+\\dfrac{1}{%s}" % (d1, d2), "[%s;+\\infty)\\setminus\\left\\{%s\\right\\}" % (L(a), L(b)), "Điều kiện: $%s\\ge 0$ và $%s\\ne 0\\Leftrightarrow x\\ge %s,\\ x\\ne %s$." % (d1, d2, L(a), L(b))


@dang("0D3-1-2", muc="N", loai="tn", ten="Tập xác định của hàm số")
def tap_xac_dinh(r):
    bt, D, lg = txd(r)
    sai = set()
    for _ in range(30):
        _, D2, _ = txd(r)
        if D2 != D:
            sai.add(D2)
    nhieu = [D.replace("[", "(").replace("]", ")"), D.replace("+\\infty)", "+\\infty)").replace("[", "[").replace("(-\\infty", "(-\\infty")]
    nhieu = [x for x in nhieu if x != D] + list(sai)
    de = T(r"Tập xác định của hàm số $y=@b$ là", b=bt)
    return TN(de, "D=" + D, ["D=" + x for x in r.tron(nhieu)], lg + " Vậy $D=" + D + "$.")


@dang("0D3-1-2", muc="H", loai="tln", ten="Số nguyên thuộc tập xác định")
def txd_nguyen(r):
    a = r.so(-8, 2)
    b = a + r.so(2, 8)
    c = r.so(a, b)
    vao = r.dung()
    k = sum(1 for x in range(a, b + 1) if not (vao and x == c))
    de = T(r"Có bao nhiêu số nguyên thuộc tập xác định của hàm số $y=\sqrt{@p}+\sqrt{@q}@t$?", p=DT([-a, 1]).tex(), q=DT([b, -1]).tex(),
           t=("+\\dfrac{1}{%s}" % DT([-c, 1]).tex()) if vao else "")
    lg = T(r"Điều kiện: $@a\le x\le @b$@t. Có $@k$ số nguyên.", a=a, b=b, t=(", x\\ne %d" % c) if vao else "", k=k)
    return TLN(de, k, lg)


@dang("0D3-1-3", muc="N", loai="tln", ten="Giá trị của hàm số cho bởi nhiều công thức")
def gia_tri_hs(r):
    m = r.so(-2, 3)
    a, b = r.so(-3, 3, khac0=True), r.so(-5, 5)
    p, q, s = r.so(-2, 2, khac0=True), r.so(-4, 4), r.so(-5, 5)
    f1 = DT([b, a])
    f2 = DT([s, q, p])
    x1 = r.so(m - 4, m - 1)
    x2 = r.so(m, m + 4)
    de = T(r"Cho hàm số $f(x)=\heva{&@f&\text{khi } x<@m\\&@g&\text{khi } x\ge @m}$. Tính $f(@a)+f(@b)$.", f=f1.tex(), g=f2.tex(), m=m, a=x1, b=x2)
    kq = f1(x1) + f2(x2)
    lg = T(r"$@a<@m$ nên $f(@a)=@u$; $@b\ge @m$ nên $f(@b)=@v$. Vậy $f(@a)+f(@b)=@k$.", a=x1, m=m, u=f1(x1), b=x2, v=f2(x2), k=kq)
    return TLN(de, kq, lg)


@dang("0D3-1-4", muc="N", loai="tn", ten="Điểm thuộc đồ thị hàm số")
def diem_do_thi(r):
    a, b, c = r.so(-3, 3, khac0=True), r.so(-4, 4), r.so(-5, 5)
    f = P2(a, b, c) if r.dung() else DT([c, a])
    xs = r.chon_k(range(-3, 4), 4)
    x0 = xs[0]
    dung = (x0, f(x0))
    sai = [(x, f(x) + r.chon([-2, -1, 1, 2])) for x in xs[1:]]
    de = T(r"Điểm nào sau đây thuộc đồ thị hàm số $y=@f$?", f=f.tex())
    lg = T(r"Thay $x=@x$ vào được $y=@y$. Vậy điểm $@p$ thuộc đồ thị.", x=x0, y=f(x0), p=td(dung))
    return TN(de, td(dung), [td(p) for p in sai], lg)


@dang("0D3-1-4", muc="H", loai="tln", ten="Tham số để đồ thị đi qua điểm")
def qua_diem(r):
    a, b = r.so(-3, 3, khac0=True), r.so(-5, 5)
    x0 = r.so(-3, 3, khac0=True)
    m = r.so(-6, 6)
    y0 = a * x0 * x0 + m * x0 + b
    de = T(r"Đồ thị hàm số $y=@{f}x^2+mx@b$ đi qua điểm $M@p$. Tìm $m$.", f="" if a == 1 else ("-" if a == -1 else a), b="" if b == 0 else ("+%d" % b if b > 0 else b), p=td((x0, y0)))
    lg = T(r"Thay toạ độ $M$: $@y=@a\cdot @{x2}+m\cdot @{x1}+@b\Rightarrow m=@m$.", y=y0, a=a, x2="(%d)^2" % x0 if x0 < 0 else "%d^2" % x0, x1="(%d)" % x0 if x0 < 0 else x0, b=b, m=m)
    return TLN(de, m, lg.replace("+-", "-"))


@dang("0D3-1-5", muc="N", loai="tn", ten="Hàm số đồng biến, nghịch biến")
def dong_bien(r):
    kieu = r.chon(["R", "kh"])
    if kieu == "R":
        tang = r.dung()
        a = r.so(1, 9) * (1 if tang else -1)
        b = r.so(-9, 9)
        dung = DT([b, a]).tex()
        sai = [DT([r.so(-9, 9), -a * r.so(1, 2)]).tex(), DT([r.so(-9, 9), 0, r.so(1, 3)]).tex(), "%d" % r.so(2, 9), DT([b, -a]).tex(), DT([0, 0, -1]).tex()]
        de = "Hàm số nào sau đây %s trên $\\mathbb{R}$?" % ("đồng biến" if tang else "nghịch biến")
        lg = "Hàm số $y=ax+b$ %s trên $\\mathbb{R}$ khi $a%s0$. Đó là hàm số $y=%s$." % ("đồng biến" if tang else "nghịch biến", ">" if tang else "<", dung)
        return TN(de, "y=" + dung, ["y=" + s for s in r.tron(sai)], lg)
    a = r.chon([1, -1, 2, -2])
    h = r.so(-4, 4)
    k = r.so(-5, 5)
    f = DT([a * h * h + k, -2 * a * h, a])
    tang = r.dung()
    dung = kh(h, "+inf") if (tang == (a > 0)) else kh("-inf", h)
    sai = [kh(h, "+inf") if dung.startswith("(-") else kh("-inf", h), kh(-h, "+inf") if h else kh(1, "+inf"), kh("-inf", -h) if h else kh("-inf", 1), kh(k, "+inf")]
    de = T(r"Hàm số $y=@f$ @t trên khoảng nào sau đây?", f=f.tex(), t="đồng biến" if tang else "nghịch biến")
    lg = T(r"Đỉnh có hoành độ $x=-\dfrac{b}{2a}=@h$, hệ số $a@s 0$ nên hàm số @t trên $@d$.", h=h, s=">" if a > 0 else "<", t="đồng biến" if tang else "nghịch biến", d=dung)
    return TN(de, dung, sai, lg)


@dang("0D3-1-5", muc="H", loai="tln", ten="Tham số để hàm bậc nhất đồng biến (nghịch biến)")
def tham_so_db(r):
    p = r.so(-5, 5)
    q = r.so(-4, 4)
    tang = r.dung()
    N = r.so(5, 10)
    ms = [m for m in range(-N, N + 1) if ((m - p) > 0 if tang else (m - p) < 0)]
    de = T(r"Có bao nhiêu số nguyên $m\in[-@N;@N]$ để hàm số $y=(m@p)x@q$ @t trên $\mathbb{R}$?", N=N, p=("-%d" % p) if p > 0 else ("+%d" % -p if p < 0 else ""), q=("+%d" % q) if q > 0 else (q if q else ""),
           t="đồng biến" if tang else "nghịch biến")
    lg = T(r"Hàm số @t khi $m-@{pp}@s 0\Leftrightarrow m@s @p$. Kết hợp $m\in[-@N;@N]$ có $@k$ giá trị.", t="đồng biến" if tang else "nghịch biến", pp="(%d)" % p if p < 0 else p,
           s=">" if tang else "<", p=p, N=N, k=len(ms))
    return TLN(de, len(ms), lg)


@dang("0D3-1-6", muc="H", loai="tn", ten="Hàm số chẵn, hàm số lẻ")
def chan_le(r):
    a, b = r.so(1, 5), r.so(1, 5)
    A = "" if a == 1 else str(a)
    chan = ["x^4-%sx^2+%d" % (A, b), "|x+%d|+|x-%d|" % (a, a), "%sx^2+%d" % (A, b), "\\sqrt{%d-x}+\\sqrt{%d+x}" % (a, a), "x^2+|x|"]
    le = ["x^3+%sx" % A, "|x+%d|-|x-%d|" % (a, a), "%sx^5-x" % A, "\\dfrac{%d}{x}" % a, "x|x|"]
    khac = ["x^2+%sx" % A, "x^3+%d" % b, "\\sqrt{x+%d}" % a, "|x+%d|" % a, "x^2-%sx+%d" % (A, b)]
    hoi = r.chon(["chẵn", "lẻ"])
    dung = r.chon(chan if hoi == "chẵn" else le)
    sai = r.chon_k(le if hoi == "chẵn" else chan, 1) + r.chon_k(khac, 3)
    de = "Hàm số nào sau đây là hàm số %s?" % hoi
    lg = "Hàm số $y=%s$ có tập xác định đối xứng và $f(-x)=%sf(x)$ nên là hàm số %s." % (dung, "" if hoi == "chẵn" else "-", hoi)
    return TN(de, "y=" + dung, ["y=" + s for s in sai], lg)


@dang("0D3-1-7", muc="V", loai="tln", ten="Bài toán thực tế: cước taxi, tiền điện theo bậc")
def taxi(r):
    if r.dung():
        k = r.chon([1, 1, 2])
        g1 = r.so(10, 15)
        g2 = r.so(g1 // 2 + 2, g1 - 1)
        n = r.so(k + 5, 40)
        kq = g1 * k + g2 * (n - k)
        if kq > 9999:
            raise Lai()
        de = T(r"Giá cước taxi: $@k$ km đầu tiên giá $@a$ nghìn đồng/km, từ km thứ $@h$ trở đi giá $@b$ nghìn đồng/km. Một hành khách đi $@n$ km phải trả bao nhiêu nghìn đồng?",
               k=k, a=g1, h=k + 1, b=g2, n=n)
        lg = T(r"Số tiền: $@k\cdot @a+(@n-@k)\cdot @b=@s$ (nghìn đồng).", k=k, a=g1, n=n, b=g2, s=kq)
        return TLN(de, kq, lg)
    b1, b2, b3 = r.so(17, 19), r.so(19, 21), r.so(23, 26)
    n = r.so(110, 180)
    kq = 50 * b1 + 50 * b2 + (n - 100) * b3
    de = T(r"Giá điện sinh hoạt (đơn vị: trăm đồng/kWh): $50$ kWh đầu giá $@a$; từ kWh thứ $51$ đến $100$ giá $@b$; từ kWh thứ $101$ trở lên giá $@c$. Một hộ dùng hết $@n$ kWh trong tháng. Tính số tiền điện phải trả (đơn vị: nghìn đồng, chưa tính thuế).",
           a=b1, b=b2, c=b3, n=n)
    kq = Fraction(kq, 10)
    lg = T(r"Số tiền: $50\cdot @a+50\cdot @b+@m\cdot @c=@s$ (trăm đồng) $=@t$ nghìn đồng.", a=b1, b=b2, m=n - 100, c=b3, s=kq * 10, t=tp(kq))
    if len(tp(kq).replace("{,}", ",")) > 4:
        raise Lai()
    return TLN(de, kq, lg)


# ================================================================ BÀI 2 — HÀM SỐ BẬC HAI
def bbt10(h, k, len_):
    """Bảng biến thiên hàm bậc hai (lớp 10: không có dòng đạo hàm)."""
    v = "+/$+\\infty$ , -/$%s$ , +/$+\\infty$" % L(k) if len_ else "-/$-\\infty$ , +/$%s$ , -/$-\\infty$" % L(k)
    return ("\\begin{center}\n\\begin{tikzpicture}[>=stealth, font=\\footnotesize, line join=round, line cap=round]\n"
            "\\tkzTabInit[nocadre=false,lgt=1.2,espcl=2.5,deltacl=0.6]{$x$/.7,$y$/2}\n{$-\\infty$ , $%s$ , $+\\infty$}\n\\tkzTabVar{%s}\n\\end{tikzpicture}\n\\end{center}") % (L(h), v)


def parabol(r, a_ds=(1, -1, 2, -2)):
    a = r.chon(list(a_ds))
    h, k = r.so(-3, 3), r.so(-5, 5)
    return a, h, k, DT([a * h * h + k, -2 * a * h, a])


@dang("0D3-2-1", muc="H", loai="tln", ten="Xác định parabol biết đỉnh và một điểm")
def xd_parabol(r):
    a, h, k, f = parabol(r, (1, -1, 2, -2, 3))
    x0 = h + r.chon([-2, -1, 1, 2])
    hoi = r.chon(["abc", "a", "b", "c"])
    tri = {"abc": f.hs[2] + f.hs[1] + f.hs[0], "a": f.hs[2], "b": f.hs[1], "c": f.hs[0]}[hoi]
    de = T(r"Biết parabol $(P)\colon y=ax^2+bx+c$ có đỉnh $I@i$ và đi qua điểm $M@m$. Tính $@h$.", i=td((h, k)), m=td((x0, f(x0))), h="a+b+c" if hoi == "abc" else hoi)
    lg = T(r"$(P)\colon y=a(x-@h)^2+@k$. Qua $M$: $@y=a\cdot @d+@k\Rightarrow a=@a$. Vậy $y=@f$, suy ra $@q=@t$.", h=h, k=k, y=f(x0), d=(x0 - h) ** 2, a=a, f=f.tex(),
           q="a+b+c" if hoi == "abc" else hoi, t=tri)
    return TLN(de, tri, lg.replace("(x-0)", "x").replace("x--", "x+").replace("+-", "-"))


@dang("0D3-2-1", muc="V", loai="tln", ten="Parabol đi qua ba điểm")
def ba_diem(r):
    a, b, c = r.so(-3, 3, khac0=True), r.so(-5, 5), r.so(-6, 6)
    f = DT([c, b, a])
    xs = sorted(r.chon_k(range(-3, 4), 3))
    hoi = r.chon(["2a+b", "a-b+c", "abc"])
    tri = {"2a+b": 2 * a + b, "a-b+c": a - b + c, "abc": a * b * c}[hoi]
    de = T(r"Parabol $y=ax^2+bx+c$ đi qua ba điểm $A@a$, $B@b$, $C@c$. Tính $@h$.", a=td((xs[0], f(xs[0]))), b=td((xs[1], f(xs[1]))), c=td((xs[2], f(xs[2]))),
           h="abc" if hoi == "abc" else hoi)
    lg = T(r"Thay toạ độ ba điểm được hệ ba phương trình bậc nhất ẩn $a$, $b$, $c$. Giải hệ: $a=@a$, $b=@b$, $c=@c$. Vậy $@h=@t$.", a=a, b=b, c=c, h="abc" if hoi == "abc" else hoi, t=tri)
    return TLN(de, tri, lg)


@dang("0D3-2-2", muc="H", loai="tln", ten="Giá trị lớn nhất, nhỏ nhất của hàm bậc hai")
def max_min(r):
    a, h, k, f = parabol(r)
    tren_doan = r.dung()
    if not tren_doan:
        de = T(r"Giá trị @l của hàm số $y=@f$ bằng", l="nhỏ nhất" if a > 0 else "lớn nhất", f=f.tex())
        lg = T(r"Đỉnh $I@i$, $a@{s}0$ nên giá trị @l là $@k$.", i=td((h, k)), s=">" if a > 0 else "<", l="nhỏ nhất" if a > 0 else "lớn nhất", k=k)
        return TLN(de, k, lg)
    p = r.so(h - 4, h + 1)
    q = r.so(max(p + 1, h - 1), h + 4)
    lon = r.dung()
    vals = [(f(x), x) for x in (p, q)] + ([(f(h), h)] if p <= h <= q else [])
    kq = max(vals)[0] if lon else min(vals)[0]
    de = T(r"Giá trị @l của hàm số $y=@f$ trên đoạn $[@p;@q]$ bằng", l="lớn nhất" if lon else "nhỏ nhất", f=f.tex(), p=p, q=q)
    lg = T(r"Hoành độ đỉnh $x=@h$. So sánh các giá trị: ", h=h) + ", ".join("$f(%s)=%s$" % (L(x), L(v)) for v, x in vals) + T(r". Vậy giá trị cần tìm là $@k$.", k=kq)
    return TLN(de, kq, lg)


@dang("0D3-2-2", muc="H", loai="tn", ten="Bảng biến thiên của hàm bậc hai")
def bbt_bac2(r):
    a, h, k, f = parabol(r)
    dung = bbt10(h, k, a > 0)
    de = T(r"Bảng biến thiên sau là của hàm số nào?@b", b="\n" + dung)
    sai = [DT([a * h * h - k, 2 * a * h, a]), DT([-a * h * h + k, 2 * a * h, -a]), DT([a * h * h - k, -2 * a * h, a]), DT([-(a * h * h) + k, -2 * a * h, -a])]
    lg = T(r"Bảng biến thiên có đỉnh $@i$ và bề lõm @c nên $a@{s}0$. Hàm số $y=@f$ thoả mãn.", i=td((h, k)), c="hướng lên" if a > 0 else "hướng xuống", s=">" if a > 0 else "<", f=f.tex())
    return TN(de.replace("bảng biến thiên", "bảng biến thiên"), "y=" + f.tex(), ["y=" + g.tex() for g in sai if g.tex() != f.tex()], lg)


@dang("0D3-2-3", muc="N", loai="tn", ten="Đỉnh, trục đối xứng của parabol")
def dinh_truc(r):
    a, b, c = r.chon([1, -1, 2, -2, 3]), r.so(-4, 4) * 2, r.so(-6, 6)
    f = DT([c, b, a])
    h = F(-b, 2 * a)
    k = f(h)
    if r.dung():
        de = T(r"Toạ độ đỉnh $I$ của parabol $y=@f$ là", f=f.tex())
        dung = "I" + td((h, k))
        sai = ["I" + td(p) for p in [(-h, k), (h, -k), (-h, -k), (h, c), (h, f(-h))]]
        lg = T(r"$x_I=-\dfrac{b}{2a}=@h$, $y_I=f(@h)=@k$.", h=h, k=k)
    else:
        de = T(r"Trục đối xứng của parabol $y=@f$ là đường thẳng", f=f.tex())
        dung = "x=" + L(h)
        sai = ["x=" + L(-h), "y=" + L(h), "x=" + L(F(-b, a)), "x=" + L(k), "x=" + L(F(b, a))]
        lg = T(r"Trục đối xứng: $x=-\dfrac{b}{2a}=@h$.", h=h)
    return TN(de, dung, r.tron(sai), lg)


@dang("0D3-2-3", muc="H", loai="tn", ten="Nhận dạng parabol từ đồ thị")
def nhan_do_thi(r):
    a, h, k, f = parabol(r, (1, -1))
    x0, x1 = min(-1, h - 3) - 0.5, max(1, h + 3) + 0.5
    ys = [f(h - 2.5), f(h + 2.5), k, 0]
    y0, y1 = float(min(ys)) - 1, float(max(ys)) + 1
    hinh = do_thi(f.pgf(), x0, x1, y0, y1, diem=[(h, k)], ty_le=0.5, mien=(h - 2.6, h + 2.6))
    de = canh_hinh("Đường cong trong hình bên là đồ thị của hàm số nào sau đây?", hinh)
    sai = [DT([a * h * h - k, -2 * a * h, a]), DT([-a * h * h + k, 2 * a * h, -a]), DT([a * h * h + k, 2 * a * h, a]), DT([-a * h * h - k, 2 * a * h, -a])]
    lg = T(r"Đồ thị có đỉnh $@i$ và bề lõm @c nên $a@{s}0$. Chỉ hàm số $y=@f$ thoả mãn.", i=td((h, k)), c="hướng lên" if a > 0 else "hướng xuống", s=">" if a > 0 else "<", f=f.tex())
    return TN(de, "y=" + f.tex(), ["y=" + g.tex() for g in sai if g.tex() != f.tex()], lg)


@dang("0D3-2-3", muc="V", loai="ds", ten="Đúng/Sai: tính chất của parabol")
def ds_parabol(r):
    a, h, k, f = parabol(r)
    c = f(0)
    y = []
    d = r.dung()
    y.append(("Đồ thị có đỉnh $I%s$." % td((h, k) if d else (h, -k if k else 1)), d, "$x_I=%s$, $y_I=%s$." % (L(h), L(k))))
    d = r.dung()
    y.append(("Đồ thị cắt trục tung tại điểm có tung độ bằng $%s$." % L(c if d else c + 1), d, "Thay $x=0$ được $y=%s$." % L(c)))
    d = r.dung()
    t = "đồng biến" if d == (a > 0) else "nghịch biến"
    y.append(("Hàm số %s trên khoảng $%s$." % (t, kh(h, "+inf")), d, "Vì $a%s0$ nên hàm số %s trên $%s$." % (">" if a > 0 else "<", "đồng biến" if a > 0 else "nghịch biến", kh(h, "+inf"))))
    D = 16 * a * a * h * h - 16 * a * (a * h * h + k)  # (2ah)^2*4 ... tính trực tiếp
    D = f.hs[1] ** 2 - 4 * f.hs[2] * f.hs[0]
    n = 2 if D > 0 else (1 if D == 0 else 0)
    hien = n if r.dung() else r.chon([x for x in (0, 1, 2) if x != n])
    y.append(("Đồ thị cắt trục hoành tại $%d$ điểm phân biệt." % hien if hien != 0 else "Đồ thị không cắt trục hoành.", hien == n,
              "$\\Delta=%s$ nên đồ thị %s." % (L(D), "cắt trục hoành tại hai điểm" if n == 2 else ("tiếp xúc trục hoành" if n == 1 else "không cắt trục hoành"))))
    return DS(T(r"Cho hàm số $y=@f$.", f=f.tex()), y)


@dang("0D3-2-4", muc="H", loai="tln", ten="Giao điểm của parabol và đường thẳng")
def giao_diem(r):
    x1, x2 = r.chon_k(range(-4, 5), 2)
    a = r.chon([1, 1, -1, 2])
    k, t = r.so(-3, 3), r.so(-5, 5)
    # a(x-x1)(x-x2) + kx + t = parabol
    f = DT.tu_nghiem([x1, x2], a) + DT([t, k])
    d = DT([t, k])
    hoi = r.chon(["tong", "tich", "tongy"])
    tri = {"tong": x1 + x2, "tich": x1 * x2, "tongy": d(x1) + d(x2)}[hoi]
    ten = {"tong": "tổng hoành độ", "tich": "tích hoành độ", "tongy": "tổng tung độ"}[hoi]
    de = T(r"Parabol $(P)\colon y=@f$ cắt đường thẳng $d\colon y=@d$ tại hai điểm $A$, $B$. Tính @t của $A$ và $B$.", f=f.tex(), d=d.tex(), t=ten)
    pt = f - d
    lg = T(r"Phương trình hoành độ giao điểm: $@p=0\Leftrightarrow x=@a$ hoặc $x=@b$. Giao điểm $A@A$, $B@B$. Vậy @t bằng $@k$.", p=pt.tex(), a=x1, b=x2, A=td((x1, d(x1))), B=td((x2, d(x2))),
           t=ten, k=tri)
    return TLN(de, tri, lg)


@dang("0D3-2-4", muc="V", loai="tln", ten="Tham số để đường thẳng y = m cắt parabol")
def cat_y_m(r):
    a, h, k, f = parabol(r, (1, -1))
    N = r.so(5, 10)
    hoi = r.chon(["2", "0"])
    if hoi == "2":
        ms = [m for m in range(-N, N + 1) if (m > k if a > 0 else m < k)]
    else:
        ms = [m for m in range(-N, N + 1) if (m < k if a > 0 else m > k)]
    de = T(r"Có bao nhiêu giá trị nguyên của $m\in[-@N;@N]$ để đường thẳng $y=m$ @t?", N=N, t=("cắt parabol $y=%s$ tại hai điểm phân biệt" if hoi == "2" else "không cắt parabol $y=%s$") % f.tex())
    lg = T(r"Đỉnh $I@i$, $a@{s}0$. Đường thẳng $y=m$ @t khi $m@c@k$. Có $@n$ giá trị nguyên.", i=td((h, k)), s=">" if a > 0 else "<", t="cắt tại hai điểm" if hoi == "2" else "không cắt",
           c=">" if (a > 0) == (hoi == "2") else "<", k=k, n=len(ms))
    return TLN(de, len(ms), lg)


@dang("0D3-2-5", muc="V", loai="tln", ten="Hàm số chứa dấu giá trị tuyệt đối")
def tri_tuyet_doi(r):
    a = r.so(1, 4)
    c = r.so(-5, 5)
    N = r.so(8, 12)
    kieu = r.dung()
    if kieu:
        # x^2 - 2a|x| + c = m có 4 nghiệm ⇔ c - a^2 < m < c
        ms = [m for m in range(-N, N + 1) if c - a * a < m < c]
        de = T(r"Có bao nhiêu giá trị nguyên của tham số $m$ để phương trình $x^2-@b|x|@c=m$ có bốn nghiệm phân biệt?", b=2 * a, c=("+%d" % c) if c > 0 else (c if c else ""))
        lg = T(r"Đồ thị $y=x^2-@b|x|@c$ nhận $Oy$ làm trục đối xứng, có giá trị nhỏ nhất $@n$ tại $x=\pm @a$ và cắt $Oy$ tại $(0;@c2)$. Phương trình có bốn nghiệm khi $@n<m<@c2$. Có $@k$ giá trị nguyên.",
               b=2 * a, c=("+%d" % c) if c > 0 else (c if c else ""), n=c - a * a, a=a, c2=c, k=len(ms))
        if not ms:
            raise Lai()
        return TLN(de, len(ms), lg)
    p, q = sorted(r.chon_k(range(-4, 5), 2))
    # y = |(x-p)(x-q)| trên đoạn [p-1; q+1]: GTLN
    f = DT.tu_nghiem([p, q])
    lo, hi = p - 1, q + 1
    cand = [abs(f(x)) for x in (lo, hi, F(p + q, 2))]
    kq = max(cand)
    if not nguyen(kq):
        raise Lai()
    de = T(r"Giá trị lớn nhất của hàm số $y=\left|@f\right|$ trên đoạn $[@a;@b]$ bằng", f=f.tex(), a=lo, b=hi)
    lg = T(r"Xét $g(x)=@f$: $g(@a)=@u$, $g(@b)=@v$, $g\left(@m\right)=@w$. Vậy $\max y=@k$.", f=f.tex(), a=lo, u=f(lo), b=hi, v=f(hi), m=F(p + q, 2), w=f(F(p + q, 2)), k=kq)
    return TLN(de, kq, lg)


@dang("0D3-2-6", muc="V", loai="tln", ten="Bài toán thực tế: chuyển động ném, cổng parabol")
def thuc_te_bac2(r):
    kieu = r.so(0, 2)
    if kieu == 0:
        a = r.chon([F(49, 10), 5])
        v = r.so(2, 6) * 5
        h0 = r.so(1, 3)
        tm = F(v, 2 * a)
        hm = h0 + v * tm - a * tm * tm
        de = T(r"Một quả bóng được ném thẳng đứng lên từ độ cao $@h$ m với độ cao theo thời gian $h(t)=-@{a}t^2+@{v}t+@h$ (m), $t$ tính bằng giây. Độ cao lớn nhất của quả bóng là bao nhiêu mét (\textit{làm tròn kết quả đến hàng phần mười})?",
               h=h0, a=tp(a), v=v)
        lg = T(r"$h(t)$ đạt giá trị lớn nhất tại $t=\dfrac{@v}{2\cdot @a}=@t$, khi đó $h_{\max}=@m\approx @k$ (m).", v=v, a=tp(a), t=tm, m=hm, k=tp(hm, 1))
        return TLN(de, hm, lg, n=1)
    if kieu == 1:
        w = r.so(4, 12) * 2
        hh = r.so(5, 15)
        d = r.so(1, w // 2 - 1)
        x = F(w, 2) - d
        y = hh - Fraction(hh, (w // 2) ** 2) * x * x
        de = T(r"Một cổng có dạng parabol, khoảng cách giữa hai chân cổng là $@w$ m, chiều cao cổng là $@h$ m. Tính chiều cao của cổng tại điểm cách chân cổng $@d$ m (\textit{làm tròn kết quả đến hàng phần mười}).",
               w=w, h=hh, d=d)
        lg = T(r"Chọn hệ trục có gốc ở trung điểm hai chân cổng: $y=@h-\dfrac{@h}{@q}x^2$. Điểm cách chân cổng $@d$ m có $x=@x$, chiều cao $y=@y\approx @k$ (m).", h=hh, q=(w // 2) ** 2, d=d, x=x,
               y=y, k=tp(y, 1))
        return TLN(de, y, lg, n=1)
    p = r.so(2, 6) * 10
    c = r.so(1, 5) * 10
    k = r.so(1, 5)
    # lợi nhuận: bán giá x (nghìn đồng), số lượng (p - k(x - c))... L(x) = (x - c)(p' - kx)
    A = p + k * c
    xm = F(A + k * c, 2 * k)
    if not nguyen(xm):
        raise Lai()
    lm = (xm - c) * (A - k * xm)
    de = T(r"Một cửa hàng nhập một loại sản phẩm với giá $@c$ nghìn đồng. Nếu bán với giá $x$ nghìn đồng thì mỗi ngày bán được $@A-@{k}x$ sản phẩm. Để lợi nhuận mỗi ngày lớn nhất thì cửa hàng nên bán với giá bao nhiêu nghìn đồng?",
           c=c, A=A, k="" if k == 1 else k)
    lg = T(r"Lợi nhuận $L(x)=(x-@c)(@A-@{k}x)$ là hàm bậc hai có hệ số $x^2$ âm, đạt lớn nhất tại $x=\dfrac{@c+@q}{2}=@m$.", c=c, A=A, k="" if k == 1 else k, q=F(A, k), m=xm)
    return TLN(de, xm, lg)
