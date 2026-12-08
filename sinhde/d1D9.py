# -*- coding: utf-8 -*-
"""Chương 1D9 — Xác suất: biến cố giao, biến cố hợp, quy tắc cộng, quy tắc nhân (lớp 11)."""
import math
from fractions import Fraction
from kmath_sinh import dang, ten_dang, TN, DS, TLN, Lai, L, T, F, tp, dap_so


def xs(p):
    p = Fraction(p)
    if (p * 10000).denominator == 1:
        return tp(p)
    return L(p)


def dap(p):
    try:
        dap_so(p)
        return None
    except Lai:
        return 2


def lt(n):
    return "" if n is None else r" (\textit{làm tròn kết quả đến hàng phần trăm})"


def gan(p, n):
    return "=" + xs(p) if n is None else "=" + L(Fraction(p)) + "\\approx " + tp(p, n)


def C(n, k):
    return math.comb(n, k)


def ly_thuyet(r, bo):
    de, dung, sai, lg = r.chon(bo)
    return TN(de, dung, r.tron(sai), lg, bao=False)


# ================================================================ BÀI 1 — BIẾN CỐ GIAO, QUY TẮC NHÂN
@dang("1D9-1-1", muc="N", loai="tn", ten="Biến cố giao, biến cố độc lập, quy tắc nhân")
def lt_giao(r):
    bo = [
        ("Cho $A$, $B$ là hai biến cố độc lập. Khẳng định nào sau đây đúng?", "$P(AB)=P(A)\\cdot P(B)$",
         ["$P(AB)=P(A)+P(B)$", "$P(A\\cup B)=P(A)\\cdot P(B)$", "$P(AB)=P(A)+P(B)-1$", "$P(AB)=0$", "$P(AB)=\\dfrac{P(A)}{P(B)}$"],
         "Quy tắc nhân cho hai biến cố độc lập: $P(AB)=P(A)P(B)$."),
        ("Biến cố giao của hai biến cố $A$ và $B$ là biến cố", "“Cả $A$ và $B$ đều xảy ra”",
         ["“$A$ hoặc $B$ xảy ra”", "“$A$ xảy ra nhưng $B$ không xảy ra”", "“Không biến cố nào xảy ra”", "“Có đúng một trong hai biến cố xảy ra”", "“$B$ xảy ra nhưng $A$ không xảy ra”"],
         "Biến cố giao $AB$ xảy ra khi và chỉ khi cả $A$ và $B$ cùng xảy ra."),
        ("Hai biến cố $A$ và $B$ được gọi là độc lập nếu", "việc xảy ra hay không xảy ra của biến cố này không làm ảnh hưởng tới xác suất xảy ra của biến cố kia",
         ["$A$ và $B$ không đồng thời xảy ra", "$P(A)+P(B)=1$", "$A\\cup B$ là biến cố chắc chắn", "$A$ xảy ra thì $B$ không xảy ra", "$P(A)=P(B)$"],
         "Theo định nghĩa hai biến cố độc lập."),
        ("Cho $A$, $B$ là hai biến cố độc lập. Khẳng định nào sau đây sai?", "$A$ và $\\overline{A}$ độc lập",
         ["$A$ và $\\overline{B}$ độc lập", "$\\overline{A}$ và $B$ độc lập", "$\\overline{A}$ và $\\overline{B}$ độc lập", "$P(AB)=P(A)P(B)$", "$P\\left(A\\overline{B}\\right)=P(A)P\\left(\\overline{B}\\right)$"],
         "Nếu $A$, $B$ độc lập thì các cặp $A$ và $\\overline{B}$, $\\overline{A}$ và $B$, $\\overline{A}$ và $\\overline{B}$ cũng độc lập; còn $A$ và $\\overline{A}$ nói chung không độc lập."),
        ("Cho $A$, $B$ là hai biến cố độc lập. Xác suất để cả $A$ và $B$ đều không xảy ra là", "$\\left[1-P(A)\\right]\\left[1-P(B)\\right]$",
         ["$1-P(A)P(B)$", "$1-P(A)-P(B)$", "$P(A)P(B)$", "$\\left[1-P(A)\\right]+\\left[1-P(B)\\right]$", "$1-\\left[P(A)+P(B)\\right]P(A)P(B)$"],
         "$\\overline{A}$, $\\overline{B}$ độc lập nên $P\\left(\\overline{A}\\,\\overline{B}\\right)=P\\left(\\overline{A}\\right)P\\left(\\overline{B}\\right)$."),
        ("Cho $A$, $B$ là hai biến cố độc lập. Xác suất để có ít nhất một trong hai biến cố xảy ra là", "$1-\\left[1-P(A)\\right]\\left[1-P(B)\\right]$",
         ["$P(A)P(B)$", "$P(A)+P(B)$", "$\\left[1-P(A)\\right]\\left[1-P(B)\\right]$", "$1-P(A)P(B)$", "$P(A)+P(B)+P(A)P(B)$"],
         "Biến cố đối của “ít nhất một xảy ra” là “cả hai không xảy ra”."),
    ]
    return ly_thuyet(r, bo)


@dang("1D9-1-2", muc="H", loai="tln", ten="Đếm số kết quả thuận lợi cho biến cố giao")
def dem_giao(r):
    if r.dung():
        N = r.so(30, 99)
        a, b = r.chon_k([2, 3, 4, 5, 6, 7], 2)
        lcm = a * b // math.gcd(a, b)
        kq = N // lcm
        if kq == 0:
            raise Lai()
        de = T(r"Chọn ngẫu nhiên một số nguyên dương không vượt quá $@N$. Gọi $A$ là biến cố “Số được chọn chia hết cho $@a$”, $B$ là biến cố “Số được chọn chia hết cho $@b$”. Biến cố $AB$ có bao nhiêu kết quả thuận lợi?",
               N=N, a=a, b=b)
        lg = T(r"$AB$: số được chọn chia hết cho cả $@a$ và $@b$, tức chia hết cho $@l$. Có $\left[\dfrac{@N}{@l}\right]=@k$ số.", a=a, b=b, l=lcm, N=N, k=kq)
        return TLN(de, kq, lg)
    s = r.so(4, 10)
    chan = r.dung()
    kq = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == s and (i % 2 == 0) == chan)
    if kq == 0:
        raise Lai()
    de = T(r"Gieo một con xúc xắc cân đối hai lần liên tiếp. Gọi $A$ là biến cố “Lần thứ nhất xuất hiện mặt có số chấm @c”, $B$ là biến cố “Tổng số chấm hai lần gieo bằng $@s$”. Biến cố $AB$ có bao nhiêu kết quả thuận lợi?",
           c="chẵn" if chan else "lẻ", s=s)
    ds = ["(%d;%d)" % (i, s - i) for i in range(1, 7) if 1 <= s - i <= 6 and (i % 2 == 0) == chan]
    lg = "Các kết quả thuận lợi: $" + ", ".join(ds) + T(r"$. Có $@k$ kết quả.", k=kq)
    return TLN(de, kq, lg)


@dang("1D9-1-3", muc="H", loai="tln", ten="Quy tắc nhân cho hai biến cố độc lập")
def nhan_doc_lap(r):
    p1, p2 = F(r.so(5, 9), 10), F(r.so(4, 9), 10)
    ten = r.chon([("Hai xạ thủ", "bắn trúng mục tiêu", "người thứ nhất", "người thứ hai", "Hai xạ thủ cùng bắn vào một mục tiêu, mỗi người bắn một viên đạn một cách độc lập"),
                  ("Hai máy", "hoạt động tốt trong ngày", "máy thứ nhất", "máy thứ hai", "Một xưởng có hai máy hoạt động độc lập với nhau"),
                  ("Hai bạn An và Bình", "giải được bài toán", "An", "Bình", "Hai bạn An và Bình cùng giải một bài toán một cách độc lập")])
    kieu = r.chon(["ca_hai", "dung_mot", "it_nhat"])
    if kieu == "ca_hai":
        kq, hoi = p1 * p2, "cả hai đều " + ten[1]
        lg = T(r"$P=@a\cdot @b=@k$.", a=xs(p1), b=xs(p2), k=xs(kq))
    elif kieu == "dung_mot":
        kq, hoi = p1 * (1 - p2) + (1 - p1) * p2, "có đúng một trong hai " + ("người" if "máy" not in ten[0] else "máy") + " " + ten[1]
        lg = T(r"$P=@a\cdot @c+@d\cdot @b=@k$.", a=xs(p1), c=xs(1 - p2), d=xs(1 - p1), b=xs(p2), k=xs(kq))
    else:
        kq, hoi = 1 - (1 - p1) * (1 - p2), "có ít nhất một trong hai " + ("người" if "máy" not in ten[0] else "máy") + " " + ten[1]
        lg = T(r"$P=1-@c\cdot @d=@k$.", c=xs(1 - p1), d=xs(1 - p2), k=xs(kq))
    de = T(r"@x. Xác suất @u @v là $@a$, của @w là $@b$. Tính xác suất để @h.", u=ten[2], v=ten[1], a=xs(p1), w=ten[3], b=xs(p2), x=ten[4], h=hoi)
    return TLN(de, kq, lg)


@dang("1D9-1-3", muc="V", loai="ds", ten="Đúng/Sai: quy tắc nhân, biến cố độc lập")
def ds_doc_lap(r):
    p1, p2 = F(r.so(5, 9), 10), F(r.so(4, 9), 10)
    de = T(r"Hai xạ thủ bắn độc lập vào một mục tiêu, mỗi người bắn một viên. Xác suất bắn trúng của xạ thủ thứ nhất là $@a$, của xạ thủ thứ hai là $@b$.", a=xs(p1), b=xs(p2))
    y = []
    v1 = p1 * p2
    d1 = r.dung()
    y.append((T(r"Xác suất cả hai xạ thủ đều bắn trúng là $@v$", v=xs(v1 if d1 else p1 + p2 - p1 * p2)), d1 or v1 == p1 + p2 - p1 * p2, T(r"$P=@a\cdot @b=@v$.", a=xs(p1), b=xs(p2), v=xs(v1))))
    v2 = (1 - p1) * (1 - p2)
    d2 = r.dung()
    y.append((T(r"Xác suất cả hai xạ thủ đều bắn trượt là $@v$", v=xs(v2 if d2 else 1 - v1)), d2 or v2 == 1 - v1, T(r"$P=@a\cdot @b=@v$.", a=xs(1 - p1), b=xs(1 - p2), v=xs(v2))))
    v3 = p1 * (1 - p2) + (1 - p1) * p2
    d3 = r.dung()
    y.append((T(r"Xác suất có đúng một xạ thủ bắn trúng là $@v$", v=xs(v3 if d3 else p1 * (1 - p2))), d3 or v3 == p1 * (1 - p2), T(r"$P=@a\cdot @b+@c\cdot @d=@v$.", a=xs(p1), b=xs(1 - p2), c=xs(1 - p1), d=xs(p2), v=xs(v3))))
    v4 = 1 - v2
    d4 = r.dung()
    y.append((T(r"Xác suất mục tiêu bị trúng đạn là $@v$", v=xs(v4 if d4 else v1)), d4 or v4 == v1, T(r"$P=1-@a=@v$.", a=xs(v2), v=xs(v4))))
    return DS(de, y)


@dang("1D9-1-4", muc="H", loai="tln", ten="Sơ đồ hình cây: lấy liên tiếp không hoàn lại")
def so_do_cay(r):
    a, b = r.so(3, 9), r.so(3, 9)
    n = a + b
    vat = r.chon([("viên bi", "đỏ", "xanh"), ("quả cầu", "trắng", "đen"), ("tấm thẻ", "vàng", "trắng")])
    kieu = r.chon(["dd", "dx", "khac"])
    if kieu == "dd":
        kq = Fraction(a, n) * Fraction(a - 1, n - 1)
        hoi = "cả hai lần đều lấy được %s %s" % (vat[0], vat[1])
        lg = T(r"Theo sơ đồ hình cây: $P=\dfrac{@a}{@n}\cdot\dfrac{@c}{@m}@g$.", a=a, n=n, c=a - 1, m=n - 1, g=gan(kq, dap(kq)))
    elif kieu == "dx":
        kq = Fraction(a, n) * Fraction(b, n - 1)
        hoi = "lần thứ nhất lấy được %s %s và lần thứ hai lấy được %s %s" % (vat[0], vat[1], vat[0], vat[2])
        lg = T(r"Theo sơ đồ hình cây: $P=\dfrac{@a}{@n}\cdot\dfrac{@b}{@m}@g$.", a=a, n=n, b=b, m=n - 1, g=gan(kq, dap(kq)))
    else:
        kq = 2 * Fraction(a * b, n * (n - 1))
        hoi = "hai %s lấy được khác màu" % vat[0]
        lg = T(r"Theo sơ đồ hình cây: $P=\dfrac{@a}{@n}\cdot\dfrac{@b}{@m}+\dfrac{@b}{@n}\cdot\dfrac{@a}{@m}@g$.", a=a, n=n, b=b, m=n - 1, g=gan(kq, dap(kq)))
    nn = dap(kq)
    de = T(r"Một hộp có $@a$ @v @d và $@b$ @v @x. Lấy ngẫu nhiên lần lượt hai @v, không hoàn lại. Tính xác suất để @h@l.", a=a, v=vat[0], d=vat[1], b=b, x=vat[2], h=hoi, l=lt(nn))
    return TLN(de, kq, lg, n=nn)


# ================================================================ BÀI 2 — BIẾN CỐ HỢP, QUY TẮC CỘNG
@dang("1D9-2-1", muc="N", loai="tn", ten="Biến cố hợp, biến cố xung khắc, quy tắc cộng")
def lt_hop(r):
    bo = [
        ("Cho $A$, $B$ là hai biến cố xung khắc. Khẳng định nào sau đây đúng?", "$P(A\\cup B)=P(A)+P(B)$",
         ["$P(A\\cup B)=P(A)\\cdot P(B)$", "$P(A\\cup B)=P(A)+P(B)-P(A)P(B)$", "$P(A\\cup B)=1$", "$P(A\\cup B)=P(A)-P(B)$", "$P(AB)=P(A)P(B)$"],
         "Quy tắc cộng cho hai biến cố xung khắc."),
        ("Cho $A$, $B$ là hai biến cố bất kì. Khẳng định nào sau đây đúng?", "$P(A\\cup B)=P(A)+P(B)-P(AB)$",
         ["$P(A\\cup B)=P(A)+P(B)$", "$P(A\\cup B)=P(A)+P(B)+P(AB)$", "$P(A\\cup B)=P(A)P(B)$", "$P(A\\cup B)=1-P(AB)$", "$P(A\\cup B)=P(A)+P(B)-2P(AB)$"],
         "Công thức cộng xác suất."),
        ("Hai biến cố $A$ và $B$ được gọi là xung khắc nếu", "$A$ và $B$ không đồng thời xảy ra",
         ["$A$ và $B$ độc lập", "$P(A)+P(B)=1$", "$A$ xảy ra thì $B$ xảy ra", "$P(A)=P(B)$", "$A\\cup B$ là biến cố chắc chắn"],
         "Theo định nghĩa hai biến cố xung khắc."),
        ("Biến cố hợp của hai biến cố $A$ và $B$ là biến cố", "“$A$ hoặc $B$ xảy ra”",
         ["“Cả $A$ và $B$ đều xảy ra”", "“Chỉ $A$ xảy ra”", "“Cả $A$ và $B$ đều không xảy ra”", "“Chỉ $B$ xảy ra”", "“$A$ xảy ra thì $B$ xảy ra”"],
         "Biến cố hợp $A\\cup B$ xảy ra khi có ít nhất một trong hai biến cố xảy ra."),
        ("Cho biến cố $A$ và biến cố đối $\\overline{A}$. Khẳng định nào sau đây đúng?", "$P\\left(\\overline{A}\\right)=1-P(A)$",
         ["$P\\left(\\overline{A}\\right)=P(A)$", "$P\\left(\\overline{A}\\right)=1+P(A)$", "$P\\left(\\overline{A}\\right)=-P(A)$", "$P\\left(\\overline{A}\\right)=\\dfrac{1}{P(A)}$",
          "$P(A)+P\\left(\\overline{A}\\right)=0$"], "$A$ và $\\overline{A}$ xung khắc, hợp là biến cố chắc chắn nên $P(A)+P(\\overline{A})=1$."),
        ("Cho $A$, $B$, $C$ là ba biến cố đôi một xung khắc. Khẳng định nào sau đây đúng?", "$P(A\\cup B\\cup C)=P(A)+P(B)+P(C)$",
         ["$P(A\\cup B\\cup C)=P(A)P(B)P(C)$", "$P(A\\cup B\\cup C)=1$", "$P(A\\cup B\\cup C)=P(A)+P(B)+P(C)-1$", "$P(ABC)=P(A)P(B)P(C)$", "$P(A\\cup B\\cup C)=0$"],
         "Quy tắc cộng mở rộng cho các biến cố đôi một xung khắc."),
    ]
    return ly_thuyet(r, bo)


@dang("1D9-2-2", muc="H", loai="tln", ten="Đếm số kết quả thuận lợi cho biến cố hợp")
def dem_hop(r):
    N = r.so(30, 120)
    a, b = r.chon_k([2, 3, 4, 5, 6, 7], 2)
    lcm = a * b // math.gcd(a, b)
    kq = N // a + N // b - N // lcm
    de = T(r"Chọn ngẫu nhiên một số nguyên dương không vượt quá $@N$. Gọi $A$ là biến cố “Số được chọn chia hết cho $@a$”, $B$ là biến cố “Số được chọn chia hết cho $@b$”. Biến cố $A\cup B$ có bao nhiêu kết quả thuận lợi?",
           N=N, a=a, b=b)
    lg = T(r"$n(A)=@p$, $n(B)=@q$, $n(AB)=@s$ (số chia hết cho $@l$). Do đó $n(A\cup B)=@p+@q-@s=@k$.", p=N // a, q=N // b, s=N // lcm, l=lcm, k=kq)
    return TLN(de, kq, lg)


@dang("1D9-2-3", muc="H", loai="tln", ten="Quy tắc cộng cho hai biến cố xung khắc")
def cong_xung_khac(r):
    a, b = r.so(3, 9), r.so(3, 9)
    n = a + b
    k = r.chon([2, 3])
    vat = r.chon([("viên bi", "đỏ", "xanh"), ("quả cầu", "trắng", "đen"), ("bông hoa", "hồng", "vàng")])
    kq = Fraction(C(a, k) + C(b, k), C(n, k))
    nn = dap(kq)
    de = T(r"Một hộp có $@a$ @v @d và $@b$ @v @x. Lấy ngẫu nhiên đồng thời $@k$ @v. Tính xác suất để các @v lấy được cùng màu@l.", a=a, v=vat[0], d=vat[1], b=b, x=vat[2], k=k, l=lt(nn))
    lg = T(r"Gọi $A$: “$@k$ @v cùng màu @d”, $B$: “$@k$ @v cùng màu @x”; $A$, $B$ xung khắc.\\ $P(A\cup B)=\dfrac{\mathrm{C}_{@a}^{@k}}{\mathrm{C}_{@n}^{@k}}+\dfrac{\mathrm{C}_{@b}^{@k}}{\mathrm{C}_{@n}^{@k}}=\dfrac{@p+@q}{@m}@g$.",
           k=k, v=vat[0], d=vat[1], x=vat[2], a=a, b=b, n=n, p=C(a, k), q=C(b, k), m=C(n, k), g=gan(kq, nn))
    return TLN(de, kq, lg, n=nn)


@dang("1D9-2-4", muc="H", loai="tln", ten="Quy tắc cộng cho hai biến cố bất kì")
def cong_bat_ki(r):
    n = r.so(30, 45)
    a = r.so(12, n - 8)
    b = r.so(10, n - 8)
    c = r.so(max(1, a + b - n + 1), min(a, b) - 1)
    mon = r.chon([("môn Toán", "môn Văn"), ("bóng đá", "cầu lông"), ("tiếng Anh", "tin học")])
    kieu = r.chon(["hop", "khong"])
    if kieu == "hop":
        kq = Fraction(a + b - c, n)
        hoi = "học sinh đó thích ít nhất một trong hai %s" % ("môn" if "môn" in mon[0] else "nội dung")
        lg = T(r"$P(A\cup B)=P(A)+P(B)-P(AB)=\dfrac{@a+@b-@c}{@n}@g$.", a=a, b=b, c=c, n=n, g=gan(kq, dap(kq)))
    else:
        kq = 1 - Fraction(a + b - c, n)
        hoi = "học sinh đó không thích %s nào trong hai %s đó" % (("môn", "môn") if "môn" in mon[0] else ("nội dung", "nội dung"))
        lg = T(r"$P(A\cup B)=\dfrac{@a+@b-@c}{@n}$, xác suất cần tìm là $1-P(A\cup B)@g$.", a=a, b=b, c=c, n=n, g=gan(kq, dap(kq)))
    nn = dap(kq)
    de = T(r"Một lớp có $@n$ học sinh, trong đó có $@a$ học sinh thích @x, $@b$ học sinh thích @y và $@c$ học sinh thích cả hai. Chọn ngẫu nhiên một học sinh. Tính xác suất để @h@l.",
           n=n, a=a, x=mon[0], b=b, y=mon[1], c=c, h=hoi, l=lt(nn))
    return TLN(de, kq, lg, n=nn)


@dang("1D9-2-4", muc="V", loai="ds", ten="Đúng/Sai: quy tắc cộng, quy tắc nhân")
def ds_cong_nhan(r):
    pa, pb = F(r.so(2, 8), 10), F(r.so(2, 8), 10)
    pab = pa * pb
    de = T(r"Cho hai biến cố độc lập $A$, $B$ với $P(A)=@a$ và $P(B)=@b$.", a=xs(pa), b=xs(pb))
    y = []
    d1 = r.dung()
    y.append((T(r"$P(AB)=@v$", v=xs(pab if d1 else pa + pb - pab)), d1 or pab == pa + pb - pab, T(r"$P(AB)=P(A)P(B)=@v$.", v=xs(pab))))
    hop = pa + pb - pab
    d2 = r.dung()
    y.append((T(r"$P(A\cup B)=@v$", v=xs(hop if d2 else min(pa + pb, F(99, 100)))), d2 or hop == min(pa + pb, F(99, 100)), T(r"$P(A\cup B)=@a+@b-@c=@v$.", a=xs(pa), b=xs(pb), c=xs(pab), v=xs(hop))))
    v3 = (1 - pa) * (1 - pb)
    d3 = r.dung()
    y.append((T(r"$P\left(\overline{A}\,\overline{B}\right)=@v$", v=xs(v3 if d3 else 1 - pab)), d3 or v3 == 1 - pab, T(r"$P\left(\overline{A}\,\overline{B}\right)=@a\cdot @b=@v$.", a=xs(1 - pa), b=xs(1 - pb), v=xs(v3))))
    v4 = pa * (1 - pb)
    d4 = r.dung()
    y.append((T(r"$P\left(A\overline{B}\right)=@v$", v=xs(v4 if d4 else pa - pb if pa > pb else pa * pb + F(1, 10))), d4 or v4 == (pa - pb if pa > pb else pa * pb + F(1, 10)),
              T(r"$P\left(A\overline{B}\right)=@a\cdot @b=@v$.", a=xs(pa), b=xs(1 - pb), v=xs(v4))))
    return DS(de, y)


@dang("1D9-2-5", muc="V", loai="tln", ten="Sơ đồ hình cây: xác suất biến cố hợp")
def cay_hop(r):
    a, b = r.so(2, 8), r.so(3, 9)
    n = a + b
    vat = r.chon([("viên bi", "đỏ", "xanh"), ("quả cầu", "trắng", "đen"), ("sản phẩm", "lỗi", "đạt chuẩn")])
    hoan = r.dung()
    if hoan:
        kq = 1 - Fraction(b, n) ** 2
        lg = T(r"Biến cố đối: cả hai lần đều không lấy được @v @d, xác suất $\dfrac{@b}{@n}\cdot\dfrac{@b}{@n}$. Vậy $P=1-\dfrac{@q}{@m}@g$.", v=vat[0], d=vat[1], b=b, n=n, q=b * b, m=n * n, g=gan(kq, dap(kq)))
        cach = "có hoàn lại"
    else:
        kq = 1 - Fraction(b * (b - 1), n * (n - 1))
        lg = T(r"Biến cố đối: cả hai lần đều không lấy được @v @d, xác suất $\dfrac{@b}{@n}\cdot\dfrac{@c}{@m}$. Vậy $P=1-\dfrac{@q}{@s}@g$.", v=vat[0], d=vat[1], b=b, n=n, c=b - 1, m=n - 1,
               q=b * (b - 1), s=n * (n - 1), g=gan(kq, dap(kq)))
        cach = "không hoàn lại"
    nn = dap(kq)
    de = T(r"Một hộp có $@a$ @v @d và $@b$ @v @x. Lấy ngẫu nhiên lần lượt hai @v (@c). Tính xác suất để có ít nhất một lần lấy được @v @d@l.", a=a, v=vat[0], d=vat[1], b=b, x=vat[2], c=cach, l=lt(nn))
    return TLN(de, kq, lg, n=nn)


for _k, _t in [
    ("1D9-1-1", "Câu hỏi lí thuyết"), ("1D9-1-2", "Xác định và đếm số phần tử biến cố giao"), ("1D9-1-3", "Công thức nhân xác suất cho 2 biến cố độc lập"),
    ("1D9-1-4", "Tính xác suất biến cố giao bằng sơ đồ hình cây"), ("1D9-2-1", "Câu hỏi lí thuyết"), ("1D9-2-2", "Xác định và đếm số phần tử biến cố hợp"),
    ("1D9-2-3", "Quy tắc cộng cho hai biến cố xung khắc"), ("1D9-2-4", "Quy tắc cộng cho hai biến cố bất kì"), ("1D9-2-5", "Tính xác suất biến cố hợp bằng sơ đồ hình cây")]:
    ten_dang(_k, _t)
