# -*- coding: utf-8 -*-
"""Chương 1D3 — Giới hạn. Hàm số liên tục (lớp 11)."""
import math
from fractions import Fraction
from kmath_sinh import dang, ten_dang, TN, DS, TLN, Lai, L, T, F, tp, ng, to_hop, dap_so
from ham import DT

VC = ["+\\infty", "-\\infty"]


def hs(c):
    return "" if c == 0 else ("+" if c > 0 else "-") + L(abs(Fraction(c)))


def dt(hs_, bien="n"):
    """Đa thức từ hệ số bậc thấp → cao."""
    return DT(hs_).tex(bien)


def ly_thuyet(r, bo):
    de, dung, sai, lg = r.chon(bo)
    return TN(de, dung, r.tron(sai), lg, bao=False)


def lim_n(bt):
    return "\\lim\\dfrac{%s}{%s}" % bt if isinstance(bt, tuple) else "\\lim\\left(%s\\right)" % bt


def lim_x(x0, bt, mot_ben=""):
    return "\\lim\\limits_{x\\to %s%s}%s" % (x0, mot_ben, bt)


def da_thuc(r, bac, bien="n", lo=-6, hi=6):
    while True:
        h = [r.so(lo, hi) for _ in range(bac + 1)]
        if h[-1] != 0:
            return h


# ================================================================ BÀI 1 — GIỚI HẠN DÃY SỐ
@dang("1D3-1-1", muc="N", loai="tn", ten="Các giới hạn đặc biệt của dãy số")
def lt_lim_day(r):
    k = r.so(1, 9)
    q = r.chon([F(1, 2), F(2, 3), F(-1, 3), F(3, 4), F(-2, 5), F(1, 5), F(-3, 4), F(4, 5), F(-1, 2), F(2, 7)])
    Q = r.chon([2, 3, 4, 5, 7, F(3, 2), F(5, 4), F(7, 3)])
    c = r.so(-9, 9, khac0=True)
    nk = "n" if k == 1 else "n^{%d}" % k
    bo = [
        ("Khẳng định nào sau đây đúng?", T(r"$\lim\dfrac{1}{@n}=0$", n=nk),
         [T(r"$\lim\dfrac{1}{@n}=1$", n=nk), T(r"$\lim @n=0$", n=nk), T(r"$\lim\dfrac{1}{@n}=+\infty$", n=nk), T(r"$\lim\dfrac{1}{@n}=-\infty$", n=nk)],
         "Với $k$ nguyên dương: $\\lim\\dfrac{1}{n^k}=0$."),
        ("Khẳng định nào sau đây đúng?", T(r"$\lim @n=+\infty$", n=nk),
         [T(r"$\lim @n=0$", n=nk), T(r"$\lim @n=1$", n=nk), T(r"$\lim @n=-\infty$", n=nk), T(r"$\lim\dfrac{1}{@n}=+\infty$", n=nk)],
         "Với $k$ nguyên dương: $\\lim n^k=+\\infty$."),
        ("Khẳng định nào sau đây đúng?", T(r"$\lim\left(@q\right)^n=0$", q=q),
         [T(r"$\lim\left(@q\right)^n=+\infty$", q=q), T(r"$\lim\left(@q\right)^n=1$", q=q), T(r"$\lim\left(@q\right)^n=@q$", q=q), T(r"$\lim\left(@q\right)^n=-\infty$", q=q)],
         "Với $|q|<1$ thì $\\lim q^n=0$."),
        ("Khẳng định nào sau đây đúng?", T(r"$\lim\left(@q\right)^n=+\infty$", q=Q),
         [T(r"$\lim\left(@q\right)^n=0$", q=Q), T(r"$\lim\left(@q\right)^n=@q$", q=Q), T(r"$\lim\left(@q\right)^n=-\infty$", q=Q), T(r"$\lim\left(@q\right)^n=1$", q=Q)],
         "Với $q>1$ thì $\\lim q^n=+\\infty$."),
        ("Khẳng định nào sau đây đúng?", T(r"$\lim\left(@c\right)=@c$", c=c),
         [T(r"$\lim\left(@c\right)=0$", c=c), T(r"$\lim\left(@c\right)=+\infty$", c=c), T(r"$\lim\left(@c\right)=-\infty$", c=c), T(r"$\lim\left(@c\right)=1$", c=c)],
         "Giới hạn của dãy hằng bằng chính hằng số đó."),
        ("Cho $\\lim u_n=a$, $\\lim v_n=b$. Khẳng định nào sau đây sai?", "$\\lim\\dfrac{u_n}{v_n}=\\dfrac{a}{b}$ với mọi $b$",
         ["$\\lim(u_n+v_n)=a+b$", "$\\lim(u_nv_n)=ab$", "$\\lim(u_n-v_n)=a-b$", "$\\lim(c\\,u_n)=ca$ với $c$ là hằng số", "$\\lim\\sqrt{u_n}=\\sqrt{a}$ nếu $u_n\\ge 0$ với mọi $n$"],
         "Phép chia chỉ đúng khi $b\\ne 0$."),
        ("Cho $\\lim u_n=a\\ne 0$ và $\\lim v_n=0$, $v_n>0$ với mọi $n$. Khẳng định nào sau đây đúng?", "$\\lim\\dfrac{u_n}{v_n}=+\\infty$ nếu $a>0$",
         ["$\\lim\\dfrac{u_n}{v_n}=0$", "$\\lim\\dfrac{u_n}{v_n}=a$", "$\\lim\\dfrac{u_n}{v_n}=-\\infty$ nếu $a>0$", "$\\lim\\dfrac{u_n}{v_n}=+\\infty$ nếu $a<0$"],
         "Tử dần tới $a>0$, mẫu dần tới $0$ và dương nên thương dần tới $+\\infty$."),
        ("Cho $\\lim u_n=+\\infty$ và $\\lim v_n=a>0$. Khẳng định nào sau đây đúng?", "$\\lim(u_nv_n)=+\\infty$",
         ["$\\lim(u_nv_n)=-\\infty$", "$\\lim(u_nv_n)=a$", "$\\lim(u_nv_n)=0$", "$\\lim\\dfrac{v_n}{u_n}=+\\infty$"], "Quy tắc tìm giới hạn vô cực của tích."),
    ]
    return ly_thuyet(r, bo)


@dang("1D3-1-2", muc="N", loai="tn", ten="Giới hạn hữu hạn của phân thức (bậc tử = bậc mẫu)")
def lim_phan_thuc(r):
    m = r.chon([1, 2, 3])
    tu = da_thuc(r, m)
    mau = da_thuc(r, m)
    kq = F(tu[-1], mau[-1])
    sai = [F(tu[0], mau[0]) if mau[0] else F(tu[0]), F(tu[-1], mau[-2]) if m >= 1 and mau[-2] else F(tu[-1] + 1, mau[-1]), F(0), F(tu[-2], mau[-1]) if m >= 1 else F(1), "+\\infty"]
    de = T(r"Tính $\lim\dfrac{@a}{@b}$.", a=dt(tu), b=dt(mau))
    lg = T(r"Chia cả tử và mẫu cho $n^{@m}$: giới hạn bằng $\dfrac{@p}{@q}=@k$.", m=m, p=tu[-1], q=mau[-1], k=kq).replace("n^{1}", "n")
    return TN(de, kq, sai, lg)


@dang("1D3-1-2", muc="H", loai="tln", ten="Giới hạn dãy số dạng phân thức, mũ")
def lim_mu(r):
    a, b = r.chon_k([2, 3, 4, 5], 2)
    a, b = max(a, b), min(a, b)
    p, q = r.so(-5, 5, khac0=True), r.so(-5, 5)
    s, t = r.so(-5, 5, khac0=True), r.so(-5, 5)
    kq = F(p, s)
    dap_so(kq)
    km = lambda c, x, dau: "" if c == 0 else (("+" if dau else "") if c == 1 else "-" if c == -1 else ("+" if c > 0 and dau else "") + "%d\\cdot " % c) + x
    tu = km(p, "%d^n" % a, False) + km(q, "%d^n" % b, True)
    mau = km(s, "%d^n" % a, False) + km(t, "%d^n" % b, True)
    if r.dung():
        tu = km(p, "%d^{n+1}" % a, False) + km(q, "%d^n" % b, True)
        kq = F(p * a, s)
        dap_so(kq)
        lg = T(r"Chia cả tử và mẫu cho $@{a}^n$: $\lim\dfrac{@p\cdot @a+@q\left(\frac{@b}{@a}\right)^n}{@s+@t\left(\frac{@b}{@a}\right)^n}=\dfrac{@m}{@s}=@k$.",
               a=a, p=p, q=q, b=b, s=s, t=t, m=p * a, k=kq)
    else:
        lg = T(r"Chia cả tử và mẫu cho $@{a}^n$: $\lim\dfrac{@p+@q\left(\frac{@b}{@a}\right)^n}{@s+@t\left(\frac{@b}{@a}\right)^n}=\dfrac{@p}{@s}=@k$.",
               a=a, p=p, q=q, b=b, s=s, t=t, k=kq)
    lg = lg.replace("+-", "-")
    de = T(r"Tính $\lim\dfrac{@u}{@v}$.", u=tu, v=mau)
    return TLN(de, kq, lg)


@dang("1D3-1-3", muc="H", loai="tln", ten="Giới hạn dãy số dùng lượng liên hợp")
def lim_lien_hop_day(r):
    a = r.so(-9, 9, khac0=True)
    b = r.so(-6, 6)
    k = r.chon([1, 1, 2, 3])
    if k == 1:
        bt = "\\sqrt{%s}-n" % dt([b, a, 1])
        kq = F(a, 2)
        lg = T(r"$\sqrt{@p}-n=\dfrac{@q}{\sqrt{@p}+n}$. Chia tử và mẫu cho $n$: giới hạn bằng $\dfrac{@a}{2}=@k$.", p=dt([b, a, 1]), q=dt([b, a]), a=a, k=kq)
    else:
        bt = "\\sqrt{%s}-%dn" % (dt([b, a, k * k]), k)
        kq = F(a, 2 * k)
        lg = T(r"$\sqrt{@p}-@{k}n=\dfrac{@q}{\sqrt{@p}+@{k}n}$. Chia tử và mẫu cho $n$: giới hạn bằng $\dfrac{@a}{@{k}+@k}=@v$.", p=dt([b, a, k * k]), q=dt([b, a]), k=k, a=a, v=kq)
    dap_so(kq)
    de = T(r"Tính $\lim\left(@b\right)$.", b=bt)
    return TLN(de, kq, lg)


@dang("1D3-1-4", muc="H", loai="tn", ten="Giới hạn vô cực của dãy số")
def lim_vo_cuc_day(r):
    if r.dung():
        m = r.chon([2, 3, 4])
        h = da_thuc(r, m)
        kq = VC[0] if h[-1] > 0 else VC[1]
        de = T(r"Tính $\lim\left(@p\right)$.", p=dt(h))
        lg = T(r"$@p=n^{@m}\left(@a+\cdots\right)$, mà $\lim n^{@m}=+\infty$ và hệ số $@a@s 0$ nên giới hạn bằng $@k$.", p=dt(h), m=m, a=h[-1], s=">" if h[-1] > 0 else "<", k=kq)
        return TN(de, kq, [VC[1] if kq == VC[0] else VC[0], L(h[-1]), "0", L(h[0])], lg)
    tu = da_thuc(r, 2)
    mau = da_thuc(r, 1)
    kq = VC[0] if tu[-1] * mau[-1] > 0 else VC[1]
    de = T(r"Tính $\lim\dfrac{@a}{@b}$.", a=dt(tu), b=dt(mau))
    lg = T(r"Chia tử và mẫu cho $n$: tử dần tới @t, mẫu dần tới $@m$. Vậy giới hạn bằng $@k$.", t="$+\\infty$" if tu[-1] > 0 else "$-\\infty$", m=mau[-1], k=kq)
    return TN(de, kq, [VC[1] if kq == VC[0] else VC[0], L(F(tu[-1], mau[-1])), "0", L(F(tu[0], mau[0])) if mau[0] else "1"], lg)


@dang("1D3-1-5", muc="H", loai="tln", ten="Tổng cấp số nhân lùi vô hạn")
def csn_lui(r):
    u1 = r.so(-9, 12, khac0=True)
    q = r.chon([F(1, 2), F(-1, 2), F(1, 3), F(-1, 3), F(2, 3), F(1, 4), F(3, 4), F(-1, 4), F(1, 5), F(4, 5)])
    S = u1 / (1 - q)
    dap_so(S)
    ds = [u1 * q ** i for i in range(3)]
    de = T(r"Tính tổng $S=@a+@b+@c+\cdots$ của cấp số nhân lùi vô hạn.", a=ds[0], b=ds[1], c=ds[2]).replace("+-", "-")
    lg = T(r"Cấp số nhân có $u_1=@u$, $q=@q$, $|q|<1$. $S=\dfrac{u_1}{1-q}=\dfrac{@u}{1-@r}=@S$.", u=u1, q=q, r=("\\left(" + L(q) + "\\right)") if q < 0 else L(q), S=S)
    return TLN(de, S, lg)


@dang("1D3-1-5", muc="H", loai="tn", ten="Số thập phân vô hạn tuần hoàn thành phân số")
def thap_phan(r):
    k = r.chon([1, 2])
    a = r.so(0, 9)
    p = r.so(1, 9) if k == 1 else r.so(10, 98)
    if k == 2 and p % 11 == 0:
        raise Lai()
    chu_ky = str(p).zfill(k)
    gt = Fraction(a) + Fraction(p, 10 ** k - 1)
    de = T(r"Số thập phân vô hạn tuần hoàn $@a{,}(@c)$ được biểu diễn dưới dạng phân số tối giản là", a=a, c=chu_ky)
    lg = T(r"$@a{,}(@c)=@a+\dfrac{@p}{10^{@k}}+\dfrac{@p}{10^{@m}}+\cdots=@a+\dfrac{@p}{@n}=@g$.", a=a, c=chu_ky, p=p, k=k, m=2 * k, n=10 ** k - 1, g=gt)
    sai = [Fraction(a) + Fraction(p, 10 ** k), Fraction(a) + Fraction(p, 10 ** k + 1), Fraction(a * 10 ** k + p, 10 ** k - 1), Fraction(a) + Fraction(p, 10 ** k - 2)]
    return TN(de, gt, sai, lg)


@dang("1D3-1-6", muc="V", loai="tln", ten="Thực tế: tổng diện tích các hình vuông lồng nhau")
def hinh_vuong_long(r):
    k = r.so(0, 3)
    if k == 0:
        a = r.so(2, 40)
        kq = 2 * a * a
        de = T(r"Cho hình vuông $H_1$ cạnh $@a$ cm. Nối trung điểm các cạnh của $H_1$ được hình vuông $H_2$; nối trung điểm các cạnh của $H_2$ được hình vuông $H_3$; cứ tiếp tục như vậy. Tính tổng diện tích (cm$^2$) của tất cả các hình vuông $H_1$, $H_2$, $H_3$, $\ldots$", a=a)
        lg = T(r"Diện tích mỗi hình vuông bằng $\dfrac{1}{2}$ diện tích hình trước nên các diện tích lập thành cấp số nhân lùi vô hạn $u_1=@s$, $q=\dfrac{1}{2}$. Tổng: $S=\dfrac{@s}{1-\frac{1}{2}}=@k$.", s=a * a, k=kq)
    elif k == 1:
        a = r.so(2, 60)
        kq = a * a
        de = T(r"Cho hình vuông $H_1$ cạnh $@a$ cm. Nối trung điểm các cạnh của $H_1$ được hình vuông $H_2$; nối trung điểm các cạnh của $H_2$ được hình vuông $H_3$; cứ tiếp tục như vậy. Tính tổng diện tích (cm$^2$) của các hình vuông $H_2$, $H_3$, $H_4$, $\ldots$ (không kể $H_1$).", a=a)
        lg = T(r"Diện tích $H_2$ bằng $\dfrac{@s}{2}$, các diện tích sau lập thành cấp số nhân lùi vô hạn công bội $\dfrac{1}{2}$. Tổng: $S=\dfrac{\frac{@s}{2}}{1-\frac{1}{2}}=@k$.", s=a * a, k=kq)
    elif k == 2:
        a = r.so(2, 99)
        kq = 6 * a
        de = T(r"Cho tam giác đều $T_1$ cạnh $@a$ cm. Nối trung điểm các cạnh của $T_1$ được tam giác $T_2$; nối trung điểm các cạnh của $T_2$ được tam giác $T_3$; cứ tiếp tục như vậy. Tính tổng chu vi (cm) của tất cả các tam giác $T_1$, $T_2$, $T_3$, $\ldots$", a=a)
        lg = T(r"Chu vi mỗi tam giác bằng $\dfrac{1}{2}$ chu vi tam giác trước, chu vi $T_1$ là $@c$. Tổng: $S=\dfrac{@c}{1-\frac{1}{2}}=@k$.", c=3 * a, k=kq)
    else:
        p, q = r.chon([(1, 2), (1, 3), (2, 3), (3, 4), (1, 4), (2, 5), (3, 5), (4, 5)])
        h = r.so(1, 20) * (q - p)
        kq = Fraction(h * (q + p), q - p)
        de = T(r"Một quả bóng được thả rơi từ độ cao $@h$ m. Mỗi lần chạm đất, quả bóng nảy lên độ cao bằng $\dfrac{@p}{@q}$ độ cao lần rơi trước. Giả sử quả bóng nảy lên và rơi xuống mãi mãi. Tính tổng quãng đường (m) quả bóng di chuyển.",
               h=h, p=p, q=q)
        lg = T(r"Tổng quãng đường: $S=@h+2\cdot\dfrac{@h\cdot\frac{@p}{@q}}{1-\frac{@p}{@q}}=@h\cdot\dfrac{@q+@p}{@q-@p}=@k$ (m).", h=h, p=p, q=q, k=kq)
    return TLN(de, kq, lg)


# ================================================================ BÀI 2 — GIỚI HẠN HÀM SỐ
@dang("1D3-2-1", muc="N", loai="tn", ten="Các giới hạn đặc biệt của hàm số")
def lt_lim_ham(r):
    k = r.so(2, 6)
    c = r.so(-5, 5, khac0=True)
    x0 = r.so(-3, 3)
    bo = [
        ("Khẳng định nào sau đây đúng?", T(r"$\lim\limits_{x\to +\infty}\dfrac{@c}{x^{@k}}=0$", c=c, k=k),
         [T(r"$\lim\limits_{x\to +\infty}\dfrac{@c}{x^{@k}}=@c$", c=c, k=k), T(r"$\lim\limits_{x\to +\infty}\dfrac{@c}{x^{@k}}=+\infty$", c=c, k=k), T(r"$\lim\limits_{x\to +\infty}x^{@k}=0$", k=k)],
         "$\\lim\\limits_{x\\to\\pm\\infty}\\dfrac{c}{x^k}=0$."),
        ("Khẳng định nào sau đây đúng?", T(r"$\lim\limits_{x\to @x}@c=@c$", x=x0, c=c),
         [T(r"$\lim\limits_{x\to @x}@c=@x$", x=x0, c=c) if x0 != c else "$\\lim\\limits_{x\\to 0}x=1$", T(r"$\lim\limits_{x\to @x}@c=0$", x=x0, c=c), T(r"$\lim\limits_{x\to @x}@c=+\infty$", x=x0, c=c)],
         "Giới hạn của hằng số bằng chính nó."),
        ("Khẳng định nào sau đây đúng?", T(r"$\lim\limits_{x\to -\infty}x^{@k}=@v$", k=k, v="+\\infty" if k % 2 == 0 else "-\\infty"),
         [T(r"$\lim\limits_{x\to -\infty}x^{@k}=@v$", k=k, v="-\\infty" if k % 2 == 0 else "+\\infty"), T(r"$\lim\limits_{x\to -\infty}x^{@k}=0$", k=k), T(r"$\lim\limits_{x\to +\infty}x^{@k}=-\infty$", k=k)],
         "$\\lim\\limits_{x\\to -\\infty}x^k=+\\infty$ khi $k$ chẵn, $-\\infty$ khi $k$ lẻ."),
        ("Khẳng định nào sau đây đúng?", "$\\lim\\limits_{x\\to 0^+}\\dfrac{1}{x}=+\\infty$",
         ["$\\lim\\limits_{x\\to 0^-}\\dfrac{1}{x}=+\\infty$", "$\\lim\\limits_{x\\to 0^+}\\dfrac{1}{x}=0$", "$\\lim\\limits_{x\\to 0^+}\\dfrac{1}{x}=-\\infty$"],
         "$\\lim\\limits_{x\\to 0^+}\\dfrac{1}{x}=+\\infty$, $\\lim\\limits_{x\\to 0^-}\\dfrac{1}{x}=-\\infty$."),
    ]
    return ly_thuyet(r, bo)


@dang("1D3-2-2", muc="N", loai="tln", ten="Giới hạn hàm số bằng thay số trực tiếp")
def thay_so(r):
    x0 = r.so(-3, 3)
    tu = da_thuc(r, 2, lo=-4, hi=4)
    mau = da_thuc(r, 1, lo=-4, hi=4)
    P, Q = DT(tu), DT(mau)
    if Q(x0) == 0:
        raise Lai()
    kq = P(x0) / Q(x0)
    dap_so(kq)
    de = T(r"Tính $@l$.", l=lim_x(x0, "\\dfrac{%s}{%s}" % (P.tex("x"), Q.tex("x"))))
    lg = T(r"Hàm số xác định tại $x=@x$ nên $@l=\dfrac{@p}{@q}=@k$.", x=x0, l=lim_x(x0, "\\dfrac{%s}{%s}" % (P.tex("x"), Q.tex("x"))), p=P(x0), q=Q(x0), k=kq)
    return TLN(de, kq, lg)


@dang("1D3-2-3", muc="H", loai="tn", ten="Giới hạn dạng 0/0 (phân tích nhân tử)")
def khu_00(r):
    x0 = r.so(-4, 4, khac0=True)
    a = r.so(-5, 5, tru=(x0,))
    b = r.so(-5, 5, tru=(x0,))
    P = DT.tu_nghiem([x0, a], r.chon([1, 1, 2]))
    if r.dung():
        Q = DT([-x0, 1])
        kq = P.hs[-1] * (x0 - a)
        lg = T(r"$@l=@L\left(@g\right)=@k$.", l=lim_x(x0, "\\dfrac{%s}{%s}" % (P.tex("x"), Q.tex("x"))), L=lim_x(x0, ""),
               g=(DT([-a, 1]) * P.hs[-1]).tex("x"), k=kq)
    else:
        Q = DT.tu_nghiem([x0, b])
        if x0 == b:
            raise Lai()
        kq = Fraction(P.hs[-1] * (x0 - a), x0 - b)
        lg = T(r"$@l=@L\dfrac{@g}{@h}=@k$.", l=lim_x(x0, "\\dfrac{%s}{%s}" % (P.tex("x"), Q.tex("x"))), L=lim_x(x0, ""),
               g=(DT([-a, 1]) * P.hs[-1]).tex("x"), h=DT([-b, 1]).tex("x"), k=kq)
    de = T(r"Tính $@l$.", l=lim_x(x0, "\\dfrac{%s}{%s}" % (P.tex("x"), Q.tex("x"))))
    return TN(de, kq, [-kq, 0, kq + 1, "+\\infty", kq * 2], lg)


@dang("1D3-2-3", muc="N", loai="tn", ten="Giới hạn tại vô cực của phân thức (hữu hạn)")
def lim_vc_huu_han(r):
    m = r.chon([1, 2, 3])
    tu, mau = da_thuc(r, m), da_thuc(r, m)
    kq = F(tu[-1], mau[-1])
    x = r.chon(["+\\infty", "-\\infty"])
    de = T(r"Tính $@l$.", l=lim_x(x, "\\dfrac{%s}{%s}" % (dt(tu, "x"), dt(mau, "x"))))
    lg = T(r"Chia cả tử và mẫu cho $x^{@m}$: giới hạn bằng $\dfrac{@p}{@q}=@k$.", m=m, p=tu[-1], q=mau[-1], k=kq).replace("x^{1}", "x")
    return TN(de, kq, [-kq, F(tu[0], mau[0]) if mau[0] else 1, 0, "+\\infty"], lg)


@dang("1D3-2-4", muc="H", loai="tn", ten="Giới hạn vô cực của hàm số tại vô cực")
def lim_vc_vc(r):
    m = r.chon([2, 3, 4])
    h = da_thuc(r, m)
    x = r.chon(["+\\infty", "-\\infty"])
    dau = h[-1] * (1 if x == "+\\infty" or m % 2 == 0 else -1)
    kq = VC[0] if dau > 0 else VC[1]
    de = T(r"Tính $@l$.", l=lim_x(x, "\\left(%s\\right)" % dt(h, "x")))
    lg = T(r"$@p=x^{@m}\left(@a+\cdots\right)$. Khi $x\to @x$ thì $x^{@m}\to @v$, hệ số $@a@s 0$ nên giới hạn bằng $@k$.",
           p=dt(h, "x"), m=m, a=h[-1], x=x, v="+\\infty" if (x == "+\\infty" or m % 2 == 0) else "-\\infty", s=">" if h[-1] > 0 else "<", k=kq)
    return TN(de, kq, [VC[1] if kq == VC[0] else VC[0], L(h[-1]), "0", L(h[0])], lg)


@dang("1D3-2-5", muc="H", loai="tln", ten="Giới hạn 0/0 có căn (lượng liên hợp)")
def lien_hop_00(r):
    c = r.so(1, 5)
    x0 = r.so(-4, 6)
    b = c * c - x0
    k = r.chon([1, 1, 2])
    if k == 1:
        bt = "\\dfrac{\\sqrt{%s}-%d}{%s}" % (dt([b, 1], "x"), c, dt([-x0, 1], "x"))
        kq = F(1, 2 * c)
        lg = T(r"Nhân liên hợp: $\dfrac{\sqrt{@u}-@c}{@v}=\dfrac{1}{\sqrt{@u}+@c}$. Giới hạn bằng $\dfrac{1}{@c+@c}=@k$.", u=dt([b, 1], "x"), c=c, v=dt([-x0, 1], "x"), k=kq)
    else:
        bt = "\\dfrac{%s}{\\sqrt{%s}-%d}" % (dt([-x0, 1], "x"), dt([b, 1], "x"), c)
        kq = F(2 * c)
        lg = T(r"Nhân liên hợp: $\dfrac{@v}{\sqrt{@u}-@c}=\sqrt{@u}+@c$. Giới hạn bằng $@c+@c=@k$.", u=dt([b, 1], "x"), c=c, v=dt([-x0, 1], "x"), k=kq)
    dap_so(kq)
    de = T(r"Tính $@l$.", l=lim_x(x0, bt))
    return TLN(de, kq, lg)


@dang("1D3-2-5", muc="V", loai="tln", ten="Giới hạn tại vô cực dạng ∞ − ∞ (liên hợp)")
def lien_hop_vc(r):
    a = r.so(-9, 9, khac0=True)
    b = r.so(-5, 5)
    duong = r.dung()
    if duong:
        bt = "\\left(\\sqrt{%s}-x\\right)" % dt([b, a, 1], "x")
        kq = F(a, 2)
        lg = T(r"$\sqrt{@p}-x=\dfrac{@q}{\sqrt{@p}+x}$. Chia tử và mẫu cho $x>0$: giới hạn bằng $\dfrac{@a}{2}=@k$.", p=dt([b, a, 1], "x"), q=dt([b, a], "x"), a=a, k=kq)
        x = "+\\infty"
    else:
        bt = "\\left(\\sqrt{%s}+x\\right)" % dt([b, a, 1], "x")
        kq = F(-a, 2)
        lg = T(r"$\sqrt{@p}+x=\dfrac{@q}{\sqrt{@p}-x}$. Với $x<0$: $\sqrt{@p}=-x\sqrt{1+\cdots}$, chia tử và mẫu cho $-x$: giới hạn bằng $\dfrac{-@a}{2}=@k$.",
               p=dt([b, a, 1], "x"), q=dt([b, a], "x"), a=ng(a), k=kq)
        x = "-\\infty"
    dap_so(kq)
    de = T(r"Tính $@l$.", l=lim_x(x, bt))
    return TLN(de, kq, lg)


@dang("1D3-2-6", muc="V", loai="tn", ten="Giới hạn có căn, kết quả vô cực")
def lien_hop_vo_cuc(r):
    k = r.so(2, 4)
    a = r.so(-5, 5)
    x = r.chon(["+\\infty", "-\\infty"])
    dau = r.chon([1, -1])
    # sqrt(k^2 x^2 + a x) + dau·x : ~ (k|x| + dau x)
    bt = "\\left(\\sqrt{%s}%sx\\right)" % (dt([0, a, k * k], "x"), "+" if dau > 0 else "-")
    he = (k if x == "+\\infty" else k) + (dau if x == "+\\infty" else -dau)
    kq = VC[0]
    de = T(r"Tính $@l$.", l=lim_x(x, bt))
    lg = T(r"Khi $x\to @x$: $\sqrt{@p}@s x=|x|\left(\sqrt{@q+\dfrac{@a}{x}}@t\right)$ với $|x|\to+\infty$ và biểu thức trong ngoặc dần tới $@k@t=@h>0$. Vậy giới hạn bằng $+\infty$.",
           x=x, p=dt([0, a, k * k], "x"), s="+" if dau > 0 else "-", q=k * k, a=a, t=("+1" if dau * (1 if x == "+\\infty" else -1) > 0 else "-1"), k=k, h=he)
    lg = lg.replace("+\\dfrac{0}{x}", "").replace("+\\dfrac{-", "-\\dfrac{")
    de = de.replace("+0x", "")
    return TN(de, kq, [VC[1], "0", L(F(a, 2 * k)), L(k)], lg)


@dang("1D3-2-7", muc="H", loai="tn", ten="Giới hạn một bên")
def mot_ben(r):
    x0 = r.so(-4, 4)
    a = r.so(-4, 4, khac0=True)
    b = r.so(-6, 6)
    if a * x0 + b == 0:
        raise Lai()
    ben = r.chon(["^+", "^-"])
    tu = dt([b, a], "x")
    mau = dt([-x0, 1], "x")
    t0 = a * x0 + b
    dau = (1 if t0 > 0 else -1) * (1 if ben == "^+" else -1)
    kq = VC[0] if dau > 0 else VC[1]
    de = T(r"Tính $@l$.", l=lim_x(x0, "\\dfrac{%s}{%s}" % (tu, mau), ben))
    lg = T(r"Khi $x\to @x@b$: tử dần tới $@t@s 0$, mẫu $@m\to 0$ và $@m@d 0$. Vậy giới hạn bằng $@k$.", x=x0, b=ben, t=t0, s=">" if t0 > 0 else "<",
           m=mau, d=">" if ben == "^+" else "<", k=kq)
    return TN(de, kq, [VC[1] if kq == VC[0] else VC[0], "0", L(t0), L(a)], lg)


@dang("1D3-2-7", muc="H", loai="tln", ten="Giới hạn một bên của hàm số cho nhiều công thức")
def mot_ben_ghep(r):
    x0 = r.so(-3, 3)
    a, b = r.so(-4, 4, khac0=True), r.so(-5, 5)
    c, d = r.so(-3, 3, khac0=True), r.so(-5, 5)
    ben = r.chon(["^+", "^-"])
    f1 = dt([b, a], "x")          # x < x0
    f2 = dt([d, 0, c], "x")       # x >= x0
    kq = (a * x0 + b) if ben == "^-" else (c * x0 * x0 + d)
    de = T(r"Cho hàm số $f(x)=\heva{&@p&&\text{khi } x<@x\\&@q&&\text{khi } x\ge @x}$. Tính $\lim\limits_{x\to @x@b}f(x)$.", p=f1, q=f2, x=x0, b=ben)
    lg = T(r"Khi $x\to @x@b$ thì $f(x)=@f$, nên giới hạn bằng $@k$.", x=x0, b=ben, f=f1 if ben == "^-" else f2, k=kq)
    return TLN(de, kq, lg)


@dang("1D3-2-8", muc="V", loai="tln", ten="Thực tế: chi phí trung bình, nồng độ dài hạn")
def thuc_te_lim(r):
    if r.dung():
        a = r.so(5, 50)
        b = r.so(100, 900)
        de = T(r"Chi phí (nghìn đồng) để sản xuất $x$ sản phẩm là $C(x)=@b+@{a}x$. Chi phí trung bình cho mỗi sản phẩm là $\overline{C}(x)=\dfrac{C(x)}{x}$. Tính $\lim\limits_{x\to +\infty}\overline{C}(x)$.", a=a, b=b)
        lg = T(r"$\overline{C}(x)=\dfrac{@b}{x}+@a\to @a$ khi $x\to+\infty$.", a=a, b=b)
        return TLN(de, a, lg)
    a = r.so(2, 30)
    b = r.so(5, 50)
    v = r.so(50, 200)
    c0 = F(a * b, b + v) if False else None
    k = r.chon([10, 20, 25, 30, 40])
    de = T(r"Một bể chứa $@v$ lít nước tinh khiết. Người ta bơm vào bể nước muối có nồng độ $@k$ gam/lít với tốc độ $@b$ lít/phút. Nồng độ muối trong bể sau $t$ phút là $C(t)=\dfrac{@{k}\cdot @{b}t}{@v+@{b}t}$ (gam/lít). Nồng độ muối trong bể dần tới giá trị bao nhiêu khi $t\to+\infty$?",
           v=v, k=k, b=b)
    lg = T(r"$\lim\limits_{t\to +\infty}\dfrac{@m t}{@v+@{b}t}=\dfrac{@m}{@b}=@k$.", m=k * b, v=v, b=b, k=k)
    return TLN(de, k, lg)


# ================================================================ BÀI 3 — HÀM SỐ LIÊN TỤC
@dang("1D3-3-1", muc="N", loai="tn", ten="Định nghĩa, định lí về hàm số liên tục")
def lt_lien_tuc(r):
    bo = [
        ("Hàm số $y=f(x)$ xác định trên khoảng $K$ chứa $x_0$ được gọi là liên tục tại $x_0$ nếu", "$\\lim\\limits_{x\\to x_0}f(x)=f(x_0)$",
         ["$\\lim\\limits_{x\\to x_0^+}f(x)=f(x_0)$", "$f(x_0)=0$", "$\\lim\\limits_{x\\to x_0}f(x)=0$", "$\\lim\\limits_{x\\to x_0^-}f(x)=f(x_0)$", "$f(x)$ xác định tại $x_0$"],
         "Theo định nghĩa hàm số liên tục tại một điểm."),
        ("Khẳng định nào sau đây đúng?", "Hàm đa thức liên tục trên $\\mathbb{R}$",
         ["Hàm phân thức hữu tỉ liên tục trên $\\mathbb{R}$", "Hàm số $y=\\tan x$ liên tục trên $\\mathbb{R}$", "Hàm số $y=\\sqrt{x}$ liên tục trên $\\mathbb{R}$",
          "Hàm số $y=\\cot x$ liên tục trên $\\mathbb{R}$", "Hàm số $y=\\dfrac{1}{x}$ liên tục trên $\\mathbb{R}$"],
         "Hàm đa thức liên tục trên $\\mathbb{R}$; các hàm còn lại chỉ liên tục trên từng khoảng của tập xác định."),
        ("Khẳng định nào sau đây đúng?", "Hàm số $y=\\sin x$ liên tục trên $\\mathbb{R}$",
         ["Hàm số $y=\\tan x$ liên tục trên $\\mathbb{R}$", "Hàm số $y=\\dfrac{1}{x-1}$ liên tục trên $\\mathbb{R}$", "Hàm số $y=\\sqrt{x-1}$ liên tục trên $\\mathbb{R}$",
          "Hàm số $y=\\cot x$ liên tục trên $\\mathbb{R}$", "Hàm số $y=\\dfrac{x}{x^2-1}$ liên tục trên $\\mathbb{R}$"],
         "Hàm số $y=\\sin x$ xác định và liên tục trên $\\mathbb{R}$."),
        ("Nếu hàm số $y=f(x)$ liên tục trên đoạn $[a;b]$ và $f(a)\\cdot f(b)<0$ thì", "phương trình $f(x)=0$ có ít nhất một nghiệm trên khoảng $(a;b)$",
         ["phương trình $f(x)=0$ vô nghiệm trên khoảng $(a;b)$", "phương trình $f(x)=0$ có đúng một nghiệm trên khoảng $(a;b)$",
          "phương trình $f(x)=0$ có hai nghiệm trên khoảng $(a;b)$", "phương trình $f(x)=0$ có nghiệm $x=a$", "phương trình $f(x)=0$ có vô số nghiệm trên $(a;b)$"],
         "Hệ quả của định lí giá trị trung gian."),
        ("Cho hai hàm số $f(x)$, $g(x)$ liên tục tại $x_0$. Khẳng định nào sau đây sai?", "Hàm số $\\dfrac{f(x)}{g(x)}$ liên tục tại $x_0$",
         ["Hàm số $f(x)+g(x)$ liên tục tại $x_0$", "Hàm số $f(x)-g(x)$ liên tục tại $x_0$", "Hàm số $f(x)\\cdot g(x)$ liên tục tại $x_0$", "Hàm số $3f(x)$ liên tục tại $x_0$"],
         "Thương $\\dfrac{f(x)}{g(x)}$ chỉ liên tục tại $x_0$ khi $g(x_0)\\ne 0$."),
        ("Hàm số $y=f(x)$ liên tục trên đoạn $[a;b]$ nếu", "nó liên tục trên khoảng $(a;b)$ và $\\lim\\limits_{x\\to a^+}f(x)=f(a)$, $\\lim\\limits_{x\\to b^-}f(x)=f(b)$",
         ["nó liên tục trên khoảng $(a;b)$", "nó xác định trên đoạn $[a;b]$", "$f(a)=f(b)$", "nó liên tục tại $a$ và tại $b$", "$f(a)\\cdot f(b)<0$"],
         "Theo định nghĩa hàm số liên tục trên một đoạn."),
    ]
    return ly_thuyet(r, bo)


@dang("1D3-3-2", muc="H", loai="tn", ten="Nhận biết điểm gián đoạn qua đồ thị")
def gian_doan_do_thi(r):
    x0 = r.so(-2, 2)
    a1, b1 = r.chon([1, -1, F(1, 2)]), r.so(-1, 2)
    a2 = r.chon([1, -1, F(1, 2), 0])
    b2 = a1 * x0 + b1 + r.chon([-2, -1, 1, 2]) - a2 * x0
    y_l, y_r = a1 * x0 + b1, a2 * x0 + b2
    s = ["\\begin{tikzpicture}[scale=0.7,>=stealth,font=\\footnotesize,line join=round,line cap=round]",
         "\\draw[->] (-4,0)--(4.2,0) node[below left]{$x$};", "\\draw[->] (0,-3.5)--(0,4) node[below left]{$y$};", "\\draw (0,0) node[below left]{$O$};",
         "\\begin{scope}\\clip (-4,-3.5) rectangle (4,4);",
         "\\draw[thick] (-4,%g)--(%g,%g);" % (float(a1 * -4 + b1), x0, float(y_l)),
         "\\draw[thick] (%g,%g)--(4,%g);" % (x0, float(y_r), float(a2 * 4 + b2)),
         "\\end{scope}",
         "\\fill (%g,%g) circle (2pt); \\draw[fill=white] (%g,%g) circle (2pt);" % (x0, float(y_r), x0, float(y_l)),
         "\\draw[dashed] (%g,0)--(%g,%g);" % (x0, x0, float(max(y_l, y_r)) if max(y_l, y_r) > 0 else float(min(y_l, y_r))),
         "\\draw (%g,0) node[%s]{$%d$};" % (x0, "below right" if x0 else "below right", x0) if x0 else "",
         "\\end{tikzpicture}"]
    from ham import canh_hinh
    de = canh_hinh("Cho hàm số $y=f(x)$ có đồ thị như hình bên. Hàm số gián đoạn tại điểm nào sau đây?", "\n".join(x for x in s if x))
    lg = T(r"Tại $x=@x$: giới hạn bên trái bằng $@l$, giới hạn bên phải bằng $@p$, khác nhau nên hàm số gián đoạn tại $x=@x$. Tại các điểm khác đồ thị liền nét.", x=x0, l=y_l, p=y_r)
    return TN(de, "x=%d" % x0, ["x=%d" % v for v in r.chon_k([v for v in range(-3, 4) if v != x0], 3)], lg)


@dang("1D3-3-3", muc="H", loai="tln", ten="Tìm tham số để hàm số liên tục tại một điểm")
def lien_tuc_diem(r):
    x0 = r.so(-4, 4, khac0=True)
    a = r.so(-5, 5, tru=(x0,))
    if r.dung():
        P = DT.tu_nghiem([x0, a])
        gh = x0 - a
        b = r.so(-4, 4)
        kq = gh - b
        de = T(r"Cho hàm số $f(x)=\heva{&\dfrac{@p}{@q}&&\text{khi } x\ne @x\\&m@b&&\text{khi } x=@x}$. Tìm $m$ để hàm số liên tục tại $x=@x$.",
               p=P.tex("x"), q=dt([-x0, 1], "x"), x=x0, b=hs(b))
        lg = T(r"$\lim\limits_{x\to @x}f(x)=\lim\limits_{x\to @x}(@g)=@h$. Hàm số liên tục tại $x=@x\Leftrightarrow m@b=@h\Leftrightarrow m=@k$.",
               x=x0, g=dt([-a, 1], "x"), h=gh, b=hs(b), k=kq)
        return TLN(de, kq, lg)
    c, d = r.so(-3, 3, khac0=True), r.so(-5, 5)
    b = r.so(-5, 5)
    # mx + b (x<x0), c x^2 + d (x>=x0)  ⇒ m x0 + b = c x0^2 + d
    if (c * x0 * x0 + d - b) % x0:
        raise Lai()
    kq = (c * x0 * x0 + d - b) // x0
    de = T(r"Cho hàm số $f(x)=\heva{&mx@b&&\text{khi } x<@x\\&@q&&\text{khi } x\ge @x}$. Tìm $m$ để hàm số liên tục tại $x=@x$.", b=hs(b), q=dt([d, 0, c], "x"), x=x0)
    lg = T(r"$f(@x)=\lim\limits_{x\to @x^+}f(x)=@v$; $\lim\limits_{x\to @x^-}f(x)=@M@b$. Liên tục tại $x=@x\Leftrightarrow @M@b=@v\Leftrightarrow m=@k$.",
           x=x0, v=c * x0 * x0 + d, b=hs(b), k=kq, M=to_hop([(x0, "m")]))
    return TLN(de, kq, lg)


@dang("1D3-3-4", muc="H", loai="tn", ten="Hàm số liên tục trên ℝ hoặc trên khoảng")
def lien_tuc_R(r):
    a, b = r.so(1, 5), r.so(1, 5)
    dung_ = ["y=%s" % dt([r.so(-5, 5), r.so(-5, 5), r.so(-3, 3), 1], "x"), "y=\\dfrac{%d}{x^2+%d}" % (a, b), "y=\\sqrt{x^2+%d}" % b, "y=\\sin %dx+\\cos x" % (a + 1),
             "y=|x-%d|" % a, "y=\\dfrac{x}{x^2+%d}" % b]
    sai_ = ["y=\\dfrac{%d}{x-%d}" % (a, b), "y=\\tan x", "y=\\sqrt{x-%d}" % a, "y=\\dfrac{x+%d}{x^2-%d}" % (a, b * b), "y=\\cot x", "y=\\dfrac{1}{\\sin x}"]
    d = r.chon(dung_)
    de = "Hàm số nào sau đây liên tục trên $\\mathbb{R}$?"
    lg = T(r"Hàm số $@d$ xác định trên $\mathbb{R}$ và là hàm sơ cấp nên liên tục trên $\mathbb{R}$. Các hàm còn lại không xác định tại một số điểm.", d=d)
    return TN(de, d, r.chon_k(sai_, 3), lg)


@dang("1D3-3-5", muc="V", loai="tn", ten="Khoảng chứa nghiệm của phương trình")
def khoang_nghiem(r):
    while True:
        h = [r.so(-6, 6), r.so(-6, 6), r.so(-3, 3), r.chon([1, -1, 2])]
        P = DT(h)
        dau = [(k, k + 1) for k in range(-4, 4) if P(k) * P(k + 1) < 0]
        khong = [(k, k + 1) for k in range(-4, 4) if P(k) * P(k + 1) > 0 and not any(P(k + i / 50.0) * P(k + (i + 1) / 50.0) <= 0 for i in range(50))]
        if dau and len(khong) >= 3 and all(P(k) != 0 for k in range(-4, 5)):
            break
    d = r.chon(dau)
    de = T(r"Phương trình $@p=0$ có ít nhất một nghiệm thuộc khoảng nào sau đây?", p=P.tex("x"))
    lg = T(r"Hàm số $f(x)=@p$ liên tục trên $\mathbb{R}$, $f(@a)=@u$, $f(@b)=@v$ nên $f(@a)\cdot f(@b)<0$. Do đó phương trình có ít nhất một nghiệm thuộc $(@a;@b)$.",
           p=P.tex("x"), a=d[0], b=d[1], u=P(d[0]), v=P(d[1]))
    return TN(de, "(%d;%d)" % d, ["(%d;%d)" % k for k in r.chon_k(khong, 3)], lg)


@dang("1D3-3-6", muc="V", loai="tln", ten="Thực tế: cước phí liên tục")
def cuoc_taxi(r):
    a = r.so(10, 20)    # giá mở cửa cho 1 km đầu
    b = r.so(10, 16)    # giá mỗi km tiếp theo
    k = r.chon([10, 20, 25, 30])
    v = a + b * (k - 1)
    de = T(r"Giá cước (nghìn đồng) của một hãng taxi khi đi $x$ km được tính bởi $f(x)=\heva{&@a&&\text{khi } 0<x\le 1\\&@a+@b(x-1)&&\text{khi } 1<x\le @k\\&@{b}x+m&&\text{khi } x>@k}$. Tìm $m$ để hàm số $f(x)$ liên tục trên $(0;+\infty)$.",
           a=a, b=b, k=k)
    kq = v - b * k
    lg = T(r"Tại $x=@k$: $f(@k)=@a+@b\cdot @c=@v$, $\lim\limits_{x\to @k^+}f(x)=@b\cdot @k+m$. Liên tục khi $@m+m=@v\Leftrightarrow m=@q$.", k=k, a=a, b=b, c=k - 1, v=v, m=b * k, q=kq)
    return TLN(de, kq, lg)


for _k, _t in [
    ("1D3-1-1", "Câu hỏi lý thuyết"), ("1D3-1-2", "Phương pháp đặt thừa số chung (lim hữu hạn)"), ("1D3-1-3", "Phương pháp lượng liên hợp (lim hữu hạn)"),
    ("1D3-1-4", "Giới hạn vô cực"), ("1D3-1-5", "Cấp số nhân lùi vô hạn"), ("1D3-1-6", "Toán thực tế áp dụng giới hạn của dãy số"),
    ("1D3-2-1", "Câu hỏi lý thuyết"), ("1D3-2-2", "Thay số trực tiếp"), ("1D3-2-3", "PP đặt thừa số chung, kết quả hữu hạn"),
    ("1D3-2-4", "PP đặt thừa số chung, kết quả vô cực"), ("1D3-2-5", "PP lượng liên hợp, kết quả hữu hạn"), ("1D3-2-6", "PP lượng liên hợp, kết quả vô cực"),
    ("1D3-2-7", "Giới hạn một bên"), ("1D3-2-8", "Toán thực tế áp dụng giới hạn của hàm số"), ("1D3-3-1", "Câu hỏi lý thuyết"),
    ("1D3-3-2", "Tính liên tục thể hiện qua đồ thị"), ("1D3-3-3", "Hàm số liên tục tại một điểm"), ("1D3-3-4", "Hàm số liên tục trên khoảng, đoạn"),
    ("1D3-3-5", "Bài toán phương trình có nghiệm"), ("1D3-3-6", "Toán thực tế áp dụng hàm số liên tục")]:
    ten_dang(_k, _t)
