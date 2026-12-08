# -*- coding: utf-8 -*-
"""Chương 1D6 — Hàm số mũ và hàm số lôgarít (lớp 11)."""
import math
from fractions import Fraction
from kmath_sinh import dang, ten_dang, TN, DS, TLN, Lai, L, T, F, tp, ng, to_hop, dap_so
from ham import DT


def hs(c):
    return "" if c == 0 else ("+" if c > 0 else "-") + L(abs(Fraction(c)))


def mu(e):
    """Số mũ hữu tỉ dạng LaTeX gọn (trong ^{…})."""
    e = Fraction(e)
    if e.denominator == 1:
        return str(e.numerator)
    return ("-" if e < 0 else "") + "\\frac{%d}{%d}" % (abs(e.numerator), e.denominator)


def luy(co, e):
    """co^{e} (co là chuỗi hoặc số)."""
    co = L(co) if not isinstance(co, str) else co
    if co.startswith("\\dfrac") or co.startswith("-"):
        co = "\\left(" + co + "\\right)"
    return "%s^{%s}" % (co, mu(e))


def log_tex(a, b):
    a = L(a) if not isinstance(a, str) else a
    b = L(b) if not isinstance(b, str) else b
    if a == "10":
        return "\\log " + b
    if a == "e":
        return "\\ln " + b
    return "\\log_{%s}%s" % (a, b if len(b) == 1 or b.startswith("\\") else "{" + b + "}" if False else b)


def chon_khoang(r, ds):
    return r.chon(ds)


def ly_thuyet(r, bo):
    de, dung, sai, lg = r.chon(bo)
    return TN(de, dung, sai, lg, bao=False)


LUY = [(2, [2, 3, 4, 5]), (3, [2, 3, 4]), (5, [2, 3]), (4, [2, 3]), (8, [2]), (9, [2]), (27, [1]), (16, [1])]


# ================================================================ BÀI 1 — LUỸ THỪA
@dang("1D6-1-1", muc="N", loai="tln", ten="Tính giá trị biểu thức chứa luỹ thừa với số mũ hữu tỉ")
def tinh_luy_thua(r):
    tong, phan = 0, []
    for _ in range(2):
        g = r.chon([2, 3, 5])
        k = r.chon([2, 3, 4] if g == 2 else [2, 3])
        co = g ** k
        m = r.so(1, k + 1) * r.chon([1, -1])
        e = Fraction(m, k)
        if r.dung(0.4):
            co = Fraction(1, co)
            val = Fraction(1, g) ** m
        else:
            val = Fraction(g) ** m
        tong += val
        phan.append((co, e, val))
    dap_so(tong)
    de = T(r"Tính giá trị của biểu thức $P=@a+@b$.", a=luy(phan[0][0], phan[0][1]), b=luy(phan[1][0], phan[1][1]))
    lg = T(r"$P=@a+@b=@c+@d=@k$.", a=luy(phan[0][0], phan[0][1]), b=luy(phan[1][0], phan[1][1]), c=phan[0][2], d=phan[1][2], k=tong)
    return TLN(de, tong, lg)


@dang("1D6-1-2", muc="H", loai="tn", ten="Rút gọn biểu thức chứa luỹ thừa, căn thức")
def rut_gon_luy(r):
    kieu = r.chon([0, 1, 2])
    if kieu == 0:
        p, q = r.so(2, 5), r.so(2, 5)
        a, b = r.so(1, 4), r.so(1, 4)
        # x^{a/p} · x^{b/q}
        e = Fraction(a, p) + Fraction(b, q)
        bt = "\\sqrt[%d]{x^{%d}}\\cdot\\sqrt[%d]{x^{%d}}" % (p, a, q, b) if a > 1 or b > 1 else "\\sqrt[%d]{x}\\cdot\\sqrt[%d]{x}" % (p, q)
        bt = bt.replace("\\sqrt[2]", "\\sqrt").replace("{x^{1}}", "{x}")
        lg = T(r"$P=x^{@a}\cdot x^{@b}=x^{@e}$.", a=mu(Fraction(a, p)), b=mu(Fraction(b, q)), e=mu(e))
        sai = [Fraction(a, p) * Fraction(b, q), Fraction(a + b, p + q), Fraction(p, a) + Fraction(q, b)]
    elif kieu == 1:
        n = r.so(2, 4)
        m = r.so(2, 4)
        # sqrt[n]{x · sqrt[m]{x}}
        e = (1 + Fraction(1, m)) / n
        bt = ("\\sqrt[%d]{x\\sqrt[%d]{x}}" % (n, m)).replace("\\sqrt[2]", "\\sqrt")
        lg = T(r"$P=\left(x\cdot x^{@a}\right)^{@b}=\left(x^{@c}\right)^{@b}=x^{@e}$.", a=mu(Fraction(1, m)), b=mu(Fraction(1, n)), c=mu(1 + Fraction(1, m)), e=mu(e))
        sai = [Fraction(1, n) + Fraction(1, m), Fraction(1, n * m), (1 + Fraction(1, n)) / m]
    else:
        a, b, c = r.so(1, 9), r.so(1, 9), r.so(1, 9)
        p = r.so(2, 4)
        e = Fraction(a + b - c, p)
        if e == 0 or any(math.gcd(t, p) > 1 for t in (a, b, c)):
            raise Lai()
        bt = "\\dfrac{x^{\\frac{%d}{%d}}\\cdot x^{\\frac{%d}{%d}}}{x^{\\frac{%d}{%d}}}" % (a, p, b, p, c, p)
        lg = T(r"$P=x^{\frac{@a+@b-@c}{@p}}=x^{@e}$.", a=a, b=b, c=c, p=p, e=mu(e))
        sai = [Fraction(a * b, c * p), Fraction(a + b + c, p), Fraction(a + b - c, 3 * p)]
    de = T(r"Với $x>0$, biểu thức $P=@b$ được viết dưới dạng luỹ thừa với số mũ hữu tỉ là", b=bt)
    return TN(de, "P=x^{%s}" % mu(e), ["P=x^{%s}" % mu(s) for s in sai if s != e] + ["P=x^{%s}" % mu(e + 1), "P=x^{%s}" % mu(-e)], lg)


@dang("1D6-1-3", muc="N", loai="tn", ten="Điều kiện xác định của luỹ thừa")
def dk_luy(r):
    a = r.so(-5, 5)
    u = "x%s" % hs(-a) if a else "x"
    kieu = r.chon(["nguyen_duong", "nguyen_am", "khong_nguyen"])
    if kieu == "nguyen_duong":
        e = str(r.so(2, 5))
        d = "D=\\mathbb{R}"
        lg = "Số mũ nguyên dương nên cơ số tùy ý."
    elif kieu == "nguyen_am":
        e = str(-r.so(1, 5))
        d = "D=\\mathbb{R}\\setminus\\{%s\\}" % L(a)
        lg = T(r"Số mũ nguyên âm nên cơ số khác $0$: $@u\ne 0\Leftrightarrow x\ne @a$.", u=u, a=a)
    else:
        e = r.chon(["\\frac{1}{3}", "\\sqrt{2}", "\\frac{2}{5}", "\\pi", "-\\frac{1}{2}", "\\sqrt{3}"])
        d = "D=(%s;+\\infty)" % L(a)
        lg = T(r"Số mũ không nguyên nên cơ số dương: $@u>0\Leftrightarrow x>@a$.", u=u, a=a)
    de = T(r"Tập xác định của hàm số $y=(@u)^{@e}$ là", u=u, e=e)
    sai = ["D=\\mathbb{R}", "D=\\mathbb{R}\\setminus\\{%s\\}" % L(a), "D=(%s;+\\infty)" % L(a), "D=[%s;+\\infty)" % L(a), "D=(-\\infty;%s)" % L(a)]
    return TN(de, d, [s for s in sai if s != d], lg)


@dang("1D6-1-4", muc="H", loai="tn", ten="So sánh các luỹ thừa")
def so_sanh_luy(r):
    co = r.chon([F(2), F(3), F(1, 2), F(2, 3), F(3, 4), F(5, 4), F(1, 3)])
    p, q = r.chon_k([F(1, 2), F(1, 3), F(2, 3), F(3, 2), F(-1, 2), F(-2), F(2), F(5, 3), F(-1, 3)], 2)
    def tex(e):
        return luy(co, e)
    lon = (float(co) ** float(p) > float(co) ** float(q))
    dung = "$%s%s%s$" % (tex(p), ">" if lon else "<", tex(q))
    sai = ["$%s%s%s$" % (tex(p), "<" if lon else ">", tex(q))]
    co2 = 1 / co
    sai.append("$%s%s%s$" % (luy(co2, p), ">" if lon else "<", luy(co2, q)))
    sai.append("$%s=%s$" % (tex(p), tex(q)))
    sai.append("$%s%s%s$" % (tex(-p), ">" if lon else "<", tex(-q)) if -p != q else "$%s>1$" % tex(0 * p + 1) if False else "$%s%s1$" % (tex(p), "<" if float(co) ** float(p) > 1 else ">"))
    de = "Khẳng định nào sau đây đúng?"
    lg = T(r"Cơ số $@c@s 1$ nên hàm số $y=@{c}^x$ @t. Vì $@p@d @q$ nên @k.", c=co if co.denominator == 1 else "\\left(" + L(co) + "\\right)", s=">" if co > 1 else "<",
           t="đồng biến" if co > 1 else "nghịch biến", p=p, d=">" if p > q else "<", q=q, k=dung)
    lg = lg.replace("\\left(", "", 0)
    return TN(de, dung, sai, lg, bao=False)


# ================================================================ BÀI 2 — LÔGARIT
def log_dep(r):
    """(cơ số a, số b, giá trị log_a b) với b = a^k, k hữu tỉ."""
    g = r.chon([2, 3, 5])
    m = r.chon([1, 2, 3] if g != 5 else [1, 2])
    n = r.chon([1, 2, 3, 4] if g == 2 else [1, 2, 3])
    a = g ** m
    b = Fraction(g) ** (n * r.chon([1, -1]))
    return a, b, Fraction(n if b >= 1 else -n, m)


@dang("1D6-2-1", muc="N", loai="tln", ten="Tính giá trị lôgarít")
def tinh_log(r):
    (a1, b1, v1), (a2, b2, v2) = log_dep(r), log_dep(r)
    s = r.chon([1, -1])
    tong = v1 + s * v2
    dap_so(tong)
    de = T(r"Tính giá trị biểu thức $P=\log_{@a}@b@s\log_{@c}@d$.", a=a1, b=b1 if b1.denominator == 1 else "\\dfrac{1}{%d}" % b1.denominator, s="+" if s > 0 else "-",
           c=a2, d=b2 if b2.denominator == 1 else "\\dfrac{1}{%d}" % b2.denominator)
    lg = T(r"$P=@x@s@y=@k$.", x=v1, s="+" if s > 0 else "-", y=ng(v2), k=tong)
    return TLN(de, tong, lg)


@dang("1D6-2-1", muc="N", loai="tn", ten="Công thức a^(log_a b), log tích, thương")
def cong_thuc_log(r):
    a = r.chon([2, 3, 5, 7])
    b = r.so(2, 9)
    k = r.so(2, 3)
    kieu = r.chon([0, 1])
    if kieu == 0:
        de = T(r"Giá trị của biểu thức $@a^{@k\log_{@a}@b}$ bằng", a=a, k=k, b=b)
        kq = b ** k
        lg = T(r"$@a^{@k\log_{@a}@b}=\left(@a^{\log_{@a}@b}\right)^{@k}=@b^{@k}=@v$.", a=a, k=k, b=b, v=kq)
        return TN(de, kq, [b * k, a * b, k * b + a, b ** (k + 1)], lg)
    de = r"Cho $a>0$, $a\ne 1$ và $x>0$, $y>0$. Khẳng định nào sau đây đúng?"
    dung_ = ["$\\log_a(xy)=\\log_ax+\\log_ay$", "$\\log_a\\dfrac{x}{y}=\\log_ax-\\log_ay$", "$\\log_ax^\\alpha=\\alpha\\log_ax$"]
    sai_ = ["$\\log_a(xy)=\\log_ax\\cdot\\log_ay$", "$\\log_a\\dfrac{x}{y}=\\dfrac{\\log_ax}{\\log_ay}$", "$\\log_a(x+y)=\\log_ax+\\log_ay$", "$\\log_ax^\\alpha=\\log_a\\alpha\\cdot x$"]
    d = r.chon(dung_)
    return TN(de, d, r.chon_k(sai_, 3), "Theo tính chất của lôgarít: " + d + ".", bao=False)


@dang("1D6-2-2", muc="H", loai="tn", ten="Biểu diễn lôgarít theo các lôgarít đã cho")
def bieu_dien_log(r):
    x, y, z = r.so(-3, 4), r.so(-2, 3, khac0=True), r.so(-2, 3)
    if y == 0 and z == 0:
        raise Lai()
    N = Fraction(2) ** x * Fraction(3) ** y * Fraction(5) ** z
    if N.numerator > 3000 or N.denominator > 3000:
        raise Lai()
    de = T(r"Cho $\log_2 3=a$, $\log_2 5=b$. Khi đó $\log_2 @N$ bằng", N=N if N.denominator == 1 else "\\dfrac{%d}{%d}" % (N.numerator, N.denominator))
    dung = to_hop([(x, ""), (y, "a"), (z, "b")]) if x else to_hop([(y, "a"), (z, "b")])
    dung = (str(x) if x else "") + to_hop([(y, "a"), (z, "b")], dau_cong_dau=bool(x))
    sai = [(str(-x) if x else "") + to_hop([(y, "a"), (z, "b")], dau_cong_dau=bool(x)), (str(x) if x else "") + to_hop([(z, "a"), (y, "b")], dau_cong_dau=bool(x)),
           (str(x) if x else "") + to_hop([(-y, "a"), (z, "b")], dau_cong_dau=bool(x)), (str(x + 1) if x + 1 else "") + to_hop([(y, "a"), (z, "b")], dau_cong_dau=bool(x + 1))]
    lg = T(r"$@N=2^{@x}\cdot 3^{@y}\cdot 5^{@z}$ nên $\log_2 @N=@x+@y\log_2 3+@z\log_2 5=@d$.", N=N if N.denominator == 1 else "\\dfrac{%d}{%d}" % (N.numerator, N.denominator),
           x=x, y=y, z=z, d=dung)
    lg = lg.replace("+-", "-")
    return TN(de, dung, sai, lg)


@dang("1D6-2-3", muc="H", loai="tln", ten="Rút gọn tổng, hiệu các lôgarít cùng cơ số")
def rut_gon_log(r):
    a = r.chon([2, 3, 5])
    k = r.so(1, 4) * r.chon([1, -1])
    p, q = r.so(2, 15), r.so(2, 15)
    # log_a p + log_a q - log_a s, với p·q/s = a^k
    s = Fraction(p * q) / Fraction(a) ** k
    if s.denominator != 1 or s < 2 or s > 200 or s in (p, q):
        raise Lai()
    s = int(s)
    de = T(r"Tính giá trị biểu thức $P=\log_{@a}@p+\log_{@a}@q-\log_{@a}@s$.", a=a, p=p, q=q, s=s)
    lg = T(r"$P=\log_{@a}\dfrac{@p\cdot @q}{@s}=\log_{@a}@v=@k$.", a=a, p=p, q=q, s=s, v=Fraction(a) ** k if k > 0 else "\\dfrac{1}{%d}" % a ** -k, k=k)
    return TLN(de, k, lg)


@dang("1D6-2-3", muc="V", loai="tn", ten="Rút gọn biểu thức lôgarít chứa biến")
def rut_gon_log_bien(r):
    m, n = r.so(2, 5), r.so(2, 5)
    p = r.so(1, 4)
    # log_a (a^m · ∛... ) style: log_a (a^p · sqrt[n]{a^m})
    e = p + Fraction(m, n)
    bt = ("\\log_a\\left(a^{%d}\\sqrt[%d]{a^{%d}}\\right)" % (p, n, m)).replace("\\sqrt[2]", "\\sqrt").replace("a^{1}", "a")
    de = T(r"Với $a$ là số thực dương khác $1$, giá trị của $P=@b$ bằng", b=bt)
    lg = T(r"$P=\log_a a^{@p+@f}=@e$.", p=p, f=mu(Fraction(m, n)), e=e)
    return TN(de, e, [p * Fraction(m, n), p + Fraction(n, m), Fraction(p + m, n), e + 1], lg)


@dang("1D6-2-4", muc="H", loai="tln", ten="Lãi kép liên tục, số e")
def lai_kep_e(r):
    P = r.so(10, 200) * 10
    rr = r.chon([4, 5, 6, 7, 8])
    t = r.so(2, 15)
    if r.dung():
        A = P * math.exp(rr * t / 100)
        de = T(r"Một khoản tiền $@P$ triệu đồng được gửi với lãi suất $@r\%$/năm theo thể thức lãi kép liên tục, số tiền thu được sau $t$ năm là $A=Pe^{rt}$. Tính số tiền (triệu đồng) thu được sau $@t$ năm (\textit{làm tròn đến hàng đơn vị}).", P=P, r=rr, t=t)
        lg = T(r"$A=@P\cdot e^{0{,}0@r\cdot @t}\approx @A$ (triệu đồng).", P=P, r=rr, t=t, A=tp(A, 0))
        if A >= 10000:
            raise Lai()
        return TLN(de, A, lg, n=0)
    k = r.chon([4, 12])
    A = P * (1 + rr / 100 / k) ** (k * t)
    if A >= 10000:
        raise Lai()
    de = T(r"Một người gửi $@P$ triệu đồng vào ngân hàng với lãi suất $@r\%$/năm, lãi nhập vốn theo @kk ($@k$ kì mỗi năm). Hỏi sau $@t$ năm người đó có bao nhiêu triệu đồng (\textit{làm tròn đến hàng đơn vị})?",
           P=P, r=rr, kk="quý" if k == 4 else "tháng", k=k, t=t)
    lg = T(r"$A=P\left(1+\dfrac{r}{n}\right)^{nt}=@P\left(1+\dfrac{0{,}0@r}{@k}\right)^{@m}\approx @A$ (triệu đồng).", P=P, r=rr, k=k, m=k * t, A=tp(A, 0))
    return TLN(de, A, lg, n=0)


@dang("1D6-2-5", muc="V", loai="tln", ten="Thực tế: độ pH, độ Richter, decibel")
def thuc_te_log(r):
    kieu = r.chon([0, 1, 2])
    if kieu == 0:
        m = r.so(1, 9)
        k = r.so(2, 9)
        ph = k - math.log10(m)
        de = T(r"Độ pH của một dung dịch được tính bởi $\text{pH}=-\log\left[\text{H}^+\right]$ với $\left[\text{H}^+\right]$ là nồng độ ion hiđrô (mol/lít). Tính độ pH của dung dịch có $\left[\text{H}^+\right]=@m\cdot 10^{-@k}$ (\textit{làm tròn đến hàng phần trăm}).", m=m, k=k)
        lg = T(r"$\text{pH}=-\log\left(@m\cdot 10^{-@k}\right)=@k-\log @m\approx @p$.", m=m, k=k, p=tp(ph, 2))
        if m == 1:
            raise Lai()
        return TLN(de, ph, lg, n=2)
    if kieu == 1:
        k = r.so(10, 100)
        L_ = 10 * math.log10(k)
        de = T(r"Mức cường độ âm $L=10\log\dfrac{I}{I_0}$ (dB). Nếu cường độ âm $I$ tăng lên $@k$ lần thì mức cường độ âm tăng thêm bao nhiêu dB (\textit{làm tròn đến hàng phần mười})?", k=k)
        lg = T(r"$\Delta L=10\log\dfrac{@{k}I}{I_0}-10\log\dfrac{I}{I_0}=10\log @k\approx @v$ (dB).", k=k, v=tp(L_, 1))
        return TLN(de, L_, lg, n=1)
    M1 = r.so(50, 80) / 10
    d = r.so(1, 20) / 10
    k = 10 ** d
    de = T(r"Độ lớn của động đất theo thang Richter là $M=\log\dfrac{A}{A_0}$. Một trận động đất có biên độ gấp $10^{@d}$ lần biên độ một trận động đất @m độ Richter. Tính độ lớn của trận động đất đó.",
           d=tp(d), m=tp(M1))
    kq = M1 + d
    lg = T(r"$M=\log\dfrac{10^{@d}A}{A_0}=@d+@m=@k$.", d=tp(d), m=tp(M1), k=tp(kq))
    return TLN(de, kq, lg)


# ================================================================ BÀI 3 — HÀM SỐ MŨ, LÔGARÍT
@dang("1D6-3-1", muc="N", loai="tn", ten="Tính chất hàm số mũ, lôgarít")
def lt_ham_mu(r):
    dung_ = ["Hàm số $y=a^x$ $(0<a\\ne 1)$ có tập giá trị là $(0;+\\infty)$", "Hàm số $y=\\log_ax$ $(0<a\\ne 1)$ có tập xác định là $(0;+\\infty)$",
             "Đồ thị hàm số $y=a^x$ $(0<a\\ne 1)$ luôn đi qua điểm $(0;1)$", "Đồ thị hàm số $y=\\log_ax$ $(0<a\\ne 1)$ luôn đi qua điểm $(1;0)$",
             "Hàm số $y=a^x$ đồng biến trên $\\mathbb{R}$ khi $a>1$", "Hàm số $y=\\log_ax$ nghịch biến trên $(0;+\\infty)$ khi $0<a<1$"]
    sai_ = ["Hàm số $y=a^x$ $(0<a\\ne 1)$ có tập giá trị là $\\mathbb{R}$", "Hàm số $y=\\log_ax$ $(0<a\\ne 1)$ có tập xác định là $\\mathbb{R}$",
            "Đồ thị hàm số $y=a^x$ $(0<a\\ne 1)$ luôn đi qua điểm $(1;0)$", "Đồ thị hàm số $y=\\log_ax$ $(0<a\\ne 1)$ luôn đi qua điểm $(0;1)$",
            "Hàm số $y=a^x$ đồng biến trên $\\mathbb{R}$ khi $0<a<1$", "Hàm số $y=\\log_ax$ đồng biến trên $(0;+\\infty)$ khi $0<a<1$"]
    d = r.chon(dung_)
    return TN("Khẳng định nào sau đây đúng?", d, r.chon_k(sai_, 3), d + ".", bao=False)


@dang("1D6-3-2", muc="H", loai="tn", ten="Tập xác định của hàm số lôgarít")
def txd_log(r):
    p, q = sorted(r.chon_k(range(-5, 7), 2))
    a = r.chon([2, 3, 5, "\\dfrac{1}{2}", "10"])
    if r.dung():
        bt = DT.tu_nghiem([p, q]).tex("x")
        d = "D=(-\\infty;%d)\\cup(%d;+\\infty)" % (p, q)
        sai = ["D=(%d;%d)" % (p, q), "D=[%d;%d]" % (p, q), "D=(-\\infty;%d]\\cup[%d;+\\infty)" % (p, q), "D=\\mathbb{R}\\setminus\\{%d;%d\\}" % (p, q)]
        lg = T(r"Điều kiện: $@b>0\Leftrightarrow x<@p$ hoặc $x>@q$.", b=bt, p=p, q=q)
    else:
        bt = (DT.tu_nghiem([p, q]) * -1).tex("x")
        d = "D=(%d;%d)" % (p, q)
        sai = ["D=(-\\infty;%d)\\cup(%d;+\\infty)" % (p, q), "D=[%d;%d]" % (p, q), "D=\\mathbb{R}\\setminus\\{%d;%d\\}" % (p, q), "D=(%d;+\\infty)" % q]
        lg = T(r"Điều kiện: $@b>0\Leftrightarrow @p<x<@q$.", b=bt, p=p, q=q)
    ham = ("\\log_{%s}\\left(%s\\right)" % (a, bt)) if a != "10" else "\\log\\left(%s\\right)" % bt
    de = T(r"Tập xác định của hàm số $y=@h$ là", h=ham)
    return TN(de, d, sai, lg)


@dang("1D6-3-3", muc="H", loai="tn", ten="Hàm số mũ, lôgarít đồng biến / nghịch biến")
def bien_thien_mu(r):
    tang = [("y=\\left(\\dfrac{%d}{%d}\\right)^x" % (b, a)) for a, b in [(2, 3), (3, 5), (2, 5), (3, 4)]] + ["y=\\log_{%s}x" % s for s in ["\\sqrt{3}", "\\frac{\\pi}{3}", "2"]] + \
           ["y=\\left(\\sqrt{2}\\right)^x", "y=e^x", "y=\\ln x"]
    giam = [("y=\\left(\\dfrac{%d}{%d}\\right)^x" % (a, b)) for a, b in [(2, 3), (3, 5), (2, 5), (3, 4)]] + ["y=\\log_{%s}x" % s for s in ["\\frac{1}{2}", "\\frac{\\pi}{4}", "\\frac{e}{3}"]] + \
           ["y=\\left(\\dfrac{\\pi}{4}\\right)^x", "y=\\left(\\dfrac{1}{e}\\right)^x"]
    if r.dung():
        d = r.chon(tang)
        de = "Hàm số nào sau đây đồng biến trên tập xác định của nó?"
        lg = T(r"Hàm số $@d$ có cơ số lớn hơn $1$ nên đồng biến; các hàm còn lại có cơ số thuộc $(0;1)$ nên nghịch biến.", d=d)
        return TN(de, d, r.chon_k(giam, 3), lg)
    d = r.chon(giam)
    de = "Hàm số nào sau đây nghịch biến trên tập xác định của nó?"
    lg = T(r"Hàm số $@d$ có cơ số thuộc $(0;1)$ nên nghịch biến; các hàm còn lại có cơ số lớn hơn $1$ nên đồng biến.", d=d)
    return TN(de, d, r.chon_k(tang, 3), lg)


@dang("1D6-3-4", muc="V", loai="tn", ten="So sánh các số dạng luỹ thừa, lôgarít")
def so_sanh_3(r):
    ung = [("\\log_{2}3", math.log(3, 2)), ("\\log_{\\frac{1}{2}}3", -math.log(3, 2)), ("2^{0{,}3}", 2 ** 0.3), ("0{,}3^2", 0.09), ("\\log_3 2", math.log(2, 3)),
           ("3^{-1}", 1 / 3), ("\\ln 2", math.log(2)), ("e^{0{,}5}", math.exp(0.5)), ("\\log 5", math.log10(5)), ("\\left(\\dfrac{1}{2}\\right)^{-2}", 4.0),
           ("\\log_5\\dfrac{1}{4}", math.log(0.25, 5)), ("5^{\\frac{1}{3}}", 5 ** (1 / 3)), ("\\log_{0{,}2}0{,}1", math.log(0.1, 0.2))]
    ba = r.chon_k(ung, 3)
    gt = [v for _, v in ba]
    if min(abs(gt[i] - gt[j]) for i in range(3) for j in range(i + 1, 3)) < 0.05:
        raise Lai()
    ten = ["a", "b", "c"]
    thu = sorted(range(3), key=lambda i: gt[i])
    def ra(ds):
        return "$%s<%s<%s$" % tuple(ten[i] for i in ds)
    import itertools
    dung = ra(thu)
    sai = [ra(p) for p in itertools.permutations(range(3)) if list(p) != thu]
    de = T(r"Cho $a=@a$, $b=@b$, $c=@c$. Khẳng định nào sau đây đúng?", a=ba[0][0], b=ba[1][0], c=ba[2][0])
    lg = T(r"Ta có $a\approx @x$, $b\approx @y$, $c\approx @z$ nên @d.", x=tp(gt[0], 2), y=tp(gt[1], 2), z=tp(gt[2], 2), d=dung)
    return TN(de, dung, r.chon_k(sai, 3), lg, bao=False)


@dang("1D6-3-5", muc="V", loai="tln", ten="Thực tế: tăng trưởng dân số theo hàm mũ")
def dan_so(r):
    P0 = r.so(50, 120)
    rr = r.chon([F(8, 10), F(1), F(12, 10), F(15, 10), F(2)])
    muc = P0 + r.so(10, 40)
    n = math.log(muc / P0) / (float(rr) / 100)
    kq = math.ceil(n)
    de = T(r"Dân số một tỉnh năm 2024 là $@P$ vạn người, tỉ lệ tăng dân số hằng năm là $@r\%$. Biết dân số sau $t$ năm được tính theo công thức $S=Ae^{rt}$. Sau ít nhất bao nhiêu năm (tính từ năm 2024) thì dân số của tỉnh vượt $@M$ vạn người?",
           P=P0, r=tp(rr), M=muc)
    lg = T(r"$@{P}e^{@x t}>@M\Leftrightarrow t>\dfrac{\ln\frac{@M}{@P}}{@x}\approx @n$. Vậy sau ít nhất $@k$ năm.", P=P0, x=tp(rr / 100), M=muc, n=tp(n, 2), k=kq)
    if abs(n - round(n)) < 0.02:
        raise Lai()
    return TLN(de, kq, lg)


# ================================================================ BÀI 4 — PHƯƠNG TRÌNH, BẤT PHƯƠNG TRÌNH
@dang("1D6-4-1", muc="H", loai="tln", ten="Số giá trị nguyên của m để phương trình mũ có nghiệm")
def dk_nghiem_mu(r):
    a = r.chon([2, 3, 5])
    k = r.so(-8, 8)
    N = r.so(8, 20)
    # a^x = m - k có nghiệm ⇔ m > k ; m ∈ [-N; N]
    dem = N - max(k + 1, -N) + 1
    de = T(r"Có bao nhiêu giá trị nguyên của tham số $m\in[-@N;@N]$ để phương trình $@a^x=m@k$ có nghiệm?", N=N, a=a, k=hs(-k))
    lg = T(r"Phương trình có nghiệm $\Leftrightarrow m@k>0\Leftrightarrow m>@v$. Kết hợp $m\in[-@N;@N]$, $m$ nguyên: có $@d$ giá trị.", k=hs(-k), v=k, N=N, d=dem)
    return TLN(de, dem, lg)


@dang("1D6-4-2", muc="N", loai="tln", ten="Phương trình mũ cơ bản")
def pt_mu(r):
    a = r.chon([2, 3, 5])
    k = r.so(-3, 4)
    p = r.so(1, 3) * r.chon([1, -1])
    q = r.so(-6, 6)
    if (k - q) % p:
        raise Lai()
    x = (k - q) // p
    b = Fraction(a) ** k
    bt = to_hop([(p, "x")]) + hs(q)
    de = T(r"Tìm nghiệm của phương trình $@a^{@e}=@b$.", a=a, e=bt, b=b if b.denominator == 1 else "\\dfrac{1}{%d}" % b.denominator)
    lg = T(r"$@a^{@e}=@a^{@k}\Leftrightarrow @e=@k\Leftrightarrow x=@x$.", a=a, e=bt, k=k, x=x)
    return TLN(de, x, lg)


@dang("1D6-4-2", muc="N", loai="tln", ten="Phương trình lôgarít cơ bản")
def pt_log(r):
    a = r.chon([2, 3, 5, 10])
    k = r.so(0, 3 if a < 10 else 2)
    p = r.so(1, 4)
    q = r.so(-8, 8)
    if (a ** k - q) % p:
        raise Lai()
    x = (a ** k - q) // p
    bt = to_hop([(p, "x")]) + hs(q)
    de = T(r"Tìm nghiệm của phương trình $@l=@k$.", l=log_tex(a, "\\left(" + bt + "\\right)") if a != 10 else "\\log\\left(%s\\right)" % bt, k=k)
    lg = T(r"$@l=@k\Leftrightarrow @e=@a^{@k}=@v\Leftrightarrow x=@x$.", l=log_tex(a, "\\left(" + bt + "\\right)") if a != 10 else "\\log\\left(%s\\right)" % bt, k=k, e=bt, a=a, v=a ** k, x=x)
    return TLN(de, x, lg)


@dang("1D6-4-3", muc="H", loai="tn", ten="Bất phương trình mũ cơ bản")
def bpt_mu(r):
    co = r.chon([F(2), F(3), F(1, 2), F(1, 3), F(2, 5)])
    k = r.so(-3, 3)
    dau = r.chon([">", "<", "\\ge", "\\le"])
    b = co ** k
    nguoc = co < 1
    dao = {">": "<", "<": ">", "\\ge": "\\le", "\\le": "\\ge"}
    d2 = dao[dau] if nguoc else dau
    def tap(d):
        return {">": "(%d;+\\infty)", "\\ge": "[%d;+\\infty)", "<": "(-\\infty;%d)", "\\le": "(-\\infty;%d]"}[d] % k
    dung = "S=" + tap(d2)
    sai = ["S=" + tap(d) for d in (">", "<", "\\ge", "\\le") if d != d2]
    co_tex = L(co) if co.denominator == 1 else "\\left(" + L(co) + "\\right)"
    de = T(r"Tập nghiệm của bất phương trình $@c^x@d @b$ là", c=co_tex, d=dau, b=b)
    lg = T(r"$@c^x@d @c^{@k}\Leftrightarrow x@e @k$ (vì cơ số @t).", c=co_tex, d=dau, k=k, e=d2, t="lớn hơn $1$" if not nguoc else "thuộc $(0;1)$")
    return TN(de, dung, sai, lg)


@dang("1D6-4-3", muc="H", loai="tln", ten="Bất phương trình lôgarít cơ bản: đếm nghiệm nguyên")
def bpt_log(r):
    a = r.chon([2, 3])
    k = r.so(1, 4 if a == 2 else 3)
    c = r.so(-5, 5)
    nho = r.dung()
    if nho:
        # log_a(x - c) < k ⇔ c < x < c + a^k
        dem = a ** k - 1
        de = T(r"Bất phương trình $\log_{@a}(x@c)<@k$ có bao nhiêu nghiệm nguyên?", a=a, c=hs(-c), k=k)
        lg = T(r"Điều kiện $x>@c$. BPT $\Leftrightarrow x@m<@a^{@k}\Leftrightarrow x<@v$. Vậy $@c<x<@v$, có $@d$ số nguyên.", c=c, m=hs(-c), a=a, k=k, v=c + a ** k, d=dem)
    else:
        # log_{1/a}(x - c) >= -k ⇔ c < x <= c + a^k
        dem = a ** k
        de = T(r"Bất phương trình $\log_{\frac{1}{@a}}(x@c)\ge -@k$ có bao nhiêu nghiệm nguyên?", a=a, c=hs(-c), k=k)
        lg = T(r"Điều kiện $x>@c$. Cơ số nhỏ hơn $1$ nên BPT $\Leftrightarrow x@m\le\left(\dfrac{1}{@a}\right)^{-@k}=@p\Leftrightarrow x\le @v$. Vậy $@c<x\le @v$, có $@d$ số nguyên.",
               c=c, m=hs(-c), a=a, k=k, p=a ** k, v=c + a ** k, d=dem)
    return TLN(de, dem, lg)


@dang("1D6-4-4", muc="H", loai="tln", ten="Phương trình mũ đưa về cùng cơ số: tổng các nghiệm")
def pt_cung_co_so(r):
    g = r.chon([2, 3])
    x1, x2 = r.so(-4, 5), r.so(-4, 5)
    if x1 == x2:
        raise Lai()
    # g^{x^2 + b x} = (g^m)^{x + c}:  x^2 + b x - m x - m c = 0 có nghiệm x1, x2
    m = r.chon([1, 2])
    S, P = x1 + x2, x1 * x2
    # x^2 + (b - m) x - m c = x^2 - S x + P ⇒ b = m - S, c = -P/m
    if P % m:
        raise Lai()
    b, c = m - S, -P // m
    tr = ("x^2" + to_hop([(b, "x")], dau_cong_dau=True)) if b else "x^2"
    ph = "x" + hs(c)
    co2 = g ** m
    de = T(r"Tính tổng các nghiệm của phương trình $@g^{@t}=@h^{@p}$.", g=g, t=tr, h=co2, p=ph)
    lg = T(r"$@h^{@p}=@g^{@m(@p)}$ nên PT $\Leftrightarrow @t=@m(@p)\Leftrightarrow @q=0\Leftrightarrow x=@a$ hoặc $x=@b$. Tổng các nghiệm bằng $@S$.",
           h=co2, p=ph, g=g, m=m, t=tr, q=DT.tu_nghiem([x1, x2]).tex("x"), a=x1, b=x2, S=S)
    if m == 1:
        lg = lg.split(" nên ", 1)[1]
        lg = "$" + lg if not lg.startswith("PT") else lg
    return TLN(de, S, lg)


@dang("1D6-4-4", muc="V", loai="tln", ten="Phương trình lôgarít đưa về cùng cơ số")
def pt_log_cung(r):
    a = r.chon([2, 3])
    x0 = r.so(1, 9)
    p = r.so(1, 4)
    # log_a(x + p) + log_a(x) = log_a(x0(x0 + p))
    N = x0 * (x0 + p)
    de = T(r"Tìm nghiệm của phương trình $\log_{@a}x+\log_{@a}(x+@p)=\log_{@a}@N$.", a=a, p=p, N=N)
    lg = T(r"Điều kiện $x>0$. PT $\Leftrightarrow x(x+@p)=@N\Leftrightarrow @q=0\Leftrightarrow x=@x$ (nhận) hoặc $x=@y$ (loại).", p=p, N=N, q=DT.tu_nghiem([x0, -x0 - p]).tex("x"), x=x0, y=-x0 - p)
    return TLN(de, x0, lg)


@dang("1D6-4-5", muc="H", loai="tln", ten="Bất phương trình mũ cùng cơ số: số nghiệm nguyên")
def bpt_cung(r):
    co = r.chon([F(1, 2), F(1, 3), F(2), F(3), F(2, 3)])
    x1, x2 = sorted(r.chon_k(range(-4, 6), 2))
    m = r.chon([1, 2])
    S, P = x1 + x2, x1 * x2
    # co^{x^2 + b x} ≤/≥ co^{m(x + c)}
    if P % m:
        raise Lai()
    b, c = m - S, -P // m
    tr = ("x^2" + to_hop([(b, "x")], dau_cong_dau=True)) if b else "x^2"
    ph = "x" + hs(c) if m == 1 else "%d(x%s)" % (m, hs(c)) if c else "%dx" % m
    dau = "\\le" if co > 1 else "\\ge"
    dem = x2 - x1 + 1
    co_tex = L(co) if co.denominator == 1 else "\\left(" + L(co) + "\\right)"
    de = T(r"Bất phương trình $@c^{@t}@d @c^{@p}$ có bao nhiêu nghiệm nguyên?", c=co_tex, t=tr, d=dau, p=ph)
    lg = T(r"Vì cơ số @k nên BPT $\Leftrightarrow @t\le @p\Leftrightarrow @q\le 0\Leftrightarrow @a\le x\le @b$. Có $@n$ nghiệm nguyên.",
           k="lớn hơn $1$" if co > 1 else "thuộc $(0;1)$", t=tr, p=ph, q=DT.tu_nghiem([x1, x2]).tex("x"), a=x1, b=x2, n=dem)
    return TLN(de, dem, lg)


@dang("1D6-4-6", muc="V", loai="tln", ten="Thực tế: thời gian để số tiền đạt mức mong muốn")
def thoi_gian_gui(r):
    P = r.so(10, 100) * 10
    rr = r.chon([5, 6, 7, 8, F(65, 10), F(55, 10)])
    k = r.chon([F(3, 2), F(2), F(5, 2), F(3)])
    n = math.log(float(k)) / math.log(1 + float(rr) / 100)
    if abs(n - round(n)) < 0.01:
        raise Lai()
    kq = math.ceil(n)
    de = T(r"Một người gửi $@P$ triệu đồng với lãi suất $@r\%$/năm theo hình thức lãi kép. Sau ít nhất bao nhiêu năm người đó nhận được số tiền không ít hơn $@M$ triệu đồng?",
           P=P, r=tp(rr), M=P * k)
    lg = T(r"$@P(1+@x)^n\ge @M\Leftrightarrow n\ge\log_{@y}@k\approx @n$. Vậy sau ít nhất $@q$ năm.", P=P, x=tp(Fraction(rr) / 100), M=P * k, y=tp(1 + Fraction(rr) / 100), k=tp(k), n=tp(n, 2), q=kq)
    return TLN(de, kq, lg)


# ================================================================ BÀI 5 — PHƯƠNG PHÁP GIẢI (giảm tải)
@dang("1D6-5-1", muc="V", loai="tln", ten="Đặt ẩn phụ t = a^x")
def an_phu(r):
    g = r.chon([2, 3])
    t1, t2 = r.chon_k([g ** k for k in range(0, 4)] + [Fraction(1, g)], 2)
    S, P = t1 + t2, t1 * t2
    if S.denominator != 1 if isinstance(S, Fraction) else False:
        raise Lai()
    hoi = r.chon(["tong", "tich"])
    x1, x2 = round(math.log(t1, g)), round(math.log(t2, g))
    de = T(r"Gọi $x_1$, $x_2$ là hai nghiệm của phương trình $@a^x-@S\cdot @g^x+@P=0$. Tính $@h$.", a=g * g, S=S, g=g, P=P, h="x_1+x_2" if hoi == "tong" else "x_1x_2")
    if Fraction(S).denominator != 1 or Fraction(P).denominator != 1:
        raise Lai()
    kq = x1 + x2 if hoi == "tong" else x1 * x2
    lg = T(r"Đặt $t=@g^x>0$: $t^2-@{S}t+@P=0\Leftrightarrow t=@a$ hoặc $t=@b$. Suy ra $x=@c$ hoặc $x=@d$. Vậy $@h=@k$.", g=g, S=S, P=P, a=t1, b=t2, c=x1, d=x2,
           h="x_1+x_2" if hoi == "tong" else "x_1x_2", k=kq)
    de = de.replace("-1\\cdot", "-")
    return TLN(de, kq, lg)


@dang("1D6-5-2", muc="V", loai="tn", ten="Lôgarít hoá hai vế")
def log_hoa(r):
    a, b = r.chon_k([2, 3, 5, 6, 7, 10], 2)
    lb = lambda p, q: "\\log %d" % q if p == 10 else "\\log_{%d}%d" % (p, q)
    kieu = r.chon([0, 1, 2])
    if kieu == 0:
        de = T(r"Tập nghiệm của phương trình $@a^{x^2}\cdot @b^x=1$ là", a=a, b=b)
        dung = "S=\\{0;-%s\\}" % lb(a, b)
        sai = ["S=\\{0;%s\\}" % lb(a, b), "S=\\{0;-%s\\}" % lb(b, a), "S=\\{-%s\\}" % lb(a, b), "S=\\{0\\}", "S=\\{0;%s\\}" % lb(b, a)]
        lg = T(r"Lấy lôgarít cơ số $@a$ hai vế: $x^2+x\log_{@a}@b=0\Leftrightarrow x\left(x+\log_{@a}@b\right)=0\Leftrightarrow x=0$ hoặc $x=-\log_{@a}@b$.", a=a, b=b)
    elif kieu == 1:
        de = T(r"Tập nghiệm của phương trình $@a^{x^2}=@b^x$ là", a=a, b=b)
        dung = "S=\\{0;%s\\}" % lb(a, b)
        sai = ["S=\\{0;-%s\\}" % lb(a, b), "S=\\{0;%s\\}" % lb(b, a), "S=\\{%s\\}" % lb(a, b), "S=\\{0\\}", "S=\\{0;-%s\\}" % lb(b, a)]
        lg = T(r"Lấy lôgarít cơ số $@a$ hai vế: $x^2=x\log_{@a}@b\Leftrightarrow x\left(x-\log_{@a}@b\right)=0\Leftrightarrow x=0$ hoặc $x=\log_{@a}@b$.", a=a, b=b)
    else:
        de = T(r"Tập nghiệm của phương trình $@a^x\cdot @b^{x^2}=1$ là", a=a, b=b)
        dung = "S=\\{0;-%s\\}" % lb(b, a)
        sai = ["S=\\{0;%s\\}" % lb(b, a), "S=\\{0;-%s\\}" % lb(a, b), "S=\\{-%s\\}" % lb(b, a), "S=\\{0\\}", "S=\\{0;%s\\}" % lb(a, b)]
        lg = T(r"Lấy lôgarít cơ số $@b$ hai vế: $x\log_{@b}@a+x^2=0\Leftrightarrow x\left(x+\log_{@b}@a\right)=0\Leftrightarrow x=0$ hoặc $x=-\log_{@b}@a$.", a=a, b=b)
    if a == 10 or b == 10:
        lg = lg.replace("\\log_{10}", "\\log ")
    return TN(de, dung, r.tron(sai), lg)


@dang("1D6-5-3", muc="V", loai="tln", ten="Phương pháp hàm số (nghiệm duy nhất)")
def ham_so_pt(r):
    k = r.so(0, 2)
    if k == 0:
        a, b, c, x0 = r.chon(BO_PYT)
        de = T(r"Tìm nghiệm của phương trình $@a^x+@b^x=@c^x$.", a=a, b=b, c=c)
        lg = T(r"PT $\Leftrightarrow\left(\dfrac{@a}{@c}\right)^x+\left(\dfrac{@b}{@c}\right)^x=1$. Vế trái là hàm nghịch biến trên $\mathbb{R}$ nên phương trình có nhiều nhất một nghiệm; thấy $x=@x$ thỏa mãn. Vậy $x=@x$.",
               a=a, b=b, c=c, x=x0)
        return TLN(de, x0, lg)
    if k == 1:
        a = r.so(2, 9)
        b = r.so(2, 12, tru=(a,))
        c, x0 = a + b, 1
        de = T(r"Tìm nghiệm của phương trình $@a^x+@b^x=@c^x$.", a=a, b=b, c=c)
        lg = T(r"PT $\Leftrightarrow\left(\dfrac{@a}{@c}\right)^x+\left(\dfrac{@b}{@c}\right)^x=1$. Vế trái là hàm nghịch biến trên $\mathbb{R}$ nên phương trình có nhiều nhất một nghiệm; thấy $x=1$ thỏa mãn. Vậy $x=1$.",
               a=a, b=b, c=c)
        return TLN(de, 1, lg)
    a = r.chon([2, 3, 5])
    m = r.so(-1, 3)
    kk = r.so(1, 5)
    c = Fraction(a) ** m + kk * m
    if c.denominator != 1:
        raise Lai()
    de = T(r"Tìm nghiệm của phương trình $@a^x+@{k}x=@c$.", a=a, k="" if kk == 1 else kk, c=c)
    lg = T(r"Hàm số $f(x)=@a^x+@{k}x$ đồng biến trên $\mathbb{R}$ nên phương trình $f(x)=@c$ có nhiều nhất một nghiệm; thấy $x=@m$ thỏa mãn. Vậy $x=@m$.",
           a=a, k="" if kk == 1 else kk, c=c, m=m)
    return TLN(de, m, lg)


@dang("1D6-5-4", muc="V", loai="tln", ten="Hệ phương trình lôgarít")
def he_log(r):
    co = r.chon([2, 2, 3])
    mu = [co ** i for i in range(0, 5 if co == 2 else 4)]
    x, y = r.chon_k(mu, 2)
    k = round(math.log(x * y, co))
    s = x + y
    hoi = r.chon([("x^2+y^2", x * x + y * y), ("|x-y|", abs(x - y)), ("x^3+y^3", x ** 3 + y ** 3)])
    if hoi[1] > 9999:
        raise Lai()
    de = T(r"Cho $(x;y)$ là nghiệm của hệ phương trình $\heva{&x+y=@s\\&\log_@{b}x+\log_@{b}y=@k}$. Tính $@h$.", s=s, k=k, b=co, h=hoi[0])
    lg = T(r"Điều kiện $x,y>0$. $\log_@{b}(xy)=@k\Leftrightarrow xy=@p$. Kết hợp $x+y=@s$ được $\{x;y\}=\{@x;@y\}$. Vậy $@h=@v$.",
           b=co, k=k, p=x * y, s=s, x=min(x, y), y=max(x, y), h=hoi[0], v=hoi[1])
    return TLN(de, hoi[1], lg)


@dang("1D6-5-5", muc="V", loai="tln", ten="Thực tế: chu kì bán rã")
def ban_ra(r):
    T_ = r.chon([5730, 1600, 30, 8, 12, 24, 28])
    p = r.chon([20, 25, 30, 40, 60, 75, 80])
    t = T_ * math.log(100 / p, 2)
    n = 0 if t >= 100 else 1
    if len(tp(t, n).replace("{,}", "")) > 4:
        raise Lai()
    de = T(r"Một chất phóng xạ có chu kì bán rã $@T$ năm, khối lượng còn lại sau $t$ năm là $m(t)=m_0\left(\dfrac{1}{2}\right)^{\frac{t}{@T}}$. Sau bao nhiêu năm thì khối lượng chất đó còn lại $@p\%$ so với ban đầu (\textit{làm tròn đến hàng @h})?",
           T=T_, p=p, h="đơn vị" if n == 0 else "phần mười")
    lg = T(r"$\left(\dfrac{1}{2}\right)^{\frac{t}{@T}}=@x\Leftrightarrow t=@T\log_2\dfrac{100}{@p}\approx @v$ (năm).", T=T_, x=tp(Fraction(p, 100)), p=p, v=tp(t, n))
    return TLN(de, t, lg, n=n)


for _k, _t in [
    ("1D6-1-1", "Tính giá trị của biểu thức chứa lũy thừa"), ("1D6-1-2", "Biến đổi, rút gọn biểu thức chứa lũy thừa"), ("1D6-1-3", "Điều kiện cho luỹ thừa, căn thức"),
    ("1D6-1-4", "So sánh các lũy thừa"), ("1D6-2-1", "Tính giá trị biểu thức chứa lôgarít"), ("1D6-2-2", "Biến đổi, biểu diễn biểu thức chứa lôgarít"),
    ("1D6-2-3", "Rút gọn, chứng minh biểu thức lôgarít"), ("1D6-2-4", "Số e và bài toán lãi kép"), ("1D6-2-5", "Toán thực tế áp dụng phép tính lôgarít"),
    ("1D6-3-1", "Câu hỏi lý thuyết hàm số lũy thừa, mũ, lôgarít"), ("1D6-3-2", "Tập xác định của hàm số"), ("1D6-3-3", "Sự biến thiên và đồ thị của hàm số mũ, lôgarít"),
    ("1D6-3-4", "So sánh các luỹ thừa và lôgarít"), ("1D6-3-5", "Toán thực tế áp dụng hàm số mũ, lôgarít"), ("1D6-4-1", "Điều kiện có nghiệm"),
    ("1D6-4-2", "Phương trình mũ, lôgarít cơ bản"), ("1D6-4-3", "Bất phương trình mũ, lôgarít cơ bản"), ("1D6-4-4", "Phương trình mũ, lôgarít đưa về cùng cơ số"),
    ("1D6-4-5", "Bất phương trình mũ, lôgarít đưa về cùng cơ số"), ("1D6-4-6", "Toán thực tế áp dụng phương trình mũ, lôgarít"),
    ("1D6-5-1", "Phương pháp đặt ẩn phụ cho PT mũ, lôgarít"), ("1D6-5-2", "Phương pháp lôgarít hóa, mũ cho PT mũ, lôgarít"),
    ("1D6-5-3", "Phương pháp hàm số, đánh giá cho PT mũ, lôgarít"), ("1D6-5-4", "Hệ PT mũ, lôgarít"), ("1D6-5-5", "Toán thực tế áp dụng phương trình mũ, lôgarít")]:
    ten_dang(_k, _t)


def _bo_pytago():
    ds = []
    for a in range(1, 30):
        for b in range(a + 1, 30):
            c2 = a * a + b * b
            c = int(round(c2 ** 0.5))
            if c * c == c2 and c <= 41:
                ds.append((a, b, c, 2))
    return ds


BO_PYT = _bo_pytago()
