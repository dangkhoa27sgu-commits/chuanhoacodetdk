# -*- coding: utf-8 -*-
"""Chương 0D6 — Thống kê: số gần đúng, sai số; mô tả dữ liệu; số đặc trưng (mẫu số liệu không ghép nhóm, lớp 10)."""
import math
from fractions import Fraction
from kmath_sinh import dang, TN, DS, TLN, Lai, L, T, F, tp, dap_so


def ly_thuyet(r, bo):
    de, dung, sai, lg = r.chon(bo)
    return TN(de, dung, r.tron(sai), lg, bao=False)


def so_vn(n):
    """1234567 → 1\\,234\\,567"""
    s = str(abs(int(n)))
    nhom = []
    while s:
        nhom.insert(0, s[-3:])
        s = s[:-3]
    return ("-" if n < 0 else "") + "\\,".join(nhom)


def trung_vi(ds):
    ds = sorted(ds)
    n = len(ds)
    return Fraction(ds[n // 2]) if n % 2 else Fraction(ds[n // 2 - 1] + ds[n // 2], 2)


def tu_phan_vi(ds):
    ds = sorted(ds)
    n = len(ds)
    duoi, tren = ds[: n // 2], ds[(n + 1) // 2:]
    return trung_vi(duoi), trung_vi(ds), trung_vi(tren)


def day_tex(ds):
    return ";\\ ".join(L(x) for x in ds)


def mau_so_lieu(r, n=None, a=1, b=20):
    n = n or r.so(7, 12)
    return [r.so(a, b) for _ in range(n)]


def bang_tan_so(xs, ns, ten_x="Giá trị ($x$)", ten_n="Tần số ($n$)"):
    cot = "|c|" + "c|" * len(xs)
    return ("\\begin{center}\n\\begin{tabular}{%s}\n\\hline\n%s & %s \\\\\n\\hline\n%s & %s \\\\\n\\hline\n\\end{tabular}\n\\end{center}") % (
        cot, ten_x, " & ".join("$%s$" % L(x) for x in xs), ten_n, " & ".join("$%d$" % k for k in ns))


def bieu_do_cot(nhan, gt, don_vi=""):
    m = max(gt)
    k = 3.0 / m
    s = ["\\begin{tikzpicture}[font=\\footnotesize,>=stealth]",
         "\\draw[->] (0,0)--(%g,0);" % (len(gt) * 1.1 + 0.4), "\\draw[->] (0,0)--(0,3.6) node[above]{%s};" % don_vi]
    for i, (t, v) in enumerate(zip(nhan, gt)):
        x = 0.4 + i * 1.1
        s.append("\\fill[gray!50] (%g,0) rectangle (%g,%g);" % (x, x + 0.6, v * k))
        s.append("\\draw (%g,%g) node[above]{$%s$};" % (x + 0.3, v * k, L(v)))
        s.append("\\draw (%g,0) node[below]{%s};" % (x + 0.3, t))
    s.append("\\end{tikzpicture}")
    return "\\begin{center}\n" + "\n".join(s) + "\n\\end{center}"


# ================================================================ BÀI 1 — SỐ GẦN ĐÚNG, SAI SỐ
HANG = [(-3, "hàng phần nghìn"), (-2, "hàng phần trăm"), (-1, "hàng phần mười"), (0, "hàng đơn vị"), (1, "hàng chục"), (2, "hàng trăm"), (3, "hàng nghìn"), (4, "hàng chục nghìn")]


def quy_tron(x, k):
    """Làm tròn x (Fraction) đến hàng 10^k (nửa lên)."""
    q = Fraction(10) ** k
    v = x / q
    n = math.floor(v + Fraction(1, 2))
    return n * q


def vn(x, k=None):
    x = Fraction(x)
    if x.denominator == 1:
        return so_vn(int(x))
    return tp(x, max(0, -k) if k is not None else None)


@dang("0D6-1-1", muc="H", loai="tln", ten="Sai số tuyệt đối, sai số tương đối")
def sai_so(r):
    kieu = r.so(0, 2)
    if kieu == 0:
        a = r.so(100, 999)
        d = r.chon([F(1, 10), F(2, 10), F(5, 10), 1, 2])
        de = T(r"Kết quả đo chiều dài một cây cầu được ghi là $@a\pm @d$ (m). Tính sai số tương đối của phép đo (\textit{đơn vị: phần nghìn, làm tròn kết quả đến hàng phần trăm}).",
               a=a, d=tp(d))
        v = Fraction(d) / a * 1000
        lg = T(r"$\delta_a\le\dfrac{d}{|a|}=\dfrac{@d}{@a}\approx @k$ phần nghìn.", d=tp(d), a=a, k=tp(v, 2))
        return TLN(de, v, lg, n=2)
    if kieu == 1:
        so, gd, ten = r.chon([(math.sqrt(2), F(141, 100), "\\sqrt{2}"), (math.sqrt(3), F(173, 100), "\\sqrt{3}"), (math.pi, F(314, 100), "\\pi"),
                              (math.sqrt(5), F(224, 100), "\\sqrt{5}"), (math.sqrt(7), F(265, 100), "\\sqrt{7}")])
        de = T(r"Lấy $@t\approx @g$. Tính sai số tuyệt đối của số gần đúng này (\textit{đơn vị: phần nghìn, làm tròn kết quả đến hàng phần mười}).", t=ten, g=tp(gd))
        v = abs(so - float(gd)) * 1000
        lg = T(r"$\Delta=\left|@t-@g\right|\approx @k$ phần nghìn.", t=ten, g=tp(gd), k=tp(v, 1))
        return TLN(de, v, lg, n=1)
    d = r.so(2, 9)
    a = r.so(20, 99) * 10
    de = T(r"Một vận động viên chạy hết quãng đường trong thời gian $t=@a\pm @d$ (giây). Sai số tương đối tối đa của phép đo là bao nhiêu phần trăm (\textit{làm tròn kết quả đến hàng phần trăm})?", a=a, d=d)
    v = Fraction(d, a) * 100
    lg = T(r"$\delta\le\dfrac{@d}{@a}\cdot 100\%\approx @k\%$.", d=d, a=a, k=tp(v, 2))
    return TLN(de, v, lg, n=2)


@dang("0D6-1-2", muc="N", loai="tn", ten="Độ chính xác của số gần đúng")
def do_chinh_xac(r):
    a = r.so(100, 999) + F(r.so(0, 9), 10)
    d = r.chon([F(1, 10), F(2, 10), F(3, 10), F(5, 10)])
    kieu = r.dung()
    if kieu:
        de = T(r"Chiều dài của một mảnh đất được đo là $\overline{a}=@a\text{ m}\pm @d\text{ m}$. Khẳng định nào sau đây đúng?", a=tp(a), d=tp(d))
        dung = "Chiều dài đúng $a$ thoả mãn $%s\\le a\\le %s$" % (tp(a - d), tp(a + d))
        sai = ["Chiều dài đúng $a$ thoả mãn $%s\\le a\\le %s$" % (tp(a - 2 * d), tp(a + 2 * d)), "Chiều dài đúng $a$ thoả mãn $%s\\le a\\le %s$" % (tp(a), tp(a + d)),
               "Chiều dài đúng $a=%s$" % tp(a), "Chiều dài đúng $a$ thoả mãn $%s\\le a\\le %s$" % (tp(a - d), tp(a))]
        lg = T(r"$a=\overline{a}\pm d$ nghĩa là $\overline{a}-d\le a\le\overline{a}+d$, tức $@p\le a\le @q$.", p=tp(a - d), q=tp(a + d))
        return TN(de, dung, sai, lg, bao=False)
    lo, hi = a - d, a + d
    de = T(r"Biết số đúng $a$ thoả mãn $@p\le a\le @q$. Lấy số gần đúng $\overline{a}=@m$ thì độ chính xác $d$ của nó là", p=tp(lo), q=tp(hi), m=tp(a))
    return TN(de, "d=" + tp(d), ["d=" + tp(x) for x in (2 * d, d / 2, hi - lo + 0 if False else hi - lo, F(1, 100))], T(r"$d=@q-@m=@d$.", q=tp(hi), m=tp(a), d=tp(d)))


@dang("0D6-1-3", muc="N", loai="tn", ten="Quy tròn số gần đúng")
def lam_tron(r):
    k, ten = r.chon(HANG[:7])
    if k >= 1:
        x = Fraction(r.so(10 ** (k + 2), 10 ** (k + 4)))
    else:
        x = Fraction(r.so(10 ** (2 - k), 10 ** (4 - k)), 10 ** (1 - k)) if k < 0 else Fraction(r.so(1000, 99999), 100)
    q = quy_tron(x, k)
    if q == x:
        raise Lai()
    kk = max(0, -k)
    f = lambda v: so_vn(int(v)) if Fraction(v).denominator == 1 and kk == 0 else tp(v, kk)
    dung = f(q)
    sai = [f(q + Fraction(10) ** k * s) for s in (-1, 1)] + [f(quy_tron(x, k + 1)), f(quy_tron(x, k - 1)) if k - 1 >= -3 else f(q + 2 * Fraction(10) ** k)]
    de = T(r"Quy tròn số $@x$ đến @h ta được số", x=vn(x), h=ten)
    lg = T(r"Chữ số ngay sau @h quyết định làm tròn lên hay xuống. Kết quả: $@q$.", h=ten, q=dung)
    return TN(de, dung, r.tron(sai), lg)


@dang("0D6-1-4", muc="H", loai="tn", ten="Viết số quy tròn của số gần đúng biết độ chính xác")
def quy_tron_d(r):
    j = r.so(1, 3)
    d = r.so(1, 9) * 10 ** (j - 1) * r.chon([1, 1, 3])
    d = min(d, 9 * 10 ** (j - 1)) if d >= 10 ** j else d
    k = len(str(d))  # d < 10^k ⇒ quy tròn đến hàng 10^k
    a = r.so(10 ** (k + 3), 10 ** (k + 5))
    q = quy_tron(Fraction(a), k)
    ten = dict(HANG)[k]
    dung = so_vn(int(q))
    sai = [so_vn(int(quy_tron(Fraction(a), k - 1))), so_vn(int(quy_tron(Fraction(a), k + 1))), so_vn(int(q + 10 ** k)), so_vn(int(q - 10 ** k))]
    de = T(r"Cho số gần đúng $a=@a$ với độ chính xác $d=@d$. Số quy tròn của $a$ là", a=so_vn(a), d=so_vn(d))
    lg = T(r"Vì $@p\le d=@d<@q$ nên ta quy tròn $a$ đến @t: $@k$.", p=so_vn(10 ** (k - 1)), d=so_vn(d), q=so_vn(10 ** k), t=ten, k=dung)
    return TN(de, dung, r.tron(sai), lg)


# ================================================================ BÀI 2 — BẢNG, BIỂU ĐỒ
@dang("0D6-2-1", muc="N", loai="tln", ten="Đọc bảng số liệu")
def doc_bang(r):
    xs = sorted(r.chon_k(range(4, 11), 5))
    ns = [r.so(1, 12) for _ in xs]
    hoi = r.chon(["tong", "it", "nhieu", "tb_tren"])
    ten = r.chon(["Điểm kiểm tra", "Số giờ tự học", "Cỡ giày"])
    bang = bang_tan_so(xs, ns, ten, "Số học sinh")
    if hoi == "tong":
        kq, q = sum(ns), "Lớp có bao nhiêu học sinh?"
        lg = "Cộng các tần số: $" + "+".join(map(str, ns)) + "=%d$." % kq
    elif hoi == "it":
        m = r.chon(xs[1:4])
        kq, q = sum(n for x, n in zip(xs, ns) if x < m), "Có bao nhiêu học sinh có giá trị nhỏ hơn $%d$?" % m
        lg = "Cộng tần số của các giá trị nhỏ hơn $%d$: $%d$." % (m, kq)
    elif hoi == "nhieu":
        m = r.chon(xs[1:4])
        kq, q = sum(n for x, n in zip(xs, ns) if x >= m), "Có bao nhiêu học sinh có giá trị không nhỏ hơn $%d$?" % m
        lg = "Cộng tần số của các giá trị từ $%d$ trở lên: $%d$." % (m, kq)
    else:
        kq = ns[xs.index(max(xs))] + ns[xs.index(min(xs))]
        q = "Tổng số học sinh có giá trị lớn nhất và nhỏ nhất là bao nhiêu?"
        lg = "$%d+%d=%d$." % (ns[xs.index(max(xs))], ns[xs.index(min(xs))], kq)
    de = T(r"Thống kê @t của học sinh một lớp được cho trong bảng sau:@b @q", t=ten.lower(), b="\n" + bang + "\n", q=q)
    return TLN(de, kq, lg)


@dang("0D6-2-2", muc="H", loai="tln", ten="Đọc biểu đồ cột")
def doc_bieu_do(r):
    nhan = r.chon([["T2", "T3", "T4", "T5", "T6"], ["10A1", "10A2", "10A3", "10A4"], ["2020", "2021", "2022", "2023", "2024"]])
    gt = [r.so(5, 40) for _ in nhan]
    hoi = r.chon(["tong", "hieu", "tb"])
    bd = bieu_do_cot(nhan, gt)
    i, j = r.chon_k(range(len(nhan)), 2)
    if hoi == "tong":
        kq, q = sum(gt), "Tổng các số liệu trên biểu đồ là bao nhiêu?"
        lg = "$" + "+".join(map(str, gt)) + "=%d$." % kq
    elif hoi == "hieu":
        kq, q = abs(gt[i] - gt[j]), "Chênh lệch giữa số liệu của %s và %s là bao nhiêu?" % (nhan[i], nhan[j])
        lg = "$|%d-%d|=%d$." % (gt[i], gt[j], kq)
    else:
        kq = Fraction(sum(gt), len(gt))
        q = "Số trung bình của các số liệu trên biểu đồ là bao nhiêu (\\textit{làm tròn kết quả đến hàng phần mười})?"
        lg = "$\\overline{x}=\\dfrac{%s}{%d}\\approx %s$." % ("+".join(map(str, gt)), len(gt), tp(kq, 1))
        return TLN("Cho biểu đồ cột sau:" + bd + q, kq, lg, n=1)
    return TLN("Cho biểu đồ cột sau:" + bd + q, kq, lg)


@dang("0D6-2-3", muc="H", loai="tn", ten="Phát hiện số liệu bất thường trên bảng")
def bat_thuong_bang(r):
    kieu = r.dung()
    if kieu:
        ten = r.chon_k(["An", "Bình", "Chi", "Dũng", "Hà", "Khánh", "Lan", "Minh"], 5)
        diem = [F(r.so(10, 20), 2) for _ in ten]
        i = r.so(0, 4)
        diem[i] = r.chon([F(r.so(21, 30), 2), F(-r.so(1, 6), 2)])
        bang = "\\begin{center}\\begin{tabular}{|c|" + "c|" * 5 + "}\\hline Học sinh & " + " & ".join(ten) + "\\\\\\hline Điểm & " + " & ".join("$%s$" % tp(x) for x in diem) + "\\\\\\hline\\end{tabular}\\end{center}"
        de = "Điểm kiểm tra môn Toán (thang điểm $10$) của năm học sinh được ghi lại trong bảng sau:" + bang + "Số liệu nào sau đây không hợp lí?"
        dung = "Điểm của bạn %s" % ten[i]
        sai = ["Điểm của bạn %s" % t for t in ten if t != ten[i]]
        lg = "Điểm theo thang $10$ phải nằm trong đoạn $[0;10]$; điểm $%s$ của bạn %s không hợp lí." % (tp(diem[i]), ten[i])
        return TN(de, dung, sai, lg, bao=False)
    nhom = ["Giỏi", "Khá", "Trung bình", "Yếu"]
    ns = [r.so(3, 15) for _ in nhom]
    tong = sum(ns) + r.chon([-3, -2, -1, 1, 2, 3])
    bang = "\\begin{center}\\begin{tabular}{|c|c|c|c|c|c|}\\hline Xếp loại & " + " & ".join(nhom) + " & Tổng\\\\\\hline Số học sinh & " + " & ".join("$%d$" % n for n in ns) + " & $%d$\\\\\\hline\\end{tabular}\\end{center}" % tong
    de = "Kết quả xếp loại học lực của một lớp được ghi trong bảng sau:" + bang + "Khẳng định nào sau đây đúng?"
    dung = "Cột Tổng bị ghi sai, tổng đúng là $%d$" % sum(ns)
    sai = ["Bảng số liệu không có sai sót", "Cột Tổng bị ghi sai, tổng đúng là $%d$" % (sum(ns) + r.chon([4, 5])), "Số học sinh xếp loại Giỏi bị ghi sai",
           "Cột Tổng bị ghi sai, tổng đúng là $%d$" % (tong + 10)]
    lg = "$%s=%d\\ne %d$ nên cột Tổng ghi sai." % ("+".join(map(str, ns)), sum(ns), tong)
    return TN(de, dung, sai, lg, bao=False)


@dang("0D6-2-4", muc="H", loai="tln", ten="Số liệu bất thường trên biểu đồ")
def bat_thuong_bd(r):
    ten = r.chon([["Toán", "Văn", "Anh", "Khác"], ["Bóng đá", "Cầu lông", "Bơi", "Cờ vua"], ["Xe buýt", "Xe đạp", "Đi bộ", "Xe máy"]])
    p = [r.so(10, 40) for _ in range(3)]
    if sum(p) >= 95:
        raise Lai()
    thieu = 100 - sum(p)
    hien = thieu + r.chon([-6, -4, 4, 6, 10])
    kieu = r.dung()
    mo = "Một biểu đồ hình quạt tròn biểu diễn tỉ lệ (phần trăm) lựa chọn của học sinh một trường ghi các tỉ lệ: " + ", ".join("%s $%d\\%%$" % (t, v) for t, v in zip(ten, p + [hien])) + "."
    if kieu:
        de = mo + " Biết ba tỉ lệ đầu đúng. Tỉ lệ đúng của nhóm “%s” là bao nhiêu phần trăm?" % ten[3]
        lg = "Tổng các tỉ lệ phải bằng $100\\%%$ nên tỉ lệ nhóm “%s” là $100-%d-%d-%d=%d$ (\\%%)." % (ten[3], p[0], p[1], p[2], thieu)
        return TLN(de, thieu, lg)
    de = mo + " Tổng các tỉ lệ ghi trên biểu đồ là bao nhiêu phần trăm?"
    return TLN(de, sum(p) + hien, "$%d+%d+%d+%d=%d$ (\\%%) $\\ne 100\\%%$ nên biểu đồ có số liệu không chính xác." % (p[0], p[1], p[2], hien, sum(p) + hien))


# ================================================================ BÀI 3 — SỐ ĐẶC TRƯNG ĐO XU THẾ TRUNG TÂM
@dang("0D6-3-1", muc="N", loai="tn", ten="Lý thuyết số trung bình, trung vị, mốt, tứ phân vị")
def lt_trung_tam(r):
    bo = [
        ("Cho mẫu số liệu $x_1, x_2, \\ldots, x_n$. Số trung bình của mẫu là", "$\\overline{x}=\\dfrac{x_1+x_2+\\cdots+x_n}{n}$",
         ["$\\overline{x}=x_1+x_2+\\cdots+x_n$", "$\\overline{x}=\\dfrac{x_1+x_n}{2}$", "$\\overline{x}=\\dfrac{x_1+x_2+\\cdots+x_n}{n-1}$", "$\\overline{x}=\\dfrac{n}{x_1+x_2+\\cdots+x_n}$"],
         "Theo định nghĩa số trung bình."),
        ("Mốt của mẫu số liệu là", "giá trị có tần số lớn nhất", ["giá trị lớn nhất của mẫu", "giá trị đứng giữa mẫu", "số trung bình của mẫu", "giá trị nhỏ nhất của mẫu"],
         "Mốt là giá trị xuất hiện với tần số lớn nhất."),
        ("Sắp xếp mẫu số liệu $n$ giá trị theo thứ tự không giảm, với $n$ lẻ thì trung vị là", "giá trị ở vị trí thứ $\\dfrac{n+1}{2}$",
         ["giá trị ở vị trí thứ $\\dfrac{n}{2}$", "trung bình cộng của hai giá trị chính giữa", "giá trị có tần số lớn nhất", "giá trị ở vị trí thứ $\\dfrac{n-1}{2}$"],
         "Với $n$ lẻ, trung vị là giá trị chính giữa, ở vị trí $\\dfrac{n+1}{2}$."),
        ("Sắp xếp mẫu số liệu $n$ giá trị theo thứ tự không giảm, với $n$ chẵn thì trung vị là", "trung bình cộng của hai giá trị ở vị trí $\\dfrac{n}{2}$ và $\\dfrac{n}{2}+1$",
         ["giá trị ở vị trí thứ $\\dfrac{n}{2}$", "giá trị ở vị trí thứ $\\dfrac{n}{2}+1$", "trung bình cộng của giá trị lớn nhất và nhỏ nhất", "giá trị có tần số lớn nhất"],
         "Với $n$ chẵn, trung vị là trung bình cộng của hai giá trị chính giữa."),
        ("Khẳng định nào sau đây đúng về tứ phân vị $Q_1$, $Q_2$, $Q_3$ của một mẫu số liệu?", "$Q_2$ là trung vị của mẫu số liệu",
         ["$Q_2$ là số trung bình của mẫu số liệu", "$Q_1$ là giá trị nhỏ nhất của mẫu", "$Q_3$ là giá trị lớn nhất của mẫu", "$Q_1+Q_3=2Q_2$ với mọi mẫu số liệu"],
         "Tứ phân vị thứ hai chính là trung vị."),
        ("Số đặc trưng nào sau đây \\textbf{không} chịu ảnh hưởng bởi giá trị quá lớn hoặc quá nhỏ của mẫu?", "Trung vị",
         ["Số trung bình", "Khoảng biến thiên", "Phương sai", "Độ lệch chuẩn"], "Trung vị chỉ phụ thuộc vào vị trí giữa nên ít bị ảnh hưởng bởi giá trị bất thường."),
        ("Một mẫu số liệu có thể có", "nhiều mốt", ["chỉ đúng một mốt", "nhiều số trung bình", "nhiều trung vị", "không có số trung bình"], "Có thể có nhiều giá trị cùng có tần số lớn nhất."),
    ]
    return ly_thuyet(r, bo)


@dang("0D6-3-2", muc="N", loai="tln", ten="Số trung bình của mẫu số liệu")
def so_tb(r):
    if r.dung():
        ds = mau_so_lieu(r, r.so(6, 10), 1, 30)
        tb = Fraction(sum(ds), len(ds))
        de = T(r"Cho mẫu số liệu: $@d$. Tính số trung bình của mẫu số liệu@l.", d=day_tex(ds), l="" if (tb * 10).denominator == 1 else r" (\textit{làm tròn kết quả đến hàng phần mười})")
        lg = T(r"$\overline{x}=\dfrac{@t}{@n}@g$.", t=sum(ds), n=len(ds), g=("=" + tp(tb)) if (tb * 10).denominator == 1 else "\\approx " + tp(tb, 1))
        return TLN(de, tb, lg, n=None if (tb * 10).denominator == 1 else 1)
    xs = sorted(r.chon_k(range(4, 11), 5))
    ns = [r.so(1, 10) for _ in xs]
    tb = Fraction(sum(x * n for x, n in zip(xs, ns)), sum(ns))
    de = "Điểm kiểm tra của một nhóm học sinh được cho trong bảng tần số sau:" + bang_tan_so(xs, ns, "Điểm", "Số học sinh") + \
         "Tính điểm trung bình của nhóm học sinh (\\textit{làm tròn kết quả đến hàng phần trăm})."
    lg = T(r"$\overline{x}=\dfrac{@t}{@n}\approx @k$.", t=sum(x * n for x, n in zip(xs, ns)), n=sum(ns), k=tp(tb, 2))
    return TLN(de, tb, lg, n=2)


@dang("0D6-3-3", muc="N", loai="tln", ten="Trung vị của mẫu số liệu")
def trung_vi_tln(r):
    ds = mau_so_lieu(r, r.so(7, 12), 1, 40)
    m = trung_vi(ds)
    de = T(r"Tìm trung vị của mẫu số liệu: $@d$.", d=day_tex(ds))
    lg = T(r"Sắp xếp theo thứ tự không giảm: $@s$ ($n=@n$). Trung vị $M_e=@m$.", s=day_tex(sorted(ds)), n=len(ds), m=tp(m))
    return TLN(de, m, lg)


@dang("0D6-3-4", muc="H", loai="tln", ten="Tứ phân vị của mẫu số liệu")
def tu_phan_vi_tln(r):
    ds = mau_so_lieu(r, r.so(8, 13), 1, 50)
    q1, q2, q3 = tu_phan_vi(ds)
    hoi = r.chon([1, 3, 0])
    tri = {1: q1, 3: q3, 0: q3 - q1}[hoi]
    ten = {1: "tứ phân vị thứ nhất $Q_1$", 3: "tứ phân vị thứ ba $Q_3$", 0: "$Q_3-Q_1$"}[hoi]
    de = T(r"Cho mẫu số liệu: $@d$. Tính @t.", d=day_tex(ds), t=ten)
    lg = T(r"Sắp xếp: $@s$. Trung vị $Q_2=@b$; $Q_1$ là trung vị của nửa dưới: $Q_1=@a$; $Q_3$ là trung vị của nửa trên: $Q_3=@c$.", s=day_tex(sorted(ds)), b=tp(q2), a=tp(q1), c=tp(q3))
    return TLN(de, tri, lg)


@dang("0D6-3-5", muc="N", loai="tn", ten="Mốt của mẫu số liệu")
def mot(r):
    xs = sorted(r.chon_k(range(35, 45), 5))
    ns = r.chon_k(range(2, 15), 5)
    M = xs[ns.index(max(ns))]
    de = "Cỡ giày của học sinh một lớp được thống kê trong bảng sau:" + bang_tan_so(xs, ns, "Cỡ giày", "Số học sinh") + "Mốt của mẫu số liệu là"
    sai = [x for x in xs if x != M][:3] + [max(ns)]
    return TN(de, M, sai, "Giá trị có tần số lớn nhất ($%d$) là $%d$." % (max(ns), M))


@dang("0D6-3-5", muc="H", loai="ds", ten="Đúng/Sai: các số đặc trưng đo xu thế trung tâm")
def ds_trung_tam(r):
    ds = mau_so_lieu(r, r.so(8, 11), 1, 20)
    tb = Fraction(sum(ds), len(ds))
    q1, q2, q3 = tu_phan_vi(ds)
    from collections import Counter
    c = Counter(ds)
    mmax = max(c.values())
    mots = sorted(k for k, v in c.items() if v == mmax)
    y = []
    d = r.dung()
    y.append(("Số trung bình của mẫu là $%s$%s." % (tp(tb, 2) if d else tp(tb + r.chon([-1, 1]), 2), " (làm tròn đến hàng phần trăm)" if (tb * 100).denominator != 1 else ""), d,
              "$\\overline{x}=\\dfrac{%d}{%d}\\approx %s$." % (sum(ds), len(ds), tp(tb, 2))))
    d = r.dung()
    y.append(("Trung vị của mẫu là $%s$." % tp(q2 if d else q2 + 1), d, "Sắp xếp: $%s$, trung vị là $%s$." % (day_tex(sorted(ds)), tp(q2))))
    d = r.dung()
    y.append(("Tứ phân vị thứ nhất là $Q_1=%s$." % tp(q1 if d else q1 - 1), d, "$Q_1=%s$." % tp(q1)))
    if mmax == 1:
        y.append(("Mẫu số liệu có mốt bằng $%d$." % ds[0], False, "Mọi giá trị đều có tần số $1$."))
    else:
        d = r.dung()
        hien = mots[0] if d else r.chon([x for x in ds if x not in mots])
        y.append(("Mẫu số liệu có mốt là $%d$." % hien, hien in mots, "Giá trị có tần số lớn nhất: $%s$." % ";\\ ".join(map(str, mots))))
    return DS(T(r"Cho mẫu số liệu: $@d$.", d=day_tex(ds)), y)


# ================================================================ BÀI 4 — SỐ ĐẶC TRƯNG ĐO MỨC ĐỘ PHÂN TÁN
@dang("0D6-4-1", muc="N", loai="tn", ten="Lý thuyết khoảng biến thiên, phương sai, độ lệch chuẩn")
def lt_phan_tan(r):
    bo = [
        ("Khoảng biến thiên của mẫu số liệu là", "hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất",
         ["hiệu giữa $Q_3$ và $Q_1$", "tổng giá trị lớn nhất và giá trị nhỏ nhất", "hiệu giữa số trung bình và trung vị", "giá trị lớn nhất của mẫu"], "$R=x_{\\max}-x_{\\min}$."),
        ("Khoảng tứ phân vị của mẫu số liệu là", "$\\Delta_Q=Q_3-Q_1$", ["$\\Delta_Q=Q_3+Q_1$", "$\\Delta_Q=Q_2-Q_1$", "$\\Delta_Q=\\dfrac{Q_3-Q_1}{2}$", "$\\Delta_Q=Q_3-Q_2$"],
         "Theo định nghĩa."),
        ("Cho mẫu số liệu $x_1,\\ldots,x_n$ có số trung bình $\\overline{x}$. Phương sai của mẫu là", "$s^2=\\dfrac{1}{n}\\left[\\left(x_1-\\overline{x}\\right)^2+\\cdots+\\left(x_n-\\overline{x}\\right)^2\\right]$",
         ["$s^2=\\dfrac{1}{n}\\left[\\left(x_1-\\overline{x}\\right)+\\cdots+\\left(x_n-\\overline{x}\\right)\\right]$", "$s^2=\\left(x_1-\\overline{x}\\right)^2+\\cdots+\\left(x_n-\\overline{x}\\right)^2$",
          "$s^2=\\sqrt{\\dfrac{1}{n}\\left[\\left(x_1-\\overline{x}\\right)^2+\\cdots+\\left(x_n-\\overline{x}\\right)^2\\right]}$", "$s^2=\\dfrac{x_1^2+\\cdots+x_n^2}{n}$"],
         "Theo định nghĩa phương sai."),
        ("Giá trị $x$ của mẫu được xem là giá trị bất thường nếu", "$x>Q_3+1{,}5\\Delta_Q$ hoặc $x<Q_1-1{,}5\\Delta_Q$",
         ["$x>Q_3+\\Delta_Q$ hoặc $x<Q_1-\\Delta_Q$", "$x>Q_3$ hoặc $x<Q_1$", "$x>2Q_3$ hoặc $x<\\dfrac{Q_1}{2}$", "$Q_1\\le x\\le Q_3$"], "Theo quy tắc phát hiện giá trị bất thường."),
        ("Độ lệch chuẩn của mẫu số liệu là", "căn bậc hai số học của phương sai", ["bình phương của phương sai", "một nửa phương sai", "hiệu giữa $Q_3$ và $Q_1$", "giá trị lớn nhất của mẫu"],
         "$s=\\sqrt{s^2}$."),
        ("Khẳng định nào sau đây đúng?", "Phương sai càng lớn thì số liệu càng phân tán", ["Phương sai càng lớn thì số liệu càng tập trung", "Phương sai có thể âm",
                                                                                          "Độ lệch chuẩn luôn bằng phương sai", "Khoảng biến thiên luôn nhỏ hơn khoảng tứ phân vị"],
         "Phương sai, độ lệch chuẩn đo mức độ phân tán của số liệu quanh số trung bình."),
    ]
    return ly_thuyet(r, bo)


@dang("0D6-4-2", muc="N", loai="tln", ten="Khoảng biến thiên, khoảng tứ phân vị")
def khoang_bt(r):
    ds = mau_so_lieu(r, r.so(8, 12), 1, 60)
    q1, _, q3 = tu_phan_vi(ds)
    if r.dung():
        de = T(r"Tìm khoảng biến thiên của mẫu số liệu: $@d$.", d=day_tex(ds))
        return TLN(de, max(ds) - min(ds), T(r"$R=@a-@b=@k$.", a=max(ds), b=min(ds), k=max(ds) - min(ds)))
    de = T(r"Tìm khoảng tứ phân vị của mẫu số liệu: $@d$.", d=day_tex(ds))
    lg = T(r"Sắp xếp: $@s$. $Q_1=@a$, $Q_3=@c$, $\Delta_Q=@k$.", s=day_tex(sorted(ds)), a=tp(q1), c=tp(q3), k=tp(q3 - q1))
    return TLN(de, q3 - q1, lg)


def mau_ngoai_le(r):
    n = r.so(9, 12)
    ds = [r.so(10, 30) for _ in range(n - 1)]
    q1, _, q3 = tu_phan_vi(ds)
    d = q3 - q1
    ds.append(int(q3 + F(3, 2) * d) + r.so(3, 15) if r.dung() else max(0, int(q1 - F(3, 2) * d) - r.so(3, 9)))
    r_ds = r.tron(ds)
    q1, _, q3 = tu_phan_vi(r_ds)
    d = q3 - q1
    lo, hi = q1 - F(3, 2) * d, q3 + F(3, 2) * d
    nl = [x for x in r_ds if x < lo or x > hi]
    return r_ds, q1, q3, lo, hi, nl


@dang("0D6-4-3", muc="H", loai="tn", ten="Phát hiện giá trị bất thường")
def ngoai_le(r):
    ds, q1, q3, lo, hi, nl = mau_ngoai_le(r)
    if len(set(nl)) != 1:
        raise Lai()
    x = nl[0]
    sai = r.chon_k(sorted(set(v for v in ds if v != x)), 3)
    de = T(r"Cho mẫu số liệu: $@d$. Giá trị bất thường của mẫu là", d=day_tex(ds))
    lg = T(r"$Q_1=@a$, $Q_3=@c$, $\Delta_Q=@d$. Giá trị bất thường nằm ngoài $\left[@l;@h\right]$, đó là $@x$.", a=tp(q1), c=tp(q3), d=tp(q3 - q1), l=tp(lo), h=tp(hi), x=x)
    return TN(de, x, sai, lg)


@dang("0D6-4-3", muc="V", loai="tln", ten="Ngưỡng giá trị bất thường")
def nguong(r):
    ds, q1, q3, lo, hi, nl = mau_ngoai_le(r)
    hoi = r.dung()
    v = hi if hoi else lo
    try:
        dap_so(v)
    except Lai:
        raise
    de = T(r"Cho mẫu số liệu: $@d$. Giá trị $x$ của mẫu là bất thường nếu $x>a$ hoặc $x<b$, với $a=Q_3+1{,}5\Delta_Q$, $b=Q_1-1{,}5\Delta_Q$. Tính @h.", d=day_tex(ds), h="$a$" if hoi else "$b$")
    lg = T(r"$Q_1=@p$, $Q_3=@q$, $\Delta_Q=@d$, $a=@a$, $b=@b$.", p=tp(q1), q=tp(q3), d=tp(q3 - q1), a=tp(hi), b=tp(lo))
    return TLN(de, v, lg)


@dang("0D6-4-4", muc="H", loai="tln", ten="Phương sai, độ lệch chuẩn")
def phuong_sai(r):
    n = r.so(5, 8)
    ds = [r.so(1, 12) for _ in range(n)]
    tb = Fraction(sum(ds), n)
    s2 = sum((x - tb) ** 2 for x in ds) / n
    hoi = r.dung()
    v = s2 if hoi else math.sqrt(s2)
    de = T(r"Cho mẫu số liệu: $@d$. Tính @h của mẫu số liệu (\textit{làm tròn kết quả đến hàng phần trăm}).", d=day_tex(ds), h="phương sai" if hoi else "độ lệch chuẩn")
    lg = T(r"$\overline{x}=@t$; $s^2=\dfrac{1}{@n}\sum\left(x_i-\overline{x}\right)^2=@s\approx @k$@g.", t=tb, n=n, s=s2, k=tp(s2, 2),
           g="" if hoi else "; $s=\\sqrt{s^2}\\approx %s$" % tp(v, 2))
    return TLN(de, v, lg, n=2)


@dang("0D6-4-4", muc="V", loai="ds", ten="Đúng/Sai: các số đặc trưng đo độ phân tán")
def ds_phan_tan(r):
    n = r.so(6, 9)
    ds = [r.so(1, 15) for _ in range(n)]
    tb = Fraction(sum(ds), n)
    s2 = sum((x - tb) ** 2 for x in ds) / n
    q1, _, q3 = tu_phan_vi(ds)
    y = []
    d = r.dung()
    R = max(ds) - min(ds)
    y.append(("Khoảng biến thiên của mẫu là $%d$." % (R if d else R + 1), d, "$R=%d-%d=%d$." % (max(ds), min(ds), R)))
    d = r.dung()
    y.append(("Khoảng tứ phân vị của mẫu là $%s$." % tp(q3 - q1 if d else q3 - q1 + 1), d, "$Q_1=%s$, $Q_3=%s$, $\\Delta_Q=%s$." % (tp(q1), tp(q3), tp(q3 - q1))))
    d = r.dung()
    y.append(("Phương sai của mẫu xấp xỉ $%s$ (làm tròn đến hàng phần trăm)." % tp(s2 if d else s2 + 1, 2), d, "$s^2\\approx %s$." % tp(s2, 2)))
    d = r.dung()
    y.append(("Độ lệch chuẩn của mẫu xấp xỉ $%s$ (làm tròn đến hàng phần trăm)." % tp(math.sqrt(s2) if d else math.sqrt(s2) + 0.5, 2), d, "$s=\\sqrt{s^2}\\approx %s$." % tp(math.sqrt(s2), 2)))
    return DS(T(r"Cho mẫu số liệu: $@d$.", d=day_tex(ds)), y)
