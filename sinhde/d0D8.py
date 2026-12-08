# -*- coding: utf-8 -*-
"""Chương 0D8 — Đại số tổ hợp: quy tắc đếm, hoán vị, chỉnh hợp, tổ hợp, nhị thức Newton (lớp 10)."""
import math
from itertools import permutations, product
from fractions import Fraction
from kmath_sinh import dang, TN, DS, TLN, Lai, L, T, F, dap_so

C = math.comb
A = math.perm
P = math.factorial


def ds_so(ds):
    return "\\left\\{" + ";".join(map(str, ds)) + "\\right\\}"


def tln(de, kq, lg):
    dap_so(kq)
    return TLN(de, kq, lg)


# ================================================================ BÀI 1 — QUY TẮC CỘNG, QUY TẮC NHÂN
@dang("0D8-1-1", muc="N", loai="tln", ten="Quy tắc cộng")
def qt_cong(r):
    bo = r.chon([("Một trường có", "học sinh tiên tiến khối 10", "học sinh tiên tiến khối 11", "học sinh tiên tiến khối 12", "Chọn một học sinh tiên tiến đi dự hội nghị. Có bao nhiêu cách chọn?"),
                 ("Trên giá sách có", "quyển sách Toán", "quyển sách Văn", "quyển sách Anh (các quyển đôi một khác nhau)", "Có bao nhiêu cách chọn một quyển sách?"),
                 ("Một thực đơn có", "món gà", "món cá", "món chay", "Có bao nhiêu cách chọn một món?"),
                 ("Một hộp có", "bút bi", "bút chì", "bút mực (các bút đôi một khác nhau)", "Có bao nhiêu cách lấy một chiếc bút?")])
    a, b, c = r.so(3, 15), r.so(3, 15), r.so(3, 15)
    ba = r.dung()
    if ba:
        de = "%s $%d$ %s, $%d$ %s và $%d$ %s. %s" % (bo[0], a, bo[1], b, bo[2], c, bo[3], bo[4])
        return tln(de, a + b + c, "Theo quy tắc cộng: $%d+%d+%d=%d$ cách." % (a, b, c, a + b + c))
    de = "%s $%d$ %s và $%d$ %s. %s" % (bo[0], a, bo[1], b, bo[2].split(" (")[0], bo[4])
    return tln(de, a + b, "Theo quy tắc cộng: $%d+%d=%d$ cách." % (a, b, a + b))


@dang("0D8-1-2", muc="N", loai="tln", ten="Quy tắc nhân")
def qt_nhan(r):
    kieu = r.so(0, 2)
    a, b, c = r.so(2, 9), r.so(2, 9), r.so(2, 6)
    if kieu == 0:
        de = "Bạn An có $%d$ chiếc áo, $%d$ chiếc quần và $%d$ đôi giày (đôi một khác nhau). Hỏi An có bao nhiêu cách chọn một bộ gồm một áo, một quần và một đôi giày?" % (a, b, c)
        return tln(de, a * b * c, "Theo quy tắc nhân: $%d\\cdot %d\\cdot %d=%d$." % (a, b, c, a * b * c))
    if kieu == 1:
        de = "Từ thành phố $A$ đến $B$ có $%d$ con đường, từ $B$ đến $C$ có $%d$ con đường. Có bao nhiêu cách đi từ $A$ đến $C$ qua $B$%s?" % (a, b, " rồi quay về $A$ qua $B$" if c > 4 else "")
        kq = a * b * (a * b if c > 4 else 1)
        return tln(de, kq, ("Đi: $%d\\cdot %d$ cách, về: $%d\\cdot %d$ cách. Tổng $%d$." % (a, b, b, a, kq)) if c > 4 else "Theo quy tắc nhân: $%d\\cdot %d=%d$." % (a, b, kq))
    n = r.so(3, 5)
    k = r.so(2, 4)
    de = "Một bài thi trắc nghiệm có $%d$ câu, mỗi câu có $%d$ phương án trả lời. Có bao nhiêu cách chọn đáp án cho cả bài thi?" % (n, k)
    return tln(de, k ** n, "Mỗi câu có $%d$ cách chọn, theo quy tắc nhân có $%d^%d=%d$ cách." % (k, k, n, k ** n))


@dang("0D8-1-3", muc="H", loai="tln", ten="Kết hợp quy tắc cộng và quy tắc nhân")
def cong_nhan(r):
    a, b, c, d = (r.so(2, 6) for _ in range(4))
    e = r.so(1, 4)
    kieu = r.dung()
    if kieu:
        de = ("Từ $A$ đến $B$ có $%d$ con đường, từ $B$ đến $D$ có $%d$ con đường; từ $A$ đến $C$ có $%d$ con đường, từ $C$ đến $D$ có $%d$ con đường; ngoài ra có $%d$ con đường đi thẳng từ $A$ đến $D$. "
              "Có bao nhiêu cách đi từ $A$ đến $D$?") % (a, b, c, d, e)
        kq = a * b + c * d + e
        return tln(de, kq, "Qua $B$: $%d\\cdot %d$; qua $C$: $%d\\cdot %d$; đi thẳng: $%d$. Tổng: $%d$ cách." % (a, b, c, d, e, kq))
    nam, nu = r.so(3, 10), r.so(3, 10)
    de = "Một nhóm có $%d$ nam và $%d$ nữ. Có bao nhiêu cách chọn hai người cùng giới để làm một cặp song ca (không tính thứ tự)?" % (nam, nu)
    kq = C(nam, 2) + C(nu, 2)
    return tln(de, kq, "Chọn hai nam: $\\mathrm{C}_{%d}^2=%d$; hai nữ: $\\mathrm{C}_{%d}^2=%d$. Tổng $%d$ cách." % (nam, C(nam, 2), nu, C(nu, 2), kq))


@dang("0D8-1-4", muc="V", loai="tln", ten="Bài toán dùng quy tắc bù trừ")
def bu_tru(r):
    N = r.so(50, 999)
    a, b = r.chon_k([2, 3, 4, 5, 6, 7, 9], 2)
    l = a * b // math.gcd(a, b)
    hoi = r.dung()
    hop = N // a + N // b - N // l
    kq = hop if hoi else N - hop
    de = "Có bao nhiêu số nguyên dương không vượt quá $%d$ và %s?" % (N, ("chia hết cho $%d$ hoặc $%d$" if hoi else "không chia hết cho $%d$ và không chia hết cho $%d$") % (a, b))
    lg = "Số chia hết cho $%d$: $%d$; cho $%d$: $%d$; cho cả hai (chia hết cho $%d$): $%d$. Số chia hết cho $%d$ hoặc $%d$: $%d$." % (a, N // a, b, N // b, l, N // l, a, b, hop)
    if not hoi:
        lg += " Vậy có $%d-%d=%d$ số." % (N, hop, kq)
    return tln(de, kq, lg)


def tao_chu_so(r):
    co0 = r.dung()
    ds = sorted(r.chon_k(range(1, 10), r.so(4, 6)) + ([0] if co0 else []))
    return ds


@dang("0D8-1-5", muc="H", loai="tln", ten="Đếm số tự nhiên bằng quy tắc nhân")
def dem_so_qt(r):
    ds = tao_chu_so(r)
    k = r.so(2, 4)
    lap = r.dung()
    dk = r.chon(["", "chẵn", "lẻ", "chia hết cho 5"])
    nguon = product(ds, repeat=k) if lap else permutations(ds, k)
    ok = lambda t: t[0] != 0 and (dk == "" or (dk == "chẵn" and t[-1] % 2 == 0) or (dk == "lẻ" and t[-1] % 2 == 1) or (dk == "chia hết cho 5" and t[-1] in (0, 5)))
    kq = sum(1 for t in nguon if ok(t))
    if kq == 0:
        raise Lai()
    de = "Từ các chữ số %s lập được bao nhiêu số tự nhiên %s gồm $%d$ chữ số%s?" % (", ".join("$%d$" % x for x in ds), dk, k, "" if lap else " đôi một khác nhau")
    lg = "Chọn lần lượt từng chữ số (chữ số đầu khác $0$%s) rồi áp dụng quy tắc nhân, ta được $%d$ số." % (", chữ số cuối thoả điều kiện " + dk if dk else "", kq)
    return tln(de.replace("  ", " "), kq, lg)


@dang("0D8-1-6", muc="H", loai="tln", ten="Sơ đồ hình cây")
def so_do_cay(r):
    kieu = r.so(0, 2)
    if kieu == 0:
        n = r.so(3, 5)
        k = r.so(1, n - 1)
        hoi = r.chon(["dung", "it"])
        mat = r.chon(["sấp", "ngửa"])
        kq = C(n, k) if hoi == "dung" else sum(C(n, j) for j in range(k, n + 1))
        de = "Tung một đồng xu $%d$ lần liên tiếp. Dùng sơ đồ hình cây, hãy cho biết có bao nhiêu kết quả có %s $%d$ lần xuất hiện mặt %s?" % (n, "đúng" if hoi == "dung" else "ít nhất", k, mat)
        return tln(de, kq, "Sơ đồ hình cây có $2^%d=%d$ nhánh. Số nhánh có %s $%d$ mặt %s là $%d$." % (n, 2 ** n, "đúng" if hoi == "dung" else "ít nhất", k, mat, kq))
    if kieu == 1:
        s = r.so(3, 11)
        hoi = r.chon(["=", ">", "<", "chan"])
        if hoi == "=":
            kq, mo = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == s), "bằng $%d$" % s
        elif hoi == ">":
            kq, mo = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j > s), "lớn hơn $%d$" % s
        elif hoi == "<":
            kq, mo = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j < s), "nhỏ hơn $%d$" % s
        else:
            kq, mo = 27, "là số chẵn và tích là số chẵn"
            kq = sum(1 for i in range(1, 7) for j in range(1, 7) if (i + j) % 2 == 0 and (i * j) % 2 == 0)
        de = "Gieo hai con xúc xắc cân đối. Dùng sơ đồ hình cây (hoặc bảng), có bao nhiêu kết quả mà tổng số chấm %s?" % mo
        return tln(de, kq, "Liệt kê các cặp $(i;j)$ thoả mãn, được $%d$ kết quả." % kq)
    m = r.so(2, 6)
    so = r.chon(["lớn hơn", "không nhỏ hơn", "nhỏ hơn", "không lớn hơn"])
    mat = r.chon(["sấp", "ngửa"])
    f = {"lớn hơn": lambda x: x > m, "không nhỏ hơn": lambda x: x >= m, "nhỏ hơn": lambda x: x < m, "không lớn hơn": lambda x: x <= m}[so]
    kq = sum(1 for x in range(1, 7) if f(x))
    de = "Gieo một con xúc xắc rồi tung một đồng xu. Có bao nhiêu kết quả mà số chấm xuất hiện %s $%d$ và đồng xu xuất hiện mặt %s?" % (so, m, mat)
    if kq == 0:
        raise Lai()
    return tln(de, kq, "Mỗi số chấm thoả mãn ghép với mặt %s cho một kết quả: $%d$ kết quả." % (mat, kq))


# ================================================================ BÀI 2 — HOÁN VỊ, CHỈNH HỢP, TỔ HỢP
@dang("0D8-2-1", muc="N", loai="tn", ten="Lý thuyết hoán vị, chỉnh hợp, tổ hợp")
def lt_pca(r):
    n = r.so(5, 12)
    k = r.so(2, n - 2)
    bo = [
        ("Số các chỉnh hợp chập $k$ của $n$ phần tử ($1\\le k\\le n$) là", "$\\mathrm{A}_n^k=\\dfrac{n!}{(n-k)!}$",
         ["$\\mathrm{A}_n^k=\\dfrac{n!}{k!(n-k)!}$", "$\\mathrm{A}_n^k=\\dfrac{n!}{k!}$", "$\\mathrm{A}_n^k=n!$", "$\\mathrm{A}_n^k=\\dfrac{(n-k)!}{n!}$"], "Theo công thức số chỉnh hợp."),
        ("Số các tổ hợp chập $k$ của $n$ phần tử ($0\\le k\\le n$) là", "$\\mathrm{C}_n^k=\\dfrac{n!}{k!(n-k)!}$",
         ["$\\mathrm{C}_n^k=\\dfrac{n!}{(n-k)!}$", "$\\mathrm{C}_n^k=\\dfrac{n!}{k!}$", "$\\mathrm{C}_n^k=k!(n-k)!$", "$\\mathrm{C}_n^k=\\dfrac{k!}{n!}$"], "Theo công thức số tổ hợp."),
        ("Số các hoán vị của $n$ phần tử là", "$P_n=n!$", ["$P_n=n$", "$P_n=(n-1)!$", "$P_n=n^2$", "$P_n=2^n$"], "Theo công thức số hoán vị."),
        ("Khẳng định nào sau đây đúng?", "$\\mathrm{C}_{%d}^{%d}=\\mathrm{C}_{%d}^{%d}$" % (n, k, n, n - k),
         ["$\\mathrm{A}_{%d}^{%d}=\\mathrm{C}_{%d}^{%d}$" % (n, k, n, k), "$\\mathrm{C}_{%d}^{%d}=\\mathrm{C}_{%d}^{%d}$" % (n, k, n, k + 1), "$\\mathrm{A}_{%d}^{%d}=\\mathrm{A}_{%d}^{%d}$" % (n, k, n, n - k),
          "$\\mathrm{C}_{%d}^{%d}=k!\\,\\mathrm{A}_{%d}^{%d}$" % (n, k, n, k)], "Tính chất $\\mathrm{C}_n^k=\\mathrm{C}_n^{n-k}$."),
        ("Khẳng định nào sau đây đúng?", "$\\mathrm{A}_{%d}^{%d}=%d!\\cdot\\mathrm{C}_{%d}^{%d}$" % (n, k, k, n, k),
         ["$\\mathrm{C}_{%d}^{%d}=%d!\\cdot\\mathrm{A}_{%d}^{%d}$" % (n, k, k, n, k), "$\\mathrm{A}_{%d}^{%d}=\\mathrm{C}_{%d}^{%d}$" % (n, k, n, k), "$\\mathrm{A}_{%d}^{%d}=%d!\\cdot\\mathrm{C}_{%d}^{%d}$" % (n, k, n, n, k),
          "$\\mathrm{A}_{%d}^{%d}=\\mathrm{P}_{%d}$" % (n, k, k)], "$\\mathrm{A}_n^k=k!\\,\\mathrm{C}_n^k$."),
        ("Khẳng định nào sau đây đúng?", "$\\mathrm{C}_{%d}^{%d}+\\mathrm{C}_{%d}^{%d}=\\mathrm{C}_{%d}^{%d}$" % (n, k - 1, n, k, n + 1, k),
         ["$\\mathrm{C}_{%d}^{%d}+\\mathrm{C}_{%d}^{%d}=\\mathrm{C}_{%d}^{%d}$" % (n, k - 1, n, k, n + 1, k - 1), "$\\mathrm{C}_{%d}^{%d}+\\mathrm{C}_{%d}^{%d}=\\mathrm{C}_{%d}^{%d}$" % (n, k - 1, n, k, n, k + 1),
          "$\\mathrm{C}_{%d}^{%d}+\\mathrm{C}_{%d}^{%d}=\\mathrm{C}_{%d}^{%d}$" % (n, k - 1, n, k, 2 * n, 2 * k - 1), "$\\mathrm{C}_{%d}^{%d}\\cdot\\mathrm{C}_{%d}^{%d}=\\mathrm{C}_{%d}^{%d}$" % (n, k - 1, n, k, n + 1, k)],
         "Hằng đẳng thức Pascal: $\\mathrm{C}_n^{k-1}+\\mathrm{C}_n^k=\\mathrm{C}_{n+1}^k$."),
    ]
    de, dung, sai, lg = r.chon(bo)
    return TN(de, dung, r.tron(sai), lg, bao=False)


@dang("0D8-2-2", muc="H", loai="tln", ten="Biểu thức, phương trình chứa P, A, C")
def bt_pca(r):
    kieu = r.so(0, 4)
    if kieu == 0:
        n = r.so(4, 9)
        k = r.so(2, 3)
        m = r.so(2, 3)
        kq = A(n, k) + C(n + 1, m)
        de = "Tính giá trị biểu thức $\\mathrm{A}_{%d}^{%d}+\\mathrm{C}_{%d}^{%d}$." % (n, k, n + 1, m)
        return tln(de, kq, "$\\mathrm{A}_{%d}^{%d}=%d$, $\\mathrm{C}_{%d}^{%d}=%d$. Tổng bằng $%d$." % (n, k, A(n, k), n + 1, m, C(n + 1, m), kq))
    if kieu == 1:
        n = r.so(4, 40)
        de = "Tìm số tự nhiên $n$ thoả mãn $\\mathrm{C}_n^2=%d$." % C(n, 2)
        return tln(de, n, "$\\dfrac{n(n-1)}{2}=%d\\Leftrightarrow n^2-n-%d=0\\Leftrightarrow n=%d$ (nhận) hoặc $n=%d$ (loại)." % (C(n, 2), 2 * C(n, 2), n, 1 - n))
    if kieu == 2:
        n = r.so(3, 40)
        v = A(n, 2) + 2 * n
        de = "Tìm số tự nhiên $n$ thoả mãn $\\mathrm{A}_n^2+2\\mathrm{C}_n^1=%d$." % v
        return tln(de, n, "$n(n-1)+2n=%d\\Leftrightarrow n^2+n-%d=0\\Leftrightarrow n=%d$ (nhận) hoặc $n=%d$ (loại)." % (v, v, n, -n - 1))
    if kieu == 3:
        n = r.so(3, 40)
        de = "Tìm số tự nhiên $n$ thoả mãn $\\mathrm{A}_n^2=%d$." % A(n, 2)
        return tln(de, n, "$n(n-1)=%d\\Leftrightarrow n=%d$ (vì $n\\ge 2$)." % (A(n, 2), n))
    n = r.so(3, 7)
    k = r.so(1, 3)
    kq = P(n) // P(n - k)
    de = "Tính giá trị biểu thức $\\dfrac{P_{%d}}{P_{%d}}$." % (n, n - k)
    return tln(de, kq, "$\\dfrac{%d!}{%d!}=%d$." % (n, n - k, kq))


@dang("0D8-2-3", muc="H", loai="tln", ten="Đếm số tự nhiên có các chữ số khác nhau")
def dem_so_hv(r):
    ds = tao_chu_so(r)
    k = r.so(3, min(4, len(ds)))
    dk = r.chon(["chẵn", "lẻ", "lớn hơn", "có chữ số", "chia hết cho 5"])
    m = r.chon(ds[1:]) if dk == "có chữ số" else None
    nguong = r.so(2, 7) * 10 ** (k - 1) if dk == "lớn hơn" else None

    def ok(t):
        if t[0] == 0:
            return False
        v = int("".join(map(str, t)))
        return {"chẵn": t[-1] % 2 == 0, "lẻ": t[-1] % 2 == 1, "lớn hơn": v > (nguong or 0), "có chữ số": m in t, "chia hết cho 5": t[-1] in (0, 5)}[dk]

    kq = sum(1 for t in permutations(ds, k) if ok(t))
    if kq == 0:
        raise Lai()
    mo = {"chẵn": "là số chẵn", "lẻ": "là số lẻ", "lớn hơn": "lớn hơn $%s$" % nguong, "có chữ số": "có mặt chữ số $%s$" % m, "chia hết cho 5": "chia hết cho $5$"}[dk]
    de = "Từ các chữ số %s lập được bao nhiêu số tự nhiên có $%d$ chữ số đôi một khác nhau và %s?" % (", ".join("$%d$" % x for x in ds), k, mo)
    lg = "Xét chữ số hàng cao nhất (khác $0$) và các vị trí có điều kiện trước, các vị trí còn lại là chỉnh hợp của các chữ số còn lại. Kết quả: $%d$ số." % kq
    return tln(de, kq, lg)


@dang("0D8-2-4", muc="H", loai="tln", ten="Bài toán chọn người")
def chon_nguoi(r):
    nam, nu = r.so(4, 12), r.so(4, 12)
    k = r.so(3, 5)
    kieu = r.chon(["dung", "it", "ca", "chuc"])
    if kieu == "dung":
        j = r.so(1, k - 1)
        kq = C(nam, j) * C(nu, k - j)
        de = "Một tổ có $%d$ nam và $%d$ nữ. Có bao nhiêu cách chọn $%d$ người trong đó có đúng $%d$ nữ?" % (nam, nu, k, k - j)
        lg = "$\\mathrm{C}_{%d}^{%d}\\cdot\\mathrm{C}_{%d}^{%d}=%d$." % (nam, j, nu, k - j, kq)
    elif kieu == "it":
        kq = C(nam + nu, k) - C(nam, k)
        de = "Một tổ có $%d$ nam và $%d$ nữ. Có bao nhiêu cách chọn $%d$ người trong đó có ít nhất một nữ?" % (nam, nu, k)
        lg = "Lấy số cách chọn tuỳ ý trừ số cách chọn toàn nam: $\\mathrm{C}_{%d}^{%d}-\\mathrm{C}_{%d}^{%d}=%d$." % (nam + nu, k, nam, k, kq)
    elif kieu == "ca":
        kq = C(nam + nu, k) - C(nam, k) - C(nu, k)
        de = "Một tổ có $%d$ nam và $%d$ nữ. Có bao nhiêu cách chọn $%d$ người có cả nam và nữ?" % (nam, nu, k)
        lg = "$\\mathrm{C}_{%d}^{%d}-\\mathrm{C}_{%d}^{%d}-\\mathrm{C}_{%d}^{%d}=%d$." % (nam + nu, k, nam, k, nu, k, kq)
    else:
        n = nam + nu
        kq = A(n, 3)
        de = "Một lớp có $%d$ học sinh. Có bao nhiêu cách chọn ra một lớp trưởng, một lớp phó và một bí thư (không kiêm nhiệm)?" % n
        lg = "Mỗi cách chọn là một chỉnh hợp chập $3$ của $%d$: $\\mathrm{A}_{%d}^3=%d$." % (n, n, kq)
    if len(str(kq)) > 4:
        raise Lai()
    return tln(de, kq, lg)


@dang("0D8-2-5", muc="H", loai="tln", ten="Bài toán chọn đồ vật")
def chon_vat(r):
    d, x, v = r.so(3, 8), r.so(3, 8), r.so(2, 6)
    k = r.so(3, 4)
    kieu = r.chon(["du3", "cung", "khongdo"])
    if kieu == "du3":
        k = 3
        kq = d * x * v
        de = "Một hộp có $%d$ viên bi đỏ, $%d$ viên bi xanh và $%d$ viên bi vàng (các viên bi đôi một khác nhau). Có bao nhiêu cách lấy $3$ viên bi có đủ ba màu?" % (d, x, v)
        lg = "$%d\\cdot %d\\cdot %d=%d$." % (d, x, v, kq)
    elif kieu == "cung":
        kq = C(d, k) + C(x, k) + C(v, k)
        de = "Một hộp có $%d$ viên bi đỏ, $%d$ viên bi xanh và $%d$ viên bi vàng (các viên bi đôi một khác nhau). Có bao nhiêu cách lấy $%d$ viên bi cùng màu?" % (d, x, v, k)
        lg = "$\\mathrm{C}_{%d}^{%d}+\\mathrm{C}_{%d}^{%d}+\\mathrm{C}_{%d}^{%d}=%d$." % (d, k, x, k, v, k, kq)
    else:
        kq = C(x + v, k)
        de = "Một hộp có $%d$ viên bi đỏ, $%d$ viên bi xanh và $%d$ viên bi vàng (các viên bi đôi một khác nhau). Có bao nhiêu cách lấy $%d$ viên bi không có viên màu đỏ?" % (d, x, v, k)
        lg = "Chọn $%d$ viên từ $%d$ viên xanh và vàng: $\\mathrm{C}_{%d}^{%d}=%d$." % (k, x + v, x + v, k, kq)
    if kq == 0 or len(str(kq)) > 4:
        raise Lai()
    return tln(de, kq, lg)


@dang("0D8-2-6", muc="H", loai="tln", ten="Bài toán đếm có yếu tố hình học")
def hinh_hoc(r):
    kieu = r.chon(["tg", "cheo", "hai_dt", "vecto", "hcn"])
    if kieu == "tg":
        n = r.so(6, 20)
        kq = C(n, 3)
        de = "Cho $%d$ điểm phân biệt, trong đó không có ba điểm nào thẳng hàng. Có bao nhiêu tam giác có ba đỉnh lấy từ các điểm đã cho?" % n
        lg = "$\\mathrm{C}_{%d}^3=%d$." % (n, kq)
    elif kieu == "cheo":
        n = r.so(5, 40)
        kq = n * (n - 3) // 2
        de = "Một đa giác lồi có $%d$ cạnh. Đa giác đó có bao nhiêu đường chéo?" % n
        lg = "Số đoạn thẳng nối hai đỉnh là $\\mathrm{C}_{%d}^2=%d$, trừ $%d$ cạnh: $%d$ đường chéo." % (n, C(n, 2), n, kq)
    elif kieu == "hai_dt":
        a, b = r.so(3, 10), r.so(3, 10)
        kq = a * C(b, 2) + b * C(a, 2)
        de = "Trên đường thẳng $d_1$ có $%d$ điểm phân biệt, trên đường thẳng $d_2$ song song với $d_1$ có $%d$ điểm phân biệt. Có bao nhiêu tam giác có đỉnh là các điểm đã cho?" % (a, b)
        lg = "Hai đỉnh trên $d_2$, một đỉnh trên $d_1$: $%d\\cdot\\mathrm{C}_{%d}^2$; hai đỉnh trên $d_1$: $%d\\cdot\\mathrm{C}_{%d}^2$. Tổng $%d$." % (a, b, b, a, kq)
    elif kieu == "vecto":
        n = r.so(4, 15)
        kq = A(n, 2)
        de = "Cho $%d$ điểm phân biệt. Có bao nhiêu vectơ khác vectơ-không có điểm đầu và điểm cuối là các điểm đã cho?" % n
        lg = "Mỗi vectơ ứng với một chỉnh hợp chập $2$: $\\mathrm{A}_{%d}^2=%d$." % (n, kq)
    else:
        a, b = r.so(3, 8), r.so(3, 8)
        kq = C(a, 2) * C(b, 2)
        de = "Cho $%d$ đường thẳng song song cắt $%d$ đường thẳng song song khác (không song song với nhóm trước). Có bao nhiêu hình bình hành được tạo thành?" % (a, b)
        lg = "Chọn $2$ đường mỗi nhóm: $\\mathrm{C}_{%d}^2\\cdot\\mathrm{C}_{%d}^2=%d$." % (a, b, kq)
    if len(str(kq)) > 4:
        raise Lai()
    return tln(de, kq, lg)


@dang("0D8-2-7", muc="H", loai="tln", ten="Bài toán xếp chỗ theo hàng")
def xep_hang(r):
    n = r.so(4, 7)
    x, y = r.chon_k(TEN, 2)
    kieu = r.chon(["canh", "khong", "dau", "xen", "mon", "dau1"])
    if kieu == "canh":
        kq = 2 * P(n - 1)
        de = "Có bao nhiêu cách xếp $%d$ học sinh, trong đó có %s và %s, thành một hàng dọc sao cho %s và %s đứng cạnh nhau?" % (n, x, y, x, y)
        lg = "Coi %s, %s là một khối: $%d!$ cách; đổi chỗ trong khối: $2$ cách. Vậy $2\\cdot %d!=%d$." % (x, y, n - 1, n - 1, kq)
    elif kieu == "khong":
        kq = P(n) - 2 * P(n - 1)
        de = "Có bao nhiêu cách xếp $%d$ học sinh, trong đó có %s và %s, thành một hàng ngang sao cho %s và %s không đứng cạnh nhau?" % (n, x, y, x, y)
        lg = "$%d!-2\\cdot %d!=%d$." % (n, n - 1, kq)
    elif kieu == "dau":
        kq = 2 * P(n - 2)
        de = "Có bao nhiêu cách xếp $%d$ học sinh, trong đó có %s và %s, thành một hàng ngang sao cho %s và %s đứng ở hai đầu hàng?" % (n, x, y, x, y)
        lg = "Xếp hai bạn ở hai đầu: $2$ cách; $%d$ bạn còn lại: $%d!$ cách. Vậy $%d$." % (n - 2, n - 2, kq)
    elif kieu == "dau1":
        kq = P(n - 1)
        de = "Có bao nhiêu cách xếp $%d$ học sinh, trong đó có %s, thành một hàng ngang sao cho %s đứng đầu hàng?" % (n, x, x)
        lg = "Xếp %s ở đầu hàng, $%d$ bạn còn lại có $%d!=%d$ cách." % (x, n - 1, n - 1, kq)
    elif kieu == "mon":
        a, b = r.so(2, 4), r.so(2, 4)
        kq = 2 * P(a) * P(b)
        de = "Có bao nhiêu cách xếp $%d$ quyển sách Toán khác nhau và $%d$ quyển sách Văn khác nhau lên một kệ dài sao cho các sách cùng môn đứng cạnh nhau?" % (a, b)
        lg = "Hai khối sách đổi chỗ: $2$ cách; trong mỗi khối: $%d!$ và $%d!$. Vậy $2\\cdot %d!\\cdot %d!=%d$." % (a, b, a, b, kq)
    else:
        m = r.so(2, 4)
        if r.dung():
            kq = 2 * P(m) ** 2
            de = "Có bao nhiêu cách xếp $%d$ nam và $%d$ nữ thành một hàng ngang sao cho nam, nữ xen kẽ nhau?" % (m, m)
            lg = "Hàng bắt đầu bởi nam hoặc nữ: $2$ cách; xếp nam: $%d!$, nữ: $%d!$. Vậy $2\\cdot(%d!)^2=%d$." % (m, m, m, kq)
        else:
            kq = P(m) * P(m + 1)
            de = "Có bao nhiêu cách xếp $%d$ nam và $%d$ nữ thành một hàng ngang sao cho nam, nữ xen kẽ nhau?" % (m + 1, m)
            lg = "Nam đứng ở hai đầu và xen kẽ: xếp nam $%d!$ cách, nữ $%d!$ cách. Vậy $%d$." % (m + 1, m, kq)
    if len(str(kq)) > 4:
        raise Lai()
    return tln(de, kq, lg)


@dang("0D8-2-8", muc="H", loai="tln", ten="Hoán vị vòng quanh (bàn tròn)")
def ban_tron(r):
    n = r.so(4, 8)
    x, y = r.chon_k(TEN, 2)
    kieu = r.chon(["thuong", "canh", "vochong", "xen", "khong"])
    if kieu == "thuong":
        kq = P(n - 1)
        de = "Có bao nhiêu cách xếp $%d$ người ngồi quanh một bàn tròn (hai cách xếp được coi là như nhau nếu cách này nhận được từ cách kia bằng phép quay)?" % n
        lg = "Số hoán vị vòng quanh của $%d$ phần tử là $(%d-1)!=%d$." % (n, n, kq)
    elif kieu == "canh":
        kq = 2 * P(n - 2)
        de = "Có bao nhiêu cách xếp $%d$ người, trong đó có %s và %s, ngồi quanh một bàn tròn sao cho %s và %s ngồi cạnh nhau (không phân biệt các cách xếp sai khác một phép quay)?" % (n, x, y, x, y)
        lg = "Coi hai bạn là một khối: hoán vị vòng quanh $%d$ phần tử có $%d!$ cách, đổi chỗ trong khối $2$ cách: $%d$." % (n - 1, n - 2, kq)
    elif kieu == "khong":
        kq = P(n - 1) - 2 * P(n - 2)
        de = "Có bao nhiêu cách xếp $%d$ người, trong đó có %s và %s, ngồi quanh một bàn tròn sao cho %s và %s không ngồi cạnh nhau (không phân biệt các cách xếp sai khác một phép quay)?" % (n, x, y, x, y)
        lg = "$(%d-1)!-2\\cdot(%d-2)!=%d$." % (n, n, kq)
    elif kieu == "xen":
        m = r.so(2, 5)
        kq = P(m - 1) * P(m)
        de = "Có bao nhiêu cách xếp $%d$ nam và $%d$ nữ ngồi quanh một bàn tròn sao cho nam, nữ xen kẽ (không phân biệt các cách xếp sai khác một phép quay)?" % (m, m)
        lg = "Xếp nam quanh bàn: $(%d-1)!$ cách; xếp nữ vào $%d$ chỗ xen giữa: $%d!$ cách. Vậy $%d$." % (m, m, m, kq)
    else:
        m = r.so(2, 4)
        kq = P(m - 1) * 2 ** m
        de = "Có bao nhiêu cách xếp $%d$ cặp vợ chồng ngồi quanh một bàn tròn sao cho mỗi cặp vợ chồng đều ngồi cạnh nhau (không phân biệt các cách xếp sai khác một phép quay)?" % m
        lg = "Coi mỗi cặp là một khối: $(%d-1)!$ cách xếp vòng; mỗi cặp đổi chỗ $2$ cách: $%d!\\cdot 2^%d=%d$." % (m, m - 1, m, kq)
    if len(str(kq)) > 4:
        raise Lai()
    return tln(de, kq, lg)


@dang("0D8-2-9", muc="V", loai="tln", ten="Hoán vị lặp")
def hv_lap(r):
    kieu = r.dung()
    if kieu:
        tu = r.chon(["LEVEL", "SEESAW", "TOAN", "HOCHOC", "ANNA", "TATTOO", "COFFEE", "GOOGLE", "ABBA", "PEPPER", "BOOK", "LOTTO", "MAMMA", "PAPAYA", "SEVEN", "TOOTH", "REFER"])
        from collections import Counter
        c = Counter(tu)
        kq = P(len(tu))
        for v in c.values():
            kq //= P(v)
        de = "Có bao nhiêu cách sắp xếp các chữ cái của từ “%s” thành một dãy chữ cái (không cần có nghĩa)?" % tu
        lg = "Số hoán vị lặp: $\\dfrac{%d!}{%s}=%d$." % (len(tu), "\\cdot ".join("%d!" % v for v in c.values() if v > 1) or "1", kq)
        return tln(de, kq, lg)
    a, b, c = r.so(1, 4), r.so(1, 4), r.so(1, 3)
    kq = P(a + b + c) // (P(a) * P(b) * P(c))
    de = "Xếp $%d$ viên bi đỏ giống nhau, $%d$ viên bi xanh giống nhau và $%d$ viên bi vàng giống nhau thành một hàng. Có bao nhiêu cách xếp?" % (a, b, c)
    lg = "$\\dfrac{%d!}{%d!\\,%d!\\,%d!}=%d$." % (a + b + c, a, b, c, kq)
    return tln(de, kq, lg)


# ================================================================ BÀI 3 — NHỊ THỨC NEWTON (n ≤ 5)
def nhi_thuc(a, b, n, bien="x"):
    """Khai triển (a·x + b)^n: danh sách (hệ số, bậc)."""
    return [(C(n, k) * a ** (n - k) * b ** k, n - k) for k in range(n + 1)]


def tex_kt(ds, bien="x"):
    s = ""
    for hs, m in ds:
        if hs == 0:
            continue
        t = bien if m == 1 else ("%s^%d" % (bien, m) if m > 1 else "")
        so = "" if abs(hs) == 1 and t else str(abs(hs))
        s += ("-" if hs < 0 else ("+" if s else "")) + so + t
    return s


@dang("0D8-3-1", muc="N", loai="tn", ten="Lý thuyết nhị thức Newton")
def lt_newton(r):
    n = r.so(4, 5)
    bo = [
        ("Khai triển $(a+b)^%d$ có bao nhiêu số hạng?" % n, "$%d$" % (n + 1), ["$%d$" % n, "$%d$" % (n + 2), "$%d$" % (n - 1), "$%d$" % (2 * n)], "Khai triển $(a+b)^n$ có $n+1$ số hạng."),
        ("Trong khai triển $(a+b)^%d$, số hạng thứ $k+1$ ($0\\le k\\le %d$) là" % (n, n), "$\\mathrm{C}_%d^k a^{%d-k}b^k$" % (n, n),
         ["$\\mathrm{C}_%d^k a^kb^k$" % n, "$\\mathrm{A}_%d^k a^{%d-k}b^k$" % (n, n), "$\\mathrm{C}_%d^{k+1} a^{%d-k}b^k$" % (n, n), "$a^{%d-k}b^k$" % n], "Số hạng tổng quát $T_{k+1}=\\mathrm{C}_n^k a^{n-k}b^k$."),
        ("Tổng các hệ số trong khai triển $(a+b)^%d$ là" % n, "$%d$" % 2 ** n, ["$%d$" % (2 * n), "$%d$" % (n + 1), "$%d$" % (2 ** n - 1), "$%d$" % (n * n)],
         "Cho $a=b=1$: tổng các hệ số là $2^%d=%d$." % (n, 2 ** n)),
        ("Trong khai triển $(a+b)^%d$, khẳng định nào sau đây đúng?" % n, "Các hệ số cách đều hai đầu thì bằng nhau",
         ["Các hệ số đều bằng nhau", "Số mũ của $a$ tăng dần từ $0$ đến $%d$" % n, "Tổng số mũ của $a$ và $b$ trong mỗi số hạng bằng $%d$" % (n + 1), "Hệ số đầu tiên bằng $%d$" % n],
         "Do $\\mathrm{C}_n^k=\\mathrm{C}_n^{n-k}$."),
    ]
    de, dung, sai, lg = r.chon(bo)
    return TN(de, dung, r.tron(sai), lg, bao=False)


@dang("0D8-3-2", muc="N", loai="tn", ten="Khai triển nhị thức Newton")
def khai_trien(r):
    n = r.so(3, 5)
    a = r.chon([1, 1, 2, 3])
    b = r.chon([1, -1, 2, -2, 3])
    ds = nhi_thuc(a, b, n)
    dung = tex_kt(ds)
    sai = [tex_kt([(h * (-1 if m % 2 == 0 and m < n else 1), m) for h, m in ds]), tex_kt([(abs(h), m) for h, m in ds]) if b < 0 else tex_kt([(h if m != n - 1 else h + a, m) for h, m in ds]),
           tex_kt([(a ** m * b ** (n - m), m) for _, m in ds]), tex_kt([(C(n, n - m) * a * b ** (n - m) if m < n else a ** n, m) for _, m in ds])]
    bt = ("%sx" % ("" if a == 1 else a)) + ("+%d" % b if b > 0 else "%d" % b)
    de = "Khai triển nhị thức $(%s)^%d$ ta được" % (bt, n)
    lg = "Theo công thức nhị thức Newton: $(%s)^%d=%s$." % (bt, n, dung)
    return TN(de, dung, [s for s in sai if s != dung] + [tex_kt([(h, m) for h, m in ds][:-1] + [(ds[-1][0] + 1, 0)])], lg)


@dang("0D8-3-3", muc="N", loai="tln", ten="Hệ số trong khai triển dùng tam giác Pascal")
def pascal(r):
    n = r.so(4, 10)
    k = r.so(1, n - 1)
    hang = [C(n, j) for j in range(n + 1)]
    if r.dung():
        de = "Dựa vào tam giác Pascal, tìm hệ số của số hạng thứ $%d$ (theo luỹ thừa giảm dần của $a$) trong khai triển $(a+b)^{%d}$." % (k + 1, n)
        kq = C(n, k)
        lg = "Dòng $%d$ của tam giác Pascal: $%s$. Số hạng thứ $%d$ có hệ số $%d$." % (n, ";\\ ".join(map(str, hang)), k + 1, kq)
    else:
        de = "Dựa vào tam giác Pascal, tìm hệ số của $a^{%d}b^{%d}$ trong khai triển $(a+b)^{%d}$." % (n - k, k, n)
        kq = C(n, k)
        lg = "Dòng $%d$ của tam giác Pascal: $%s$. Hệ số của $a^{%d}b^{%d}$ là $%d$." % (n, ";\\ ".join(map(str, hang)), n - k, k, kq)
    return tln(de, kq, lg)


@dang("0D8-3-4", muc="H", loai="tln", ten="Tìm hệ số, số hạng trong khai triển")
def he_so(r):
    n = r.so(4, 5)
    a = r.chon([1, 2, 3])
    b = r.chon([1, -1, 2, -2, 3, -3])
    m = r.so(1, n - 1)
    k = n - m
    hs = C(n, k) * a ** m * b ** k
    bt = ("%sx" % ("" if a == 1 else a)) + ("+%d" % b if b > 0 else "%d" % b)
    if r.dung(0.3):
        c = r.so(1, 4)
        de = "Tìm số hạng không chứa $x$ trong khai triển $\\left(x+\\dfrac{%d}{x}\\right)^4$." % c
        kq = C(4, 2) * c ** 2
        return tln(de, kq, "$T_{k+1}=\\mathrm{C}_4^k x^{4-k}\\left(\\dfrac{%d}{x}\\right)^k=\\mathrm{C}_4^k %d^k x^{4-2k}$. Không chứa $x$ khi $k=2$: $\\mathrm{C}_4^2\\cdot %d^2=%d$." % (c, c, c, kq))
    xm = "x" if m == 1 else "x^%d" % m
    ax = ("x" if a == 1 else "(%dx)" % a) + ("" if m == 1 else "^%d" % m)
    de = "Tìm hệ số của $%s$ trong khai triển $(%s)^%d$." % (xm, bt, n)
    lg = "Số hạng chứa $%s$ là $\\mathrm{C}_%d^%d%s\\cdot%s^%d$, hệ số $%d$." % (xm, n, k, ax, ("(%d)" % b) if b < 0 else str(b), k, hs)
    return tln(de, hs, lg)


@dang("0D8-3-5", muc="V", loai="tln", ten="Tính tổng nhờ khai triển nhị thức Newton")
def tong_newton(r):
    n = r.so(3, 5)
    a = r.chon([1, 1, 2, 3])
    t = r.chon([1, 2, 3, -1, -2])
    kq = (a + t) ** n
    s = ""
    for k in range(n + 1):
        h = a ** (n - k) * abs(t) ** k
        dau = "-" if t < 0 and k % 2 == 1 else ("+" if k else "")
        s += dau + ("" if h == 1 else str(h)) + "\\mathrm{C}_%d^%d" % (n, k)
    de = "Tính tổng $S=%s$." % s
    lg = "Ta có $(%s)^%d=\\sum_{k=0}^{%d}\\mathrm{C}_%d^k\\cdot %s^{%d-k}\\cdot(%d)^k$, suy ra $S=(%d%s)^%d=%d$." % (
        "%d+%s" % (a, t) if t > 0 else "%d%d" % (a, t), n, n, n, a, n, t, a, "+%d" % t if t > 0 else "%d" % t, n, kq)
    return tln(de, kq, lg)


@dang("0D8-3-6", muc="V", loai="tln", ten="Toán tổ hợp dùng nhị thức Newton")
def to_hop_newton(r):
    kieu = r.so(0, 2)
    if kieu == 0:
        n = r.so(3, 5)
        a, b = r.chon([(2, -1), (1, -2), (3, -1), (1, 2), (2, 1), (3, -2), (2, 3), (1, -3), (3, 1)])
        kq = (a + b) ** n
        de = "Tính tổng các hệ số trong khai triển $(%sx%s)^%d$." % ("" if a == 1 else a, "+%d" % b if b > 0 else "%d" % b, n)
        return tln(de, kq, "Tổng các hệ số bằng giá trị của biểu thức tại $x=1$: $(%d%s)^%d=%d$." % (a, "+%d" % b if b > 0 else "%d" % b, n, kq))
    n = r.so(4, 12)
    if kieu == 1:
        kq = 2 ** n - 1 - n
        de = "Một tập hợp có $%d$ phần tử. Có bao nhiêu tập con có ít nhất hai phần tử?" % n
        lg = "Tổng số tập con: $\\mathrm{C}_{%d}^0+\\mathrm{C}_{%d}^1+\\cdots+\\mathrm{C}_{%d}^{%d}=2^{%d}=%d$; trừ tập rỗng và $%d$ tập một phần tử: $%d$." % (n, n, n, n, n, 2 ** n, n, kq)
        return tln(de, kq, lg)
    kq = 2 ** (n - 1)
    de = "Một tập hợp có $%d$ phần tử. Có bao nhiêu tập con có số phần tử chẵn (kể cả tập rỗng)?" % n
    lg = "Từ $(1+1)^{%d}$ và $(1-1)^{%d}$ suy ra tổng các $\\mathrm{C}_{%d}^k$ với $k$ chẵn bằng $2^{%d}=%d$." % (n, n, n, n - 1, kq)
    return tln(de, kq, lg)


TEN = ["An", "Bình", "Cường", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Quân", "Thảo", "Vy"]
