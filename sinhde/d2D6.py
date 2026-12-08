# -*- coding: utf-8 -*-
"""Chương 2D6 — Xác suất có điều kiện, công thức xác suất toàn phần, công thức Bayes."""
from fractions import Fraction
from kmath_sinh import dang, ten_dang, TN, DS, TLN, Lai, L, T, tp, dap_so


def xs(p):
    """Xác suất dạng thập phân gọn nếu được (0{,}35), ngược lại phân số."""
    p = Fraction(p)
    if (p * 10000).denominator == 1:
        return tp(p)
    return L(p)


def dap(p):
    """(giá trị, số chữ số làm tròn) cho câu trả lời ngắn."""
    try:
        dap_so(p)
        return p, None
    except Lai:
        return p, 2


def lam_tron_lt(n):
    return "" if n is None else r" (\textit{làm tròn kết quả đến hàng phần trăm})"


def gan(p, n):
    return "=" + xs(p) if n is None else "=" + L(Fraction(p)) + "\\approx " + tp(p, n)


# ================================================================ BÀI 1
@dang("2D6-1-1", muc="N", loai="tn", ten="Công thức xác suất có điều kiện")
def ct_dieu_kien(r):
    bo = [
        (r"Cho hai biến cố $A$ và $B$ với $P(B)>0$. Xác suất của biến cố $A$ với điều kiện biến cố $B$ đã xảy ra được tính theo công thức",
         "P(A|B)=\\dfrac{P(AB)}{P(B)}",
         ["P(A|B)=\\dfrac{P(AB)}{P(A)}", "P(A|B)=P(A)\\cdot P(B)", "P(A|B)=\\dfrac{P(A)}{P(B)}", "P(A|B)=\\dfrac{P(B)}{P(AB)}", "P(A|B)=P(AB)\\cdot P(B)"],
         "Theo định nghĩa: $P(A|B)=\\dfrac{P(AB)}{P(B)}$."),
        (r"Cho hai biến cố $A$ và $B$ với $P(A)>0$. Xác suất của biến cố $B$ với điều kiện biến cố $A$ đã xảy ra được tính theo công thức",
         "P(B|A)=\\dfrac{P(AB)}{P(A)}",
         ["P(B|A)=\\dfrac{P(AB)}{P(B)}", "P(B|A)=P(A)\\cdot P(B)", "P(B|A)=\\dfrac{P(B)}{P(A)}", "P(B|A)=\\dfrac{P(A)}{P(AB)}", "P(B|A)=1-P(A|B)"],
         "Theo định nghĩa: $P(B|A)=\\dfrac{P(AB)}{P(A)}$."),
        (r"Cho hai biến cố $A$ và $B$ với $0<P(A)<1$. Công thức nhân xác suất nào sau đây đúng?", "P(AB)=P(A)\\cdot P(B|A)",
         ["P(AB)=P(A)\\cdot P(A|B)", "P(AB)=P(B)\\cdot P(B|A)", "P(AB)=P(A)+P(B|A)", "P(AB)=\\dfrac{P(B|A)}{P(A)}", "P(AB)=P(A|B)\\cdot P(B|A)"],
         "Từ định nghĩa: $P(B|A)=\\dfrac{P(AB)}{P(A)}\\Rightarrow P(AB)=P(A)\\cdot P(B|A)$."),
        (r"Cho hai biến cố độc lập $A$, $B$ với $P(B)>0$. Khẳng định nào sau đây đúng?", "P(A|B)=P(A)",
         ["P(A|B)=P(B)", "P(A|B)=P(A)P(B)", "P(A|B)=0", "P(A|B)=1", "P(A|B)=\\dfrac{P(A)}{P(B)}"],
         "$A$, $B$ độc lập nên $P(AB)=P(A)P(B)$, do đó $P(A|B)=\\dfrac{P(A)P(B)}{P(B)}=P(A)$."),
        (r"Cho hai biến cố $A$ và $B$ với $P(B)>0$. Khẳng định nào sau đây đúng?", "P(\\overline{A}|B)=1-P(A|B)",
         ["P(\\overline{A}|B)=1-P(A)", "P(\\overline{A}|B)=P(A|\\overline{B})", "P(\\overline{A}|B)=1+P(A|B)", "P(\\overline{A}|B)=P(A|B)", "P(\\overline{A}|B)=1-P(B|A)"],
         "Với điều kiện $B$ đã xảy ra, $A$ và $\\overline{A}$ là hai biến cố đối nên $P(A|B)+P(\\overline{A}|B)=1$."),
    ]
    de, dung, sai, lg = r.chon(bo)
    return TN(de, dung, r.tron(sai), lg)


@dang("2D6-1-2", muc="H", loai="tn", ten="Tính P(A|B) bằng công thức")
def tinh_dieu_kien(r):
    pb = Fraction(r.so(3, 9), 10)
    pab = Fraction(r.so(1, int(pb * 10) - 1), 10)
    kq = pab / pb
    de = T(r"Cho hai biến cố $A$, $B$ với $P(B)=@b$ và $P(AB)=@ab$. Tính $P(A|B)$.", b=xs(pb), ab=xs(pab))
    lg = T(r"$P(A|B)=\dfrac{P(AB)}{P(B)}=\dfrac{@ab}{@b}=@k$.", ab=xs(pab), b=xs(pb), k=L(kq))
    return TN(de, L(kq), [xs(pab * pb), L(pb / pab) if pb / pab != kq else "1", xs(pb - pab), xs(pab)], lg)


@dang("2D6-1-2", muc="H", loai="tln", ten="Lấy liên tiếp không hoàn lại (xác suất có điều kiện)")
def khong_hoan_lai(r):
    do, xanh = r.so(3, 10), r.so(3, 10)
    n = do + xanh
    vat = r.chon([("viên bi", "đỏ", "xanh", "Một hộp có"), ("quả cầu", "trắng", "đen", "Một túi có"), ("tấm thẻ", "vàng", "trắng", "Một hộp có")])
    lan1_do = r.dung()
    if lan1_do:
        kq = Fraction(do - 1, n - 1)
        dk = vat[1]
    else:
        kq = Fraction(do, n - 1)
        dk = vat[2]
    p, nn = dap(kq)
    de = T(r"@m $@a$ @v @d và $@b$ @v @x. Lấy ngẫu nhiên lần lượt hai @v (không hoàn lại). Tính xác suất để lần thứ hai lấy được @v @d, biết rằng lần thứ nhất lấy được @v @k@lt.",
           m=vat[3], a=do, b=xanh, v=vat[0], d=vat[1], x=vat[2], k=dk, lt=lam_tron_lt(nn))
    lg = T(r"Sau lần thứ nhất lấy được @v @k, trong hộp còn $@c$ @v, trong đó có $@e$ @v @d.\\ Xác suất cần tìm là $\dfrac{@e}{@c}@g$.",
           v=vat[0], k=dk, c=n - 1, e=kq * (n - 1), d=vat[1], g=("=" + tp(kq)) if nn is None and kq.denominator != 1 and (kq * 100).denominator == 1 else ("" if nn is None else "\\approx " + tp(kq, 2)))
    return TLN(de, p, lg, n=nn)


def bang_2x2(r):
    """Bảng 2×2: (tên hàng, tên cột, số liệu a b / c d)."""
    bc = r.chon([
        ("Nam", "Nữ", "Thích bóng đá", "Không thích bóng đá", "học sinh khối 12 về sở thích bóng đá"),
        ("Nam", "Nữ", "Đeo kính", "Không đeo kính", "học sinh của một câu lạc bộ về việc đeo kính"),
        ("Lớp 12A", "Lớp 12B", "Đạt", "Không đạt", "học sinh hai lớp 12A, 12B về kết quả kiểm tra thể lực"),
        ("Đã tiêm vắc xin", "Chưa tiêm vắc xin", "Mắc bệnh", "Không mắc bệnh", "người dân một khu phố trong một đợt dịch cúm"),
    ])
    a, b, c, d = [r.so(3, 25) for _ in range(4)]
    return bc, (a, b, c, d)


def ve_bang(bc, s):
    a, b, c, d = s
    return ("\\begin{center}\n\\begin{tabular}{|c|c|c|}\n\\hline\n & %s & %s \\\\\n\\hline\n%s & $%d$ & $%d$ \\\\\n\\hline\n%s & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}"
            % (bc[2], bc[3], bc[0], a, b, bc[1], c, d))


@dang("2D6-1-3", muc="H", loai="tln", ten="Sơ đồ cây: xác suất của giao hai biến cố")
def so_do_cay(r):
    pa = Fraction(r.so(2, 8), 10)
    pba = Fraction(r.so(1, 9), 10)
    pbna = Fraction(r.so(1, 9), 10)
    bc = r.chon([("Một xạ thủ bắn hai viên đạn", "viên thứ nhất trúng", "viên thứ hai trúng"),
                 ("Một học sinh làm hai bài kiểm tra liên tiếp", "bài thứ nhất đạt", "bài thứ hai đạt"),
                 ("Trong một ngày", "trời mưa", "An đi học muộn")])
    kieu = r.chon([0, 1])
    if kieu == 0:
        kq = pa * pba
        hoi = T(r"cả hai biến cố “@a” và “@b” cùng xảy ra", a=bc[1], b=bc[2])
        lg = T(r"Gọi $A$: “@a”, $B$: “@b”. Theo sơ đồ cây: $P(AB)=P(A)\cdot P(B|A)=@x\cdot @y=@k$.", a=bc[1], b=bc[2], x=xs(pa), y=xs(pba), k=xs(kq))
    else:
        kq = pa * pba + (1 - pa) * pbna
        hoi = T(r"biến cố “@b” xảy ra", b=bc[2])
        lg = T(r"Gọi $A$: “@a”, $B$: “@b”. Theo sơ đồ cây: $P(B)=P(A)P(B|A)+P(\overline{A})P(B|\overline{A})=@x\cdot @y+@z\cdot @w=@k$.",
               a=bc[1], b=bc[2], x=xs(pa), y=xs(pba), z=xs(1 - pa), w=xs(pbna), k=xs(kq))
    p, nn = dap(kq)
    de = T(r"@m. Xác suất “@a” là $@x$. Nếu “@a” thì xác suất “@b” là $@y$; nếu không “@a” thì xác suất “@b” là $@z$. Tính xác suất để @h@lt.",
           m=bc[0], a=bc[1], b=bc[2], x=xs(pa), y=xs(pba), z=xs(pbna), h=hoi, lt=lam_tron_lt(nn))
    if nn:
        lg = lg[:-1] + T(r"\approx @t$.", t=tp(kq, 2))
    return TLN(de, p, lg, n=nn)


@dang("2D6-1-4", muc="V", loai="ds", ten="Đúng/Sai: bảng số liệu hai tiêu chí")
def ds_bang(r):
    bc, s = bang_2x2(r)
    a, b, c, d = s
    n = a + b + c + d
    de = T(r"Kết quả khảo sát $@n$ @m được cho trong bảng sau:", n=n, m=bc[4]) + "\n" + ve_bang(bc, s) + "\nChọn ngẫu nhiên một người trong nhóm khảo sát."
    y = []
    p1 = Fraction(a + c, n)
    d1 = r.dung()
    y.append((T(r"Xác suất chọn được người thuộc nhóm “@c” bằng $@p$", c=bc[2], p=L(p1 if d1 else Fraction(a, n))), d1 or Fraction(a, n) == p1,
              T(r"Có $@a+@c=@s$ người thuộc nhóm “@k” trên tổng số $@n$ người nên xác suất bằng $\dfrac{@s}{@n}=@p$.", a=a, c=c, s=a + c, k=bc[2], n=n, p=L(p1))))
    p2 = Fraction(a, a + b)
    d2 = r.dung()
    y.append((T(r"Biết người được chọn thuộc nhóm “@h”, xác suất người đó thuộc nhóm “@c” bằng $@p$", h=bc[0], c=bc[2], p=L(p2 if d2 else Fraction(a, a + c))),
              d2 or Fraction(a, a + c) == p2, T(r"Trong $@t$ người thuộc nhóm “@h” có $@a$ người thuộc nhóm “@c” nên $P=\dfrac{@a}{@t}=@p$.", t=a + b, h=bc[0], a=a, c=bc[2], p=L(p2))))
    p3 = Fraction(c, a + c)
    d3 = r.dung()
    y.append((T(r"Biết người được chọn thuộc nhóm “@c”, xác suất người đó thuộc nhóm “@h” bằng $@p$", c=bc[2], h=bc[1], p=L(p3 if d3 else Fraction(c, c + d))),
              d3 or Fraction(c, c + d) == p3, T(r"Trong $@t$ người thuộc nhóm “@c” có $@k$ người thuộc nhóm “@h” nên $P=\dfrac{@k}{@t}=@p$.", t=a + c, c=bc[2], k=c, h=bc[1], p=L(p3))))
    hai_dl = Fraction(a, n) == Fraction(a + b, n) * Fraction(a + c, n)
    hoi = r.dung()
    y.append((T(r"Hai biến cố “thuộc nhóm @h” và “thuộc nhóm @c” @v", h=bc[0], c=bc[2], v="độc lập" if hoi else "không độc lập"), hoi == hai_dl,
              T(r"$P(A)\cdot P(B)=\dfrac{@x}{@n}\cdot\dfrac{@y}{@n}@s P(AB)=\dfrac{@a}{@n}$ nên hai biến cố @v.", x=a + b, y=a + c, n=n, a=a, s="=" if hai_dl else "\\ne",
                v="độc lập" if hai_dl else "không độc lập")))
    return DS(de, y)


# ================================================================ BÀI 2
@dang("2D6-2-1", muc="N", loai="tn", ten="Công thức xác suất toàn phần, công thức Bayes")
def ct_toan_phan(r):
    TP = "P(B)\\cdot P(A|B)+P(\\overline{B})\\cdot P(A|\\overline{B})"
    bo = [
        (r"Cho hai biến cố $A$, $B$ với $0<P(B)<1$. Công thức xác suất toàn phần là", "P(A)=" + TP,
         ["P(A)=P(B)\\cdot P(A|B)+P(\\overline{B})\\cdot P(A|B)", "P(A)=P(A|B)+P(A|\\overline{B})", "P(A)=P(B)\\cdot P(B|A)+P(\\overline{B})\\cdot P(\\overline{B}|A)",
          "P(A)=P(B)\\cdot P(A|B)-P(\\overline{B})\\cdot P(A|\\overline{B})", "P(A)=P(A|B)\\cdot P(A|\\overline{B})"],
         "Công thức xác suất toàn phần: $P(A)=" + TP + "$."),
        (r"Cho hai biến cố $A$, $B$ với $P(A)>0$, $P(B)>0$. Công thức Bayes là", "P(B|A)=\\dfrac{P(B)\\cdot P(A|B)}{P(A)}",
         ["P(B|A)=\\dfrac{P(A)\\cdot P(A|B)}{P(B)}", "P(B|A)=\\dfrac{P(B)\\cdot P(A)}{P(A|B)}", "P(B|A)=P(B)\\cdot P(A|B)", "P(B|A)=\\dfrac{P(A|B)}{P(A)}",
          "P(B|A)=\\dfrac{P(A)\\cdot P(B|A)}{P(B)}"],
         "Công thức Bayes: $P(B|A)=\\dfrac{P(B)\\cdot P(A|B)}{P(A)}$."),
        (r"Cho hai biến cố $A$, $B$ với $P(A)>0$ và $0<P(B)<1$. Công thức Bayes có thể viết dưới dạng", "P(B|A)=\\dfrac{P(B)\\cdot P(A|B)}{" + TP + "}",
         ["P(B|A)=\\dfrac{P(A|B)}{" + TP + "}", "P(B|A)=\\dfrac{P(B)\\cdot P(A|B)}{P(A|B)+P(A|\\overline{B})}", "P(B|A)=\\dfrac{P(\\overline{B})\\cdot P(A|\\overline{B})}{" + TP + "}",
          "P(B|A)=\\dfrac{" + TP + "}{P(B)\\cdot P(A|B)}", "P(B|A)=P(B)\\cdot P(A|B)+P(\\overline{B})"],
         "Thay $P(A)$ trong công thức Bayes bởi công thức xác suất toàn phần."),
        (r"Cho hai biến cố $A$, $B$ với $0<P(B)<1$, $P(A)>0$. Khẳng định nào sau đây đúng?", "P(B|A)+P(\\overline{B}|A)=1",
         ["P(B|A)+P(B|\\overline{A})=1", "P(A|B)+P(A|\\overline{B})=1", "P(B|A)=P(A|B)", "P(B|A)+P(\\overline{B}|A)=P(A)", "P(B|A)\\cdot P(\\overline{B}|A)=1"],
         "Khi $A$ đã xảy ra, $B$ và $\\overline{B}$ là hai biến cố đối nên $P(B|A)+P(\\overline{B}|A)=1$."),
    ]
    de, dung, sai, lg = r.chon(bo)
    return TN(de, dung, r.tron(sai), lg)


def hai_nguon(r):
    """Hai nguồn sản phẩm: tỉ lệ nguồn 1 (%), tỉ lệ lỗi (%) mỗi nguồn."""
    p1 = r.chon([30, 40, 45, 55, 60, 65, 70])
    l1, l2 = r.so(1, 9), r.so(1, 9)
    if l1 == l2:
        raise Lai()
    bc = r.chon([("Một cửa hàng nhập sản phẩm từ hai nhà máy I và II", "sản phẩm của nhà máy I", "nhà máy I", "nhà máy II", "phế phẩm", "là phế phẩm", "sản phẩm"),
                 ("Một kho hàng chứa linh kiện do hai dây chuyền A và B sản xuất", "linh kiện của dây chuyền A", "dây chuyền A", "dây chuyền B", "bị lỗi", "bị lỗi", "linh kiện"),
                 ("Một công ty có hai đội giao hàng X và Y", "đơn hàng do đội X giao", "đội X", "đội Y", "giao trễ", "bị giao trễ", "đơn hàng")])
    return Fraction(p1, 100), Fraction(l1, 100), Fraction(l2, 100), bc


@dang("2D6-2-2", muc="H", loai="tln", ten="Công thức xác suất toàn phần")
def toan_phan(r):
    p1, l1, l2, bc = hai_nguon(r)
    pB = p1 * l1 + (1 - p1) * l2
    de = T(r"@m, trong đó @a chiếm $@x\%$. Tỉ lệ @e của @b và @c lần lượt là $@y\%$ và $@z\%$. Chọn ngẫu nhiên một @v. Tính xác suất @v đó @f (\textit{kết quả viết dưới dạng phần trăm, làm tròn đến hàng phần mười}).",
           m=bc[0], a=bc[1], x=int(p1 * 100), e=bc[4], b=bc[2], c=bc[3], y=int(l1 * 100), z=int(l2 * 100), f=bc[5], v=bc[6])
    lg = T(r"Gọi $A$: “@v thuộc @b”, $B$: “@v @f”.\\ $P(B)=P(A)P(B|A)+P(\overline{A})P(B|\overline{A})=@x\cdot @y+@xx\cdot @z=@k$, tức khoảng $@p\%$.",
           b=bc[2], f=bc[5], v=bc[6], x=xs(p1), y=xs(l1), xx=xs(1 - p1), z=xs(l2), k=xs(pB), p=tp(pB * 100, 1))
    return TLN(de, pB * 100, lg, n=1)


@dang("2D6-2-3", muc="H", loai="tln", ten="Công thức Bayes")
def bayes(r):
    p1, l1, l2, bc = hai_nguon(r)
    pB = p1 * l1 + (1 - p1) * l2
    kq = p1 * l1 / pB
    p, nn = dap(kq)
    de = T(r"@m, trong đó @a chiếm $@x\%$. Tỉ lệ @e của @b và @c lần lượt là $@y\%$ và $@z\%$. Chọn ngẫu nhiên một @v và thấy @v đó @f. Tính xác suất @v đó thuộc @b@lt.",
           m=bc[0], a=bc[1], x=int(p1 * 100), e=bc[4], b=bc[2], c=bc[3], y=int(l1 * 100), z=int(l2 * 100), f=bc[5], v=bc[6], lt=lam_tron_lt(nn))
    lg = T(r"Gọi $A$: “@v thuộc @b”, $B$: “@v @f”.\\ $P(B)=@x\cdot @y+@xx\cdot @z=@k$.\\ Theo công thức Bayes: $P(A|B)=\dfrac{P(A)P(B|A)}{P(B)}=\dfrac{@x\cdot @y}{@k}@g$.",
           b=bc[2], f=bc[5], v=bc[6], x=xs(p1), y=xs(l1), xx=xs(1 - p1), z=xs(l2), k=xs(pB), g=gan(kq, nn))
    return TLN(de, p, lg, n=nn)


@dang("2D6-2-4", muc="V", loai="ds", ten="Đúng/Sai: xét nghiệm y tế (toàn phần, Bayes)")
def ds_xet_nghiem(r):
    benh = Fraction(r.chon([1, 2, 4, 5, 10]), 100)
    nhay = Fraction(r.chon([90, 95, 98, 99]), 100)
    dac = Fraction(r.chon([90, 95, 97, 98, 99]), 100)
    pD = benh * nhay + (1 - benh) * (1 - dac)
    pBD = benh * nhay / pD
    pKA = (1 - benh) * dac / (1 - pD)
    de = T(r"Một loại bệnh có tỉ lệ người mắc trong cộng đồng là $@b\%$. Một xét nghiệm cho kết quả dương tính với $@n\%$ người mắc bệnh và cho kết quả âm tính với $@d\%$ người không mắc bệnh. Chọn ngẫu nhiên một người để xét nghiệm.",
           b=tp(benh * 100), n=tp(nhay * 100), d=tp(dac * 100))
    y = []
    d1 = r.dung()
    y.append((T(r"Xác suất người đó không mắc bệnh nhưng có kết quả dương tính bằng $@p$", p=xs((1 - benh) * (1 - dac) if d1 else (1 - dac))), d1,
              T(r"$P(\overline{B}D)=P(\overline{B})\cdot P(D|\overline{B})=@a\cdot @c=@p$.", a=xs(1 - benh), c=xs(1 - dac), p=xs((1 - benh) * (1 - dac)))))
    d2 = r.dung()
    y.append((T(r"Xác suất người đó có kết quả dương tính bằng $@p$", p=xs(pD if d2 else benh * nhay)), d2,
              T(r"$P(D)=@b\cdot @n+@k\cdot @c=@p$.", b=xs(benh), n=xs(nhay), k=xs(1 - benh), c=xs(1 - dac), p=xs(pD))))
    d3 = r.dung()
    nguong = r.chon([Fraction(1, 2), Fraction(1, 4), Fraction(3, 4)])
    y.append((T(r"Biết người đó có kết quả dương tính, xác suất người đó thực sự mắc bệnh lớn hơn $@t$", t=xs(nguong)), pBD > nguong,
              T(r"$P(B|D)=\dfrac{P(B)P(D|B)}{P(D)}=\dfrac{@x}{@p}\approx @k$.", x=xs(benh * nhay), p=xs(pD), k=tp(pBD, 3))))
    d4 = r.dung()
    y.append((T(r"Biết người đó có kết quả âm tính, xác suất người đó không mắc bệnh lớn hơn $0{,}99$"), pKA > Fraction(99, 100),
              T(r"$P(\overline{B}|\overline{D})=\dfrac{@x}{@p}\approx @k$.", x=xs((1 - benh) * dac), p=xs(1 - pD), k=tp(pKA, 4))))
    if abs(pBD - nguong) < Fraction(1, 100) or abs(pKA - Fraction(99, 100)) < Fraction(1, 2000):
        raise Lai()
    return DS(de, y, r"Gọi $B$: “người đó mắc bệnh”, $D$: “kết quả dương tính”.")


for _k, _t in [("2D6-1-1", "Công thức lý thuyết xác suất có điều kiện"), ("2D6-1-2", "Tính xác suất có điều kiện bằng công thức"),
               ("2D6-1-3", "Tính xác suất có điều kiện bằng sơ đồ cây"), ("2D6-1-4", "Bài toán tổng hợp xác suất có điều kiện"),
               ("2D6-2-1", "Công thức lý thuyết toàn phần, Bayes"), ("2D6-2-2", "Công thức xác suất toàn phần"),
               ("2D6-2-3", "Công thức Bayes"), ("2D6-2-4", "Bài toán tổng hợp toàn phần, Bayes")]:
    ten_dang(_k, _t)
