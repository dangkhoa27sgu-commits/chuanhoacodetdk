# -*- coding: utf-8 -*-
"""Chương 0D0 (Chương 10) — Xác suất: không gian mẫu, biến cố, định nghĩa cổ điển của xác suất (lớp 10)."""
import math
from itertools import permutations, product, combinations
from fractions import Fraction
from kmath_sinh import dang, TN, DS, TLN, Lai, L, T, F, tp, dap_so

C = math.comb
P = math.factorial
TEN = ["An", "Bình", "Cường", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Quân", "Thảo", "Vy"]


def xs(p):
    p = Fraction(p)
    return tp(p) if (p * 10000).denominator == 1 else L(p)


def tln_p(de, p, lg):
    """Trả lời ngắn cho xác suất: đúng nếu đủ ngắn, nếu không làm tròn hàng phần trăm."""
    p = Fraction(p)
    try:
        dap_so(p)
        return TLN(de, p, lg + " $P=" + xs(p) + "$.")
    except Lai:
        return TLN(de + " (\\textit{làm tròn kết quả đến hàng phần trăm})", p, lg + " $P=" + L(p) + "\\approx " + tp(p, 2) + "$.", n=2)


def ly_thuyet(r, bo):
    de, dung, sai, lg = r.chon(bo)
    return TN(de, dung, r.tron(sai), lg, bao=False)


def tap(ds):
    return "\\left\\{" + ";\\ ".join(ds) + "\\right\\}"


# ================================================================ BÀI 1 — KHÔNG GIAN MẪU, BIẾN CỐ
@dang("0D0-1-1", muc="N", loai="tn", ten="Lý thuyết phép thử, không gian mẫu, biến cố")
def lt_kgm(r):
    bo = [
        ("Không gian mẫu của một phép thử là", "tập hợp tất cả các kết quả có thể xảy ra của phép thử",
         ["một kết quả bất kì của phép thử", "tập hợp các kết quả thuận lợi cho một biến cố", "số phần tử của biến cố", "biến cố chắc chắn không xảy ra"], "Theo định nghĩa không gian mẫu."),
        ("Biến cố đối của biến cố $A$, kí hiệu $\\overline{A}$, là biến cố", "“$A$ không xảy ra”", ["“$A$ xảy ra”", "“$A$ xảy ra hai lần”", "luôn xảy ra", "không bao giờ xảy ra"],
         "$\\overline{A}$ xảy ra khi và chỉ khi $A$ không xảy ra."),
        ("Biến cố chắc chắn là biến cố", "luôn xảy ra khi thực hiện phép thử", ["không bao giờ xảy ra", "có xác suất bằng $0$", "chỉ gồm một kết quả", "là tập rỗng"],
         "Biến cố chắc chắn bằng không gian mẫu $\\Omega$."),
        ("Biến cố không thể là biến cố", "không bao giờ xảy ra khi thực hiện phép thử", ["luôn xảy ra", "có xác suất bằng $1$", "bằng không gian mẫu", "có đúng một kết quả thuận lợi"],
         "Biến cố không thể là tập $\\varnothing$."),
        ("Cho biến cố $A\\subset\\Omega$. Khẳng định nào sau đây đúng?", "$\\overline{A}=\\Omega\\setminus A$", ["$\\overline{A}=A$", "$\\overline{A}=\\Omega$", "$\\overline{A}=\\varnothing$", "$\\overline{A}=A\\cup\\Omega$"],
         "Biến cố đối là phần bù của $A$ trong $\\Omega$."),
        ("Phép thử ngẫu nhiên là phép thử mà", "ta không đoán trước được kết quả nhưng biết được tập hợp tất cả các kết quả có thể xảy ra",
         ["ta biết trước được kết quả", "chỉ có một kết quả", "không có kết quả nào", "kết quả luôn giống nhau mỗi lần thử"], "Theo định nghĩa phép thử ngẫu nhiên."),
    ]
    return ly_thuyet(r, bo)


@dang("0D0-1-2", muc="N", loai="tn", ten="Mô tả không gian mẫu, biến cố")
def mo_ta(r):
    kieu = r.so(0, 3)
    if kieu == 0:
        n = r.so(2, 3)
        kg = ["".join(t) for t in product("SN", repeat=n)]
        de = "Tung một đồng xu $%d$ lần liên tiếp. Không gian mẫu của phép thử là" % n
        dung = tap(kg)
        sai = [tap(kg[: len(kg) // 2]), tap(["S", "N"]), tap(kg[:-1]), tap(["".join(t) for t in product("SN", repeat=n - 1)])]
        return TN(de, dung, sai, "Mỗi lần tung có hai kết quả S, N; liệt kê tất cả các dãy được $" + dung + "$.")
    if kieu == 1:
        n = r.so(2, 3)
        mat = r.chon(["S", "N"])
        k = r.so(1, n)
        ok = ["".join(t) for t in product("SN", repeat=n) if "".join(t).count(mat) >= k]
        de = "Tung một đồng xu $%d$ lần liên tiếp. Biến cố $A$: “Có ít nhất $%d$ lần xuất hiện mặt %s” là" % (n, k, "sấp" if mat == "S" else "ngửa")
        tat = ["".join(t) for t in product("SN", repeat=n)]
        sai = [tap([x for x in tat if x.count(mat) == k]) if k < n else tap(tat[:2]), tap([x for x in tat if x not in ok]), tap(ok[:-1]) if len(ok) > 1 else tap(tat), tap(tat)]
        return TN(de, tap(ok), [s for s in sai if s != tap(ok)] + [tap(["S" * n])], "Liệt kê các kết quả có ít nhất $%d$ chữ %s: $%s$." % (k, mat, tap(ok)))
    if kieu == 2:
        s = r.so(4, 10)
        ok = ["(%d;%d)" % (i, s - i) for i in range(1, 7) if 1 <= s - i <= 6]
        de = "Gieo một con xúc xắc hai lần liên tiếp. Biến cố $A$: “Tổng số chấm hai lần gieo bằng $%d$” là" % s
        sai = [tap(ok[: (len(ok) + 1) // 2]), tap(["(%d;%d)" % (i, s + 1 - i) for i in range(1, 7) if 1 <= s + 1 - i <= 6]), tap(["(%d;%d)" % (i, s - 1 - i) for i in range(1, 7) if 1 <= s - 1 - i <= 6]),
               tap(ok + ["(%d;%d)" % (s // 2 + 1, s // 2 + 1)])]
        return TN(de, tap(ok), [x for x in sai if x != tap(ok)], "Các cặp $(i;j)$ với $i+j=%d$: $%s$." % (s, tap(ok)))
    ten = r.chon_k(["A", "B", "C", "D", "E"], r.so(3, 4))
    de = "Một hộp có %d tấm thẻ ghi các chữ %s. Lấy ngẫu nhiên đồng thời $2$ thẻ. Không gian mẫu là" % (len(ten), ", ".join(ten))
    kg = ["\\{%s;%s\\}" % c for c in combinations(ten, 2)]
    kg_tt = ["(%s;%s)" % c for c in permutations(ten, 2)]
    dung = tap(kg)
    sai = [tap(kg_tt[: len(kg) + 1]), tap(kg[:-1]), tap(kg + ["\\{%s;%s\\}" % (ten[0], ten[0])]), tap(ten)]
    return TN(de, dung, sai, "Mỗi kết quả là một tập con $2$ phần tử; có $\\mathrm{C}_{%d}^2=%d$ kết quả: $%s$." % (len(ten), len(kg), dung))


@dang("0D0-1-3", muc="N", loai="tln", ten="Đếm số phần tử của không gian mẫu, biến cố")
def dem_kgm(r):
    kieu = r.so(0, 3)
    if kieu == 0:
        a, b = r.so(3, 10), r.so(3, 10)
        k = r.so(2, 4)
        de = "Một hộp có $%d$ viên bi đỏ và $%d$ viên bi xanh. Lấy ngẫu nhiên đồng thời $%d$ viên bi. Tính số phần tử của không gian mẫu." % (a, b, k)
        kq = C(a + b, k)
        lg = "$n(\\Omega)=\\mathrm{C}_{%d}^{%d}=%d$." % (a + b, k, kq)
    elif kieu == 1:
        s = r.so(3, 11)
        kq = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j >= s)
        de = "Gieo một con xúc xắc hai lần. Biến cố $A$: “Tổng số chấm không nhỏ hơn $%d$” có bao nhiêu kết quả thuận lợi?" % s
        lg = "Đếm các cặp $(i;j)$ có $i+j\\ge %d$: $%d$ cặp." % (s, kq)
    elif kieu == 2:
        n = r.so(2, 4)
        kq = 2 ** n * 6
        de = "Tung một đồng xu $%d$ lần rồi gieo một con xúc xắc. Không gian mẫu có bao nhiêu phần tử?" % n
        lg = "$n(\\Omega)=2^%d\\cdot 6=%d$." % (n, kq)
    else:
        n = r.so(10, 40)
        a = r.so(2, 7)
        kq = n // a
        de = "Chọn ngẫu nhiên một số nguyên dương không vượt quá $%d$. Biến cố $A$: “Số được chọn chia hết cho $%d$” có bao nhiêu kết quả thuận lợi?" % (n, a)
        lg = "Các bội của $%d$ trong $[1;%d]$: $%d$ số." % (a, n, kq)
    if len(str(kq)) > 4:
        raise Lai()
    return TLN(de, kq, lg)


# ================================================================ BÀI 2 — XÁC SUẤT CỦA BIẾN CỐ
@dang("0D0-2-1", muc="N", loai="tn", ten="Lý thuyết xác suất của biến cố")
def lt_xs(r):
    bo = [
        ("Cho phép thử có không gian mẫu $\\Omega$ gồm hữu hạn kết quả đồng khả năng và biến cố $A$. Xác suất của $A$ là", "$P(A)=\\dfrac{n(A)}{n(\\Omega)}$",
         ["$P(A)=\\dfrac{n(\\Omega)}{n(A)}$", "$P(A)=n(A)$", "$P(A)=n(\\Omega)-n(A)$", "$P(A)=\\dfrac{n(A)}{n(\\Omega)+1}$"], "Định nghĩa cổ điển của xác suất."),
        ("Cho biến cố $A$. Khẳng định nào sau đây đúng?", "$P\\left(\\overline{A}\\right)=1-P(A)$",
         ["$P\\left(\\overline{A}\\right)=P(A)$", "$P\\left(\\overline{A}\\right)=1+P(A)$", "$P\\left(\\overline{A}\\right)=-P(A)$", "$P\\left(\\overline{A}\\right)=\\dfrac{1}{P(A)}$"], "Công thức xác suất của biến cố đối."),
        ("Với mọi biến cố $A$, ta có", "$0\\le P(A)\\le 1$", ["$P(A)>0$", "$P(A)\\ge 1$", "$-1\\le P(A)\\le 1$", "$0<P(A)<1$"], "Xác suất của một biến cố nằm trong đoạn $[0;1]$."),
        ("Khẳng định nào sau đây đúng?", "$P(\\Omega)=1$, $P(\\varnothing)=0$", ["$P(\\Omega)=0$, $P(\\varnothing)=1$", "$P(\\Omega)=P(\\varnothing)=1$", "$P(\\Omega)=P(\\varnothing)=0$", "$P(\\Omega)=\\dfrac{1}{2}$"],
         "Biến cố chắc chắn có xác suất $1$, biến cố không thể có xác suất $0$."),
        ("Cho biến cố $A$ có $P(A)=%s$. Xác suất của biến cố đối $\\overline{A}$ là" % tp(F(r.so(1, 9), 10)), None, None, None),
    ]
    k = r.so(0, len(bo) - 1)
    if k == 4:
        p = F(r.so(1, 9), 10)
        de = "Cho biến cố $A$ có $P(A)=%s$. Xác suất của biến cố đối $\\overline{A}$ là" % tp(p)
        return TN(de, tp(1 - p), [tp(p), tp(1 + p), tp(F(1, 2)) if p != F(1, 2) else tp(F(1, 10)), tp(abs(p - F(1, 10)) or F(1, 5))], "$P\\left(\\overline{A}\\right)=1-%s=%s$." % (tp(p), tp(1 - p)))
    de, dung, sai, lg = bo[k]
    return TN(de, dung, r.tron(sai), lg, bao=False)


@dang("0D0-2-2", muc="H", loai="tln", ten="Xác suất liên quan xúc xắc, đồng xu")
def xs_xuc_xac(r):
    kieu = r.so(0, 3)
    if kieu == 0:
        s = r.so(3, 11)
        so = r.chon(["bằng", "lớn hơn", "nhỏ hơn"])
        f = {"bằng": lambda v: v == s, "lớn hơn": lambda v: v > s, "nhỏ hơn": lambda v: v < s}[so]
        k = sum(1 for i in range(1, 7) for j in range(1, 7) if f(i + j))
        de = "Gieo một con xúc xắc cân đối, đồng chất hai lần. Tính xác suất để tổng số chấm hai lần gieo %s $%d$." % (so, s)
        return tln_p(de, F(k, 36), "$n(\\Omega)=36$, $n(A)=%d$." % k)
    if kieu == 1:
        n = r.so(2, 5)
        k = r.so(1, n)
        so = r.chon(["đúng", "ít nhất"])
        m = C(n, k) if so == "đúng" else sum(C(n, j) for j in range(k, n + 1))
        de = "Tung một đồng xu cân đối, đồng chất $%d$ lần. Tính xác suất để có %s $%d$ lần xuất hiện mặt ngửa." % (n, so, k)
        return tln_p(de, F(m, 2 ** n), "$n(\\Omega)=2^%d=%d$, $n(A)=%d$." % (n, 2 ** n, m))
    if kieu == 2:
        k = sum(1 for i in range(1, 7) for j in range(1, 7) if (i * j) % 2 == 0)
        loai = r.chon([("tích số chấm là số chẵn", lambda i, j: (i * j) % 2 == 0), ("tích số chấm là số lẻ", lambda i, j: (i * j) % 2 == 1),
                       ("số chấm hai lần gieo bằng nhau", lambda i, j: i == j), ("lần đầu có số chấm lớn hơn lần sau", lambda i, j: i > j),
                       ("có ít nhất một lần xuất hiện mặt $6$ chấm", lambda i, j: i == 6 or j == 6), ("tổng số chấm chia hết cho $3$", lambda i, j: (i + j) % 3 == 0)])
        k = sum(1 for i in range(1, 7) for j in range(1, 7) if loai[1](i, j))
        de = "Gieo một con xúc xắc cân đối, đồng chất hai lần. Tính xác suất để %s." % loai[0]
        return tln_p(de, F(k, 36), "$n(\\Omega)=36$, $n(A)=%d$." % k)
    m = r.so(1, 5)
    so = r.chon(["lớn hơn", "không nhỏ hơn"])
    k = sum(1 for x in range(1, 7) if (x > m if so == "lớn hơn" else x >= m))
    de = "Gieo một con xúc xắc cân đối rồi tung một đồng xu cân đối. Tính xác suất để con xúc xắc xuất hiện mặt có số chấm %s $%d$ và đồng xu xuất hiện mặt sấp." % (so, m)
    return tln_p(de, F(k, 12), "$n(\\Omega)=12$, $n(A)=%d$." % k)


@dang("0D0-2-2", muc="V", loai="ds", ten="Đúng/Sai: gieo hai con xúc xắc")
def ds_xuc_xac(r):
    s = r.so(5, 9)
    y = []
    k1 = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == s)
    d = r.dung()
    y.append(("Số phần tử của không gian mẫu là $%d$." % (36 if d else 12), d, "$n(\\Omega)=6\\cdot 6=36$."))
    d = r.dung()
    y.append(("Xác suất để tổng số chấm bằng $%d$ là $%s$." % (s, L(F(k1, 36) if d else F(k1 + 1, 36))), d, "Có $%d$ kết quả thuận lợi, $P=%s$." % (k1, L(F(k1, 36)))))
    d = r.dung()
    y.append(("Xác suất để hai lần gieo có số chấm bằng nhau là $%s$." % L(F(1, 6) if d else F(1, 3)), d, "Có $6$ kết quả, $P=\\dfrac{6}{36}=\\dfrac{1}{6}$."))
    k4 = 11
    d = r.dung()
    y.append(("Xác suất để có ít nhất một lần xuất hiện mặt $6$ chấm là $%s$." % L(F(11, 36) if d else F(1, 3)), d, "$P=1-\\left(\\dfrac{5}{6}\\right)^2=\\dfrac{11}{36}$."))
    return DS("Gieo một con xúc xắc cân đối, đồng chất hai lần liên tiếp.", y)


@dang("0D0-2-3", muc="H", loai="tln", ten="Xác suất liên quan việc sắp xếp chỗ")
def xs_xep_cho(r):
    n = r.so(4, 10)
    x, y = r.chon_k(TEN, 2)
    kieu = r.chon(["canh", "khong", "dau", "dau1"])
    if kieu == "canh":
        p, lg = F(2, n), "$n(\\Omega)=%d!$, $n(A)=2\\cdot %d!$." % (n, n - 1)
        hoi = "%s và %s đứng cạnh nhau" % (x, y)
    elif kieu == "khong":
        p, lg = 1 - F(2, n), "$P=1-\\dfrac{2\\cdot %d!}{%d!}$." % (n - 1, n)
        hoi = "%s và %s không đứng cạnh nhau" % (x, y)
    elif kieu == "dau":
        p, lg = F(2, n * (n - 1)), "$n(A)=2\\cdot %d!$, $n(\\Omega)=%d!$." % (n - 2, n)
        hoi = "%s và %s đứng ở hai đầu hàng" % (x, y)
    else:
        p, lg = F(2, n), "%s đứng đầu hoặc cuối hàng: $n(A)=2\\cdot %d!$." % (x, n - 1)
        hoi = "%s đứng ở đầu hàng hoặc cuối hàng" % x
    de = "Xếp ngẫu nhiên $%d$ học sinh, trong đó có %s và %s, thành một hàng ngang. Tính xác suất để %s." % (n, x, y, hoi)
    return tln_p(de, p, lg)


@dang("0D0-2-4", muc="H", loai="tln", ten="Xác suất liên quan việc chọn người")
def xs_chon_nguoi(r):
    nam, nu = r.so(3, 10), r.so(3, 10)
    k = r.so(2, 4)
    kieu = r.chon(["dung", "it", "ca", "cung"])
    N = C(nam + nu, k)
    if kieu == "dung":
        j = r.so(0, k)
        m = C(nam, j) * C(nu, k - j)
        hoi = "có đúng $%d$ nữ" % (k - j)
        lg = "$n(\\Omega)=\\mathrm{C}_{%d}^{%d}=%d$, $n(A)=\\mathrm{C}_{%d}^{%d}\\cdot\\mathrm{C}_{%d}^{%d}=%d$." % (nam + nu, k, N, nam, j, nu, k - j, m)
    elif kieu == "it":
        m = N - C(nam, k)
        hoi = "có ít nhất một nữ"
        lg = "$n(\\Omega)=%d$, $n\\left(\\overline{A}\\right)=\\mathrm{C}_{%d}^{%d}=%d$." % (N, nam, k, C(nam, k))
    elif kieu == "ca":
        m = N - C(nam, k) - C(nu, k)
        hoi = "có cả nam và nữ"
        lg = "$n(\\Omega)=%d$, $n(A)=%d-%d-%d=%d$." % (N, N, C(nam, k), C(nu, k), m)
    else:
        m = C(nam, k) + C(nu, k)
        hoi = "các bạn được chọn cùng giới"
        lg = "$n(\\Omega)=%d$, $n(A)=\\mathrm{C}_{%d}^{%d}+\\mathrm{C}_{%d}^{%d}=%d$." % (N, nam, k, nu, k, m)
    if m == 0:
        raise Lai()
    de = "Một tổ có $%d$ nam và $%d$ nữ. Chọn ngẫu nhiên $%d$ bạn. Tính xác suất để %s." % (nam, nu, k, hoi)
    return tln_p(de, F(m, N), lg)


@dang("0D0-2-5", muc="H", loai="tln", ten="Xác suất liên quan việc chọn đồ vật")
def xs_chon_vat(r):
    d, x, v = r.so(2, 8), r.so(2, 8), r.so(2, 6)
    kieu = r.chon(["du", "cung", "khong", "the"])
    if kieu == "du":
        N = C(d + x + v, 3)
        m = d * x * v
        de = "Một hộp có $%d$ bi đỏ, $%d$ bi xanh và $%d$ bi vàng. Lấy ngẫu nhiên $3$ viên bi. Tính xác suất để lấy được đủ ba màu." % (d, x, v)
        lg = "$n(\\Omega)=\\mathrm{C}_{%d}^3=%d$, $n(A)=%d\\cdot %d\\cdot %d=%d$." % (d + x + v, N, d, x, v, m)
    elif kieu == "cung":
        k = r.so(2, 3)
        N = C(d + x + v, k)
        m = C(d, k) + C(x, k) + C(v, k)
        de = "Một hộp có $%d$ bi đỏ, $%d$ bi xanh và $%d$ bi vàng. Lấy ngẫu nhiên $%d$ viên bi. Tính xác suất để các viên bi lấy được cùng màu." % (d, x, v, k)
        lg = "$n(\\Omega)=%d$, $n(A)=\\mathrm{C}_{%d}^{%d}+\\mathrm{C}_{%d}^{%d}+\\mathrm{C}_{%d}^{%d}=%d$." % (N, d, k, x, k, v, k, m)
    elif kieu == "khong":
        k = r.so(2, 3)
        N = C(d + x + v, k)
        m = N - C(x + v, k)
        de = "Một hộp có $%d$ bi đỏ, $%d$ bi xanh và $%d$ bi vàng. Lấy ngẫu nhiên $%d$ viên bi. Tính xác suất để có ít nhất một viên bi đỏ." % (d, x, v, k)
        lg = "$n(\\Omega)=%d$, $n\\left(\\overline{A}\\right)=\\mathrm{C}_{%d}^{%d}=%d$." % (N, x + v, k, C(x + v, k))
    else:
        n = r.so(10, 30)
        a = r.so(2, 6)
        k = 2
        bo = n // a
        N, m = C(n, 2), C(bo, 2)
        de = "Có $%d$ tấm thẻ đánh số từ $1$ đến $%d$. Rút ngẫu nhiên $2$ thẻ. Tính xác suất để cả hai thẻ đều mang số chia hết cho $%d$." % (n, n, a)
        lg = "$n(\\Omega)=\\mathrm{C}_{%d}^2=%d$; có $%d$ số chia hết cho $%d$, $n(A)=\\mathrm{C}_{%d}^2=%d$." % (n, N, bo, a, bo, m)
    if m == 0:
        raise Lai()
    return tln_p(de, F(m, N), lg)


@dang("0D0-2-6", muc="V", loai="tln", ten="Xác suất liên quan hình học")
def xs_hinh_hoc(r):
    kieu = r.chon(["vuong", "canh", "cheo", "khong_canh", "hcn", "canh2"])
    if kieu in ("vuong", "hcn"):
        n = r.chon([6, 8, 10, 12, 14, 16, 18, 20])
    else:
        n = r.so(5, 20)
    if kieu == "vuong":
        N = C(n, 3)
        m = (n // 2) * (n - 2)
        de = "Chọn ngẫu nhiên $3$ đỉnh của một đa giác đều $%d$ cạnh. Tính xác suất để $3$ đỉnh được chọn tạo thành một tam giác vuông." % n
        lg = "Tam giác vuông khi có một cạnh là đường kính đường tròn ngoại tiếp: $%d$ đường kính, mỗi đường kính ghép với $%d$ đỉnh còn lại. $n(A)=%d$, $n(\\Omega)=\\mathrm{C}_{%d}^3=%d$." % (n // 2, n - 2, m, n, N)
    elif kieu == "hcn":
        N = C(n, 4)
        m = C(n // 2, 2)
        de = "Chọn ngẫu nhiên $4$ đỉnh của một đa giác đều $%d$ cạnh. Tính xác suất để $4$ đỉnh được chọn là bốn đỉnh của một hình chữ nhật." % n
        lg = "Mỗi hình chữ nhật ứng với cách chọn $2$ trong $%d$ đường kính: $n(A)=\\mathrm{C}_{%d}^2=%d$, $n(\\Omega)=\\mathrm{C}_{%d}^4=%d$." % (n // 2, n // 2, m, n, N)
    elif kieu == "canh":
        N = C(n, 3)
        m = n * (n - 4) + n
        de = "Chọn ngẫu nhiên $3$ đỉnh của một đa giác lồi $%d$ cạnh. Tính xác suất để tam giác tạo thành có ít nhất một cạnh là cạnh của đa giác." % n
        lg = "Tam giác có đúng $2$ cạnh của đa giác: $%d$; có đúng một cạnh: $%d\\cdot %d$. $n(A)=%d$, $n(\\Omega)=%d$." % (n, n, n - 4, m, N)
    elif kieu == "khong_canh":
        N = C(n, 3)
        m = N - n * (n - 4) - n
        de = "Chọn ngẫu nhiên $3$ đỉnh của một đa giác lồi $%d$ cạnh. Tính xác suất để tam giác tạo thành không có cạnh nào là cạnh của đa giác." % n
        lg = "Số tam giác có ít nhất một cạnh của đa giác là $%d+%d\\cdot %d$. $n(A)=%d$, $n(\\Omega)=%d$." % (n, n, n - 4, m, N)
    elif kieu == "canh2":
        N = C(n, 2)
        m = n
        de = "Chọn ngẫu nhiên $2$ đỉnh của một đa giác lồi $%d$ cạnh. Tính xác suất để đoạn thẳng nối hai đỉnh đó là một cạnh của đa giác." % n
        lg = "$n(\\Omega)=\\mathrm{C}_{%d}^2=%d$, $n(A)=%d$." % (n, N, m)
    else:
        N = C(n, 2)
        m = n * (n - 3) // 2
        de = "Chọn ngẫu nhiên $2$ đỉnh của một đa giác lồi $%d$ cạnh. Tính xác suất để đoạn thẳng nối hai đỉnh đó là một đường chéo." % n
        lg = "$n(\\Omega)=\\mathrm{C}_{%d}^2=%d$, số đường chéo $%d$." % (n, N, m)
    if m <= 0:
        raise Lai()
    return tln_p(de, F(m, N), lg)


@dang("0D0-2-7", muc="V", loai="tln", ten="Xác suất liên quan việc đếm số")
def xs_dem_so(r):
    ds = sorted(r.chon_k(range(1, 10), r.so(4, 6)) + ([0] if r.dung() else []))
    k = r.so(3, 4) if len(ds) >= 4 else 3
    tat = [t for t in permutations(ds, k) if t[0] != 0]
    dk = r.chon([("là số chẵn", lambda t: t[-1] % 2 == 0), ("là số lẻ", lambda t: t[-1] % 2 == 1), ("chia hết cho $5$", lambda t: t[-1] in (0, 5)),
                 ("có chữ số hàng đơn vị lớn hơn chữ số hàng chục", lambda t: t[-1] > t[-2]), ("có các chữ số tăng dần từ trái sang phải", lambda t: list(t) == sorted(t))])
    m = sum(1 for t in tat if dk[1](t))
    if m == 0:
        raise Lai()
    de = "Gọi $S$ là tập các số tự nhiên có $%d$ chữ số đôi một khác nhau lập từ các chữ số %s. Chọn ngẫu nhiên một số từ $S$. Tính xác suất để số được chọn %s." % (k, ", ".join("$%d$" % x for x in ds), dk[0])
    return tln_p(de, F(m, len(tat)), "$n(\\Omega)=%d$, $n(A)=%d$." % (len(tat), m))


@dang("0D0-2-8", muc="V", loai="tln", ten="Xác suất liên quan bàn tròn, hoán vị lặp")
def xs_ban_tron(r):
    kieu = r.chon(["tron", "tron_khong", "lap"])
    if kieu == "lap":
        a, b = r.so(2, 4), r.so(2, 4)
        N = C(a + b, a)
        m = b + 1 if True else 0
        # a bi đỏ đứng liền nhau
        m = b + 1
        de = "Xếp ngẫu nhiên $%d$ viên bi đỏ giống nhau và $%d$ viên bi xanh giống nhau thành một hàng. Tính xác suất để các viên bi đỏ đứng liền nhau." % (a, b)
        return tln_p(de, F(m, N), "$n(\\Omega)=\\mathrm{C}_{%d}^{%d}=%d$; coi khối bi đỏ là một viên: $n(A)=%d$." % (a + b, a, N, m))
    n = r.so(4, 10)
    x, y = r.chon_k(TEN, 2)
    if kieu == "tron":
        de = "Xếp ngẫu nhiên $%d$ người, trong đó có %s và %s, ngồi quanh một bàn tròn. Tính xác suất để %s và %s ngồi cạnh nhau." % (n, x, y, x, y)
        return tln_p(de, F(2, n - 1), "$n(\\Omega)=(%d-1)!$, $n(A)=2\\cdot(%d-2)!$." % (n, n))
    de = "Xếp ngẫu nhiên $%d$ người, trong đó có %s và %s, ngồi quanh một bàn tròn. Tính xác suất để %s và %s không ngồi cạnh nhau." % (n, x, y, x, y)
    return tln_p(de, 1 - F(2, n - 1), "$P=1-\\dfrac{2\\cdot(%d-2)!}{(%d-1)!}$." % (n, n))


@dang("0D0-2-9", muc="V", loai="tln", ten="Xác suất trong các vấn đề khác")
def xs_khac(r):
    kieu = r.chon(["tracnghiem", "thang_may", "phong", "sinh_nhat"])
    if kieu == "tracnghiem":
        n = r.so(2, 6)
        k = r.so(1, n)
        so = r.chon(["đúng", "ít nhất"])
        m = sum(C(n, j) * 3 ** (n - j) for j in (range(k, n + 1) if so == "ít nhất" else [k]))
        de = "Một học sinh chọn ngẫu nhiên đáp án cho $%d$ câu trắc nghiệm, mỗi câu có $4$ phương án trong đó chỉ có $1$ phương án đúng. Tính xác suất để học sinh làm đúng %s $%d$ câu." % (n, so, k)
        return tln_p(de, F(m, 4 ** n), "$n(\\Omega)=4^%d=%d$, $n(A)=%d$." % (n, 4 ** n, m))
    if kieu == "thang_may":
        t = r.so(3, 10)
        k = r.so(2, min(4, t))
        N = t ** k
        m = math.perm(t, k)
        de = "Có $%d$ người cùng vào thang máy của một toà nhà, mỗi người chọn ngẫu nhiên ra ở một trong $%d$ tầng. Tính xác suất để mỗi người ra ở một tầng khác nhau." % (k, t)
        return tln_p(de, F(m, N), "$n(\\Omega)=%d^%d=%d$, $n(A)=\\mathrm{A}_{%d}^{%d}=%d$." % (t, k, N, t, k, m))
    if kieu == "sinh_nhat":
        k = r.so(2, 4)
        de = "Có $%d$ bạn, mỗi bạn sinh vào một ngày ngẫu nhiên trong tuần (đồng khả năng). Tính xác suất để có ít nhất hai bạn sinh cùng một ngày trong tuần." % k
        m = 7 ** k - math.perm(7, k)
        return tln_p(de, F(m, 7 ** k), "$n(\\Omega)=7^%d$, các bạn sinh khác ngày: $\\mathrm{A}_7^%d$; $n(A)=%d-%d=%d$." % (k, k, 7 ** k, math.perm(7, k), m))
    n = r.so(3, 8)
    k = r.so(2, 4)
    N = n ** k
    m = n
    de = "Có $%d$ bạn, mỗi bạn chọn ngẫu nhiên một trong $%d$ câu lạc bộ để tham gia. Tính xác suất để cả $%d$ bạn chọn cùng một câu lạc bộ." % (k, n, k)
    return tln_p(de, F(m, N), "$n(\\Omega)=%d^%d=%d$, $n(A)=%d$." % (n, k, N, m))
