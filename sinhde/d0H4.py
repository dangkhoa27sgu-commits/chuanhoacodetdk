# -*- coding: utf-8 -*-
"""Chương 0H4 — Hệ thức lượng trong tam giác (lớp 10)."""
import math
from fractions import Fraction
from kmath_sinh import dang, TN, DS, TLN, Lai, L, T, F, tp, can, Can, SIN, COS

GOC = [30, 45, 60, 120, 135, 150]
TAN = {0: F(0), 30: Can(F(1, 3), 3), 45: F(1), 60: Can(1, 3), 120: Can(-1, 3), 135: F(-1), 150: Can(F(-1, 3), 3), 180: F(0)}


def rad(d):
    return math.radians(d)


def sd(x):
    """số chính xác → LaTeX, có ngoặc khi âm."""
    s = L(x)
    return s


# ================================================================ BÀI 1 — GIÁ TRỊ LƯỢNG GIÁC CỦA GÓC 0°–180°
@dang("0H4-1-1", muc="N", loai="tn", ten="Dấu của giá trị lượng giác")
def xet_dau(r):
    tu = r.dung()
    kieu = r.chon(["sin", "cos", "tan", "cot"])
    dau = {"sin": True, "cos": not tu, "tan": not tu, "cot": not tu}
    de = T(r"Cho góc $\alpha$ thoả mãn $@k$. Khẳng định nào sau đây đúng?", k="90^\\circ<\\alpha<180^\\circ" if tu else "0^\\circ<\\alpha<90^\\circ")
    ds = []
    for f in ["sin", "cos", "tan", "cot"]:
        ds.append(("\\%s\\alpha%s0" % (f, ">" if dau[f] else "<"), True))
        ds.append(("\\%s\\alpha%s0" % (f, "<" if dau[f] else ">"), False))
    dung = "\\%s\\alpha%s0" % (kieu, ">" if dau[kieu] else "<")
    sai = [s for s, d in ds if not d]
    lg = "Với $%s$: $\\sin\\alpha>0$, $\\cos\\alpha%s0$, $\\tan\\alpha%s0$, $\\cot\\alpha%s0$." % ("90^\\circ<\\alpha<180^\\circ" if tu else "0^\\circ<\\alpha<90^\\circ", "<" if tu else ">", "<" if tu else ">", "<" if tu else ">")
    return TN(de, dung, r.tron(sai), lg)


@dang("0H4-1-1", muc="H", loai="ds", ten="Đúng/Sai: dấu và giá trị lượng giác của góc tù")
def ds_dau(r):
    a = r.chon([100, 110, 120, 130, 135, 140, 150, 160, 170])
    b = r.chon([20, 30, 40, 50, 60, 70])
    y = []
    y.append(("$\\sin %d^\\circ>0$." % a, True, "Góc từ $0^\\circ$ đến $180^\\circ$ có sin không âm."))
    y.append(("$\\cos %d^\\circ>0$." % a, False, "Góc tù có côsin âm."))
    d = r.dung()
    y.append(("$\\sin %d^\\circ=\\sin %d^\\circ$." % (a, 180 - a if d else a - 90), d or (180 - a) == (a - 90), "$\\sin(180^\\circ-\\alpha)=\\sin\\alpha$ nên $\\sin %d^\\circ=\\sin %d^\\circ$." % (a, 180 - a)))
    d = r.dung()
    y.append(("$\\cos %d^\\circ=%s\\cos %d^\\circ$." % (180 - b, "-" if d else "", b), d, "$\\cos(180^\\circ-\\alpha)=-\\cos\\alpha$."))
    return DS("Xét tính đúng sai của các khẳng định sau.", y)


@dang("0H4-1-2", muc="N", loai="tn", ten="Giá trị lượng giác của các góc đặc biệt")
def gt_dac_biet(r):
    a, b = r.chon_k([0, 30, 45, 60, 90, 120, 135, 150, 180], 2)
    f1, f2 = r.chon(["sin", "cos"]), r.chon(["sin", "cos"])
    v1 = (SIN if f1 == "sin" else COS)[a]
    v2 = (SIN if f2 == "sin" else COS)[b]
    dau = r.chon(["+", "-"])
    try:
        kq = v1 + v2 if dau == "+" else v1 - v2
    except TypeError:
        raise Lai()
    if not isinstance(kq, (int, Fraction)):
        raise Lai()
    de = T(r"Giá trị của biểu thức $\@f @a^\circ@d\@g @b^\circ$ bằng", f=f1, a=a, d=dau, g=f2, b=b)
    lg = T(r"$\@f @a^\circ=@u$, $\@g @b^\circ=@v$ nên biểu thức bằng $@k$.", f=f1, a=a, u=v1, g=f2, b=b, v=v2, k=kq)
    return TN(de, kq, [kq + 1, -kq if kq else F(1, 2), kq - F(1, 2), kq + F(1, 2), 2 * kq if kq else 1], lg)


@dang("0H4-1-2", muc="H", loai="tn", ten="Tính giá trị lượng giác khi biết một giá trị")
def biet_mot(r):
    p, q = r.chon([(1, 3), (2, 3), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5), (5, 13), (12, 13), (1, 2), (8, 17), (15, 17)])
    tu = r.dung()
    s = F(p, q)
    c = can(1 - s * s)
    if tu:
        c = -c
    hoi = r.chon(["cos", "tan"])
    kq = c if hoi == "cos" else s / c
    de = T(r"Cho góc $\alpha$ với $@k$ và $\sin\alpha=@s$. Tính $\@h\alpha$.", k="90^\\circ<\\alpha<180^\\circ" if tu else "0^\\circ<\\alpha<90^\\circ", s=s, h=hoi)
    lg = T(r"$\cos^2\alpha=1-\sin^2\alpha=@c2$; vì $\alpha$ @g nên $\cos\alpha=@c$@t.", c2=1 - s * s, g="tù" if tu else "nhọn", c=c, t="" if hoi == "cos" else ", $\\tan\\alpha=\\dfrac{\\sin\\alpha}{\\cos\\alpha}=%s$" % L(kq))
    sai = [-kq, (s / c if hoi == "cos" else c), (-(s / c) if hoi == "cos" else -c), 1 - s, s]
    return TN(de, kq, sai, lg)


@dang("0H4-1-3", muc="H", loai="tln", ten="Tính giá trị biểu thức lượng giác khi biết tan")
def bieu_thuc_tan(r):
    t = r.chon([F(k) for k in range(-5, 6) if k not in (0, 1, -1)] + [F(1, 2), F(1, 3), F(-1, 2), F(3, 2)])
    a, b, c, d = r.so(1, 4), r.so(-4, 4, khac0=True), r.so(1, 4), r.so(-4, 4, khac0=True)
    mau = c * t + d
    if mau == 0:
        raise Lai()
    kq = (a * t + b) / mau
    try:
        from kmath_sinh import dap_so
        dap_so(kq)
    except Lai:
        raise
    f = lambda x, y: ("%s\\sin\\alpha" % ("" if x == 1 else x)) + ("+" if y > 0 else "-") + ("%s\\cos\\alpha" % ("" if abs(y) == 1 else abs(y)))
    de = T(r"Cho $\tan\alpha=@t$. Tính giá trị biểu thức $P=\dfrac{@u}{@v}$.", t=t, u=f(a, b), v=f(c, d))
    lg = T(r"Chia cả tử và mẫu cho $\cos\alpha\ne 0$: $P=\dfrac{@a\tan\alpha@b}{@c\tan\alpha@d}=@k$.", a="" if a == 1 else a, b=("+%d" % b) if b > 0 else b, c="" if c == 1 else c,
           d=("+%d" % d) if d > 0 else d, k=kq)
    return TLN(de, kq, lg)


@dang("0H4-1-3", muc="N", loai="tn", ten="Hệ thức giữa giá trị lượng giác của hai góc bù nhau")
def hai_goc_bu(r):
    bo = [("\\sin(180^\\circ-\\alpha)=\\sin\\alpha", ["\\sin(180^\\circ-\\alpha)=-\\sin\\alpha", "\\sin(180^\\circ-\\alpha)=\\cos\\alpha"]),
          ("\\cos(180^\\circ-\\alpha)=-\\cos\\alpha", ["\\cos(180^\\circ-\\alpha)=\\cos\\alpha", "\\cos(180^\\circ-\\alpha)=\\sin\\alpha"]),
          ("\\tan(180^\\circ-\\alpha)=-\\tan\\alpha", ["\\tan(180^\\circ-\\alpha)=\\tan\\alpha", "\\tan(180^\\circ-\\alpha)=\\cot\\alpha"]),
          ("\\sin^2\\alpha+\\cos^2\\alpha=1", ["\\sin\\alpha+\\cos\\alpha=1", "\\sin^2\\alpha-\\cos^2\\alpha=1"]),
          ("1+\\tan^2\\alpha=\\dfrac{1}{\\cos^2\\alpha}", ["1+\\tan^2\\alpha=\\dfrac{1}{\\sin^2\\alpha}", "1-\\tan^2\\alpha=\\dfrac{1}{\\cos^2\\alpha}"]),
          ("\\tan\\alpha\\cdot\\cot\\alpha=1", ["\\tan\\alpha\\cdot\\cot\\alpha=-1", "\\tan\\alpha+\\cot\\alpha=1"])]
    dung, s1 = r.chon(bo)
    sai = s1 + sum((x[1] for x in bo if x[0] != dung), [])
    de = "Với góc $\\alpha$ ($0^\\circ<\\alpha<180^\\circ$, $\\alpha\\ne 90^\\circ$), khẳng định nào sau đây đúng?"
    return TN(de, dung, s1 + r.chon_k([s for s in sai if s not in s1], 2), "Theo các hệ thức lượng giác cơ bản: $%s$." % dung)


# ================================================================ BÀI 2 — ĐỊNH LÍ SIN, CÔSIN
def bo_ba_cos():
    ds = []
    for a in range(2, 16):
        for b in range(a, 16):
            for g in (60, 120):
                c2 = a * a + b * b - (a * b if g == 60 else -a * b)
                c = math.isqrt(c2)
                if c * c == c2:
                    ds.append((a, b, c, g))
    return ds


BO_COS = bo_ba_cos()
TAM_GIAC_HERON = [(13, 14, 15), (5, 12, 13), (6, 8, 10), (9, 10, 17), (10, 13, 13), (7, 15, 20), (13, 20, 21), (11, 13, 20), (5, 5, 6), (5, 5, 8), (10, 17, 21), (15, 20, 25), (8, 15, 17), (13, 13, 24), (9, 12, 15), (12, 16, 20)]


@dang("0H4-2-1", muc="H", loai="tln", ten="Định lí côsin: tính cạnh")
def dl_cos(r):
    a, b, c, g = r.chon(BO_COS)
    if r.dung():
        a, b = b, a
    A, B, Cc = r.diem(3)
    de = T(r"Cho tam giác $@P$ có $@{B}@{C}=@a$, $@{C}@{A}=@b$ và $\widehat{@{C}}=@g^\circ$. Tính độ dài cạnh $@{A}@{B}$.", P=A + B + Cc, A=A, B=B, C=Cc, a=a, b=b, g=g)
    lg = T(r"$@{A}@{B}^2=@a^2+@b^2-2\cdot @a\cdot @b\cdot\cos @g^\circ=@q$, suy ra $@{A}@{B}=@c$.", A=A, B=B, a=a, b=b, g=g, q=c * c, c=c)
    return TLN(de, c, lg)


@dang("0H4-2-1", muc="H", loai="tln", ten="Định lí côsin: tính góc; định lí sin: bán kính ngoại tiếp")
def dl_sin(r):
    if r.dung():
        a, b, c, g = r.chon(BO_COS)
        A, B, Cc = r.diem(3)
        de = T(r"Cho tam giác $@P$ có $@{A}@{B}=@c$, $@{B}@{C}=@a$, $@{C}@{A}=@b$. Tính số đo góc $\widehat{@{C}}$ (đơn vị: độ).", P=A + B + Cc, A=A, B=B, C=Cc, a=a, b=b, c=c)
        lg = T(r"$\cos\widehat{@{C}}=\dfrac{@a^2+@b^2-@c^2}{2\cdot @a\cdot @b}=@k$, suy ra $\widehat{@{C}}=@g^\circ$.", C=Cc, a=a, b=b, c=c, k=F(a * a + b * b - c * c, 2 * a * b), g=g)
        return TLN(de, g, lg)
    g = r.chon([30, 45, 60, 120, 135, 150])
    R = r.so(2, 9)
    a = 2 * R * SIN[g]
    A, B, Cc = r.diem(3)
    de = T(r"Cho tam giác $@P$ có $@{B}@{C}=@a$ và $\widehat{@{A}}=@g^\circ$. Tính bán kính $R$ của đường tròn ngoại tiếp tam giác.", P=A + B + Cc, A=A, B=B, C=Cc, a=a, g=g)
    lg = T(r"Theo định lí sin: $2R=\dfrac{@{B}@{C}}{\sin @g^\circ}=\dfrac{@a}{@s}=@d$, suy ra $R=@R$.", B=B, C=Cc, g=g, a=a, s=SIN[g], d=2 * R, R=R)
    return TLN(de, R, lg)


@dang("0H4-2-2", muc="H", loai="tln", ten="Công thức diện tích tam giác, bán kính nội tiếp, ngoại tiếp")
def dien_tich(r):
    a, b, c = r.chon(TAM_GIAC_HERON)
    k = r.chon([1, 1, 2])
    a, b, c = a * k, b * k, c * k
    p = F(a + b + c, 2)
    S = math.isqrt(int(p * (p - a) * (p - b) * (p - c)))
    hoi = r.chon(["S", "r", "R", "h"])
    if hoi == "S":
        kq, ten = S, "diện tích $S$ của tam giác"
        lg = T(r"$p=@p$, $S=\sqrt{p(p-a)(p-b)(p-c)}=@S$.", p=p, S=S)
    elif hoi == "r":
        kq, ten = F(S) / p, "bán kính $r$ của đường tròn nội tiếp tam giác"
        lg = T(r"$p=@p$, $S=@S$, $r=\dfrac{S}{p}=@k$.", p=p, S=S, k=kq)
    elif hoi == "R":
        kq, ten = F(a * b * c, 4 * S), "bán kính $R$ của đường tròn ngoại tiếp tam giác"
        lg = T(r"$S=@S$, $R=\dfrac{abc}{4S}=\dfrac{@t}{@m}=@k$.", S=S, t=a * b * c, m=4 * S, k=kq)
    else:
        kq, ten = F(2 * S, a), "độ dài đường cao ứng với cạnh dài $%d$" % a
        lg = T(r"$S=@S$, $h=\dfrac{2S}{@a}=@k$.", S=S, a=a, k=kq)
    from kmath_sinh import dap_so
    try:
        dap_so(kq)
        n = None
    except Lai:
        n = 2
        ten += " (\\textit{làm tròn kết quả đến hàng phần trăm})"
    de = T(r"Cho tam giác có độ dài ba cạnh là $@a$, $@b$, $@c$. Tính @t.", a=a, b=b, c=c, t=ten)
    return TLN(de, kq, lg, n=n)


@dang("0H4-2-2", muc="H", loai="tln", ten="Diện tích tam giác biết hai cạnh và góc xen giữa")
def dien_tich_goc(r):
    b, c = r.so(2, 12), r.so(2, 12)
    g = r.chon([30, 150, 30, 60, 45, 120, 135])
    S = F(1, 2) * b * c * SIN[g]
    v = float(S)
    A, B, Cc = r.diem(3)
    from kmath_sinh import dap_so
    try:
        dap_so(S)
        n, lt = None, ""
    except Lai:
        n, lt = 1, " (\\textit{làm tròn kết quả đến hàng phần mười})"
    de = T(r"Cho tam giác $@P$ có $@{A}@{B}=@c$, $@{A}@{C}=@b$, $\widehat{@{A}}=@g^\circ$. Tính diện tích tam giác $@P$@l.", P=A + B + Cc, A=A, B=B, C=Cc, b=b, c=c, g=g, l=lt)
    lg = T(r"$S=\dfrac{1}{2}\cdot @c\cdot @b\cdot\sin @g^\circ=@S@x$.", c=c, b=b, g=g, S=S, x="" if n is None else "\\approx " + tp(v, 1))
    return TLN(de, S, lg, n=n)


@dang("0H4-2-3", muc="H", loai="tn", ten="Hệ thức trong tam giác")
def he_thuc(r):
    bo = [
        ("\\sin(%(A)s+%(B)s)=\\sin %(C)s", ["\\sin(%(A)s+%(B)s)=-\\sin %(C)s", "\\sin(%(A)s+%(B)s)=\\cos %(C)s", "\\sin(%(A)s+%(B)s)=-\\cos %(C)s"]),
        ("\\cos(%(A)s+%(B)s)=-\\cos %(C)s", ["\\cos(%(A)s+%(B)s)=\\cos %(C)s", "\\cos(%(A)s+%(B)s)=\\sin %(C)s", "\\cos(%(A)s+%(B)s)=-\\sin %(C)s"]),
        ("%(a)s^2=%(b)s^2+%(c)s^2-2%(b)s%(c)s\\cos %(A)s", ["%(a)s^2=%(b)s^2+%(c)s^2+2%(b)s%(c)s\\cos %(A)s", "%(a)s^2=%(b)s^2+%(c)s^2-%(b)s%(c)s\\cos %(A)s", "%(a)s^2=%(b)s^2-%(c)s^2-2%(b)s%(c)s\\cos %(A)s", "%(a)s^2=%(b)s^2+%(c)s^2-2%(b)s%(c)s\\sin %(A)s"]),
        ("\\dfrac{%(a)s}{\\sin %(A)s}=2R", ["\\dfrac{%(a)s}{\\sin %(A)s}=R", "\\dfrac{\\sin %(A)s}{%(a)s}=2R", "\\dfrac{%(a)s}{\\cos %(A)s}=2R", "\\dfrac{%(a)s}{\\sin %(B)s}=2R"]),
        ("S=\\dfrac{1}{2}%(b)s%(c)s\\sin %(A)s", ["S=%(b)s%(c)s\\sin %(A)s", "S=\\dfrac{1}{2}%(b)s%(c)s\\cos %(A)s", "S=\\dfrac{1}{2}%(a)s%(b)s\\sin %(A)s"]),
        ("S=\\dfrac{abc}{4R}", ["S=\\dfrac{abc}{2R}", "S=\\dfrac{abc}{R}", "S=4Rabc"]),
        ("S=pr", ["S=2pr", "S=\\dfrac{pr}{2}", "S=\\dfrac{p}{r}"]),
        ("\\cos %(A)s=\\dfrac{%(b)s^2+%(c)s^2-%(a)s^2}{2%(b)s%(c)s}", ["\\cos %(A)s=\\dfrac{%(b)s^2+%(c)s^2+%(a)s^2}{2%(b)s%(c)s}", "\\cos %(A)s=\\dfrac{%(a)s^2+%(b)s^2-%(c)s^2}{2%(a)s%(b)s}", "\\cos %(A)s=\\dfrac{%(b)s^2+%(c)s^2-%(a)s^2}{%(b)s%(c)s}"]),
        ("\\sin %(A)s=\\sin(%(B)s+%(C)s)", ["\\sin %(A)s=-\\sin(%(B)s+%(C)s)", "\\sin %(A)s=\\cos(%(B)s+%(C)s)", "\\cos %(A)s=\\cos(%(B)s+%(C)s)"]),
        ("%(b)s=2R\\sin %(B)s", ["%(b)s=R\\sin %(B)s", "%(b)s=2R\\cos %(B)s", "%(b)s=2R\\sin %(A)s"]),
    ]
    p = r.chon([("A", "B", "C"), ("B", "C", "A"), ("C", "A", "B"), ("A", "C", "B"), ("B", "A", "C"), ("C", "B", "A")])
    m = {"A": p[0], "B": p[1], "C": p[2], "a": p[0].lower(), "b": p[1].lower(), "c": p[2].lower()}
    dung, sai = r.chon(bo)
    dung, sai = dung % m, [s % m for s in sai]
    de = "Cho tam giác $ABC$ có $BC=a$, $CA=b$, $AB=c$, bán kính đường tròn ngoại tiếp $R$, nội tiếp $r$, nửa chu vi $p$ và diện tích $S$. "
    if r.dung(0.65):
        return TN(de + "Khẳng định nào sau đây đúng?", dung, r.tron(sai), "Theo hệ thức lượng trong tam giác: $%s$." % dung)
    d2 = [x % m for x, _ in r.chon_k([b_ for b_ in bo if b_[0] % m != dung], 3)]
    s0 = r.chon(sai)
    return TN(de + "Khẳng định nào sau đây \\textbf{sai}?", s0, d2, "Hệ thức đúng phải là $%s$." % dung)

@dang("0H4-2-4", muc="H", loai="tn", ten="Nhận dạng tam giác theo độ dài ba cạnh")
def nhan_dang(r):
    for _ in range(50):
        a, b, c = sorted(r.so(2, 20) for _ in range(3))
        if a + b > c:
            break
    else:
        raise Lai()
    t = a * a + b * b - c * c
    loai = "vuông" if t == 0 else ("nhọn" if t > 0 else "tù")
    if r.dung(0.3):
        x, y, z = r.chon([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10), (9, 12, 15), (20, 21, 29)])
        a, b, c, loai, t = x, y, z, "vuông", 0
    sx = r.tron([a, b, c])
    de = T(r"Tam giác có độ dài ba cạnh là $@x$, $@y$, $@z$ là tam giác", x=sx[0], y=sx[1], z=sx[2])
    dung = "tam giác " + loai
    sai = ["tam giác " + x for x in ["nhọn", "vuông", "tù"] if x != loai] + ["tam giác đều" if a != c else "tam giác vuông cân"]
    lg = T(r"Cạnh lớn nhất là $@c$; so sánh: $@a^2+@b^2-@c^2=@t$ nên góc lớn nhất @g, tam giác @l.", a=a, b=b, c=c, t=t, g="vuông" if t == 0 else ("nhọn" if t > 0 else "tù"), l=loai)
    return TN(de, dung, sai, lg, bao=False)


# ================================================================ BÀI 3 — GIẢI TAM GIÁC, ỨNG DỤNG
@dang("0H4-3-1", muc="V", loai="tln", ten="Giải tam giác")
def giai_tg(r):
    A_, B_ = r.so(3, 9) * 10, r.so(3, 9) * 10
    if A_ + B_ >= 170:
        raise Lai()
    C_ = 180 - A_ - B_
    a = r.so(5, 20)
    P, Q, S = r.diem(3)
    hoi = r.dung()
    if hoi:
        kq = a * math.sin(rad(B_)) / math.sin(rad(A_))
        de = T(r"Cho tam giác $@T$ có $@{Q}@{S}=@a$, $\widehat{@{P}}=@A^\circ$, $\widehat{@{Q}}=@B^\circ$. Tính độ dài cạnh $@{P}@{S}$ (\textit{làm tròn kết quả đến hàng phần mười}).",
               T=P + Q + S, P=P, Q=Q, S=S, a=a, A=A_, B=B_)
        lg = T(r"Định lí sin: $@{P}@{S}=\dfrac{@{Q}@{S}\cdot\sin @B^\circ}{\sin @A^\circ}\approx @k$.", P=P, S=S, Q=Q, B=B_, A=A_, k=tp(kq, 1))
    else:
        kq = a * math.sin(rad(C_)) / math.sin(rad(A_))
        de = T(r"Cho tam giác $@T$ có $@{Q}@{S}=@a$, $\widehat{@{P}}=@A^\circ$, $\widehat{@{Q}}=@B^\circ$. Tính độ dài cạnh $@{P}@{Q}$ (\textit{làm tròn kết quả đến hàng phần mười}).",
               T=P + Q + S, P=P, Q=Q, S=S, a=a, A=A_, B=B_)
        lg = T(r"$\widehat{@{S}}=180^\circ-@A^\circ-@B^\circ=@C^\circ$. Định lí sin: $@{P}@{Q}=\dfrac{@{Q}@{S}\cdot\sin @C^\circ}{\sin @A^\circ}\approx @k$.", S=S, A=A_, B=B_, C=C_, P=P, Q=Q,
               k=tp(kq, 1))
    return TLN(de, kq, lg, n=1)


@dang("0H4-3-2", muc="V", loai="tln", ten="Ứng dụng thực tế của hệ thức lượng")
def thuc_te(r):
    kieu = r.chon(["cao", "ho", "tau"])
    if kieu == "cao":
        d = r.so(10, 50)
        a1, a2 = sorted(r.chon_k([25, 30, 35, 40, 45, 50, 55, 60], 2))
        # đứng tại A nhìn đỉnh với góc a1, tiến lại d m tới B nhìn với góc a2 > a1
        h = d * math.sin(rad(a1)) * math.sin(rad(a2)) / math.sin(rad(a2 - a1))
        de = T(r"Để đo chiều cao của một toà tháp, người ta đứng tại điểm $A$ nhìn đỉnh tháp với góc nâng $@a^\circ$, rồi tiến thẳng về phía tháp $@d$ m đến điểm $B$ thì nhìn đỉnh tháp với góc nâng $@b^\circ$. Tính chiều cao của tháp (đơn vị: m, \textit{làm tròn kết quả đến hàng phần mười}; bỏ qua chiều cao người đo).",
               a=a1, d=d, b=a2)
        lg = T(r"Gọi $C$ là đỉnh tháp. Trong tam giác $ABC$: $\widehat{ACB}=@g^\circ$, $BC=\dfrac{@d\sin @a^\circ}{\sin @g^\circ}$. Chiều cao $h=BC\sin @b^\circ\approx @k$ (m).", g=a2 - a1, d=d, a=a1,
               b=a2, k=tp(h, 1))
        return TLN(de, h, lg, n=1)
    if kieu == "ho":
        a, b = r.so(20, 90), r.so(20, 90)
        g = r.chon([40, 50, 60, 70, 80, 100, 110, 120])
        c = math.sqrt(a * a + b * b - 2 * a * b * math.cos(rad(g)))
        de = T(r"Để đo khoảng cách giữa hai điểm $A$, $B$ ở hai bên bờ hồ, người ta chọn điểm $C$ sao cho $CA=@a$ m, $CB=@b$ m và $\widehat{ACB}=@g^\circ$. Tính khoảng cách $AB$ (đơn vị: m, \textit{làm tròn kết quả đến hàng đơn vị}).",
               a=a, b=b, g=g)
        lg = T(r"$AB^2=@a^2+@b^2-2\cdot @a\cdot @b\cos @g^\circ$, suy ra $AB\approx @k$ (m).", a=a, b=b, g=g, k=tp(c, 0))
        return TLN(de, c, lg, n=0)
    v1, v2 = r.so(10, 30), r.so(10, 30)
    t = r.chon([1, 2])
    g = r.chon([60, 90, 120, 45, 135])
    a, b = v1 * t, v2 * t
    c = math.sqrt(a * a + b * b - 2 * a * b * math.cos(rad(g)))
    de = T(r"Hai tàu thuỷ cùng xuất phát từ một cảng, đi theo hai hướng hợp với nhau góc $@g^\circ$ với vận tốc lần lượt $@u$ km/h và $@v$ km/h. Sau $@t$ giờ hai tàu cách nhau bao nhiêu km (\textit{làm tròn kết quả đến hàng phần mười})?",
           g=g, u=v1, v=v2, t=t)
    lg = T(r"Quãng đường hai tàu: $@a$ km và $@b$ km. Khoảng cách: $\sqrt{@a^2+@b^2-2\cdot @a\cdot @b\cos @g^\circ}\approx @k$ (km).", a=a, b=b, g=g, k=tp(c, 1))
    if len(tp(c, 1).replace("{,}", ",")) > 4:
        raise Lai()
    return TLN(de, c, lg, n=1)
