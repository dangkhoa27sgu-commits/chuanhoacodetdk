# -*- coding: utf-8 -*-
"""Chương 0D2 — Bất phương trình và hệ bất phương trình bậc nhất hai ẩn (lớp 10)."""
import math
from fractions import Fraction
from kmath_sinh import dang, TN, DS, TLN, Lai, L, T, F, td, to_hop

DAU = {"<": "<", ">": ">", "le": "\\le", "ge": "\\ge"}


def bpt(a, b, c, s):
    return to_hop([(a, "x"), (b, "y")]) + DAU[s] + L(c)


def thoa(a, b, c, s, p):
    v = a * p[0] + b * p[1]
    return {"<": v < c, ">": v > c, "le": v <= c, "ge": v >= c}[s]


def bpt_ngau(r):
    a, b = r.so(-5, 5, khac0=True), r.so(-5, 5, khac0=True)
    return a, b, r.so(-9, 9), r.chon(list(DAU))


def diem_ngau(r, k=6):
    ds = set()
    while len(ds) < k:
        ds.add((r.so(-4, 4), r.so(-4, 4)))
    return list(ds)


def tinh(a, b, p):
    ng = lambda v: "(%d)" % v if v < 0 else str(v)
    return "%s\\cdot %s%s%s\\cdot %s" % (L(a), ng(p[0]), "+" if b >= 0 else "-", L(abs(b)), ng(p[1]))


# ================================================================ BÀI 1 — BẤT PHƯƠNG TRÌNH BẬC NHẤT HAI ẨN
@dang("0D2-1-1", muc="N", loai="tn", ten="Nhận biết bất phương trình bậc nhất hai ẩn")
def nhan_biet_bpt(r):
    a, b, c, s = bpt_ngau(r)
    dung = bpt(a, b, c, s)
    m, n = r.so(2, 9), r.so(2, 9)
    sai = [("%sx^2+%dy%s%d" % ("" if a == 1 else L(a), n, DAU[s], c)).replace("+-", "-"),"%dxy+%dy%s%d" % (m, n, DAU[s], c), "\\dfrac{%d}{x}+%dy%s%d" % (m, n, DAU[s], c),
           "x+y^2%s%d" % (DAU[s], c), "%dx^3-y%s0" % (m, DAU[s]), "\\sqrt{x}+%dy%s%d" % (n, DAU[s], m)]
    de = "Bất phương trình nào sau đây là bất phương trình bậc nhất hai ẩn?"
    lg = "Bất phương trình bậc nhất hai ẩn có dạng $ax+by<c$ ($\\le$, $>$, $\\ge$) với $a$, $b$ không đồng thời bằng $0$. Đó là $" + dung + "$."
    return TN(de, dung, r.tron(sai), lg)


@dang("0D2-1-1", muc="N", loai="tn", ten="Cặp số là nghiệm của bất phương trình")
def nghiem_bpt(r):
    a, b, c, s = bpt_ngau(r)
    hoi = r.dung(0.7)
    ds = diem_ngau(r, 12)
    dung = [p for p in ds if thoa(a, b, c, s, p) == hoi]
    sai = [p for p in ds if thoa(a, b, c, s, p) != hoi]
    if not dung or len(sai) < 3:
        raise Lai()
    p = dung[0]
    de = T(r"Cặp số nào sau đây @h là nghiệm của bất phương trình $@b$?", h="" if hoi else "\\textbf{không}", b=bpt(a, b, c, s))
    lg = T(r"Thay $@p$ vào vế trái: $@t=@v$, @k.", p=td(p), t=tinh(a, b, p), v=a * p[0] + b * p[1], k="thoả mãn bất phương trình" if hoi else "không thoả mãn bất phương trình")
    return TN(de, td(p), [td(q) for q in sai], lg)


@dang("0D2-1-2", muc="H", loai="ds", ten="Đúng/Sai: miền nghiệm của bất phương trình")
def ds_mien_bpt(r):
    a, b, c, s = bpt_ngau(r)
    ds = diem_ngau(r, 4)
    y = []
    for p in ds[:3]:
        d = thoa(a, b, c, s, p)
        y.append(("Điểm $M%s$ thuộc miền nghiệm của bất phương trình." % td(p), d, "$%s=%s$ nên $M$ %sthuộc miền nghiệm." % (tinh(a, b, p), L(a * p[0] + b * p[1]), "" if d else "không ")))
    O = thoa(a, b, c, s, (0, 0))
    if c == 0:
        y.append(("Đường thẳng $%s=%s$ đi qua gốc toạ độ $O$." % (to_hop([(a, "x"), (b, "y")]), L(c)), True, "Vì $c=0$ nên đường thẳng đi qua $O$."))
    else:
        tra = r.dung()
        y.append(("Miền nghiệm của bất phương trình %s gốc toạ độ $O$." % ("chứa" if tra else "không chứa"), O == tra, "Thay $O(0;0)$: $0%s%s$ là mệnh đề %s." % (DAU[s], L(c), "đúng" if O else "sai")))
    return DS(T(r"Cho bất phương trình $@b$.", b=bpt(a, b, c, s)), y)


@dang("0D2-1-2", muc="H", loai="tn", ten="Miền nghiệm chứa điểm / nửa mặt phẳng")
def mien_chua(r):
    a, b, c, s = bpt_ngau(r)
    if c == 0:
        raise Lai()
    O = thoa(a, b, c, s, (0, 0))
    bo = "(kể cả bờ)" if s in ("le", "ge") else "(không kể bờ)"
    dung = "Nửa mặt phẳng bờ là đường thẳng $%s=%s$ %s chứa gốc toạ độ $O$ %s" % (to_hop([(a, "x"), (b, "y")]), L(c), "" if O else "không", bo)
    sai = ["Nửa mặt phẳng bờ là đường thẳng $%s=%s$ %s chứa gốc toạ độ $O$ %s" % (to_hop([(a, "x"), (b, "y")]), L(c), "không" if O else "", bo),
           "Nửa mặt phẳng bờ là đường thẳng $%s=%s$ %s chứa gốc toạ độ $O$ %s" % (to_hop([(a, "x"), (b, "y")]), L(c), "" if O else "không", "(không kể bờ)" if s in ("le", "ge") else "(kể cả bờ)"),
           "Đường thẳng $%s=%s$" % (to_hop([(a, "x"), (b, "y")]), L(c))]
    dung, sai = dung.replace("  ", " "), [x.replace("  ", " ") for x in sai]
    de = T(r"Miền nghiệm của bất phương trình $@b$ là", b=bpt(a, b, c, s))
    lg = T(r"Vẽ đường thẳng $@d$. Thay $O(0;0)$ vào bất phương trình được $0@s@c$ là mệnh đề @k nên miền nghiệm @m chứa $O$.", d=to_hop([(a, "x"), (b, "y")]) + "=" + L(c), s=DAU[s], c=c,
           k="đúng" if O else "sai", m="" if O else "không")
    return TN(de, dung, sai, lg.replace("  ", " "), bao=False)


@dang("0D2-1-3", muc="V", loai="tn", ten="Lập bất phương trình từ bài toán thực tế")
def thuc_te_bpt(r):
    ten = r.chon([("bút bi", "vở", "nghìn đồng", "không quá"), ("vé người lớn", "vé trẻ em", "nghìn đồng", "ít nhất"), ("áo", "quần", "nghìn đồng", "không quá"),
                  ("bánh ngọt", "bánh mặn", "nghìn đồng", "ít nhất")])
    a, b = r.so(2, 9) * 5, r.so(2, 9) * 5
    if a == b:
        raise Lai()
    M = r.so(20, 90) * 10
    s = "le" if ten[3] == "không quá" else "ge"
    if ten[3] == "không quá":
        de = T(r"Bạn Lan mua $x$ chiếc @u giá $@a$ @d mỗi chiếc và $y$ chiếc @v giá $@b$ @d mỗi chiếc với số tiền @q $@M$ @d. Bất phương trình mô tả điều kiện của $x$, $y$ là",
               u=ten[0], v=ten[1], a=a, b=b, d=ten[2], q=ten[3], M=M)
    else:
        de = T(r"Một cửa hàng bán $x$ @u giá $@a$ @d mỗi chiếc và $y$ @v giá $@b$ @d mỗi chiếc. Để doanh thu @q $@M$ @d thì $x$, $y$ phải thoả mãn",
               u=ten[0], v=ten[1], a=a, b=b, d=ten[2], q=ten[3], M=M)
    dung = bpt(a, b, M, s)
    khac = "ge" if s == "le" else "le"
    sai = [bpt(a, b, M, khac), bpt(b, a, M, s), bpt(a, b, M, ">" if s == "ge" else "<"), bpt(b, a, M, khac)]
    lg = T(r"Số tiền là $@a x+@b y$ (@d). Điều kiện: $@k$.", a=a, b=b, d=ten[2], k=dung)
    return TN(de, dung, sai, lg)


@dang("0D2-1-3", muc="V", loai="tln", ten="Số cặp nghiệm nguyên trong bài toán thực tế")
def dem_nghiem_nguyen(r):
    a, b = r.so(2, 6), r.so(2, 6)
    M = r.so(8, 20)
    kq = sum(1 for x in range(0, M + 1) for y in range(0, M + 1) if a * x + b * y <= M and x >= 1 and y >= 1)
    if kq == 0 or kq > 60:
        raise Lai()
    de = T(r"Một bạn mua $x$ quyển vở giá $@a$ nghìn đồng mỗi quyển và $y$ cây bút giá $@b$ nghìn đồng mỗi cây ($x\ge 1$, $y\ge 1$) với số tiền không quá $@M$ nghìn đồng. Có bao nhiêu cặp số nguyên $(x;y)$ thoả mãn?",
           a=a, b=b, M=M)
    lg = T(r"Điều kiện: $@a x+@b y\le @M$ với $x,y$ nguyên dương. Liệt kê theo từng giá trị của $x$ ta được $@k$ cặp.", a=a, b=b, M=M, k=kq)
    return TLN(de, kq, lg)


# ================================================================ BÀI 2 — HỆ BẤT PHƯƠNG TRÌNH
def he_tex(ds):
    return "\\heva{&" + "\\\\&".join(bpt(*x) for x in ds) + "}"


@dang("0D2-2-1", muc="N", loai="tn", ten="Nhận biết hệ bất phương trình bậc nhất hai ẩn")
def nhan_biet_he(r):
    h1, h2 = bpt_ngau(r), bpt_ngau(r)
    dung = he_tex([h1, h2])
    m = r.so(2, 9)
    x1 = bpt(*h1)
    sai = ["\\heva{&%s\\\\&x^2+%dy<%d}" % (x1, m, h2[2]), "\\heva{&%s\\\\&xy-%d\\ge 0}" % (x1, m), "\\heva{&x^2+y^2\\le %d\\\\&%s}" % (m, x1),
           "\\heva{&\\dfrac{1}{x}+y>%d\\\\&%s}" % (m, x1)]
    de = "Hệ bất phương trình nào sau đây là hệ bất phương trình bậc nhất hai ẩn?"
    return TN(de, dung, r.tron(sai), "Hệ bất phương trình bậc nhất hai ẩn gồm các bất phương trình bậc nhất hai ẩn.")


@dang("0D2-2-1", muc="H", loai="tn", ten="Cặp số là nghiệm của hệ bất phương trình")
def nghiem_he(r):
    hs = [bpt_ngau(r) for _ in range(r.chon([2, 2, 3]))]
    ds = diem_ngau(r, 16)
    dung = [p for p in ds if all(thoa(*h, p) for h in hs)]
    sai = [p for p in ds if not all(thoa(*h, p) for h in hs)]
    if not dung or len(sai) < 3:
        raise Lai()
    p = dung[0]
    de = T(r"Cặp số nào sau đây là nghiệm của hệ bất phương trình $@h$?", h=he_tex(hs))
    lg = T(r"Thay $@p$ vào từng bất phương trình của hệ đều thoả mãn.", p=td(p))
    return TN(de, td(p), [td(q) for q in r.tron(sai)], lg)


# ---------------------------------------------------------------- miền nghiệm, cực trị
def dinh(rb):
    """Đỉnh miền nghiệm của hệ a x + b y ≤ c (danh sách (a,b,c))."""
    ds = []
    for i in range(len(rb)):
        for j in range(i + 1, len(rb)):
            a1, b1, c1 = rb[i]
            a2, b2, c2 = rb[j]
            D = a1 * b2 - a2 * b1
            if D == 0:
                continue
            x = Fraction(c1 * b2 - c2 * b1, D)
            y = Fraction(a1 * c2 - a2 * c1, D)
            if all(a * x + b * y <= c for a, b, c in rb) and (x, y) not in ds:
                ds.append((x, y))
    return ds


def le_bpt(a, b, c):
    """a x + b y ≤ c → chuỗi gọn (đổi dấu khi cần cho đẹp)."""
    if a <= 0 and b <= 0:
        return to_hop([(-a, "x"), (-b, "y")]) + "\\ge " + L(-c)
    return to_hop([(a, "x"), (b, "y")]) + "\\le " + L(c)


def he_mien(r):
    """Hệ x≥0, y≥0 và hai ràng buộc, có đỉnh nguyên."""
    x0, y0 = r.so(1, 6), r.so(1, 6)
    a1, b1 = r.so(1, 4), r.so(1, 4)
    a2, b2 = r.so(1, 4), r.so(1, 4)
    if a1 * b2 == a2 * b1:
        raise Lai()
    g1, g2 = math.gcd(a1, b1), math.gcd(a2, b2)
    rb = [(-1, 0, 0), (0, -1, 0), (a1 // g1, b1 // g1, (a1 * x0 + b1 * y0) // g1), (a2 // g2, b2 // g2, (a2 * x0 + b2 * y0) // g2)]
    D = dinh(rb)
    if (x0, y0) not in D or len(D) != 4 or any(not (p[0].denominator == 1 and p[1].denominator == 1) for p in D):
        raise Lai()
    return rb, D


@dang("0D2-2-2", muc="V", loai="tln", ten="Giá trị lớn nhất, nhỏ nhất của F = ax + by trên miền nghiệm")
def cuc_tri_F(r):
    rb, D = he_mien(r)
    p, q = r.so(1, 6), r.so(1, 6)
    lon = r.dung(0.7)
    if not lon:
        # min trên miền có đỉnh O là 0 — đổi: F = px - qy
        q = -q
    vals = [(p * x + q * y, (x, y)) for x, y in D]
    kq = max(vals)[0] if lon else min(vals)[0]
    he = "\\heva{&" + "\\\\&".join(["x\\ge 0", "y\\ge 0"] + [le_bpt(*c) for c in rb[2:]]) + "}"
    de = T(r"Cho hệ bất phương trình $@h$. Tìm giá trị @l của biểu thức $F(x;y)=@f$ trên miền nghiệm của hệ.", h=he, l="lớn nhất" if lon else "nhỏ nhất",
           f=to_hop([(p, "x"), (q, "y")]))
    lg = "Miền nghiệm là tứ giác có các đỉnh " + ", ".join("$" + td(d) + "$" for d in D) + ". Giá trị của $F$ tại các đỉnh lần lượt là " + ", ".join("$" + L(v) + "$" for v, _ in vals) + \
         T(r". Vậy giá trị @l của $F$ là $@k$.", l="lớn nhất" if lon else "nhỏ nhất", k=kq)
    return TLN(de, kq, lg)


@dang("0D2-2-2", muc="H", loai="ds", ten="Đúng/Sai: miền nghiệm của hệ bất phương trình")
def ds_he(r):
    rb, D = he_mien(r)
    he = "\\heva{&" + "\\\\&".join(["x\\ge 0", "y\\ge 0"] + [le_bpt(*c) for c in rb[2:]]) + "}"
    y = []
    O = (0, 0)
    y.append(("Điểm $O(0;0)$ thuộc miền nghiệm của hệ.", True, "Thay $O(0;0)$ thoả mãn mọi bất phương trình của hệ."))
    p = (r.so(1, 6), r.so(0, 6))
    d = all(a * p[0] + b * p[1] <= c for a, b, c in rb)
    y.append(("Điểm $M%s$ thuộc miền nghiệm của hệ." % td(p), d, "Thay toạ độ $M$ vào hệ thấy %s." % ("thoả mãn" if d else "không thoả mãn")))
    sd = r.dung()
    y.append(("Miền nghiệm của hệ là một tứ giác." if sd else "Miền nghiệm của hệ là một tam giác.", sd, "Miền nghiệm là tứ giác có các đỉnh " + ", ".join("$" + td(x) + "$" for x in D) + "."))
    xd = max(D, key=lambda t: t[0])
    dd = r.dung()
    hien = xd[0] if dd else xd[0] + r.chon([-1, 1])
    y.append(("Giá trị lớn nhất của $x$ trên miền nghiệm là $%s$." % L(hien), dd, "Giá trị lớn nhất của $x$ đạt tại đỉnh $%s$ và bằng $%s$." % (td(xd), L(xd[0]))))
    return DS(T(r"Cho hệ bất phương trình $@h$.", h=he), y)


@dang("0D2-2-3", muc="V", loai="tln", ten="Bài toán lợi nhuận lớn nhất (quy hoạch tuyến tính)")
def loi_nhuan(r):
    rb, D = he_mien(r)
    (a1, b1, c1), (a2, b2, c2) = rb[2], rb[3]
    l1, l2 = r.so(2, 9), r.so(2, 9)
    vals = [(l1 * x + l2 * y, (x, y)) for x, y in D]
    kq, (xm, ym) = max(vals)
    vat = r.chon([("sản phẩm I", "sản phẩm II", "máy A", "máy B", "giờ", "triệu đồng", "tấn"),
                  ("bàn", "ghế", "khâu cắt", "khâu lắp ráp", "giờ", "trăm nghìn đồng", "chiếc"),
                  ("bánh dẻo", "bánh nướng", "bột", "đường", "kg", "chục nghìn đồng", "chiếc")])
    de = T(r"Một cơ sở sản xuất hai loại @u và @v. Sản xuất một đơn vị @u cần $@a$ @g @m và $@c$ @g @n; một đơn vị @v cần $@b$ @g @m và $@d$ @g @n. Mỗi ngày cơ sở có tối đa $@p$ @g @m và $@q$ @g @n. Lãi của một đơn vị @u là $@x$ @t, của một đơn vị @v là $@y$ @t. Lãi lớn nhất mỗi ngày là bao nhiêu @t?",
           u=vat[0], v=vat[1], m=vat[2], n=vat[3], g=vat[4], t=vat[5], a=a1, b=b1, c=a2, d=b2, p=c1, q=c2, x=l1, y=l2)
    lg = T(r"Gọi $x$, $y$ là số đơn vị @u, @v. Ta có hệ $\heva{&x\ge 0,\ y\ge 0\\&@a x+@b y\le @p\\&@c x+@d y\le @q}$, lãi $F=@x x+@y y$.\\ ", u=vat[0], v=vat[1],
           a=a1, b=b1, p=c1, c=a2, d=b2, q=c2, x=l1, y=l2).replace("1 x", "x").replace("1 y", "y")
    lg += "Miền nghiệm có các đỉnh " + ", ".join("$" + td(d) + "$" for d in D) + T(r". $F$ lớn nhất bằng $@k$ tại $@p$.", k=kq, p=td((xm, ym)))
    return TLN(de, kq, lg)
