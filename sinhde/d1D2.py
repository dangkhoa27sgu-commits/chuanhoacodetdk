# -*- coding: utf-8 -*-
"""Chương 1D2 — Dãy số. Cấp số cộng. Cấp số nhân (lớp 11)."""
import math
from fractions import Fraction
from kmath_sinh import dang, ten_dang, TN, DS, TLN, Lai, L, T, F, tp, ng, to_hop, dap_so


def hs(c):
    return "" if c == 0 else ("+" if c > 0 else "-") + L(abs(Fraction(c)))


def bac1(a, b, n="n"):
    """a·n + b."""
    s = to_hop([(a, n)])
    return (s if a else "") + (hs(b) if a else L(b))


def ly_thuyet(r, bo):
    de, dung, sai, lg = r.chon(bo)
    return TN(de, dung, r.tron(sai), lg, bao=False)


def day(f, k=5):
    return ", ".join("$" + L(f(n)) + "$" for n in range(1, k + 1))


# các dạng công thức số hạng tổng quát: (tex, hàm)
def cong_thuc(r):
    a = r.so(-4, 5, khac0=True)
    b = r.so(-5, 5)
    c = r.so(2, 3)
    p = r.so(1, 4)
    q = r.so(1, 4)
    ds = [
        (bac1(a, b), lambda n: a * n + b),
        ("n^2" + hs(b), lambda n: n * n + b),
        (("" if p == 1 else str(p)) + "\\cdot %d^n" % c if p != 1 else "%d^n" % c, lambda n: p * c ** n),
        ("\\dfrac{%s}{%s}" % (bac1(1, p), bac1(1, q + p)), lambda n: Fraction(n + p, n + q + p)),
        ("(-1)^n\\cdot " + ("n" if p == 1 else "%dn" % p), lambda n: (-1) ** n * p * n),
        ("\\dfrac{%d}{n}" % p, lambda n: Fraction(p, n)),
        ("n^2-%dn" % p, lambda n: n * n - p * n),
        ("\\dfrac{n}{%d^n}" % c, lambda n: Fraction(n, c ** n)),
    ]
    return ds


# ================================================================ BÀI 1 — DÃY SỐ
@dang("1D2-1-1", muc="N", loai="tn", ten="Khái niệm dãy số, dãy số tăng, giảm, bị chặn")
def lt_day_so(r):
    N = "với mọi $n\\in\\mathbb{N}^*$"
    bo = [
        ("Dãy số $(u_n)$ được gọi là dãy số tăng nếu", "$u_{n+1}>u_n$ " + N,
         ["$u_{n+1}<u_n$ " + N, "$u_{n+1}\\ge u_n$ với một số $n\\in\\mathbb{N}^*$", "$u_n>0$ " + N, "$u_{n+1}=u_n$ " + N, "$u_{n+1}>u_n$ với một số $n\\in\\mathbb{N}^*$",
          "$u_1<u_2$"],
         "Theo định nghĩa: dãy số tăng khi $u_{n+1}>u_n$ với mọi $n\\in\\mathbb{N}^*$."),
        ("Dãy số $(u_n)$ được gọi là dãy số giảm nếu", "$u_{n+1}<u_n$ " + N,
         ["$u_{n+1}>u_n$ " + N, "$u_n<0$ " + N, "$u_{n+1}=u_n$ " + N, "$u_{n+1}<u_n$ với một số $n\\in\\mathbb{N}^*$", "$u_1>u_2$"],
         "Theo định nghĩa: dãy số giảm khi $u_{n+1}<u_n$ với mọi $n\\in\\mathbb{N}^*$."),
        ("Dãy số $(u_n)$ được gọi là bị chặn trên nếu", "tồn tại số $M$ sao cho $u_n\\le M$ " + N,
         ["tồn tại số $m$ sao cho $u_n\\ge m$ " + N, "$u_{n+1}\\le u_n$ " + N, "$u_n\\le 0$ " + N, "$u_n\\le u_1$ với một số $n\\in\\mathbb{N}^*$",
          "với mọi số $M$ đều có $u_n\\le M$ " + N],
         "Theo định nghĩa dãy số bị chặn trên."),
        ("Dãy số $(u_n)$ được gọi là bị chặn dưới nếu", "tồn tại số $m$ sao cho $u_n\\ge m$ " + N,
         ["tồn tại số $M$ sao cho $u_n\\le M$ " + N, "$u_{n+1}\\ge u_n$ " + N, "$u_n\\ge 0$ với một số $n\\in\\mathbb{N}^*$", "với mọi số $m$ đều có $u_n\\ge m$ " + N],
         "Theo định nghĩa dãy số bị chặn dưới."),
        ("Dãy số $(u_n)$ được gọi là bị chặn nếu", "nó vừa bị chặn trên, vừa bị chặn dưới",
         ["nó bị chặn trên hoặc bị chặn dưới", "nó là dãy số tăng", "nó là dãy số giảm", "nó là dãy số không đổi", "nó có hữu hạn số hạng dương"],
         "Dãy bị chặn là dãy vừa bị chặn trên vừa bị chặn dưới."),
        ("Một dãy số vô hạn là", "một hàm số xác định trên tập $\\mathbb{N}^*$",
         ["một hàm số xác định trên tập $\\mathbb{R}$", "một tập hợp hữu hạn các số", "một hàm số xác định trên tập $\\{1;2;\\ldots;m\\}$", "một hàm số xác định trên tập $\\mathbb{Z}$",
          "một hàm số xác định trên tập $\\mathbb{Q}$"],
         "Mỗi hàm số $u:\\mathbb{N}^*\\to\\mathbb{R}$ được gọi là một dãy số vô hạn."),
        ("Dãy số tăng $(u_n)$ luôn", "bị chặn dưới bởi $u_1$", ["bị chặn trên bởi $u_1$", "bị chặn", "có các số hạng dương", "có giới hạn hữu hạn", "không bị chặn dưới"],
         "Dãy tăng có $u_n\\ge u_1$ với mọi $n$ nên bị chặn dưới bởi $u_1$."),
        ("Dãy số giảm $(u_n)$ luôn", "bị chặn trên bởi $u_1$", ["bị chặn dưới bởi $u_1$", "bị chặn", "có các số hạng âm", "có giới hạn bằng $0$", "không bị chặn trên"],
         "Dãy giảm có $u_n\\le u_1$ với mọi $n$ nên bị chặn trên bởi $u_1$."),
    ]
    return ly_thuyet(r, bo)


@dang("1D2-1-2", muc="N", loai="tn", ten="Tìm công thức số hạng tổng quát từ các số hạng đầu")
def tim_cong_thuc(r):
    ds = cong_thuc(r)
    d = r.chon(ds)
    gt = [d[1](n) for n in range(1, 6)]
    sai = [x for x in ds if [x[1](n) for n in range(1, 6)] != gt]
    sai = r.chon_k(sai, 3)
    de = T(r"Cho dãy số $(u_n)$ có năm số hạng đầu là @d. Số hạng tổng quát của dãy số có thể là", d=day(d[1]))
    lg = T(r"Thay $n=1,2,3,4,5$ vào $u_n=@f$ ta được đúng các số hạng đã cho.", f=d[0])
    return TN(de, "u_n=" + d[0], ["u_n=" + x[0] for x in sai], lg)


@dang("1D2-1-3", muc="N", loai="tln", ten="Tính số hạng cụ thể từ công thức")
def so_hang_cu_the(r):
    a, b = r.so(1, 5), r.so(-5, 5)
    c, d = r.so(1, 4), r.so(1, 6)
    k = r.so(2, 12)
    v = Fraction(a * k + b, c * k + d)
    dap_so(v)
    de = T(r"Cho dãy số $(u_n)$ với $u_n=\dfrac{@t}{@m}$. Tính $u_{@k}$.", t=bac1(a, b), m=bac1(c, d), k=k)
    lg = T(r"$u_{@k}=\dfrac{@a\cdot @k@b}{@c@k+@d}=@v$.", k=k, a=a, b=hs(b), c="" if c == 1 else "%d\\cdot " % c, d=d, v=v)
    return TLN(de, v, lg)


@dang("1D2-1-3", muc="H", loai="tln", ten="Dãy số cho bởi hệ thức truy hồi")
def truy_hoi(r):
    u1 = r.so(-3, 5)
    p = r.chon([1, 2, 2, 3, -1])
    q = r.so(-4, 4, khac0=True)
    k = r.so(4, 6)
    u = [u1]
    for _ in range(k - 1):
        u.append(p * u[-1] + q)
    dap_so(u[-1])
    de = T(r"Cho dãy số $(u_n)$ xác định bởi $u_1=@a$ và $u_{n+1}=@f$ với mọi $n\ge 1$. Tính $u_{@k}$.", a=u1,
           f=(to_hop([(p, "u_n")]) + hs(q)), k=k)
    lg = "Ta có " + ", ".join("$u_{%d}=%s$" % (i + 1, L(x)) for i, x in enumerate(u)) + "."
    return TLN(de, u[-1], lg)


@dang("1D2-1-3", muc="H", loai="tln", ten="Số đã cho là số hạng thứ mấy")
def so_hang_thu(r):
    a, b = r.so(1, 4), r.so(-3, 5)
    c, d = r.so(1, 4), r.so(1, 6)
    if a * d == b * c:
        raise Lai()
    k = r.so(5, 40)
    v = Fraction(a * k + b, c * k + d)
    de = T(r"Cho dãy số $(u_n)$ với $u_n=\dfrac{@t}{@m}$. Số $@v$ là số hạng thứ mấy của dãy số?", t=bac1(a, b), m=bac1(c, d), v=v)
    lg = T(r"$\dfrac{@t}{@m}=@v\Leftrightarrow n=@k$ (thỏa mãn $n\in\mathbb{N}^*$).", t=bac1(a, b), m=bac1(c, d), v=v, k=k)
    # kiểm tra nghiệm duy nhất
    if v.denominator * (c * k + d) != (c * k + d) * v.denominator:
        raise Lai()
    return TLN(de, k, lg)


def don_dieu(f, N=60):
    d = [f(n + 1) - f(n) for n in range(1, N)]
    if all(x > 0 for x in d):
        return "tang"
    if all(x < 0 for x in d):
        return "giam"
    return "khong"


@dang("1D2-1-4", muc="H", loai="tn", ten="Nhận biết dãy số tăng, dãy số giảm")
def tang_giam(r):
    a = r.so(2, 5)
    b = r.so(1, 6)
    ds = [
        (bac1(a, -b), lambda n: a * n - b), (bac1(-a, b), lambda n: -a * n + b), ("\\dfrac{%d}{n+%d}" % (a, b), lambda n: Fraction(a, n + b)),
        ("\\dfrac{n}{n+%d}" % b, lambda n: Fraction(n, n + b)), ("(-1)^n\\cdot %d" % a, lambda n: (-1) ** n * a), ("%d^n" % a, lambda n: a ** n),
        ("\\left(\\dfrac{1}{%d}\\right)^n" % a, lambda n: Fraction(1, a ** n)), ("n^2-%dn" % (2 * b + 3), lambda n: n * n - (2 * b + 3) * n),
        ("\\dfrac{%dn+%d}{n+1}" % (a, a + b), lambda n: Fraction(a * n + a + b, n + 1)), ("\\dfrac{%dn+1}{n+2}" % a, lambda n: Fraction(a * n + 1, n + 2)),
        ("\\sin n", lambda n: math.sin(n)), ("(-2)^n", lambda n: (-2) ** n), ("\\sqrt{n+%d}" % b, lambda n: math.sqrt(n + b)),
    ]
    hoi = r.chon(["tang", "giam"])
    dung = [x for x in ds if don_dieu(x[1]) == hoi]
    sai = [x for x in ds if don_dieu(x[1]) != hoi]
    d = r.chon(dung)
    ten = "tăng" if hoi == "tang" else "giảm"
    de = T(r"Trong các dãy số $(u_n)$ cho bởi số hạng tổng quát sau, dãy số nào là dãy số @t?", t=ten)
    lg = T(r"Với $u_n=@f$, xét hiệu $u_{n+1}-u_n$ (hoặc thương $\dfrac{u_{n+1}}{u_n}$) ta thấy dãy là dãy số @t. Các dãy còn lại không là dãy số @t.", f=d[0], t=ten)
    return TN(de, "u_n=" + d[0], ["u_n=" + x[0] for x in r.chon_k(sai, 3)], lg)


@dang("1D2-1-5", muc="H", loai="tn", ten="Nhận biết dãy số bị chặn")
def bi_chan(r):
    a, b = r.so(2, 5), r.so(1, 6)
    chan = [("\\dfrac{%d}{n+%d}" % (a, b), "$0<u_n\\le\\dfrac{%d}{%d}$" % (a, 1 + b)), ("\\dfrac{%dn+%d}{n+%d}" % (a, b, b + 1), "$u_n$ nằm giữa $\\dfrac{%d}{%d}$ và $%d$" % (a + b, b + 2, a)),
            ("(-1)^n\\cdot\\dfrac{1}{n}", "$|u_n|\\le 1$"), ("\\sin n+%d" % a, "$%d\\le u_n\\le %d$" % (a - 1, a + 1)), ("\\dfrac{1}{n^2+%d}" % b, "$0<u_n<1$"),
            ("%d\\cos n" % a, "$|u_n|\\le %d$" % a)]
    khong = [("n^2+%d" % b, ""), ("%d^n" % a, ""), ("(-1)^n\\cdot n", ""), (bac1(-a, b), ""), ("\\sqrt{n}+%d" % b, ""), ("n+\\dfrac{1}{n}", "")]
    if r.dung():
        d = r.chon(chan)
        de = "Dãy số nào sau đây bị chặn?"
        lg = T(r"Với $u_n=@f$ ta có @g với mọi $n\in\mathbb{N}^*$ nên dãy bị chặn. Các dãy còn lại không bị chặn trên hoặc không bị chặn dưới.", f=d[0], g=d[1])
        return TN(de, "u_n=" + d[0], ["u_n=" + x[0] for x in r.chon_k(khong, 3)], lg)
    d = r.chon(khong)
    de = "Dãy số nào sau đây không bị chặn?"
    lg = T(r"Dãy $u_n=@f$ có $|u_n|$ lớn tùy ý khi $n$ đủ lớn nên không bị chặn. Các dãy còn lại đều bị chặn.", f=d[0])
    return TN(de, "u_n=" + d[0], ["u_n=" + x[0] for x in r.chon_k(chan, 3)], lg)


@dang("1D2-1-6", muc="V", loai="tln", ten="Bài toán thực tế dãy số (truy hồi)")
def thuc_te_day(r):
    u1 = r.so(50, 200) * 10
    p = r.chon([F(11, 10), F(12, 10), F(105, 100)])
    q = r.so(1, 9) * 10
    k = r.so(3, 5)
    u = [Fraction(u1)]
    for _ in range(k):
        u.append(u[-1] * p - q)
    v = u[-1]
    try:
        n = None
        dap_so(v)
    except Lai:
        n = 0
    if len(tp(v, 0).replace("{,}", "")) > 4:
        raise Lai()
    de = T(r"Một trang trại nuôi cá có $@a$ con. Mỗi tháng số cá tăng thêm $@p\%$ so với tháng trước, nhưng sau đó trang trại bán đi $@q$ con. Gọi $u_n$ là số cá sau $n$ tháng ($u_0=@a$). Tính số cá sau $@k$ tháng@lt.",
           a=u1, p=int((p - 1) * 100), q=q, k=k, lt="" if n is None else r" (\textit{làm tròn đến hàng đơn vị})")
    lg = T(r"$u_{n+1}=@p u_n-@q$. ", p=tp(p), q=q) + ", ".join("$u_{%d}%s%s$" % (i, "=" if u[i].denominator == 1 else "\\approx ", tp(u[i], 2) if u[i].denominator != 1 else L(u[i])) for i in range(1, k + 1)) + "."
    return TLN(de, v, lg, n=n)


# ================================================================ BÀI 2 — CẤP SỐ CỘNG
@dang("1D2-2-1", muc="N", loai="tn", ten="Định nghĩa, tính chất cấp số cộng")
def lt_csc(r):
    bo = [
        ("Dãy số $(u_n)$ là cấp số cộng với công sai $d$ khi và chỉ khi", "$u_{n+1}=u_n+d$ với mọi $n\\ge 1$",
         ["$u_{n+1}=u_n\\cdot d$ với mọi $n\\ge 1$", "$u_{n+1}=u_n+nd$ với mọi $n\\ge 1$", "$u_{n+1}=d-u_n$ với mọi $n\\ge 1$", "$u_{n+1}=u_n-nd$ với mọi $n\\ge 1$",
          "$u_{n+1}=u_n+d^n$ với mọi $n\\ge 1$"], "Theo định nghĩa cấp số cộng."),
        ("Cho cấp số cộng $(u_n)$ có số hạng đầu $u_1$ và công sai $d$. Số hạng tổng quát là", "$u_n=u_1+(n-1)d$",
         ["$u_n=u_1+nd$", "$u_n=u_1\\cdot d^{n-1}$", "$u_n=u_1-(n-1)d$", "$u_n=u_1+(n+1)d$", "$u_n=(u_1+d)n$"], "$u_n=u_1+(n-1)d$."),
        ("Cho cấp số cộng $(u_n)$ có số hạng đầu $u_1$, công sai $d$. Tổng $n$ số hạng đầu $S_n$ là", "$S_n=\\dfrac{n\\left[2u_1+(n-1)d\\right]}{2}$",
         ["$S_n=\\dfrac{n\\left[u_1+(n-1)d\\right]}{2}$", "$S_n=n\\left[2u_1+(n-1)d\\right]$", "$S_n=\\dfrac{(n-1)(u_1+u_n)}{2}$", "$S_n=\\dfrac{n\\left[2u_1+nd\\right]}{2}$",
          "$S_n=\\dfrac{u_1(1-d^n)}{1-d}$"],
         "$S_n=\\dfrac{n(u_1+u_n)}{2}=\\dfrac{n\\left[2u_1+(n-1)d\\right]}{2}$."),
        ("Cho cấp số cộng $(u_n)$. Tổng $n$ số hạng đầu $S_n$ là", "$S_n=\\dfrac{n(u_1+u_n)}{2}$",
         ["$S_n=n(u_1+u_n)$", "$S_n=\\dfrac{(n-1)(u_1+u_n)}{2}$", "$S_n=\\dfrac{n(u_1-u_n)}{2}$", "$S_n=\\dfrac{u_1+u_n}{2}$", "$S_n=\\dfrac{(n+1)(u_1+u_n)}{2}$"],
         "Công thức tổng $n$ số hạng đầu của cấp số cộng."),
        ("Ba số $a$, $b$, $c$ theo thứ tự lập thành cấp số cộng khi và chỉ khi", "$a+c=2b$",
         ["$ac=b^2$", "$a+b=2c$", "$a+c=b$", "$b+c=2a$", "$a+b+c=0$"], "Tính chất cấp số cộng: $u_k=\\dfrac{u_{k-1}+u_{k+1}}{2}$."),
        ("Cho cấp số cộng $(u_n)$ có công sai $d$. Với $k\\ge 2$, khẳng định nào sau đây đúng?", "$u_k=\\dfrac{u_{k-1}+u_{k+1}}{2}$",
         ["$u_k=\\sqrt{u_{k-1}u_{k+1}}$", "$u_k=u_{k-1}+u_{k+1}$", "$u_k=\\dfrac{u_{k-1}-u_{k+1}}{2}$", "$u_k^2=u_{k-1}u_{k+1}$", "$u_k=u_{k+1}+d$"],
         "Mỗi số hạng (trừ số hạng đầu) là trung bình cộng của hai số hạng kề nó."),
        ("Cấp số cộng $(u_n)$ có công sai $d>0$ là", "dãy số tăng", ["dãy số giảm", "dãy số không đổi", "dãy số bị chặn", "dãy số có các số hạng dương", "dãy số bị chặn trên"],
         "$u_{n+1}-u_n=d>0$ nên dãy tăng."),
    ]
    return ly_thuyet(r, bo)


@dang("1D2-2-2", muc="N", loai="tn", ten="Nhận diện cấp số cộng")
def nhan_dien_csc(r):
    u1, d = r.so(-6, 8), r.so(-5, 5, khac0=True)
    dung = [u1 + i * d for i in range(5)]
    sai = []
    for _ in range(6):
        s = list(dung)
        i = r.so(1, 4)
        s[i] += r.chon([1, -1, 2])
        sai.append(s)
    q = r.chon([2, 3, -2])
    sai.append([u1 * q ** i if u1 else q ** i for i in range(5)])
    sai.append([i * i + u1 for i in range(1, 6)])
    fm = lambda s: "$" + ";\\,".join(L(x) for x in s) + "$"
    de = "Dãy số hữu hạn nào sau đây là một cấp số cộng?"
    lg = T(r"Dãy @d có hiệu hai số hạng liên tiếp không đổi, bằng $@k$ nên là cấp số cộng.", d=fm(dung), k=d)
    return TN(de, fm(dung), [fm(s) for s in sai if s != dung], lg, bao=False)


@dang("1D2-2-2", muc="N", loai="tn", ten="Công sai của cấp số cộng cho bởi công thức")
def cong_sai(r):
    a, b = r.so(-6, 6, khac0=True), r.so(-9, 9)
    de = T(r"Cho cấp số cộng $(u_n)$ với $u_n=@f$. Công sai của cấp số cộng là", f=bac1(a, b))
    lg = T(r"$d=u_{n+1}-u_n=@a(n+1)@b-(@f)=@a$.", a=a, b=hs(b), f=bac1(a, b))
    return TN(de, a, [b, -a, a + b, b - a, a * 2], lg)


@dang("1D2-2-3", muc="N", loai="tn", ten="Số hạng tổng quát của cấp số cộng")
def tq_csc(r):
    u1, d = r.so(-8, 8), r.so(-5, 5, khac0=True)
    de = T(r"Cho cấp số cộng $(u_n)$ có $u_1=@u$ và công sai $d=@d$. Số hạng tổng quát của cấp số cộng là", u=u1, d=d)
    lg = T(r"$u_n=u_1+(n-1)d=@u+(n-1)\cdot @e=@f$.", u=u1, e=ng(d), f=bac1(d, u1 - d))
    return TN(de, "u_n=" + bac1(d, u1 - d), ["u_n=" + bac1(d, u1), "u_n=" + bac1(u1, d), "u_n=" + bac1(d, u1 + d), "u_n=" + bac1(-d, u1 + d)], lg)


@dang("1D2-2-4", muc="H", loai="tln", ten="Tìm số hạng khi biết hai số hạng")
def tim_so_hang_csc(r):
    u1, d = r.so(-10, 10), r.so(-6, 6, khac0=True)
    i, j = r.chon_k(range(2, 10), 2)
    k = r.so(10, 30)
    u = lambda n: u1 + (n - 1) * d
    if len(str(u(k))) > 4:
        raise Lai()
    de = T(r"Cho cấp số cộng $(u_n)$ có $u_{@i}=@a$ và $u_{@j}=@b$. Tính $u_{@k}$.", i=i, a=u(i), j=j, b=u(j), k=k)
    lg = T(r"$\heva{&u_1+@{p}d=@a\\&u_1+@{q}d=@b}\Leftrightarrow\heva{&u_1=@u\\&d=@d}$. Suy ra $u_{@k}=@u+@{m}\cdot @e=@v$.",
           p=i - 1, a=u(i), q=j - 1, b=u(j), u=u1, d=d, k=k, m=k - 1, e=ng(d), v=u(k))
    return TLN(de, u(k), lg)


@dang("1D2-2-4", muc="H", loai="tln", ten="Số đã cho là số hạng thứ mấy của cấp số cộng")
def so_thu_may_csc(r):
    u1, d = r.so(-10, 10), r.so(-6, 6, khac0=True)
    k = r.so(8, 60)
    v = u1 + (k - 1) * d
    de = T(r"Cho cấp số cộng $(u_n)$ có $u_1=@u$ và công sai $d=@d$. Số $@v$ là số hạng thứ mấy của cấp số cộng?", u=u1, d=d, v=v)
    lg = T(r"$u_n=@u+(n-1)\cdot @e=@v\Leftrightarrow n-1=@m\Leftrightarrow n=@k$.", u=u1, e=ng(d), v=v, m=k - 1, k=k)
    return TLN(de, k, lg)


@dang("1D2-2-5", muc="H", loai="tln", ten="Tìm x để ba số lập thành cấp số cộng")
def dk_csc(r):
    x = r.so(-6, 8)
    a1, b1 = r.so(1, 3), r.so(-5, 5)
    a3, b3 = r.so(1, 4), r.so(-5, 5)
    a2 = r.so(1, 4)
    # 2(a2 x + b2) = (a1 x + b1) + (a3 x + b3)
    if 2 * a2 == a1 + a3:
        raise Lai()
    num = (a1 + a3 - 2 * a2) * x + b1 + b3
    if num % 2:
        raise Lai()
    b2 = num // 2
    e1, e2, e3 = bac1(a1, b1, "x"), bac1(a2, b2, "x"), bac1(a3, b3, "x")
    de = T(r"Tìm $x$ để ba số $@a$; $@b$; $@c$ theo thứ tự lập thành một cấp số cộng.", a=e1, b=e2, c=e3)
    lg = T(r"Điều kiện: $(@a)+(@c)=2(@b)\Leftrightarrow x=@x$.", a=e1, c=e3, b=e2, x=x)
    return TLN(de, x, lg)


@dang("1D2-2-6", muc="H", loai="tln", ten="Tổng n số hạng đầu của cấp số cộng")
def tong_csc(r):
    u1, d = r.so(-10, 10), r.so(-4, 5, khac0=True)
    n = r.so(8, 30)
    S = n * (2 * u1 + (n - 1) * d) // 2
    if len(str(S)) > 4:
        raise Lai()
    de = T(r"Cho cấp số cộng $(u_n)$ có $u_1=@u$ và công sai $d=@d$. Tính tổng $@n$ số hạng đầu tiên của cấp số cộng.", u=u1, d=d, n=n)
    lg = T(r"$S_{@n}=\dfrac{@n\left[2\cdot @u+@m\cdot @e\right]}{2}=@S$.", n=n, u=ng(u1), m=n - 1, e=ng(d), S=S)
    return TLN(de, S, lg)


@dang("1D2-2-6", muc="V", loai="tln", ten="Tìm n khi biết tổng của cấp số cộng")
def tim_n_csc(r):
    u1, d = r.so(-5, 10), r.so(1, 6)
    n = r.so(5, 25)
    S = n * (2 * u1 + (n - 1) * d) // 2
    if n * (2 * u1 + (n - 1) * d) % 2:
        raise Lai()
    # nghiệm còn lại của d n^2 + (2u1-d) n - 2S = 0
    n2 = Fraction(-(2 * u1 - d), d) - n
    if n2 > 0 and n2.denominator == 1:
        raise Lai()
    de = T(r"Cho cấp số cộng $(u_n)$ có $u_1=@u$, công sai $d=@d$ và tổng $n$ số hạng đầu $S_n=@S$. Tìm $n$.", u=u1, d=d, S=S)
    lg = T(r"$\dfrac{n\left[2\cdot @u+(n-1)\cdot @d\right]}{2}=@S\Leftrightarrow @p=0\Leftrightarrow n=@n$ (vì $n\in\mathbb{N}^*$).",
           u=ng(u1), d=d, S=S, p=to_hop([(d, "n^2"), (2 * u1 - d, "n"), (-2 * S, "")]).replace("n^2", "n^2"), n=n)
    return TLN(de, n, lg)


@dang("1D2-2-6", muc="V", loai="ds", ten="Đúng/Sai: tổng hợp cấp số cộng")
def ds_csc(r):
    u1, d = r.so(-8, 8), r.so(-4, 5, khac0=True)
    a, b = r.chon_k(range(2, 8), 2)
    u = lambda n: u1 + (n - 1) * d
    de = T(r"Cho cấp số cộng $(u_n)$ có $u_{@a}=@x$ và $u_{@b}=@y$.", a=a, x=u(a), b=b, y=u(b))
    y = []
    d1 = r.dung()
    y.append((T(r"Công sai $d=@d$", d=d if d1 else -d), d1, T(r"$d=\dfrac{u_{@b}-u_{@a}}{@k}=@d$.", a=a, b=b, k=b - a, d=d)))
    d2 = r.dung()
    y.append((T(r"$u_1=@v$", v=u1 if d2 else u1 + d), d2, T(r"$u_1=u_{@a}-@{k}d=@v$.", a=a, k=a - 1, v=u1)))
    k = r.so(10, 20)
    d3 = r.dung()
    y.append((T(r"$u_{@k}=@v$", k=k, v=u(k) if d3 else u(k) + d), d3, T(r"$u_{@k}=u_1+@{m}d=@v$.", k=k, m=k - 1, v=u(k))))
    n = r.so(10, 20)
    S = n * (u1 + u(n)) // 2
    d4 = r.dung()
    y.append((T(r"Tổng $@n$ số hạng đầu bằng $@S$", n=n, S=S if d4 else S + n), d4, T(r"$S_{@n}=\dfrac{@n(u_1+u_{@n})}{2}=@S$.", n=n, S=S)))
    return DS(de, y)


@dang("1D2-2-7", muc="V", loai="tln", ten="Bài toán thực tế cấp số cộng")
def thuc_te_csc(r):
    kieu = r.chon([0, 1, 2])
    if kieu == 0:
        a, d, n = r.so(10, 25), r.so(1, 4), r.so(10, 30)
        S = n * (2 * a + (n - 1) * d) // 2
        if n * (2 * a + (n - 1) * d) % 2 or S >= 10000:
            raise Lai()
        de = T(r"Một hội trường có $@n$ dãy ghế. Dãy đầu tiên có $@a$ ghế, mỗi dãy sau nhiều hơn dãy trước $@d$ ghế. Hỏi hội trường có tất cả bao nhiêu ghế?", n=n, a=a, d=d)
        lg = T(r"Số ghế các dãy lập thành cấp số cộng với $u_1=@a$, $d=@d$. Tổng số ghế: $S_{@n}=\dfrac{@n\left[2\cdot @a+@m\cdot @d\right]}{2}=@S$.", a=a, d=d, n=n, m=n - 1, S=S)
        return TLN(de, S, lg)
    if kieu == 1:
        a, d, n = r.so(5, 12), r.so(1, 3), r.so(3, 10)
        v = a + (n - 1) * d * F(1, 2)
        de = T(r"Một người bắt đầu đi làm với mức lương $@a$ triệu đồng mỗi tháng. Cứ sau mỗi năm, mức lương mỗi tháng tăng thêm $@d$ triệu đồng. Hỏi ở năm thứ $@n$, mức lương mỗi tháng của người đó là bao nhiêu triệu đồng?",
               a=a, d=tp(Fraction(d * 5, 10)), n=n)
        v = a + (n - 1) * Fraction(d * 5, 10)
        lg = T(r"Mức lương mỗi tháng theo từng năm lập thành cấp số cộng $u_1=@a$, $d=@e$ (triệu đồng). $u_{@n}=@a+@m\cdot @e=@v$ (triệu đồng).", a=a, e=tp(Fraction(d * 5, 10)), n=n, m=n - 1, v=tp(v))
        return TLN(de, v, lg)
    a, d = r.so(20, 60), r.so(2, 6)
    h = r.so(5, 15)
    S = h * (2 * a + (h - 1) * d) // 2
    if h * (2 * a + (h - 1) * d) % 2 or S >= 10000:
        raise Lai()
    de = T(r"Người ta xếp các hộp sữa thành một tháp gồm $@h$ tầng: tầng trên cùng có $@a$ hộp, mỗi tầng phía dưới nhiều hơn tầng ngay trên nó $@d$ hộp. Tính tổng số hộp sữa trong tháp.", h=h, a=a, d=d)
    lg = T(r"Số hộp các tầng (từ trên xuống) lập thành cấp số cộng $u_1=@a$, $d=@d$. Tổng: $S_{@h}=\dfrac{@h\left[2\cdot @a+@m\cdot @d\right]}{2}=@S$.", a=a, d=d, h=h, m=h - 1, S=S)
    return TLN(de, S, lg)


# ================================================================ BÀI 3 — CẤP SỐ NHÂN
@dang("1D2-3-1", muc="N", loai="tn", ten="Định nghĩa, tính chất cấp số nhân")
def lt_csn(r):
    bo = [
        ("Dãy số $(u_n)$ là cấp số nhân với công bội $q$ khi và chỉ khi", "$u_{n+1}=u_n\\cdot q$ với mọi $n\\ge 1$",
         ["$u_{n+1}=u_n+q$ với mọi $n\\ge 1$", "$u_{n+1}=u_n\\cdot q^n$ với mọi $n\\ge 1$", "$u_{n+1}=q-u_n$ với mọi $n\\ge 1$", "$u_{n+1}=\\dfrac{u_n}{q^n}$ với mọi $n\\ge 1$",
          "$u_{n+1}=u_n+nq$ với mọi $n\\ge 1$"], "Theo định nghĩa cấp số nhân."),
        ("Cho cấp số nhân $(u_n)$ có số hạng đầu $u_1$ và công bội $q$. Số hạng tổng quát là", "$u_n=u_1\\cdot q^{n-1}$",
         ["$u_n=u_1\\cdot q^n$", "$u_n=u_1+(n-1)q$", "$u_n=u_1\\cdot q^{n+1}$", "$u_n=u_1\\cdot(n-1)q$", "$u_n=(u_1q)^{n-1}$"], "$u_n=u_1q^{n-1}$."),
        ("Cho cấp số nhân $(u_n)$ có số hạng đầu $u_1$, công bội $q\\ne 1$. Tổng $n$ số hạng đầu là", "$S_n=\\dfrac{u_1\\left(1-q^n\\right)}{1-q}$",
         ["$S_n=\\dfrac{u_1\\left(1-q^{n-1}\\right)}{1-q}$", "$S_n=\\dfrac{u_1\\left(1-q^n\\right)}{1+q}$", "$S_n=\\dfrac{u_1q^n}{1-q}$", "$S_n=\\dfrac{u_1\\left(1+q^n\\right)}{1-q}$",
          "$S_n=\\dfrac{n\\left(u_1+u_n\\right)}{2}$"], "$S_n=\\dfrac{u_1(1-q^n)}{1-q}$."),
        ("Ba số khác $0$ là $a$, $b$, $c$ theo thứ tự lập thành cấp số nhân khi và chỉ khi", "$b^2=ac$",
         ["$2b=a+c$", "$a^2=bc$", "$b=ac$", "$c^2=ab$", "$b=\\dfrac{a+c}{2}$"], "Tính chất cấp số nhân: $u_k^2=u_{k-1}u_{k+1}$."),
        ("Cho cấp số nhân $(u_n)$. Với $k\\ge 2$, khẳng định nào sau đây đúng?", "$u_k^2=u_{k-1}\\cdot u_{k+1}$",
         ["$2u_k=u_{k-1}+u_{k+1}$", "$u_k=u_{k-1}\\cdot u_{k+1}$", "$u_k^2=u_{k-1}+u_{k+1}$", "$u_k=\\dfrac{u_{k-1}}{u_{k+1}}$", "$u_k^2=u_1\\cdot u_{k+1}$"],
         "Tính chất cấp số nhân: $u_k^2=u_{k-1}u_{k+1}$."),
        ("Cho cấp số nhân lùi vô hạn có số hạng đầu $u_1$ và công bội $q$ ($|q|<1$). Tổng của cấp số nhân đó là", "$S=\\dfrac{u_1}{1-q}$",
         ["$S=\\dfrac{u_1}{1+q}$", "$S=\\dfrac{u_1}{q-1}$", "$S=\\dfrac{1}{1-q}$", "$S=\\dfrac{u_1q}{1-q}$", "$S=u_1(1-q)$"], "$S=\\dfrac{u_1}{1-q}$."),
        ("Cấp số nhân $(u_n)$ có $u_1>0$ và công bội $q>1$ là", "dãy số tăng", ["dãy số giảm", "dãy số không đổi", "dãy số bị chặn", "dãy số đan dấu", "dãy số bị chặn trên"],
         "$u_n=u_1q^{n-1}>0$ và $\\dfrac{u_{n+1}}{u_n}=q>1$ nên dãy tăng."),
    ]
    return ly_thuyet(r, bo)


@dang("1D2-3-2", muc="N", loai="tn", ten="Nhận diện cấp số nhân, công bội")
def nhan_dien_csn(r):
    u1 = r.chon([1, 2, 3, -1, -2, 5])
    q = F(r.chon([2, 3, -2, -3, F(1, 2), F(-1, 2)]))
    dung = [u1 * q ** i for i in range(5)]
    fm = lambda s: "$" + ";\\,".join(L(x) for x in s) + "$"
    sai = [[u1 + i * (q if q.denominator == 1 else 2) for i in range(5)] if isinstance(q, Fraction) else [u1 + i * q for i in range(5)]]
    for _ in range(5):
        s = list(dung)
        i = r.so(2, 4)
        s[i] = -s[i]
        sai.append(s)
    if r.dung():
        de = "Dãy số hữu hạn nào sau đây là một cấp số nhân?"
        lg = T(r"Dãy @d có thương hai số hạng liên tiếp không đổi, bằng $@q$ nên là cấp số nhân.", d=fm(dung), q=q)
        return TN(de, fm(dung), [fm(s) for s in sai if s != dung], lg, bao=False)
    de = T(r"Cấp số nhân @d có công bội bằng", d=fm(dung[:4]))
    lg = T(r"$q=\dfrac{u_2}{u_1}=@q$.", q=q)
    return TN(de, q, [-q, 1 / q, u1, q * 2 if q * 2 != u1 else q + 3], lg)


@dang("1D2-3-3", muc="N", loai="tn", ten="Số hạng tổng quát của cấp số nhân")
def tq_csn(r):
    u1 = r.chon([1, 2, 3, 5, -2, -3])
    q = r.chon([2, 3, 4, -2, -3])
    U = lambda e: ("" if u1 == 1 else "-" if u1 == -1 else L(u1) + "\\cdot ") + ("(%d)" % q if q < 0 else str(q)) + "^{%s}" % e
    de = T(r"Cho cấp số nhân $(u_n)$ có $u_1=@u$ và công bội $q=@q$. Số hạng tổng quát của cấp số nhân là", u=u1, q=q)
    lg = T(r"$u_n=u_1q^{n-1}=@f$.", f=U("n-1"))
    return TN(de, "u_n=" + U("n-1"), ["u_n=" + U("n"), "u_n=" + U("n+1"), "u_n=" + bac1(q, u1 - q), "u_n=" + ("%d^{n-1}" % abs(u1) if abs(u1) != 1 else "%d^n" % q).replace("-", "")], lg)


@dang("1D2-3-4", muc="H", loai="tln", ten="Tìm số hạng của cấp số nhân")
def tim_so_hang_csn(r):
    u1 = r.chon([1, 2, 3, -1, -2, 4, 5])
    q = r.chon([2, 3, -2, -3])
    i = r.so(2, 3)
    j = i + r.chon([2, 3])
    k = r.so(5, 8)
    if k in (i, j):
        raise Lai()
    u = lambda n: u1 * q ** (n - 1)
    if len(str(u(k))) > 4:
        raise Lai()
    de = T(r"Cho cấp số nhân $(u_n)$ có $u_{@i}=@a$ và $u_{@j}=@b$. Tính $u_{@k}$.", i=i, a=u(i), j=j, b=u(j), k=k)
    m = j - i
    lg = T(r"$q^{@m}=\dfrac{u_{@j}}{u_{@i}}=@t\Rightarrow q=@q$; $u_1=\dfrac{u_{@i}}{q^{@p}}=@u$. Suy ra $u_{@k}=u_1q^{@n}=@v$.", m=m, j=j, i=i, t=q ** m, q=q, p=i - 1, u=u1, k=k, n=k - 1, v=u(k))
    if m % 2 == 0:
        lg = lg.replace(T(r"\Rightarrow q=@q$", q=q), T(r"\Rightarrow q=\pm @a$", a=abs(q)))
        # với q^2 chẵn cả ±q đều được: chỉ hỏi khi q>0 để duy nhất
        raise Lai()
    return TLN(de, u(k), lg)


@dang("1D2-3-4", muc="H", loai="tn", ten="Tìm u1, q khi biết hệ điều kiện")
def he_csn(r):
    u1 = r.chon([1, 2, 3, 4, -1, -2])
    q = r.chon([2, 3, -2, -3, F(1, 2)])
    u = lambda n: u1 * q ** (n - 1)
    a1 = u(1) + u(3)
    a2 = u(2) + u(4)
    if a1 == 0:
        raise Lai()
    de = T(r"Cho cấp số nhân $(u_n)$ thỏa mãn $u_1+u_3=@a$ và $u_2+u_4=@b$. Công bội $q$ và số hạng đầu $u_1$ lần lượt là", a=a1, b=a2)
    lg = T(r"$u_2+u_4=q(u_1+u_3)\Rightarrow q=\dfrac{@b}{@a}=@q$. Khi đó $u_1(1+q^2)=@a\Rightarrow u_1=@u$.", a=a1, b=a2, q=q, u=u1)
    f = lambda q_, u_: "$q=%s$, $u_1=%s$" % (L(q_), L(u_))
    return TN(de, f(q, u1), [f(1 / q, u1), f(q, u1 * q), f(-q, u1), f(q, -u1)], lg, bao=False)


@dang("1D2-3-5", muc="H", loai="tln", ten="Tìm x để ba số lập thành cấp số nhân")
def dk_csn(r):
    a = r.chon([1, 2, 3, 4, 5])
    q = r.chon([2, 3, 4])
    c = a * q * q
    x = a * q
    k = r.so(-5, 5, khac0=True)
    de = T(r"Tìm số thực dương $x$ để ba số $@a$; $x@k$; $@c$ theo thứ tự lập thành một cấp số nhân.", a=a, k=hs(k), c=c)
    lg = T(r"Điều kiện: $(x@k)^2=@a\cdot @c=@p\Rightarrow x@k=\pm @x$. Vì $x>0$ nên $x=@v$.", k=hs(k), a=a, c=c, p=a * c, x=x, v=x - k)
    if x - k <= 0 or -x - k > 0:
        raise Lai()
    return TLN(de, x - k, lg)


@dang("1D2-3-6", muc="H", loai="tln", ten="Tổng n số hạng đầu của cấp số nhân")
def tong_csn(r):
    u1 = r.chon([1, 2, 3, -1, -2, 5])
    q = r.chon([2, 3, -2, -3])
    n = r.so(4, 9)
    S = u1 * (q ** n - 1) // (q - 1)
    if len(str(S)) > 4:
        raise Lai()
    de = T(r"Cho cấp số nhân $(u_n)$ có $u_1=@u$ và công bội $q=@q$. Tính tổng $@n$ số hạng đầu tiên.", u=u1, q=q, n=n)
    lg = T(r"$S_{@n}=\dfrac{u_1\left(q^{@n}-1\right)}{q-1}=\dfrac{@u\left[@Q^{@n}-1\right]}{@Q-1}=@S$.", n=n, u=u1, Q=ng(q), S=S)
    return TLN(de, S, lg)


@dang("1D2-3-6", muc="V", loai="tn", ten="Tổng dạng 1 + q + q² + … + qⁿ")
def tong_dac_biet(r):
    q = r.chon([2, 3, 5, F(1, 2), F(1, 3)])
    n = r.so(10, 30)
    if isinstance(q, int):
        hien = "1+%d+%d^2+\\cdots+%d^{%d}" % (q, q, q, n)
    else:
        hien = "1+\\dfrac{1}{%d}+\\dfrac{1}{%d^2}+\\cdots+\\dfrac{1}{%d^{%d}}" % (q.denominator, q.denominator, q.denominator, n)
    if isinstance(q, int):
        dung = "\\dfrac{%d^{%d}-1}{%d}" % (q, n + 1, q - 1) if q != 2 else "2^{%d}-1" % (n + 1)
        sai = ["\\dfrac{%d^{%d}-1}{%d}" % (q, n, q - 1) if q != 2 else "2^{%d}-1" % n, "\\dfrac{%d^{%d}+1}{%d}" % (q, n + 1, q - 1) if q != 2 else "2^{%d}+1" % (n + 1),
               "\\dfrac{%d^{%d}-1}{%d}" % (q, n + 1, q + 1), "%d^{%d}-1" % (q, n + 2)]
        lg = T(r"Đây là tổng $@m$ số hạng đầu của cấp số nhân $u_1=1$, $q=@q$: $S=\dfrac{@q^{@n}-1}{@q-1}=@d$.", m=n + 1, q=q, n=n + 1, d=dung)
    else:
        p = q.denominator
        dung = "\\dfrac{%d}{%d}\\left(1-\\dfrac{1}{%d^{%d}}\\right)" % (p, p - 1, p, n + 1) if p != 2 else "2\\left(1-\\dfrac{1}{2^{%d}}\\right)" % (n + 1)
        sai = ["\\dfrac{%d}{%d}\\left(1-\\dfrac{1}{%d^{%d}}\\right)" % (p, p - 1, p, n) if p != 2 else "2\\left(1-\\dfrac{1}{2^{%d}}\\right)" % n,
               "\\dfrac{%d}{%d}\\left(1+\\dfrac{1}{%d^{%d}}\\right)" % (p, p - 1, p, n + 1) if p != 2 else "2\\left(1+\\dfrac{1}{2^{%d}}\\right)" % (n + 1),
               "\\dfrac{%d}{%d}\\left(1-\\dfrac{1}{%d^{%d}}\\right)" % (p - 1, p, p, n + 1), "1-\\dfrac{1}{%d^{%d}}" % (p, n + 1)]
        lg = T(r"Đây là tổng $@m$ số hạng đầu của cấp số nhân $u_1=1$, $q=@q$: $S=\dfrac{1-q^{@m}}{1-q}=@d$.", m=n + 1, q=q, d=dung)
    de = T(r"Tổng $S=@h$ bằng", h=hien)
    return TN(de, dung, sai, lg)


@dang("1D2-3-7", muc="V", loai="tln", ten="Kết hợp cấp số nhân và cấp số cộng")
def ket_hop(r):
    x = r.so(1, 12)
    q = r.so(2, 5)
    a, b, c = x, x * q, x * q * q
    S = a + b + c
    t = x * (q - 1) ** 2
    hoi = r.chon([("số thứ hai", b), ("số thứ nhất", a), ("số thứ ba", c)])
    if hoi[1] > 9999:
        raise Lai()
    de = T(r"Ba số có tổng bằng $@S$ theo thứ tự lập thành một cấp số nhân tăng. Nếu giữ nguyên hai số đầu và giảm số thứ ba đi $@t$ đơn vị thì được ba số theo thứ tự lập thành một cấp số cộng. Tìm @h của cấp số nhân.",
           S=S, t=t, h=hoi[0])
    lg = T(r"Gọi ba số là $u$, $uq$, $uq^2$. Ta có $u(1+q+q^2)=@S$ và $2uq=u+uq^2-@t\Leftrightarrow u(q-1)^2=@t$.\\ Chia vế theo vế: $\dfrac{1+q+q^2}{(q-1)^2}=\dfrac{@S}{@t}$, giải được $q=@q$ (cấp số nhân tăng). Ba số là $@a$, $@b$, $@c$.",
           S=S, t=t, q=q, a=a, b=b, c=c)
    return TLN(de, hoi[1], lg)


@dang("1D2-3-8", muc="V", loai="tln", ten="Bài toán thực tế cấp số nhân")
def thuc_te_csn(r):
    kieu = r.chon([0, 1, 2])
    if kieu == 0:
        a = r.so(1, 9) * 100
        q = r.chon([2, 3])
        h = r.chon([1, 2, 3, 4])
        t = r.so(2, 4)
        n = t // h if False else t
        v = a * q ** t
        if v >= 10000:
            raise Lai()
        de = T(r"Một loại vi khuẩn cứ sau mỗi giờ số lượng tăng gấp $@q$ lần. Ban đầu có $@a$ con vi khuẩn. Hỏi sau $@t$ giờ có bao nhiêu con vi khuẩn?", q=q, a=a, t=t)
        lg = T(r"Số vi khuẩn sau mỗi giờ lập thành cấp số nhân với công bội $@q$. Sau $@t$ giờ: $@a\cdot @q^{@t}=@v$ con.", q=q, t=t, a=a, v=v)
        return TLN(de, v, lg)
    if kieu == 1:
        h = r.so(5, 20)
        k = r.chon([F(1, 2), F(2, 3), F(3, 4), F(3, 5), F(4, 5)])
        tong = h + 2 * h * k / (1 - k)
        de = T(r"Một quả bóng được thả rơi từ độ cao $@h$ m. Mỗi lần chạm đất, quả bóng nảy lên một độ cao bằng $@k$ độ cao lần rơi trước đó. Tính tổng quãng đường (m) quả bóng đã di chuyển cho đến khi dừng hẳn (coi quá trình là vô hạn).", h=h, k=k)
        lg = T(r"Tổng quãng đường: $S=@h+2\left(@h\cdot @k+@h\cdot @k^2+\cdots\right)=@h+2\cdot\dfrac{@h\cdot @k}{1-@k}=@S$ (m).", h=h, k="\\left(" + L(k) + "\\right)" if False else L(k), S=tong)
        lg = lg.replace(L(k) + "^2", "\\left(" + L(k) + "\\right)^2")
        try:
            dap_so(tong)
            n = None
        except Lai:
            n = 1
            lg = lg.replace("=" + L(tong) + "$", "\\approx " + tp(tong, 1) + "$")
        return TLN(de, tong, lg, n=n)
    a = r.so(10, 50) * 10
    p = r.chon([5, 6, 7, 8])
    n = r.so(3, 8)
    v = a * (1 + p / 100) ** n
    de = T(r"Một người gửi tiết kiệm $@a$ triệu đồng với lãi suất $@p\%$/năm theo hình thức lãi kép (tiền lãi mỗi năm được nhập vào vốn). Sau $@n$ năm người đó nhận được bao nhiêu triệu đồng (\textit{làm tròn đến hàng đơn vị})?", a=a, p=p, n=n)
    lg = T(r"Số tiền sau mỗi năm lập thành cấp số nhân công bội $1+@p\%$. Sau $@n$ năm: $@a\cdot(1+0{,}0@p)^{@n}\approx @v$ (triệu đồng).", a=a, p=p, n=n, v=tp(v, 0))
    return TLN(de, v, lg, n=0)


for _k, _t in [
    ("1D2-1-1", "Câu hỏi lý thuyết"), ("1D2-1-2", "Số hạng tổng quát, biểu diễn dãy số"), ("1D2-1-3", "Tìm số hạng cụ thể của dãy số"),
    ("1D2-1-4", "Dãy số tăng, dãy số giảm"), ("1D2-1-5", "Dãy số bị chặn"), ("1D2-1-6", "Toán thực tế áp dụng dãy số"),
    ("1D2-2-1", "Câu hỏi lý thuyết"), ("1D2-2-2", "Nhận diện cấp số cộng, công sai d"), ("1D2-2-3", "Số hạng tổng quát của cấp số cộng"),
    ("1D2-2-4", "Tìm số hạng cụ thể trong cấp số cộng"), ("1D2-2-5", "Điều kiện để dãy số là cấp số cộng"), ("1D2-2-6", "Tính tổng của cấp số cộng"),
    ("1D2-2-7", "Toán thực tế áp dụng cấp số cộng"), ("1D2-3-1", "Câu hỏi lý thuyết"), ("1D2-3-2", "Nhận diện cấp số nhân, công bội q"),
    ("1D2-3-3", "Số hạng tổng quát của cấp số nhân"), ("1D2-3-4", "Tìm số hạng cụ thể trong cấp số nhân"), ("1D2-3-5", "Điều kiện để dãy số là cấp số nhân"),
    ("1D2-3-6", "Tính tổng của cấp số nhân"), ("1D2-3-7", "Kết hợp cấp số nhân và cấp số cộng"), ("1D2-3-8", "Toán thực tế áp dụng cấp số nhân")]:
    ten_dang(_k, _t)
