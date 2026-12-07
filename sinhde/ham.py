# -*- coding: utf-8 -*-
"""ham.py — công cụ chung cho các chương: đa thức, toạ độ, bảng biến thiên (tkzTab), đồ thị TikZ, bảng ghép nhóm."""
import math
from fractions import Fraction
from kmath_sinh import L, Lai, Can, can, F, tp, ng, td, to_hop

# ---------------------------------------------------------------- toạ độ


def cong(u, v):
    return tuple(a + b for a, b in zip(u, v))


def tru(u, v):
    return tuple(a - b for a, b in zip(u, v))


def nhan(k, u):
    return tuple(k * a for a in u)


def vh(u, v):
    return sum(a * b for a, b in zip(u, v))


def ch(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def bp(u):
    return vh(u, u)


def dai(u):
    return can(bp(u))


def khong(u):
    return all(a == 0 for a in u)


def gian_uoc(u):
    """Chia vectơ nguyên cho ƯCLN (giữ dấu thành phần khác 0 đầu tiên dương)."""
    u = [int(a) for a in u]
    g = 0
    for a in u:
        g = math.gcd(g, abs(a))
    if g == 0:
        return tuple(u)
    u = [a // g for a in u]
    for a in u:
        if a != 0:
            if a < 0:
                u = [-x for x in u]
            break
    return tuple(u)


def mp(n, d=0):
    """Phương trình mặt phẳng ax+by+cz+d=0."""
    s = to_hop([(n[0], "x"), (n[1], "y"), (n[2], "z")])
    d = Fraction(d)
    if d != 0:
        s += ("+" if d > 0 else "-") + L(abs(d))
    return s + "=0"


def _hieu(bien, a):
    """x-1, y+2, z."""
    a = Fraction(a)
    if a == 0:
        return bien
    return bien + ("-" if a > 0 else "+") + L(abs(a))


def dt_chinh_tac(M, u):
    """\\dfrac{x-1}{2}=\\dfrac{y+1}{-3}=\\dfrac{z}{1} (u không có thành phần 0)."""
    if any(a == 0 for a in u):
        raise Lai()
    return "=".join("\\dfrac{%s}{%s}" % (_hieu(b, m), L(a)) for b, m, a in zip("xyz", M, u))


def dt_tham_so(M, u, t="t"):
    """\\begin{cases}x=1+2t\\\\y=...\\end{cases}"""
    dong = []
    for b, m, a in zip("xyz", M, u):
        s = L(m) if m != 0 else ""
        if a != 0:
            s += to_hop([(a, t)], dau_cong_dau=bool(s))
        dong.append(b + "=" + (s or "0"))
    return "\\heva{&" + "\\\\&".join(dong) + "}"


# ---------------------------------------------------------------- đa thức (hệ số hữu tỉ)
class DT:
    """Đa thức: hs[i] là hệ số của x^i."""

    def __init__(self, hs):
        hs = [Fraction(c) for c in hs]
        while len(hs) > 1 and hs[-1] == 0:
            hs.pop()
        self.hs = hs or [Fraction(0)]

    @staticmethod
    def tu_nghiem(nghiem, a=1):
        p = DT([a])
        for r in nghiem:
            p = p * DT([-Fraction(r), 1])
        return p

    @property
    def bac(self):
        return len(self.hs) - 1

    def __call__(self, x):
        kq = 0
        for c in reversed(self.hs):
            kq = kq * x + c
        return kq

    def __add__(self, o):
        o = o if isinstance(o, DT) else DT([o])
        n = max(len(self.hs), len(o.hs))
        return DT([(self.hs[i] if i < len(self.hs) else 0) + (o.hs[i] if i < len(o.hs) else 0) for i in range(n)])

    __radd__ = __add__

    def __neg__(self):
        return DT([-c for c in self.hs])

    def __sub__(self, o):
        return self + (-(o if isinstance(o, DT) else DT([o])))

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, DT):
            return DT([c * o for c in self.hs])
        kq = [Fraction(0)] * (len(self.hs) + len(o.hs) - 1)
        for i, a in enumerate(self.hs):
            for j, b in enumerate(o.hs):
                kq[i + j] += a * b
        return DT(kq)

    __rmul__ = __mul__

    def dh(self):
        return DT([i * c for i, c in enumerate(self.hs)][1:] or [0])

    def nh(self):
        return DT([0] + [c / (i + 1) for i, c in enumerate(self.hs)])

    def tp(self, a, b):
        P = self.nh()
        return P(Fraction(b)) - P(Fraction(a))

    def tex(self, x="x"):
        ds = []
        for i in range(len(self.hs) - 1, -1, -1):
            c = self.hs[i]
            if c == 0:
                continue
            bien = "" if i == 0 else (x if i == 1 else "%s^%d" % (x, i) if i < 10 else "%s^{%d}" % (x, i))
            ds.append((c, bien))
        if not ds:
            return "0"
        s = ""
        for c, bien in ds:
            if bien == "":
                t = L(abs(c))
            elif abs(c) == 1:
                t = bien
            else:
                t = L(abs(c)) + bien
            s += ("-" if c < 0 else ("+" if s else "")) + t
        return s

    def pgf(self, x="\\x"):
        """Biểu thức cho TikZ plot: 1*(\\x)^3-3*(\\x)^2+2."""
        s = ""
        for i, c in enumerate(self.hs):
            if c == 0:
                continue
            t = "%s" % repr(float(c))
            if i:
                t += "*(%s)^%d" % (x, i) if i > 1 else "*(%s)" % x
            s += ("+" if s and not t.startswith("-") else "") + t
        return s or "0"


def nguyen(x):
    return Fraction(x).denominator == 1


# ---------------------------------------------------------------- bảng biến thiên
def _o(x):
    if x in ("-inf", "+inf"):
        return "$-\\infty$" if x == "-inf" else "$+\\infty$"
    return "$" + L(x) + "$"


def bbt(xs, dau, ys, ten="y", dh="y'"):
    """xs: các mốc x (kể cả '-inf','+inf'); dau: dấu trên mỗi khoảng ('+'/'-');
    ys: giá trị tại các mốc. Mốc giữa là nghiệm đạo hàm (ghi 0)."""
    hang_dau = " , " + " , 0 , ".join(dau) + " , "
    hang_dau = hang_dau.replace(" 0 ", " $0$ ")
    var = []
    for i, y in enumerate(ys):
        if i == 0:
            k = "-" if dau[0] == "+" else "+"
        elif i == len(ys) - 1:
            k = "+" if dau[-1] == "+" else "-"
        else:
            k = "+" if (dau[i - 1] == "+" and dau[i] == "-") else "-" if (dau[i - 1] == "-" and dau[i] == "+") else "R"
        var.append(k + "/" + _o(y))
    return ("\\begin{center}\n\\begin{tikzpicture}[>=stealth, font=\\footnotesize, line join=round, line cap=round]\n"
            "\\tkzTabInit[nocadre=false,lgt=1.2,espcl=2,deltacl=0.6]{$x$/.7,$%s$/.7,$%s$/2}\n{%s}\n"
            "\\tkzTabLine{%s}\n\\tkzTabVar{%s}\n\\end{tikzpicture}\n\\end{center}") % (
        dh, ten, " , ".join(_o(x) for x in xs), hang_dau.strip(), " , ".join(var))


def bbt_da_thuc(f, nghiem, ten="f(x)", dh="f'(x)"):
    """BBT của đa thức f (bậc 3 hoặc 4) với các nghiệm đơn của f' (đã sắp)."""
    nghiem = sorted(Fraction(r) for r in nghiem)
    fp = f.dh()
    moc = [nghiem[0] - 1] + [(nghiem[i] + nghiem[i + 1]) / 2 for i in range(len(nghiem) - 1)] + [nghiem[-1] + 1]
    dau = ["+" if fp(m) > 0 else "-" for m in moc]
    a = f.hs[-1]
    trai = "+inf" if (f.bac % 2 == 0) == (a > 0) else "-inf"
    phai = "+inf" if a > 0 else "-inf"
    return bbt(["-inf"] + nghiem + ["+inf"], dau, [trai] + [f(r) for r in nghiem] + [phai], ten, dh), dau


# ---------------------------------------------------------------- đồ thị
def do_thi(bt_pgf, x0, x1, y0, y1, diem=(), nhan_truc=(), ten="", ty_le=0.6, mien=None):
    """Đồ thị TikZ có trục, lưới chấm các điểm đặc biệt. diem: [(x,y)] vẽ nét đứt chiếu xuống trục."""
    d0, d1 = mien if mien else (x0 + 0.2, x1 - 0.2)
    s = ["\\begin{tikzpicture}[scale=%s,>=stealth,font=\\footnotesize,line join=round,line cap=round]" % ty_le,
         "\\draw[->] (%s,0)--(%s,0) node[below left]{$x$};" % (x0, x1),
         "\\draw[->] (0,%s)--(0,%s) node[below left]{$y$};" % (y0, y1),
         "\\draw (0,0) node[below left]{$O$};"]
    for (x, y) in diem:
        x, y = float(x), float(y)
        s.append("\\draw[dashed] (%g,0)--(%g,%g)--(0,%g);" % (x, x, y, y))
        if abs(x) > 1e-9:
            s.append("\\draw (%g,0) node[%s]{$%s$};" % (x, "above" if y < 0 else "below", L(Fraction(x).limit_denominator(100))))
        if abs(y) > 1e-9:
            s.append("\\draw (0,%g) node[%s]{$%s$};" % (y, "right" if x < 0 else "left", L(Fraction(y).limit_denominator(100))))
        s.append("\\fill (%g,%g) circle (1.5pt);" % (x, y))
    s.append("\\begin{scope}\\clip (%s,%s) rectangle (%s,%s);" % (x0, y0, x1, y1))
    s.append("\\draw[thick,smooth,samples=120,domain=%g:%g] plot (\\x,{%s});" % (d0, d1, bt_pgf))
    s.append("\\end{scope}")
    if ten:
        s.append("\\draw (%g,%g) node[right]{$%s$};" % (x1 - 1.6, y1 - 0.4, ten))
    s.append("\\end{tikzpicture}")
    return "\n".join(s)


def canh_hinh(noi_dung, hinh):
    """Đặt đề bên trái, hình bên phải (\\immini của ex_test)."""
    return "\\immini{" + noi_dung + "}{" + hinh + "}"


# ---------------------------------------------------------------- bảng ghép nhóm
def bang_ghep(dau, rong, tan_so, ten_x="Nhóm", ten_n="Tần số"):
    """Bảng số liệu ghép nhóm [dau; dau+rong) …"""
    nhom = ["$[%s;%s)$" % (L(dau + i * rong), L(dau + (i + 1) * rong)) for i in range(len(tan_so))]
    cot = "|c|" + "c|" * len(tan_so)
    return ("\\begin{center}\n\\begin{tabular}{%s}\n\\hline\n%s & %s \\\\\n\\hline\n%s & %s \\\\\n\\hline\n\\end{tabular}\n\\end{center}") % (
        cot, ten_x, " & ".join(nhom), ten_n, " & ".join("$%d$" % n for n in tan_so))


def tu_phan_vi(dau, rong, tan_so, k):
    """Q_k (k=1,2,3) của mẫu ghép nhóm theo SGK: u_m + (kn/4 - C)/n_m · h. Trả (giá trị Fraction, chỉ số nhóm, C)."""
    n = sum(tan_so)
    vt = Fraction(k * n, 4)
    C = 0
    for i, m in enumerate(tan_so):
        if C + m >= vt and m > 0:
            return Fraction(dau) + i * Fraction(rong) + (vt - C) / m * Fraction(rong), i, C
        C += m
    raise Lai()


def trung_binh(dau, rong, tan_so):
    n = sum(tan_so)
    return sum((Fraction(dau) + (i + Fraction(1, 2)) * rong) * m for i, m in enumerate(tan_so)) / n


def phuong_sai(dau, rong, tan_so):
    n = sum(tan_so)
    tb = trung_binh(dau, rong, tan_so)
    return sum(m * ((Fraction(dau) + (i + Fraction(1, 2)) * rong) - tb) ** 2 for i, m in enumerate(tan_so)) / n


def gan_dung(x, n):
    """Chuỗi LaTeX của số làm tròn n chữ số, kèm '=' nếu chính xác hoặc '\\approx'."""
    v = float(x)
    s = tp(v, n)
    return ("=" if abs(round(v, n) - v) < 1e-12 else "\\approx ") + s
