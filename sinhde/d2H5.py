# -*- coding: utf-8 -*-
"""Chương 2H5 — Phương trình mặt phẳng, đường thẳng, mặt cầu trong không gian Oxyz."""
import math
from fractions import Fraction
from kmath_sinh import dang, ten_dang, TN, DS, TLN, Lai, L, T, F, can, Can, td, vt, to_hop, ng, tp, dap_so
from ham import cong, tru, nhan, vh, ch, bp, dai, khong, gian_uoc, mp, dt_chinh_tac, dt_tham_so

OXYZ = r"Trong không gian $Oxyz$, "
# vectơ có độ dài nguyên
BO_DEP = [(1, 2, 2), (2, 3, 6), (1, 4, 8), (2, 6, 9), (4, 4, 7), (3, 4, 12), (0, 3, 4), (2, 1, 2), (6, 6, 7), (2, 10, 11)]


def vec_dep(r):
    b = r.tron(list(r.chon(BO_DEP)))
    return tuple(x * r.chon([1, -1]) for x in b)


def vec(r, a=-4, b=4):
    while True:
        u = r.toa_do(a, b)
        if not khong(u):
            return u


def ten_mp(r):
    return r.chon(["P", "Q", "\\alpha", "\\beta"])


def ten_dt(r):
    return r.chon(["d", "\\Delta", "d_1"])


def goc_dep(r):
    """Cặp vectơ có góc đẹp (đã xoay ngẫu nhiên): trả (u, v, góc độ)."""
    CAP = [((1, 1, 0), (0, 1, 1), 60), ((1, 0, 0), (1, 1, 0), 45), ((1, 1, 0), (-1, 0, 1), 120),
           ((1, 0, 0), (0, 1, 0), 90), ((1, 0, 0), (-1, 1, 0), 135), ((1, 2, 2), (2, 1, -2), 90),
           ((2, 1, -2), (0, 3, -3), 45), ((1, -1, 0), (1, 0, -1), 60)]
    u0, v0, g = r.chon(CAP)
    hv = r.tron([0, 1, 2])
    dau = [r.chon([1, -1]) for _ in range(3)]
    k1, k2 = r.so(1, 2), r.so(1, 2)
    u = tuple(k1 * dau[i] * u0[hv[i]] for i in range(3))
    v = tuple(k2 * dau[i] * v0[hv[i]] for i in range(3))
    return u, v, g


def thay_so(n, m, d):
    """a·x0+b·y0+c·z0+d dạng chữ: 2\\cdot 1+(-3)\\cdot (-2)…"""
    s = "+".join("%s\\cdot %s" % (L(a), ng(x)) for a, x in zip(n, m))
    if d:
        s += ("+" if d > 0 else "-") + L(abs(d))
    return s.replace("+-", "-")


def chia_can(t, m):
    """t / m với m có thể là Can."""
    return Fraction(t) / m if not isinstance(m, Can) else t / m


# ================================================================ BÀI 1 — MẶT PHẲNG
ten_dang("2H5-1-1", "Câu hỏi lý thuyết")
ten_dang("2H5-1-2", "Xác định véc-tơ pháp tuyến, cặp véc-tơ chỉ phương")
ten_dang("2H5-1-3", "Viết phương trình tổng quát mặt phẳng")
ten_dang("2H5-1-4", "Vị trí tương đối giữa hai mặt phẳng (song song, vuông góc)")
ten_dang("2H5-1-5", "Khoảng cách điểm tới mặt phẳng")
ten_dang("2H5-1-6", "Góc giữa hai mặt phẳng")
ten_dang("2H5-1-7", "Toán thực tế áp dụng phương trình mặt phẳng")


@dang("2H5-1-1", muc="N", loai="tn", ten="Phương trình mặt phẳng toạ độ")
def mp_toa_do(r):
    k = r.chon(["Oxy", "Oyz", "Oxz"])
    bien = {"Oxy": "z", "Oyz": "x", "Oxz": "y"}
    tdo = {"Oxy": "cao độ", "Oyz": "hoành độ", "Oxz": "tung độ"}
    kieu = r.chon([0, 1, 1, 2])
    if kieu == 0:
        pt = {x: "%s=0" % bien[x] for x in bien}
        de = OXYZ + T(r"mặt phẳng $(@k)$ có phương trình là", k=k)
        lg = T(r"Mặt phẳng $(@k)$ gồm các điểm có @t bằng $0$ nên có phương trình $@p$.", k=k, t=tdo[k], p=pt[k])
        return TN(de, pt[k], r.tron([pt[x] for x in pt if x != k] + ["x+y+z=0", "x+y=0", "x=y=0"]), lg)
    M = [r.so(-9, 9, khac0=True) for _ in range(3)]
    i = "xyz".index(bien[k])
    if kieu == 1:
        dung = "%s=%d" % (bien[k], M[i])
        sai = ["%s=%d" % (c, M[j]) for j, c in enumerate("xyz") if j != i] + ["%s=%d" % (bien[k], -M[i]), "%s=0" % bien[k], "x+y+z=%d" % sum(M)]
        de = OXYZ + T(r"mặt phẳng đi qua điểm $M@m$ và song song với mặt phẳng $(@k)$ có phương trình là", m=td(M), k=k)
        lg = T(r"Mặt phẳng song song với $(@k)$ có dạng $@b=c$; đi qua $M$ nên $@d$.", k=k, b=bien[k], d=dung)
        return TN(de, dung, r.tron(sai), lg)
    ten = {"x": "Ox", "y": "Oy", "z": "Oz"}[bien[k]]
    dung = "%s=%d" % (bien[k], M[i])
    sai = ["%s=%d" % (c, M[j]) for j, c in enumerate("xyz") if j != i] + ["%s=%d" % (bien[k], -M[i]), "%s=0" % bien[k], "x+y+z=%d" % sum(M)]
    de = OXYZ + T(r"mặt phẳng đi qua điểm $M@m$ và vuông góc với trục $@t$ có phương trình là", m=td(M), t=ten)
    lg = T(r"Mặt phẳng vuông góc với trục $@t$ nhận vectơ đơn vị của trục làm vectơ pháp tuyến nên có dạng $@b=c$; đi qua $M$ nên $@d$.", t=ten, b=bien[k], d=dung)
    return TN(de, dung, r.tron(sai), lg)


@dang("2H5-1-1", muc="N", loai="tn", ten="Nhận biết phương trình mặt phẳng")
def nhan_biet_mp(r):
    a, b, c, d = r.so(-5, 5, khac0=True), r.so(-5, 5, khac0=True), r.so(-5, 5, khac0=True), r.so(-9, 9)
    dung = mp((a, b, c), d)
    sai = [to_hop([(a, "x^2"), (b, "y"), (c, "z")]) + "+%d=0" % abs(d) if d >= 0 else to_hop([(a, "x^2"), (b, "y"), (c, "z")]) + "-%d=0" % abs(d),
           to_hop([(a, "xy"), (b, "z")]) + "=%d" % d,
           to_hop([(a, "x"), (b, "y^2")]) + "+z=0",
           to_hop([(a, "x"), (b, "y")]) + "+\\dfrac{%d}{z}=0" % abs(c)]
    de = OXYZ + "phương trình nào sau đây là phương trình của một mặt phẳng?"
    lg = T(r"Phương trình mặt phẳng có dạng $Ax+By+Cz+D=0$ với $A^2+B^2+C^2>0$. Chỉ có $@p$ có dạng này.", p=dung)
    return TN(de, dung, r.tron(sai), lg)


@dang("2H5-1-2", muc="N", loai="tn", ten="Vectơ pháp tuyến từ phương trình")
def vtpt(r):
    P = ten_mp(r)
    n = vec(r, -6, 6)
    d = r.so(-9, 9, khac0=True)
    k = r.chon([1, 1, 2, -1])
    dung = vt("n") + "=" + td(nhan(k, n))
    sai = [vt("n") + "=" + td(n[0], n[1], d), vt("n") + "=" + td(n[1], n[0], n[2]), vt("n") + "=" + td(n[0], -n[1], n[2]) if n[1] else vt("n") + "=" + td(-n[0], n[1], n[2] + 1),
           vt("n") + "=" + td(n[0] + 1, n[1], n[2]), vt("n") + "=" + td(d, n[1], n[2])]
    de = OXYZ + T(r"cho mặt phẳng $(@P):@pt$. Vectơ nào dưới đây là một vectơ pháp tuyến của $(@P)$?", P=P, pt=mp(n, d))
    lg = T(r"$(@P)$ có một vectơ pháp tuyến là $@n$, nên $@d$ cũng là một vectơ pháp tuyến.", P=P, n=td(n), d=dung)
    return TN(de, dung, r.tron(sai), lg)


@dang("2H5-1-2", muc="H", loai="tn", ten="Vectơ pháp tuyến của mặt phẳng qua ba điểm")
def vtpt_ba_diem(r):
    A, B, C = r.diem(3)
    a, b, c = vec(r, -4, 4), vec(r, -4, 4), vec(r, -4, 4)
    n = ch(tru(b, a), tru(c, a))
    if khong(n):
        raise Lai()
    ng_ = gian_uoc(n)
    dung = td(ng_)
    sai = [td(ng_[0], -ng_[1], ng_[2]), td(tru(b, a)), td(tru(c, a)), td(ng_[1], ng_[0], ng_[2])]
    de = OXYZ + T(r"cho ba điểm $@A@a$, $@B@b$, $@C@c$. Mặt phẳng $(@A@B@C)$ có một vectơ pháp tuyến là", A=A, B=B, C=C, a=td(a), b=td(b), c=td(c))
    lg = T(r"$@x=@vx$, $@y=@vy$, $\left[@x,@y\right]=@n$. Do đó $(@A@B@C)$ có một vectơ pháp tuyến là $@d$.",
           x=vt(A + B), y=vt(A + C), vx=td(tru(b, a)), vy=td(tru(c, a)), n=td(n), A=A, B=B, C=C, d=dung)
    return TN(de, dung, sai, lg)


@dang("2H5-1-3", muc="N", loai="tn", ten="Mặt phẳng qua điểm, biết vectơ pháp tuyến")
def mp_qua_diem(r):
    M = r.diem(1)[0]
    m, n = vec(r, -5, 5), vec(r, -4, 4)
    d = -vh(n, m)
    de = OXYZ + T(r"mặt phẳng đi qua điểm $@M@m$ và có vectơ pháp tuyến $@n=@vn$ có phương trình là", M=M, m=td(m), n=vt("n"), vn=td(n))
    sai = [mp(n, vh(n, m)), mp(m, -vh(n, m)), mp(n, -vh(n, m) + r.chon([1, -1, 2]))]
    def h(b, a):
        s = b if a == 0 else b + ("-" if a > 0 else "+") + str(abs(a))
        return s if a == 0 else "(" + s + ")"
    lg = T(r"Phương trình: $@q=0\Leftrightarrow @p$.", q=to_hop([(n[0], h("x", m[0])), (n[1], h("y", m[1])), (n[2], h("z", m[2]))]), p=mp(n, d))
    return TN(de, mp(n, d), sai, lg)


@dang("2H5-1-3", muc="H", loai="tn", ten="Mặt phẳng qua điểm, song song mặt phẳng khác")
def mp_song_song(r):
    M = r.diem(1)[0]
    P = ten_mp(r)
    n, m = vec(r, -4, 4), vec(r, -5, 5)
    d0 = r.so(-9, 9)
    d = -vh(n, m)
    if d == d0:
        raise Lai()
    de = OXYZ + T(r"mặt phẳng đi qua điểm $@M@m$ và song song với mặt phẳng $(@P):@p$ có phương trình là", M=M, m=td(m), P=P, p=mp(n, d0))
    sai = [mp(n, -d), mp(n, d0), mp(m, d)]
    lg = T(r"Mặt phẳng cần tìm có vectơ pháp tuyến $@n$ và đi qua $@M$ nên có phương trình $@p$.", n=td(n), M=M, p=mp(n, d))
    return TN(de, mp(n, d), sai, lg)


@dang("2H5-1-3", muc="N", loai="tn", ten="Phương trình mặt phẳng theo đoạn chắn")
def doan_chan(r):
    A, B, C = r.diem(3)
    a, b, c = r.so(-6, 6, khac0=True), r.so(-6, 6, khac0=True), r.so(-6, 6, khac0=True)
    pt = "\\dfrac{x}{%s}+\\dfrac{y}{%s}+\\dfrac{z}{%s}=1" % (L(a), L(b), L(c))
    sai = ["\\dfrac{x}{%s}+\\dfrac{y}{%s}+\\dfrac{z}{%s}=0" % (L(a), L(b), L(c)), "\\dfrac{x}{%s}+\\dfrac{y}{%s}+\\dfrac{z}{%s}=1" % (L(-a), L(-b), L(-c)),
           to_hop([(a, "x"), (b, "y"), (c, "z")]) + "=1"]
    de = OXYZ + T(r"cho ba điểm $@A(@a;0;0)$, $@B(0;@b;0)$, $@C(0;0;@c)$. Phương trình mặt phẳng $(@A@B@C)$ là", A=A, B=B, C=C, a=a, b=b, c=c)
    lg = T(r"Theo phương trình mặt phẳng theo đoạn chắn: $(@A@B@C):@p$.", A=A, B=B, C=C, p=pt)
    return TN(de, pt, sai, lg)


@dang("2H5-1-3", muc="V", loai="tln", ten="Mặt phẳng qua ba điểm (tìm hệ số)")
def mp_ba_diem(r):
    A, B, C = r.diem(3)
    b, c = r.so(-4, 4), r.so(-4, 4)
    d = r.so(-8, 8)
    n = (1, b, c)
    pts = []
    for _ in range(3):
        y, z = r.so(-4, 4), r.so(-4, 4)
        pts.append((-(b * y + c * z + d), y, z))
    if khong(ch(tru(pts[1], pts[0]), tru(pts[2], pts[0]))) or max(abs(x) for p in pts for x in p) > 15:
        raise Lai()
    de = OXYZ + T(r"mặt phẳng đi qua ba điểm $@A@a$, $@B@b$, $@C@c$ có phương trình $x+by+cz+d=0$. Tính $b+c+d$.",
                  A=A, B=B, C=C, a=td(pts[0]), b=td(pts[1]), c=td(pts[2]))
    lg = T(r"$\left[@x,@y\right]$ cùng phương với $@n$, nên $(@A@B@C):@p$. Vậy $b+c+d=@kq$.",
           x=vt(A + B), y=vt(A + C), n=td(n), A=A, B=B, C=C, p=mp(n, d), kq=b + c + d)
    return TLN(de, b + c + d, lg)


@dang("2H5-1-4", muc="H", loai="tn", ten="Xét vị trí tương đối hai mặt phẳng")
def vi_tri_hai_mp(r):
    P, Q = "P", "Q"
    n = vec(r, -4, 4)
    d1 = r.so(-9, 9)
    kieu = r.chon(["ss", "trung", "vg", "cat"])
    k = r.chon([1, 2, -1, -2, 3])
    if kieu == "ss":
        n2, d2 = nhan(k, n), k * d1 + r.chon([1, 2, -3, 5]) * (1 if k > 0 else -1)
    elif kieu == "trung":
        n2, d2 = nhan(k, n), k * d1
    else:
        while True:
            n2 = vec(r, -4, 4)
            if not khong(ch(n, n2)) and ((vh(n, n2) == 0) == (kieu == "vg")):
                break
        d2 = r.so(-9, 9)
    dap = {"ss": "$(P)\\parallel(Q)$", "trung": "$(P)\\equiv(Q)$", "vg": "$(P)\\perp(Q)$", "cat": "$(P)$ cắt $(Q)$ nhưng không vuông góc"}
    de = OXYZ + T(r"cho hai mặt phẳng $(P):@p$ và $(Q):@q$. Khẳng định nào sau đây đúng?", p=mp(n, d1), q=mp(n2, d2))
    if kieu in ("ss", "trung"):
        lg = T(r"$@n2=@k@n1$ và $@d2@s@k\cdot @d1$ nên @kl.", n2=td(n2), k=k, n1=td(n), d2=L(d2), s="\\ne" if kieu == "ss" else "=", d1=ng(d1), kl=dap[kieu])
    else:
        lg = T(r"Hai vectơ pháp tuyến $@a$, $@b$ không cùng phương và tích vô hướng bằng $@t$ nên @kl.", a=td(n), b=td(n2), t=vh(n, n2), kl=dap[kieu])
    return TN(de, dap[kieu], [dap[x] for x in dap if x != kieu], lg, bao=False)


@dang("2H5-1-4", muc="H", loai="tln", ten="Tìm m để hai mặt phẳng vuông góc")
def m_vuong_goc(r):
    n = vec(r, -4, 4)
    n2 = list(vec(r, -4, 4))
    i = r.so(0, 2)
    if n[i] == 0:
        raise Lai()
    m = Fraction(-sum(n[j] * n2[j] for j in range(3) if j != i), n[i])
    dap_so(m)
    d1, d2 = r.so(-9, 9), r.so(-9, 9)
    hs = [(n2[0], "x"), (n2[1], "y"), (n2[2], "z")]
    hs[i] = (1, "m" + "xyz"[i])
    q = to_hop(hs).replace("m" + "xyz"[i], "m" + "xyz"[i])
    q += ("+" if d2 >= 0 else "-") + str(abs(d2)) + "=0" if d2 else "=0"
    de = OXYZ + T(r"cho hai mặt phẳng $(P):@p$ và $(Q):@q$. Tìm $m$ để $(P)\perp(Q)$.", p=mp(n, d1), q=q)
    vq = [L(x) for x in n2]
    vq[i] = "m"
    lg = T(r"$(P)\perp(Q)\Leftrightarrow @a\cdot @b=0$, với $@a=@va$, $@b=(@vb)$. Suy ra $m=@m$.",
           a=vt("n_P"), b=vt("n_Q"), va=td(n), vb=";".join(vq), m=m)
    return TLN(de, m, lg)


@dang("2H5-1-5", muc="N", loai="tn", ten="Khoảng cách từ điểm đến mặt phẳng")
def kc_diem_mp(r):
    M = r.diem(1)[0]
    P = ten_mp(r)
    n = vec_dep(r)
    m = r.toa_do(-5, 5)
    d = r.so(-12, 12)
    t = vh(n, m) + d
    if t == 0:
        raise Lai()
    kq = Fraction(abs(t), int(math.isqrt(bp(n))))
    de = OXYZ + T(r"khoảng cách từ điểm $@M@m$ đến mặt phẳng $(@P):@p$ bằng", M=M, m=td(m), P=P, p=mp(n, d))
    sai = [abs(t), Fraction(abs(t), bp(n)), Fraction(abs(vh(n, m)), int(math.isqrt(bp(n)))), kq + 1]
    lg = T(r"$d\left(@M,(@P)\right)=\dfrac{\left|@bt\right|}{\sqrt{@a^2+@b^2+@c^2}}=\dfrac{@t}{@s}=@kq$.",
           M=M, P=P, bt=thay_so(n, m, d), a=ng(n[0]), b=ng(n[1]), c=ng(n[2]), t=abs(t), s=math.isqrt(bp(n)), kq=kq)
    return TN(de, kq, sai, lg)


@dang("2H5-1-5", muc="H", loai="tln", ten="Khoảng cách giữa hai mặt phẳng song song")
def kc_hai_mp(r):
    n = vec_dep(r)
    d1 = r.so(-15, 15)
    k = r.chon([1, 2, -1])
    d2 = r.so(-15, 15)
    if d2 == d1:
        raise Lai()
    s = math.isqrt(bp(n))
    kq = Fraction(abs(d1 - d2), s)
    try:
        dap_so(kq)
        n_ = None
    except Lai:
        n_ = 2
    de = OXYZ + T(r"tính khoảng cách giữa hai mặt phẳng song song $(P):@p$ và $(Q):@q$@lt.", p=mp(n, d1), q=mp(nhan(k, n), k * d2),
                  lt="" if n_ is None else r" (\textit{làm tròn kết quả đến hàng phần trăm})")
    lg = T(r"$(Q):@q$. Do đó $d\left((P),(Q)\right)=\dfrac{\left|@d1-@d2\right|}{@s}=@kq$.", q=mp(n, d2), d1=d1, d2=ng(d2), s=s, kq=kq if n_ is None else L(kq) + "\\approx " + tp(kq, 2))
    return TLN(de, kq, lg, n=n_)


@dang("2H5-1-5", muc="V", loai="ds", ten="Đúng/Sai: điểm và mặt phẳng")
def ds_diem_mp(r):
    A, B = r.diem(2)
    n = vec_dep(r)
    s = math.isqrt(bp(n))
    a = r.toa_do(-4, 4)
    d = r.so(-10, 10)
    ta = vh(n, a) + d
    if ta == 0:
        raise Lai()
    b = r.toa_do(-4, 4)
    tb = vh(n, b) + d
    y = []
    vn = nhan(r.chon([2, -1]), n) if r.dung() else (n[0], -n[1], n[2]) if n[1] else (n[0] + 1, n[1], n[2])
    dd = khong(ch(vn, n))
    y.append((T(r"Vectơ $@v$ là một vectơ pháp tuyến của $(P)$", v=td(vn)), dd, T(r"$(P)$ có vectơ pháp tuyến $@n$; $@v$ @x.", n=td(n), v=td(vn), x="cùng phương với nó" if dd else "không cùng phương với nó")))
    kc = Fraction(abs(ta), s)
    dd = r.dung()
    gt = kc if dd else Fraction(abs(ta), bp(n))
    if gt == kc and not dd:
        gt = kc + 1
    y.append((T(r"$d\left(@A,(P)\right)=@k$", A=A, k=gt), dd, T(r"$d\left(@A,(P)\right)=\dfrac{@t}{@s}=@k$.", A=A, t=abs(ta), s=s, k=kc)))
    cung = ta * tb > 0
    y.append((T(r"Hai điểm $@A$ và $@B$ nằm cùng phía đối với $(P)$", A=A, B=B), cung,
              T(r"Thay toạ độ vào vế trái: tại $@A$ được $@ta$, tại $@B$ được $@tb$, @x.", A=A, B=B, ta=ta, tb=tb, x="cùng dấu" if cung else ("trái dấu" if ta * tb < 0 else "điểm $" + B + "$ thuộc $(P)$"))))
    # ý d: mp qua A song song (P)
    d2 = -vh(n, a)
    dd = r.dung()
    gt = d2 if dd else -d2 if d2 != 0 else 1
    y.append((T(r"Mặt phẳng qua $@A$ và song song với $(P)$ có phương trình $@p$", A=A, p=mp(n, gt)), dd,
              T(r"Mặt phẳng cần tìm có dạng $@p$.", p=mp(n, d2))))
    de = OXYZ + T(r"cho mặt phẳng $(P):@p$ và hai điểm $@A@a$, $@B@b$.", p=mp(n, d), A=A, a=td(a), B=B, b=td(b))
    return DS(de, y)


@dang("2H5-1-6", muc="H", loai="tn", ten="Góc giữa hai mặt phẳng")
def goc_hai_mp(r):
    n1, n2, g = goc_dep(r)
    g = min(g, 180 - g)
    d1, d2 = r.so(-9, 9), r.so(-9, 9)
    de = OXYZ + T(r"góc giữa hai mặt phẳng $(P):@p$ và $(Q):@q$ bằng", p=mp(n1, d1), q=mp(n2, d2))
    c = chia_can(abs(vh(n1, n2)), dai(n1) * dai(n2))
    lg = T(r"$\cos\left((P),(Q)\right)=\dfrac{\left|@a\cdot @b\right|}{\left|@a\right|\cdot\left|@b\right|}=\dfrac{@t}{@m\cdot @n}=@c$. Suy ra góc bằng $@g^\circ$.",
           a=vt("n_P"), b=vt("n_Q"), t=abs(vh(n1, n2)), m=dai(n1), n=dai(n2), c=c, g=g)
    sai = [x for x in [30, 45, 60, 90] if x != g] + [180 - g]
    return TN(de, "$%d^\\circ$" % g, ["$%d^\\circ$" % x for x in sai], lg, bao=False)


@dang("2H5-1-7", muc="V", loai="tln", ten="Góc nghiêng mái nhà so với mặt đất")
def mai_nha(r):
    # mái là mặt phẳng qua A(0;0;h), B(dài;0;h), C(0;rộng;h+cao) → pháp tuyến (0;-cao;rộng)
    h = r.so(3, 6)
    dai_ = r.so(6, 12)
    rong = r.so(3, 8)
    cao = r.so(1, 4)
    n = (0, -cao, rong)
    g = math.degrees(math.acos(rong / math.sqrt(cao * cao + rong * rong)))
    de = T(r"Một mái hiên phẳng được gắn vào hệ trục $Oxyz$ (đơn vị: mét, mặt đất là mặt phẳng $(Oxy)$), mái đi qua ba điểm $A(0;0;@h)$, $B(@d;0;@h)$ và $C(0;@r;@h2)$. Tính góc giữa mái hiên và mặt đất (đơn vị: độ, \textit{làm tròn kết quả đến hàng phần mười}).",
           h=h, d=dai_, r=rong, h2=h + cao)
    lg = T(r"$\overrightarrow{AB}=(@d;0;0)$, $\overrightarrow{AC}=(0;@r;@c)$, mái có vectơ pháp tuyến $@n$; mặt đất có vectơ pháp tuyến $(0;0;1)$.\\ $\cos\varphi=\dfrac{@r}{\sqrt{@c2+@r2}}$, suy ra $\varphi\approx @g^\circ$.",
           d=dai_, r=rong, c=cao, n=td(n), c2=cao * cao, r2=rong * rong, g=tp(g, 1))
    return TLN(de, g, lg, n=1)


@dang("2H5-1-7", muc="V", loai="tln", ten="Khoảng cách từ đỉnh cột đến mặt phẳng tấm pin")
def tam_pin(r):
    n = vec_dep(r)
    if any(x == 0 for x in n):
        raise Lai()
    n = (abs(n[0]), abs(n[1]), abs(n[2]))
    d = -r.so(10, 40)
    m = (r.so(0, 3), r.so(0, 3), 0)
    t = vh(n, m) + d
    s = math.isqrt(bp(n))
    kq = Fraction(abs(t), s)
    de = T(r"Gắn hệ trục $Oxyz$ (đơn vị: mét) vào một khu nhà, tấm pin mặt trời nằm trên mặt phẳng $(P):@p$. Một chiếc đèn đặt tại điểm $M@m$ trên mặt đất. Tính khoảng cách từ đèn đến mặt phẳng tấm pin (đơn vị: m, \textit{làm tròn kết quả đến hàng phần mười}).",
           p=mp(n, d), m=td(m))
    lg = T(r"$d\left(M,(P)\right)=\dfrac{\left|@t\right|}{@s}\approx @kq$ (m).", t=t, s=s, kq=tp(kq, 1))
    return TLN(de, kq, lg, n=1)


# ================================================================ BÀI 2 — ĐƯỜNG THẲNG
ten_dang("2H5-2-1", "Câu hỏi lý thuyết")
ten_dang("2H5-2-2", "Xác định véc-tơ chỉ phương, cặp véc-tơ pháp tuyến")
ten_dang("2H5-2-3", "Viết phương trình tổng quát, chính tắc, tham số đường thẳng")
ten_dang("2H5-2-4", "Vị trí tương đối giữa hai đường thẳng")
ten_dang("2H5-2-5", "Vị trí tương đối giữa đường thẳng và mặt phẳng")
ten_dang("2H5-2-6", "Khoảng cách điểm tới đường thẳng")
ten_dang("2H5-2-7", "Góc giữa hai đường thẳng, đường thẳng và mặt phẳng")
ten_dang("2H5-2-8", "Toán thực tế áp dụng phương trình đường thẳng")


@dang("2H5-2-1", muc="N", loai="tn", ten="Phương trình trục toạ độ")
def truc_toa_do(r):
    k = r.so(0, 2)
    ten = ["Ox", "Oy", "Oz"][k]
    u = [0, 0, 0]
    u[k] = 1
    if r.dung(0.4):
        M = (0, 0, 0)
        de = OXYZ + T(r"trục $@t$ có phương trình tham số là", t=ten)
        lg = T(r"Trục $@t$ đi qua $O(0;0;0)$ và có vectơ chỉ phương $@u$.", t=ten, u=td(u))
    else:
        M = tuple(r.so(-9, 9, khac0=True) for _ in range(3))
        de = OXYZ + T(r"đường thẳng đi qua điểm $M@m$ và song song với trục $@t$ có phương trình tham số là", m=td(M), t=ten)
        lg = T(r"Đường thẳng song song với trục $@t$ nhận $@u$ làm vectơ chỉ phương, đi qua $M@m$.", t=ten, u=td(u), m=td(M))
    dung = dt_tham_so(M, u)
    sai = []
    for j in range(3):
        if j != k:
            v = [0, 0, 0]
            v[j] = 1
            sai.append(dt_tham_so(M, v))
    sai += [dt_tham_so(M, (1, 1, 1)), dt_tham_so(tuple(-x for x in M), u) if any(M) else dt_tham_so((1, 1, 1), u), dt_tham_so(u, M) if any(M) else dt_tham_so((0, 0, 0), (1, 0, 1))]
    sai = [s for s in sai if s != dung]
    return TN(de, "$" + dung + "$", ["$" + s + "$" for s in r.tron(sai)], lg, bao=False)


@dang("2H5-2-1", muc="N", loai="tn", ten="Điểm thuộc đường thẳng")
def diem_thuoc_dt(r):
    d = ten_dt(r)
    M0 = r.toa_do(-5, 5)
    u = vec(r, -4, 4)
    if any(x == 0 for x in u):
        raise Lai()
    t = r.so(-2, 2, khac0=True)
    dung = cong(M0, nhan(t, u))
    sai = [cong(M0, (1, 0, 0)), (-M0[0], -M0[1], -M0[2]) if not khong(M0) else (1, 1, 1), u, cong(dung, (0, 1, 0))]
    sai = [s for s in sai if khong(ch(tru(s, M0), u)) is False]
    de = OXYZ + T(r"cho đường thẳng $@d:@pt$. Điểm nào dưới đây thuộc $@d$?", d=d, pt=dt_chinh_tac(M0, u))
    lg = T(r"Thay toạ độ vào phương trình: điểm $@p$ ứng với tỉ số chung bằng $@t$.", p=td(dung), t=t)
    return TN(de, "$" + td(dung) + "$", ["$" + td(s) + "$" for s in sai], lg, bao=False)


@dang("2H5-2-2", muc="N", loai="tn", ten="Vectơ chỉ phương từ phương trình")
def vtcp(r):
    d = ten_dt(r)
    M0 = r.toa_do(-5, 5)
    u = vec(r, -5, 5)
    chinh_tac = all(x != 0 for x in u) and r.dung()
    pt = dt_chinh_tac(M0, u) if chinh_tac else dt_tham_so(M0, u)
    dung = td(u)
    sai = [td(M0), td(nhan(-1, M0)), td(u[0], -u[1], u[2]) if u[1] else td(u[0] + 1, u[1], u[2]), td(cong(M0, u))]
    de = OXYZ + T(r"cho đường thẳng $@d:@pt$. Vectơ nào dưới đây là một vectơ chỉ phương của $@d$?", d=d, pt=pt)
    lg = T(r"Từ phương trình, $@d$ có một vectơ chỉ phương là $@u$.", d=d, u=dung)
    return TN(de, vt("u") + "=" + dung, [vt("u") + "=" + s for s in sai], lg)


@dang("2H5-2-3", muc="N", loai="tn", ten="Phương trình tham số qua điểm, biết vectơ chỉ phương")
def pt_tham_so(r):
    M = r.diem(1)[0]
    m, u = r.toa_do(-5, 5), vec(r, -5, 5)
    de = OXYZ + T(r"đường thẳng đi qua điểm $@M@m$ và có vectơ chỉ phương $@u=@vu$ có phương trình tham số là", M=M, m=td(m), u=vt("u"), vu=td(u))
    sai = [dt_tham_so(u, m), dt_tham_so(nhan(-1, m), u), dt_tham_so(m, (u[0], -u[1], u[2]) if u[1] else (u[0], u[1], u[2] + 1))]
    lg = T(r"Phương trình tham số: $@p$.", p=dt_tham_so(m, u))
    return TN(de, "$" + dt_tham_so(m, u) + "$", ["$" + s + "$" for s in sai], lg, bao=False)


@dang("2H5-2-3", muc="H", loai="tn", ten="Phương trình chính tắc qua hai điểm")
def chinh_tac_hai_diem(r):
    A, B = r.diem(2)
    a = r.toa_do(-5, 5)
    u = vec(r, -4, 4)
    if any(x == 0 for x in u):
        raise Lai()
    b = cong(a, u)
    de = OXYZ + T(r"đường thẳng đi qua hai điểm $@A@a$ và $@B@b$ có phương trình chính tắc là", A=A, B=B, a=td(a), b=td(b))
    sai = [dt_chinh_tac(nhan(-1, a), u) if not khong(a) else dt_chinh_tac(cong(a, (1, 0, 0)), u),
           dt_chinh_tac(a, (u[0], -u[1], u[2])), dt_chinh_tac(b, (u[0], u[1], -u[2]))]
    lg = T(r"Đường thẳng có vectơ chỉ phương $@x=@u$ và đi qua $@A$ nên có phương trình $@p$.", x=vt(A + B), u=td(u), A=A, p=dt_chinh_tac(a, u))
    return TN(de, "$" + dt_chinh_tac(a, u) + "$", ["$" + s + "$" for s in sai], lg, bao=False)


@dang("2H5-2-3", muc="H", loai="tn", ten="Đường thẳng qua điểm, vuông góc mặt phẳng")
def dt_vuong_goc_mp(r):
    M = r.diem(1)[0]
    n = vec(r, -4, 4)
    if any(x == 0 for x in n):
        raise Lai()
    m = r.toa_do(-5, 5)
    d = r.so(-9, 9)
    de = OXYZ + T(r"đường thẳng đi qua điểm $@M@m$ và vuông góc với mặt phẳng $(P):@p$ có phương trình là", M=M, m=td(m), p=mp(n, d))
    sai = [dt_chinh_tac(nhan(-1, m), n), dt_chinh_tac(m, (n[0], -n[1], n[2])), dt_chinh_tac(n, m) if all(x != 0 for x in m) else dt_chinh_tac(m, (n[0], n[1], -n[2]))]
    lg = T(r"Đường thẳng vuông góc với $(P)$ nhận $@n$ làm vectơ chỉ phương, nên có phương trình $@pt$.", n=td(n), pt=dt_chinh_tac(m, n))
    return TN(de, "$" + dt_chinh_tac(m, n) + "$", ["$" + s + "$" for s in sai], lg, bao=False)


def phan_loai_hai_dt(a, u, b, v):
    if khong(ch(u, v)):
        return "trung" if khong(ch(tru(b, a), u)) else "ss"
    return "cat" if vh(ch(u, v), tru(b, a)) == 0 else "cheo"


@dang("2H5-2-4", muc="H", loai="tn", ten="Vị trí tương đối hai đường thẳng")
def vi_tri_hai_dt(r):
    a, u = r.toa_do(-4, 4), vec(r, -3, 3)
    kieu = r.chon(["ss", "cat", "cheo", "trung"])
    if kieu in ("ss", "trung"):
        v = nhan(r.chon([1, -1, 2]), u)
        b = cong(a, nhan(r.so(-2, 2), u))
        if kieu == "ss":
            b = cong(b, r.chon([(1, 0, 0), (0, 1, 0), (0, 0, 1)]))
    else:
        v = vec(r, -3, 3)
        I = cong(a, nhan(r.so(-2, 2), u))
        b = cong(I, nhan(r.so(-2, 2, khac0=True), v))
        if kieu == "cheo":
            b = cong(b, r.chon([(1, 0, 0), (0, 1, 0), (0, 0, 1)]))
    k = phan_loai_hai_dt(a, u, b, v)
    dap = {"ss": "Song song", "trung": "Trùng nhau", "cat": "Cắt nhau", "cheo": "Chéo nhau"}
    de = OXYZ + T(r"cho hai đường thẳng $d_1:@p$ và $d_2:@q$. Vị trí tương đối của $d_1$ và $d_2$ là", p=dt_tham_so(a, u, "t"), q=dt_tham_so(b, v, "s"))
    lg = T(r"$d_1$ qua $A@a$, có vectơ chỉ phương $@u$; $d_2$ qua $B@b$, có vectơ chỉ phương $@v$. Ta có $\left[@x,@y\right]=@c$, $\left[@x,@y\right]\cdot\overrightarrow{AB}=@t$. Vậy hai đường thẳng @kl.",
           a=td(a), u=td(u), b=td(b), v=td(v), x=vt("u_1"), y=vt("u_2"), c=td(ch(u, v)), t=vh(ch(u, v), tru(b, a)), kl=dap[k].lower())
    return TN(de, dap[k] + ".", [dap[x] + "." for x in dap if x != k], lg, bao=False)


@dang("2H5-2-5", muc="H", loai="tln", ten="Giao điểm đường thẳng và mặt phẳng")
def giao_diem(r):
    n = vec(r, -3, 3)
    u = vec(r, -3, 3)
    if vh(n, u) == 0:
        raise Lai()
    I = r.toa_do(-4, 4)
    d = -vh(n, I)
    t0 = r.so(-3, 3, khac0=True)
    a = tru(I, nhan(t0, u))
    hoi = r.chon([(1, 1, 1), (1, -1, 1), (2, 1, -1)])
    kq = vh(hoi, I)
    bt = to_hop(list(zip(hoi, ["a", "b", "c"])))
    de = OXYZ + T(r"đường thẳng $d:@p$ cắt mặt phẳng $(P):@q$ tại điểm $M(a;b;c)$. Tính $@bt$.", p=dt_tham_so(a, u), q=mp(n, d), bt=bt)
    lg = T(r"Thay $x, y, z$ theo $t$ vào phương trình $(P)$ được $t=@t$. Suy ra $M@m$ và $@bt=@kq$.", t=t0, m=td(I), bt=bt, kq=kq)
    return TLN(de, kq, lg)


@dang("2H5-2-5", muc="H", loai="tn", ten="Vị trí tương đối đường thẳng và mặt phẳng")
def vi_tri_dt_mp(r):
    n = vec(r, -3, 3)
    kieu = r.chon(["ss", "nam", "cat", "vg"])
    a = r.toa_do(-4, 4)
    if kieu in ("ss", "nam"):
        while True:
            u = vec(r, -3, 3)
            if vh(u, n) == 0:
                break
        d = -vh(n, a) + (0 if kieu == "nam" else r.chon([1, 2, -3]))
    elif kieu == "vg":
        u = nhan(r.chon([1, -1, 2]), n)
        d = r.so(-9, 9)
    else:
        while True:
            u = vec(r, -3, 3)
            if vh(u, n) != 0 and not khong(ch(u, n)):
                break
        d = r.so(-9, 9)
    dap = {"ss": "$d\\parallel(P)$", "nam": "$d\\subset(P)$", "vg": "$d\\perp(P)$", "cat": "$d$ cắt $(P)$ nhưng không vuông góc"}
    de = OXYZ + T(r"cho đường thẳng $d:@p$ và mặt phẳng $(P):@q$. Khẳng định nào sau đây đúng?", p=dt_tham_so(a, u), q=mp(n, d))
    lg = T(r"$@u\cdot @n=@t$; điểm $A@a$ thuộc $d$ cho vế trái của $(P)$ bằng $@v$. Vậy @kl.", u=vt("u"), n=vt("n"), t=vh(u, n), a=td(a), v=vh(n, a) + d, kl=dap[kieu])
    return TN(de, dap[kieu], [dap[x] for x in dap if x != kieu], lg, bao=False)


@dang("2H5-2-6", muc="H", loai="tln", ten="Khoảng cách từ điểm đến đường thẳng")
def kc_diem_dt(r):
    M = r.diem(1)[0]
    a, u = r.toa_do(-4, 4), vec(r, -3, 3)
    m = r.toa_do(-4, 4)
    c = ch(tru(m, a), u)
    if khong(c):
        raise Lai()
    kq = math.sqrt(bp(c) / bp(u))
    ex = can(Fraction(bp(c), bp(u)))
    try:
        dap_so(ex)
        n_ = None
    except Exception:
        n_ = 2
    de = OXYZ + T(r"tính khoảng cách từ điểm $@M@m$ đến đường thẳng $d:@p$@lt.", M=M, m=td(m), p=dt_tham_so(a, u), lt="" if n_ is None else r" (\textit{làm tròn kết quả đến hàng phần trăm})")
    lg = T(r"$d$ qua $A@a$, có vectơ chỉ phương $@u$. $\left[\overrightarrow{A@M},@x\right]=@c$.\\ $d(@M,d)=\dfrac{\left|\left[\overrightarrow{A@M},@x\right]\right|}{\left|@x\right|}=\sqrt{\dfrac{@c2}{@u2}}@kq$.",
           a=td(a), u=td(u), x=vt("u"), c=td(c), M=M, c2=bp(c), u2=bp(u), kq=("=" + L(ex)) if n_ is None else "\\approx " + tp(kq, 2))
    return TLN(de, ex if n_ is None else kq, lg, n=n_)


@dang("2H5-2-7", muc="H", loai="tn", ten="Góc giữa hai đường thẳng")
def goc_hai_dt(r):
    u, v, g = goc_dep(r)
    g = min(g, 180 - g)
    a, b = r.toa_do(-4, 4), r.toa_do(-4, 4)
    de = OXYZ + T(r"góc giữa hai đường thẳng $d_1:@p$ và $d_2:@q$ bằng", p=dt_tham_so(a, u, "t"), q=dt_tham_so(b, v, "s"))
    c = chia_can(abs(vh(u, v)), dai(u) * dai(v))
    lg = T(r"$\cos\left(d_1,d_2\right)=\dfrac{\left|@x\cdot @y\right|}{\left|@x\right|\cdot\left|@y\right|}=@c$, suy ra góc bằng $@g^\circ$.", x=vt("u_1"), y=vt("u_2"), c=c, g=g)
    return TN(de, "$%d^\\circ$" % g, ["$%d^\\circ$" % x for x in [30, 45, 60, 90, 120, 135] if x != g], lg, bao=False)


@dang("2H5-2-7", muc="V", loai="tln", ten="Góc giữa đường thẳng và mặt phẳng (làm tròn)")
def goc_dt_mp(r):
    u, n = vec(r, -4, 4), vec(r, -4, 4)
    s = abs(vh(u, n)) / math.sqrt(bp(u) * bp(n))
    if s < 0.05:
        raise Lai()
    g = math.degrees(math.asin(min(1, s)))
    a, d = r.toa_do(-4, 4), r.so(-9, 9)
    de = OXYZ + T(r"tính góc giữa đường thẳng $d:@p$ và mặt phẳng $(P):@q$ (đơn vị: độ, \textit{làm tròn kết quả đến hàng phần mười}).", p=dt_tham_so(a, u), q=mp(n, d))
    lg = T(r"$\sin\left(d,(P)\right)=\dfrac{\left|@x\cdot @y\right|}{\left|@x\right|\cdot\left|@y\right|}=\dfrac{@t}{@m\cdot @k}$, suy ra góc $\approx @g^\circ$.",
           x=vt("u"), y=vt("n"), t=abs(vh(u, n)), m=dai(u), k=dai(n), g=tp(g, 1))
    return TLN(de, g, lg, n=1)


@dang("2H5-2-8", muc="V", loai="tln", ten="Tia sáng / đường bay gặp mặt đất")
def tia_sang(r):
    a = (r.so(-10, 10), r.so(-10, 10), r.so(6, 20))
    u = (r.so(-4, 4), r.so(-4, 4), -r.so(1, 3))
    t = Fraction(a[2], -u[2])
    M = cong(a, nhan(t, u))
    kq = M[0] + M[1]
    try:
        dap_so(kq)
    except Lai:
        raise
    de = T(r"Trong không gian $Oxyz$ (đơn vị: mét, mặt đất là mặt phẳng $(Oxy)$), một tia laser phát ra từ điểm $A@a$ theo hướng vectơ $@u$ và chiếu xuống mặt đất tại điểm $M(a;b;0)$. Tính $a+b$.", a=td(a), u=td(u))
    lg = T(r"Tia laser nằm trên đường thẳng $@p$. Cho $z=0$ được $t=@t$, suy ra $M@m$. Vậy $a+b=@kq$.", p=dt_tham_so(a, u), t=t, m=td(M), kq=kq)
    return TLN(de, kq, lg)


@dang("2H5-2-8", muc="V", loai="tln", ten="Khoảng cách từ trạm radar đến đường bay")
def radar(r):
    a = (r.so(-20, 20), r.so(-20, 20), r.so(5, 12))
    u = (r.so(-4, 4, khac0=True), r.so(-4, 4, khac0=True), r.so(-1, 1))
    m = (r.so(-10, 10), r.so(-10, 10), 0)
    c = ch(tru(m, a), u)
    if khong(c):
        raise Lai()
    kq = math.sqrt(bp(c) / bp(u))
    n_ = 1 if kq < 100 else 0
    de = T(r"Trong không gian $Oxyz$ (đơn vị: km), một máy bay bay theo đường thẳng đi qua điểm $A@a$ và có vectơ chỉ phương $@u$. Một trạm radar đặt tại $M@m$. Tính khoảng cách ngắn nhất từ trạm radar đến đường bay (đơn vị: km, \textit{làm tròn kết quả đến @lt}).",
           a=td(a), u=td(u), m=td(m), lt="hàng phần mười" if n_ else "hàng đơn vị")
    lg = T(r"$d(M,d)=\dfrac{\left|\left[\overrightarrow{AM},@x\right]\right|}{\left|@x\right|}=\sqrt{\dfrac{@c2}{@u2}}\approx @kq$ (km).", x=vt("u"), c2=bp(c), u2=bp(u), kq=tp(kq, n_))
    return TLN(de, kq, lg, n=n_)


# ================================================================ BÀI 3 — MẶT CẦU
ten_dang("2H5-3-1", "Câu hỏi lý thuyết")
ten_dang("2H5-3-2", "Xác định tâm, bán kính, đường kính mặt cầu")
ten_dang("2H5-3-3", "Viết phương trình tổng quát mặt cầu")
ten_dang("2H5-3-4", "Toán thực tế áp dụng phương trình mặt cầu")


def mc_chuan(I, R2):
    """(x-1)^2+(y+2)^2+z^2=9"""
    return "+".join(("(%s%s%s)^2" % (b, "-" if x > 0 else "+", L(abs(x)))) if x != 0 else b + "^2" for b, x in zip("xyz", I)) + "=" + L(R2)


def mc_khai_trien(I, d):
    """x^2+y^2+z^2-2x+4y-6z+d=0"""
    s = "x^2+y^2+z^2"
    tt = [(-2 * I[0], "x"), (-2 * I[1], "y"), (-2 * I[2], "z")]
    if any(c != 0 for c, _ in tt):
        s += to_hop(tt, dau_cong_dau=True)
    if d:
        s += ("+" if d > 0 else "-") + L(abs(d))
    return s + "=0"


@dang("2H5-3-1", muc="N", loai="tn", ten="Nhận biết phương trình mặt cầu")
def nhan_biet_mc(r):
    I = r.toa_do(-4, 4, khac0=True)
    R2 = r.so(1, 30)
    d = bp(I) - R2
    dung = mc_khai_trien(I, d)
    sai = ["x^2+2y^2+z^2" + to_hop([(-2 * I[0], "x"), (-2 * I[1], "y")], dau_cong_dau=True) + "-1=0",
           "x^2+y^2-z^2" + to_hop([(-2 * I[0], "x")], dau_cong_dau=True) + "-3=0",
           mc_khai_trien(I, bp(I) + r.so(1, 9)),
           "x^2+y^2+z^2+2xy-1=0"]
    de = OXYZ + "phương trình nào sau đây là phương trình của một mặt cầu?"
    lg = T(r"Phương trình $@p$ có dạng $x^2+y^2+z^2-2ax-2by-2cz+d=0$ với $a^2+b^2+c^2-d=@R2>0$ nên là phương trình mặt cầu.", p=dung, R2=R2)
    return TN(de, "$" + dung + "$", ["$" + s.replace("+-", "-") + "$" for s in sai], lg, bao=False)


@dang("2H5-3-2", muc="N", loai="tn", ten="Tâm và bán kính từ phương trình chính tắc")
def tam_bk_chinh_tac(r):
    I = r.toa_do(-6, 6)
    R2 = r.chon([1, 4, 9, 16, 25, 2, 3, 5, 7, 8, 12])
    de = OXYZ + T(r"mặt cầu $(S):@p$ có tâm $I$ và bán kính $R$ là", p=mc_chuan(I, R2))
    R = can(R2)
    dung = T(r"$I@i$, $R=@R$", i=td(I), R=R)
    sai = [T(r"$I@i$, $R=@R$", i=td(nhan(-1, I)), R=R), T(r"$I@i$, $R=@R$", i=td(I), R=R2), T(r"$I@i$, $R=@R$", i=td(nhan(-1, I)), R=R2)]
    lg = T(r"Mặt cầu có tâm $I@i$ và bán kính $R=\sqrt{@R2}=@R$.", i=td(I), R2=R2, R=R)
    return TN(de, dung, sai, lg, bao=False)


@dang("2H5-3-2", muc="H", loai="tln", ten="Bán kính từ phương trình khai triển")
def bk_khai_trien(r):
    I = r.toa_do(-5, 5)
    R = r.so(1, 9)
    d = bp(I) - R * R
    de = OXYZ + T(r"cho mặt cầu $(S):@p$. Tính bán kính của $(S)$.", p=mc_khai_trien(I, d))
    lg = T(r"$(S)$ có tâm $I@i$, bán kính $R=\sqrt{@a+@b+@c-@d}=@R$.", i=td(I), a=I[0] ** 2, b=I[1] ** 2, c=I[2] ** 2, d=ng(d), R=R)
    return TLN(de, R, lg)


@dang("2H5-3-3", muc="H", loai="tn", ten="Mặt cầu có đường kính AB")
def mc_duong_kinh(r):
    A, B = r.diem(2)
    I = r.toa_do(-4, 4)
    v = vec(r, -3, 3)
    a, b = tru(I, v), cong(I, v)
    R2 = bp(v)
    de = OXYZ + T(r"cho hai điểm $@A@a$, $@B@b$. Phương trình mặt cầu đường kính $@A@B$ là", A=A, B=B, a=td(a), b=td(b))
    sai = [mc_chuan(I, 4 * R2), mc_chuan(nhan(-1, I), R2) if not khong(I) else mc_chuan((1, 0, 0), R2), mc_chuan(a, 4 * R2)]
    lg = T(r"Tâm là trung điểm $I@i$ của $@A@B$, bán kính $R=\dfrac{@A@B}{2}=@R$. Vậy $(S):@p$.", i=td(I), A=A, B=B, R=can(R2), p=mc_chuan(I, R2))
    return TN(de, "$" + mc_chuan(I, R2) + "$", ["$" + s + "$" for s in sai], lg, bao=False)


@dang("2H5-3-3", muc="H", loai="tn", ten="Mặt cầu tâm I tiếp xúc mặt phẳng")
def mc_tiep_xuc(r):
    I = r.toa_do(-4, 4)
    n = vec_dep(r)
    d = r.so(-12, 12)
    t = vh(n, I) + d
    if t == 0:
        raise Lai()
    s = math.isqrt(bp(n))
    R = Fraction(abs(t), s)
    de = OXYZ + T(r"mặt cầu tâm $I@i$ và tiếp xúc với mặt phẳng $(P):@p$ có phương trình là", i=td(I), p=mp(n, d))
    sai = [mc_chuan(I, R), mc_chuan(I, Fraction(t * t, 1)), mc_chuan(nhan(-1, I), R * R) if not khong(I) else mc_chuan(I, R * R + 1)]
    lg = T(r"$R=d\left(I,(P)\right)=\dfrac{@t}{@s}=@R$. Vậy $(S):@p$.", t=abs(t), s=s, R=R, p=mc_chuan(I, R * R))
    return TN(de, "$" + mc_chuan(I, R * R) + "$", ["$" + x + "$" for x in sai], lg, bao=False)


@dang("2H5-3-3", muc="V", loai="ds", ten="Đúng/Sai: mặt cầu, điểm và mặt phẳng")
def ds_mat_cau(r):
    A = r.diem(1)[0]
    I = r.toa_do(-4, 4)
    R = r.so(2, 6)
    y = []
    dd = r.dung()
    y.append((T(r"Mặt cầu $(S)$ có tâm $I@i$", i=td(I if dd else nhan(-1, I))), dd or khong(I), T(r"$(S)$ có tâm $I@i$.", i=td(I))))
    dd = r.dung()
    y.append((T(r"Bán kính của $(S)$ bằng $@R$", R=R if dd else R * R), dd or R == 1, T(r"$R=\sqrt{@R2}=@R$.", R2=R * R, R=R)))
    a = cong(I, r.chon([(R, 0, 0), (0, R - 1, 0), (1, 1, R), (0, 0, R + 1)]))
    k = bp(tru(a, I))
    trong = k < R * R
    y.append((T(r"Điểm $@A@a$ nằm trong mặt cầu $(S)$", A=A, a=td(a)), trong,
              T(r"$I@A^2=@k$ @x $R^2=@R2$ nên điểm $@A$ @y.", A=A, k=k, x="<" if trong else ("=" if k == R * R else ">"), R2=R * R, y="nằm trong mặt cầu" if trong else ("nằm trên mặt cầu" if k == R * R else "nằm ngoài mặt cầu"))))
    n = vec_dep(r)
    s = math.isqrt(bp(n))
    d = -vh(n, I) + r.chon([0, s * R, s * (R + 1), s])
    kc = Fraction(abs(vh(n, I) + d), s)
    cat = kc < R
    y.append((T(r"Mặt phẳng $(P):@p$ cắt mặt cầu $(S)$ theo một đường tròn", p=mp(n, d)), cat,
              T(r"$d\left(I,(P)\right)=@k$ @x $R=@R$.", k=kc, x="<" if cat else ("=" if kc == R else ">"), R=R)))
    de = OXYZ + T(r"cho mặt cầu $(S):@p$.", p=mc_chuan(I, R * R))
    return DS(de, y)


@dang("2H5-3-4", muc="V", loai="tln", ten="Vùng phủ sóng: khoảng cách ngắn nhất đến mặt cầu")
def phu_song(r):
    I = (r.so(-10, 10), r.so(-10, 10), r.so(0, 3))
    R = r.so(3, 9)
    m = cong(I, (r.so(-15, 15), r.so(-15, 15), r.so(0, 5)))
    kc = math.sqrt(bp(tru(m, I)))
    if kc <= R + 0.5:
        raise Lai()
    kq = kc - R
    de = T(r"Gắn hệ trục $Oxyz$ (đơn vị: km). Một trạm phát sóng đặt tại $I@i$ có vùng phủ sóng là khối cầu bán kính $@R$ km. Một người đang ở vị trí $M@m$ cần di chuyển ngắn nhất bao nhiêu km để vào vùng phủ sóng (\textit{làm tròn kết quả đến hàng phần mười})?",
           i=td(I), R=R, m=td(m))
    lg = T(r"$IM=\sqrt{@k}\approx @kc$ km $>@R$ nên $M$ ở ngoài vùng phủ sóng. Quãng đường ngắn nhất là $IM-R\approx @kq$ (km).", k=bp(tru(m, I)), kc=tp(kc, 2), R=R, kq=tp(kq, 1))
    return TLN(de, kq, lg, n=1)


@dang("2H5-3-4", muc="H", loai="tln", ten="Quả bóng tiếp xúc mặt đất và tường")
def bong_goc_phong(r):
    R = r.chon([F(k, 2) for k in range(2, 31)])
    dv = r.chon(["dm", "cm"])
    I = (R, R, R)
    hoi = r.chon(["tong", "kc", "goc", "gan"])
    mo = T(r"Gắn hệ trục $Oxyz$ vào góc phòng (đơn vị: @d) sao cho sàn nhà là mặt phẳng $(Oxy)$, hai bức tường là $(Oxz)$ và $(Oyz)$. Một quả bóng hình cầu bán kính $@R$ @d nằm ở góc phòng, tiếp xúc với sàn và cả hai bức tường.",
           d=dv, R=tp(R))
    if hoi == "tong":
        kq = 3 * R
        de = mo + " Tâm quả bóng là $I(a;b;c)$. Tính $a+b+c$."
        lg = T(r"Quả bóng tiếp xúc với ba mặt phẳng toạ độ nên khoảng cách từ tâm đến mỗi mặt bằng $@R$, tâm nằm trong phòng nên $I@i$. Vậy $a+b+c=@k$.", R=tp(R), i=td([tp(R)] * 3), k=tp(kq))
        return TLN(de, kq, lg)
    if hoi == "kc":
        kq = math.sqrt(3) * float(R)
        de = mo + T(r" Tính khoảng cách từ góc phòng $O$ đến tâm quả bóng (đơn vị: @d, \textit{làm tròn kết quả đến hàng phần mười}).", d=dv)
        lg = T(r"Tâm quả bóng là $I@i$, nên $OI=@R\sqrt{3}\approx @k$ (@d).", i=td([tp(R)] * 3), R=tp(R), k=tp(kq, 1), d=dv)
        return TLN(de, kq, lg, n=1)
    if hoi == "goc":
        kq = math.sqrt(2) * float(R)
        de = mo + T(r" Tính khoảng cách từ tâm quả bóng đến đường giao tuyến của hai bức tường (trục $Oz$) (đơn vị: @d, \textit{làm tròn kết quả đến hàng phần mười}).", d=dv)
        lg = T(r"Tâm $I@i$, hình chiếu của $I$ trên $Oz$ là $H(0;0;@R)$ nên $IH=\sqrt{@{R}^2+@{R}^2}=@R\sqrt{2}\approx @k$ (@d).", i=td([tp(R)] * 3), R=tp(R), k=tp(kq, 1), d=dv)
        return TLN(de, kq, lg, n=1)
    kq = (math.sqrt(3) - 1) * float(R)
    de = mo + T(r" Tính khoảng cách ngắn nhất từ góc phòng $O$ đến một điểm trên mặt quả bóng (đơn vị: @d, \textit{làm tròn kết quả đến hàng phần mười}).", d=dv)
    lg = T(r"Khoảng cách ngắn nhất bằng $OI-R=@R\sqrt{3}-@R\approx @k$ (@d).", R=tp(R), k=tp(kq, 1), d=dv)
    return TLN(de, kq, lg, n=1)
