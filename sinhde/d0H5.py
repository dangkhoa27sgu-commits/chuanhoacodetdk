# -*- coding: utf-8 -*-
"""Chương 0H5 — Vectơ (chưa xét toạ độ, lớp 10).
Các đẳng thức vectơ được kiểm tra tự động bằng toạ độ affine của hình (hình bình hành, tam giác, lục giác đều);
độ dài, tích vô hướng tính trên hình cụ thể (hình vuông, chữ nhật, tam giác đều, tam giác vuông)."""
import math
from fractions import Fraction
from kmath_sinh import dang, TN, DS, TLN, Lai, L, T, F, tp, can, Can, dap_so, COS, SIN

VT = lambda s: "\\overrightarrow{%s}" % s
KHONG = "\\vec{0}"


# ---------------------------------------------------------------- hình affine (đẳng thức vectơ)
def hinh_affine(r, loai=None):
    loai = loai or r.chon(["hbh", "tg", "lgd", "hbh", "tg"])
    if loai == "hbh":
        g = {"A": (0, 0), "B": (1, 0), "C": (1, 1), "D": (0, 1), "O": (F(1, 2), F(1, 2))}
        ten = r.diem(5, tru=("O",))[:4] + ["O"]
        m = dict(zip("ABCDO", ten))
        mo = "Cho hình bình hành $%s%s%s%s$ tâm $O$." % tuple(ten[:4])
    elif loai == "tg":
        g = {"A": (0, 0), "B": (1, 0), "C": (0, 1), "M": (F(1, 2), F(1, 2)), "N": (0, F(1, 2)), "P": (F(1, 2), 0), "G": (F(1, 3), F(1, 3))}
        ten = r.diem(3, tru=("M", "N", "P", "G")) + ["M", "N", "P", "G"]
        m = dict(zip("ABCMNPG", ten))
        mo = "Cho tam giác $%s%s%s$ có $M$, $N$, $P$ lần lượt là trung điểm của các cạnh $%s%s$, $%s%s$, $%s%s$ và $G$ là trọng tâm." % (
            ten[0], ten[1], ten[2], ten[1], ten[2], ten[2], ten[0], ten[0], ten[1])
    else:
        g = {"A": (1, 0), "B": (0, 1), "C": (-1, 1), "D": (-1, 0), "E": (0, -1), "F": (1, -1), "O": (0, 0)}
        m = {k: k for k in g}
        mo = "Cho lục giác đều $ABCDEF$ tâm $O$."
    toa = {m[k]: v for k, v in g.items()}
    return toa, mo


def vec(toa, s):
    a, b = toa[s[0]], toa[s[1]]
    return (Fraction(b[0]) - a[0], Fraction(b[1]) - a[1])


def cong(u, v, k=1):
    return (u[0] + k * v[0], u[1] + k * v[1])


def cac_cap(toa):
    ds = list(toa)
    return [a + b for a in ds for b in ds if a != b]


def tim_cap(toa, v, tru=()):
    return [c for c in cac_cap(toa) if vec(toa, c) == v and c not in tru]


def bieu_thuc(ds):
    """[(hệ số, 'AB')] → LaTeX."""
    s = ""
    for k, c in ds:
        if k == 0:
            continue
        hs = "" if abs(k) == 1 else L(abs(k))
        s += ("-" if k < 0 else ("+" if s else "")) + hs + VT(c)
    return s or KHONG


def gia_tri(toa, ds):
    v = (Fraction(0), Fraction(0))
    for k, c in ds:
        v = cong(v, vec(toa, c), k)
    return v


def ten_vt(toa, v, r):
    if v == (0, 0):
        return KHONG
    ds = tim_cap(toa, v)
    if not ds:
        return None
    return VT(r.chon(ds))


# ================================================================ BÀI 1 — KHÁI NIỆM VECTƠ
@dang("0H5-1-1", muc="N", loai="tln", ten="Đếm số vectơ tạo bởi các điểm")
def dem_vecto(r):
    n = r.so(3, 15)
    hinh = {3: "ba đỉnh của một tam giác", 4: "bốn đỉnh của một tứ giác", 5: "năm đỉnh của một ngũ giác", 6: "sáu đỉnh của một lục giác"}
    khac0 = r.chon([True, True, False, "dau"])
    mo = hinh.get(n, "$%d$ điểm phân biệt" % n)
    if khac0 == "dau":
        de = "Cho %s, trong đó có điểm $A$. Có bao nhiêu vectơ khác vectơ-không có điểm đầu là $A$ và điểm cuối là một trong các điểm còn lại?" % (mo if n > 6 else "các điểm là " + mo)
        return TLN(de, n - 1, "Điểm cuối là một trong $%d$ điểm còn lại: có $%d$ vectơ." % (n - 1, n - 1))
    if khac0:
        de = "Có bao nhiêu vectơ khác vectơ-không có điểm đầu và điểm cuối là %s?" % mo
        kq = n * (n - 1)
        lg = "Mỗi vectơ ứng với một cặp điểm có thứ tự: $%d\\cdot %d=%d$." % (n, n - 1, kq)
    else:
        de = "Có bao nhiêu vectơ (kể cả vectơ-không) có điểm đầu và điểm cuối thuộc tập hợp gồm %s?" % mo
        kq = n * (n - 1) + 1
        lg = "Có $%d\\cdot %d=%d$ vectơ khác vectơ-không và thêm vectơ-không: $%d$." % (n, n - 1, n * (n - 1), kq)
    return TLN(de, kq, lg)


@dang("0H5-1-1", muc="N", loai="tn", ten="Khái niệm vectơ, vectơ-không")
def lt_vecto(r):
    A, B = r.diem(2)
    bo = [
        ("Vectơ có điểm đầu $%s$, điểm cuối $%s$ được kí hiệu là" % (A, B), "$" + VT(A + B) + "$", ["$" + VT(B + A) + "$", "$%s%s$" % (A, B), "$\\overline{%s%s}$" % (A, B), "$|%s|$" % VT(A + B)],
         "Kí hiệu vectơ có điểm đầu $%s$, điểm cuối $%s$ là $%s$." % (A, B, VT(A + B))),
        ("Vectơ-không là vectơ", "có điểm đầu và điểm cuối trùng nhau", ["có độ dài bằng $1$", "có điểm đầu là gốc toạ độ", "không có hướng nào", "vuông góc với mọi vectơ"],
         "Vectơ-không là vectơ có điểm đầu và điểm cuối trùng nhau."),
        ("Khẳng định nào sau đây đúng?", "Vectơ-không cùng phương, cùng hướng với mọi vectơ", ["Vectơ-không không cùng phương với vectơ nào", "Vectơ-không có độ dài bằng $1$",
                                                                                         "Hai vectơ cùng phương thì cùng hướng", "Hai vectơ cùng độ dài thì bằng nhau"],
         "Quy ước: vectơ-không cùng phương, cùng hướng với mọi vectơ."),
        ("Độ dài của vectơ $%s$ là" % VT(A + B), "khoảng cách giữa hai điểm $%s$ và $%s$" % (A, B), ["toạ độ của điểm $%s$" % B, "luôn bằng $1$", "hướng từ $%s$ đến $%s$" % (A, B), "giá của vectơ"],
         "$|%s|=%s%s$." % (VT(A + B), A, B)),
    ]
    de, d, sai, lg = r.chon(bo)
    return TN(de, d, r.tron(sai), lg, bao=False)


@dang("0H5-1-2", muc="H", loai="tn", ten="Phương, hướng của các vectơ")
def phuong_huong(r):
    toa, mo = hinh_affine(r)
    for _ in range(40):
        c = r.chon(cac_cap(toa))
        v = vec(toa, c)
        cung = [x for x in cac_cap(toa) if x != c and _ti_so(vec(toa, x), v) is not None and _ti_so(vec(toa, x), v) > 0]
        nguoc = [x for x in cac_cap(toa) if _ti_so(vec(toa, x), v) is not None and _ti_so(vec(toa, x), v) < 0]
        khac = [x for x in cac_cap(toa) if _ti_so(vec(toa, x), v) is None]
        if cung and len(nguoc) + len(khac) >= 3:
            break
    else:
        raise Lai()
    hoi = r.dung()
    if hoi:
        dung = VT(r.chon(cung))
        sai = [VT(x) for x in r.chon_k(nguoc, min(2, len(nguoc)))] + [VT(x) for x in r.chon_k(khac, min(3, len(khac)))]
        de = mo + " Vectơ nào sau đây cùng hướng với vectơ $%s$?" % VT(c)
        lg = "Vectơ $%s$ cùng phương và cùng chiều với $%s$." % (dung, VT(c))
    else:
        dung = VT(r.chon(nguoc))
        sai = [VT(x) for x in r.chon_k(cung, min(2, len(cung)))] + [VT(x) for x in r.chon_k(khac, min(3, len(khac)))]
        de = mo + " Vectơ nào sau đây ngược hướng với vectơ $%s$?" % VT(c)
        lg = "Vectơ $%s$ cùng phương nhưng ngược chiều với $%s$." % (dung, VT(c))
    return TN(de, dung, r.tron(sai), lg)


def _ti_so(u, v):
    """u = k v ? trả k (k≠0) hoặc None."""
    if u[0] * v[1] - u[1] * v[0] != 0 or u == (0, 0):
        return None
    return u[0] / v[0] if v[0] != 0 else u[1] / v[1]


@dang("0H5-1-3", muc="N", loai="tn", ten="Hai vectơ bằng nhau")
def bang_nhau(r):
    toa, mo = hinh_affine(r)
    for _ in range(40):
        c = r.chon(cac_cap(toa))
        v = vec(toa, c)
        bang = tim_cap(toa, v, tru=(c,))
        if bang:
            break
    else:
        raise Lai()
    dung = VT(r.chon(bang))
    sai = [VT(x) for x in cac_cap(toa) if vec(toa, x) != v and (_ti_so(vec(toa, x), v) is not None or r.dung(0.3))]
    de = mo + " Vectơ nào sau đây bằng vectơ $%s$?" % VT(c)
    return TN(de, dung, r.tron(sai), "Vectơ $%s$ cùng hướng và cùng độ dài với $%s$ nên $%s=%s$." % (dung, VT(c), dung, VT(c)))


@dang("0H5-1-3", muc="H", loai="ds", ten="Đúng/Sai: vectơ bằng nhau, đối nhau, cùng phương")
def ds_vecto(r):
    toa, mo = hinh_affine(r)
    cap = cac_cap(toa)
    y = []
    gap = set()
    while len(y) < 4:
        c1, c2 = r.chon_k(cap, 2)
        if (c1, c2) in gap:
            continue
        gap.add((c1, c2))
        u, v = vec(toa, c1), vec(toa, c2)
        k = r.chon(["bang", "doi", "phuong"])
        if k == "bang":
            d = u == v
            if not d and r.dung(0.6):
                ds = tim_cap(toa, u, tru=(c1,))
                if ds:
                    c2, d = r.chon(ds), True
            y.append(("$%s=%s$." % (VT(c1), VT(c2)), d, "Hai vectơ %s." % ("cùng hướng, cùng độ dài" if d else "không bằng nhau")))
        elif k == "doi":
            d = u == (-v[0], -v[1])
            if not d and r.dung(0.6):
                ds = tim_cap(toa, (-u[0], -u[1]), tru=(c1[::-1],))
                if ds:
                    c2, d = r.chon(ds), True
            y.append(("$%s=-%s$." % (VT(c1), VT(c2)), d, "Hai vectơ %s." % ("ngược hướng, cùng độ dài" if d else "không đối nhau")))
        else:
            d = _ti_so(u, vec(toa, c2)) is not None
            if not d and r.dung(0.5):
                ds = [x for x in cap if x not in (c1, c1[::-1]) and _ti_so(vec(toa, x), u) is not None]
                if ds:
                    c2, d = r.chon(ds), True
            y.append(("Hai vectơ $%s$ và $%s$ cùng phương." % (VT(c1), VT(c2)), d, "Giá của hai vectơ %s." % ("song song hoặc trùng nhau" if d else "cắt nhau")))
    return DS(mo, y)


@dang("0H5-1-4", muc="N", loai="tn", ten="Hai vectơ đối nhau")
def doi_nhau(r):
    toa, mo = hinh_affine(r)
    for _ in range(40):
        c = r.chon(cac_cap(toa))
        v = vec(toa, c)
        doi = tim_cap(toa, (-v[0], -v[1]), tru=(c[::-1],))
        if doi:
            break
    else:
        raise Lai()
    dung = VT(r.chon(doi))
    sai = [VT(x) for x in cac_cap(toa) if vec(toa, x) != (-v[0], -v[1]) and _ti_so(vec(toa, x), v) is not None] + [VT(x) for x in r.chon_k(cac_cap(toa), 4) if vec(toa, x) != (-v[0], -v[1])]
    de = mo + " Vectơ nào sau đây là vectơ đối của vectơ $%s$?" % VT(c)
    return TN(de, dung, r.tron(sai), "Vectơ $%s$ ngược hướng và cùng độ dài với $%s$." % (dung, VT(c)))


# ---------------------------------------------------------------- hình có số đo (độ dài, tích vô hướng)
def hinh_so(r, loai=None):
    """Trả (toạ độ, k, mô tả, tên): độ dài thật của (x, y) là sqrt(x^2 + k y^2)."""
    loai = loai or r.chon(["vuong", "cn", "deu", "tgv"])
    a = r.so(1, 6) * 2
    if loai == "vuong":
        g = {"A": (0, 0), "B": (a, 0), "C": (a, a), "D": (0, a), "O": (F(a, 2), F(a, 2)), "M": (a, F(a, 2))}
        return g, 1, "Cho hình vuông $ABCD$ tâm $O$ có cạnh bằng $%d$, $M$ là trung điểm của $BC$." % a, loai
    if loai == "cn":
        b = r.so(1, 6) * 2
        if b == a:
            b += 2
        g = {"A": (0, 0), "B": (a, 0), "C": (a, b), "D": (0, b), "O": (F(a, 2), F(b, 2))}
        return g, 1, "Cho hình chữ nhật $ABCD$ tâm $O$ có $AB=%d$, $AD=%d$." % (a, b), loai
    if loai == "deu":
        g = {"A": (0, 0), "B": (a, 0), "C": (F(a, 2), F(a, 2)), "M": (F(3 * a, 4), F(a, 4)), "G": (F(a, 2), F(a, 6))}
        return g, 3, "Cho tam giác đều $ABC$ có cạnh bằng $%d$, $M$ là trung điểm của $BC$ và $G$ là trọng tâm." % a, loai
    b = r.so(1, 6) * 2
    g = {"A": (0, 0), "B": (a, 0), "C": (0, b), "M": (F(a, 2), F(b, 2))}
    return g, 1, "Cho tam giác $ABC$ vuông tại $A$ có $AB=%d$, $AC=%d$, $M$ là trung điểm của $BC$." % (a, b), loai


def do_dai(u, k):
    return can(u[0] * u[0] + k * u[1] * u[1])


def tich(u, v, k):
    return u[0] * v[0] + k * u[1] * v[1]


def nhieu_so(x):
    ds = []
    for f in (lambda: x * 2, lambda: x * F(1, 2), lambda: x * can(2), lambda: x * can(3), lambda: x + 1, lambda: x + 2, lambda: x * 3):
        try:
            ds.append(f())
        except Exception:
            pass
    return ds


def tn_so(de, x, lg):
    sai = []
    for v in nhieu_so(x):
        try:
            if v != x and L(v) not in [L(s) for s in sai]:
                sai.append(v)
        except Exception:
            pass
    return TN(de, x, sai, lg)


@dang("0H5-1-5", muc="N", loai="tn", ten="Độ dài của một vectơ")
def do_dai_vt(r):
    g, k, mo, _ = hinh_so(r)
    cap = [a + b for a in g for b in g if a != b]
    c = r.chon(cap)
    d = do_dai(vec(g, c), k)
    de = mo + " Độ dài của vectơ $%s$ bằng" % VT(c)
    return tn_so(de, d, "$|%s|=%s%s=%s$." % (VT(c), c[0], c[1], L(d)))


@dang("0H5-1-6", muc="H", loai="tln", ten="Toán thực tế: vận tốc, lực (biểu diễn vectơ)")
def thuc_te_vt(r):
    v1, v2 = r.so(2, 15), r.so(1, 8)
    kieu = r.chon(["xuoi", "nguoc", "vuong"])
    if kieu == "xuoi":
        de = "Một ca nô chạy với vận tốc riêng $%d$ km/h xuôi theo dòng nước chảy với vận tốc $%d$ km/h. Tính độ lớn vận tốc thực của ca nô (km/h)." % (v1, v2)
        return TLN(de, v1 + v2, "Hai vectơ vận tốc cùng hướng nên độ lớn vận tốc thực là $%d+%d=%d$ (km/h)." % (v1, v2, v1 + v2))
    if kieu == "nguoc":
        if v1 <= v2:
            raise Lai()
        de = "Một ca nô chạy với vận tốc riêng $%d$ km/h ngược dòng nước chảy với vận tốc $%d$ km/h. Tính độ lớn vận tốc thực của ca nô (km/h)." % (v1, v2)
        return TLN(de, v1 - v2, "Hai vectơ vận tốc ngược hướng nên độ lớn vận tốc thực là $%d-%d=%d$ (km/h)." % (v1, v2, v1 - v2))
    kq = math.hypot(v1, v2)
    de = "Một chiếc thuyền chạy với vận tốc riêng $%d$ km/h theo hướng vuông góc với bờ sông, dòng nước chảy với vận tốc $%d$ km/h. Tính độ lớn vận tốc thực của thuyền (km/h, \\textit{làm tròn kết quả đến hàng phần mười})." % (v1, v2)
    return TLN(de, kq, "Hai vectơ vận tốc vuông góc nên độ lớn vận tốc thực là $\\sqrt{%d^2+%d^2}\\approx %s$ (km/h)." % (v1, v2, tp(kq, 1)), n=1)


# ================================================================ BÀI 2 — TỔNG VÀ HIỆU HAI VECTƠ
def chasles(r):
    """Điểm ở vị trí tổng quát; biểu thức gồm 2–4 vectơ."""
    ten = r.diem(5)
    toa = {t: (r.so(-50, 50), r.so(-50, 50)) for t in ten}
    for _ in range(80):
        n = r.so(2, 4)
        ds = [(r.chon([1, -1]), "".join(r.chon_k(ten, 2))) for _ in range(n)]
        v = gia_tri(toa, ds)
        kq = KHONG if v == (0, 0) else (VT(tim_cap(toa, v)[0]) if tim_cap(toa, v) else None)
        if kq:
            return toa, ds, kq, ten
    raise Lai()


@dang("0H5-2-1", muc="N", loai="tn", ten="Thu gọn tổng, hiệu các vectơ (quy tắc ba điểm)")
def thu_gon(r):
    toa, ds, kq, ten = chasles(r)
    v = gia_tri(toa, ds)
    sai = set()
    if kq != KHONG:
        sai.add(KHONG)
        c = kq.split("{")[1][:2]
        sai.add(VT(c[::-1]))
    for _ in range(30):
        c = "".join(r.chon_k(ten, 2))
        if vec(toa, c) != v:
            sai.add(VT(c))
    sai.discard(kq)
    de = T(r"Cho các điểm @d phân biệt. Thu gọn $@b$ ta được", d=", ".join("$%s$" % t for t in sorted(set("".join(c for _, c in ds)))), b=bieu_thuc(ds))
    lg = "Áp dụng quy tắc ba điểm $%s+%s=%s$ và $%s-%s=%s$, ta được $%s=%s$." % (VT("XY"), VT("YZ"), VT("XZ"), VT("YZ"), VT("YX"), VT("XZ"), bieu_thuc(ds), kq)
    return TN(de, kq, r.tron(list(sai)), lg)


@dang("0H5-2-2", muc="H", loai="tn", ten="Đẳng thức vectơ đúng (sai)")
def dang_thuc(r):
    toa, mo = hinh_affine(r)
    cap = cac_cap(toa)
    dung, sai = None, []
    for _ in range(300):
        ds = [(r.chon([1, -1]), c) for c in r.chon_k(cap, 2)]
        v = gia_tri(toa, ds)
        if v == (0, 0):
            ve = KHONG
        else:
            p = tim_cap(toa, v)
            if not p:
                continue
            ve = VT(r.chon(p))
        if dung is None:
            dung = "%s=%s" % (bieu_thuc(ds), ve)
        elif len(sai) < 3:
            # biến sai: đổi vế phải
            c = r.chon(cap)
            if vec(toa, c) != v:
                s = "%s=%s" % (bieu_thuc(ds), VT(c))
                if s not in sai:
                    sai.append(s)
        else:
            break
    if dung is None or len(sai) < 3:
        raise Lai()
    hoi = r.dung(0.7)
    if hoi:
        return TN(mo + " Đẳng thức nào sau đây đúng?", dung, sai, "Áp dụng quy tắc ba điểm, quy tắc hình bình hành ta thấy $%s$." % dung)
    # hỏi sai: lấy 1 sai làm đáp án, cần 3 đúng
    dungs = [dung]
    for _ in range(300):
        ds = [(r.chon([1, -1]), c) for c in r.chon_k(cap, 2)]
        v = gia_tri(toa, ds)
        ve = KHONG if v == (0, 0) else (VT(r.chon(tim_cap(toa, v))) if tim_cap(toa, v) else None)
        if ve and "%s=%s" % (bieu_thuc(ds), ve) not in dungs:
            dungs.append("%s=%s" % (bieu_thuc(ds), ve))
        if len(dungs) == 3:
            break
    if len(dungs) < 3:
        raise Lai()
    return TN(mo + " Đẳng thức nào sau đây \\textbf{sai}?", sai[0], dungs, "Kiểm tra từng đẳng thức bằng quy tắc ba điểm, quy tắc hình bình hành; đẳng thức $%s$ sai." % sai[0])


def mo_ta_diem(toa, P, ten):
    """Mô tả điểm P theo các điểm có tên trong hình (trùng điểm, trung điểm, đỉnh thứ tư hình bình hành)."""
    ds = []
    for t, q in toa.items():
        if q == P:
            ds.append("$%s$ trùng với điểm $%s$" % (ten, t))
    ten_ds = list(toa)
    for i in range(len(ten_ds)):
        for j in range(i + 1, len(ten_ds)):
            a, b = toa[ten_ds[i]], toa[ten_ds[j]]
            if ((Fraction(a[0]) + b[0]) / 2, (Fraction(a[1]) + b[1]) / 2) == P:
                ds.append("$%s$ là trung điểm của đoạn $%s%s$" % (ten, ten_ds[i], ten_ds[j]))
    for x in ten_ds:
        for y in ten_ds:
            for z in ten_ds:
                if len({x, y, z}) == 3 and y < z:
                    a, b, c = toa[x], toa[y], toa[z]
                    if (Fraction(b[0]) + c[0] - a[0], Fraction(b[1]) + c[1] - a[1]) == P:
                        ds.append("$%s%s%s%s$ là hình bình hành" % (x, y, ten, z))
    return ds


@dang("0H5-2-3", muc="V", loai="tn", ten="Xác định điểm thoả mãn đẳng thức vectơ (tổng, hiệu)")
def tim_diem_tong(r):
    ten = r.diem(3, tru=("M",))
    toa = {ten[0]: (0, 0), ten[1]: (1, 0), ten[2]: (0, 1)}
    kieu = r.chon(["hbh", "trung", "hbh2", "trung2"])
    A, B, C = ten
    if kieu == "hbh":
        bt, P = "%s+%s=%s" % (VT("M" + A), VT("M" + C), VT("M" + B)), (1, 1)   # A + C - B → MA+MC = MB ⇔ M = A + C - B
        P = (Fraction(toa[A][0] + toa[C][0] - toa[B][0]), Fraction(toa[A][1] + toa[C][1] - toa[B][1]))
    elif kieu == "hbh2":
        bt = "%s-%s=%s" % (VT(A + "M"), VT(A + B), VT(A + C))
        P = (Fraction(toa[B][0] + toa[C][0] - toa[A][0]), Fraction(toa[B][1] + toa[C][1] - toa[A][1]))
    elif kieu == "trung":
        bt = "%s+%s=%s" % (VT("M" + B), VT("M" + C), KHONG)
        P = (Fraction(toa[B][0] + toa[C][0], 2), Fraction(toa[B][1] + toa[C][1], 2))
    else:
        bt = "%s=%s" % (VT(A + "M"), VT("M" + B))
        P = (Fraction(toa[A][0] + toa[B][0], 2), Fraction(toa[A][1] + toa[B][1], 2))
    mt = mo_ta_diem(toa, P, "M")
    if not mt:
        raise Lai()
    dung = mt[0]
    # nhiễu: mô tả điểm khác
    sai = []
    for Q in [(0, 0), (1, 0), (0, 1), (F(1, 2), F(1, 2)), (F(1, 2), 0), (0, F(1, 2)), (1, 1), (-1, 1), (1, -1)]:
        Q = (Fraction(Q[0]), Fraction(Q[1]))
        if Q != P:
            for x in mo_ta_diem(toa, Q, "M"):
                if x not in sai and x != dung:
                    sai.append(x)
    de = "Cho tam giác $%s%s%s$. Điểm $M$ thoả mãn $%s$. Khẳng định nào sau đây đúng?" % (A, B, C, bt)
    return TN(de, dung, r.tron(sai), "Biến đổi đẳng thức bằng quy tắc ba điểm ta được: " + dung + ".", bao=False)


@dang("0H5-2-4", muc="H", loai="tn", ten="Độ dài của vectơ tổng, hiệu")
def do_dai_tong(r):
    g, k, mo, _ = hinh_so(r)
    cap = [a + b for a in g for b in g if a != b]
    for _ in range(50):
        c1, c2 = r.chon_k(cap, 2)
        s = r.chon([1, -1])
        v = cong(vec(g, c1), vec(g, c2), s)
        if v != (0, 0):
            break
    d = do_dai(v, k)
    de = mo + " Tính $\\left|%s%s%s\\right|$." % (VT(c1), "+" if s > 0 else "-", VT(c2))
    return tn_so(de, d, "Dùng quy tắc ba điểm, quy tắc hình bình hành đưa về một vectơ rồi tính độ dài: $\\left|%s%s%s\\right|=%s$." % (VT(c1), "+" if s > 0 else "-", VT(c2), L(d)))


@dang("0H5-2-4", muc="V", loai="tln", ten="Độ dài vectơ tổng, hiệu (trả lời ngắn)")
def do_dai_tong_tln(r):
    g, k, mo, _ = hinh_so(r)
    cap = [a + b for a in g for b in g if a != b]
    for _ in range(50):
        c1, c2 = r.chon_k(cap, 2)
        s = r.chon([1, -1])
        v = cong(vec(g, c1), vec(g, c2), s)
        if v != (0, 0):
            break
    d = do_dai(v, k)
    try:
        dap_so(d)
        n, lt = None, ""
    except Lai:
        n, lt = 2, " (\\textit{làm tròn kết quả đến hàng phần trăm})"
    de = mo + " Tính $\\left|%s%s%s\\right|$%s." % (VT(c1), "+" if s > 0 else "-", VT(c2), lt)
    return TLN(de, d, "$\\left|%s%s%s\\right|=%s%s$." % (VT(c1), "+" if s > 0 else "-", VT(c2), L(d), "" if n is None else "\\approx " + tp(d, 2)), n=n)


@dang("0H5-2-5", muc="V", loai="tln", ten="Cực trị hình học (tổng, hiệu vectơ)")
def cuc_tri_tong(r):
    a, b = r.so(2, 10), r.so(2, 10)
    kieu = r.dung()
    if kieu:
        de = "Cho hình chữ nhật $ABCD$ có $AB=%d$, $AD=%d$. Điểm $M$ di động trên cạnh $CD$. Tìm giá trị nhỏ nhất của $\\left|%s+%s\\right|$." % (a, b, VT("MA"), VT("MB"))
        return TLN(de, 2 * b, "Gọi $I$ là trung điểm $AB$: $%s+%s=2%s$. $MI$ nhỏ nhất bằng khoảng cách từ $I$ đến $CD$ là $%d$. Vậy giá trị nhỏ nhất là $%d$." % (VT("MA"), VT("MB"), VT("MI"), b, 2 * b))
    de = "Cho hình chữ nhật $ABCD$ có $AB=%d$, $AD=%d$. Điểm $M$ di động trên cạnh $BC$. Tìm giá trị nhỏ nhất của $\\left|%s+%s\\right|$." % (a, b, VT("MA"), VT("MD"))
    return TLN(de, 2 * a, "Gọi $J$ là trung điểm $AD$: $%s+%s=2%s$. $MJ\\ge %d$ (khoảng cách giữa $AD$ và $BC$). Vậy giá trị nhỏ nhất là $%d$." % (VT("MA"), VT("MD"), VT("MJ"), a, 2 * a))


@dang("0H5-2-6", muc="V", loai="tln", ten="Toán thực tế: tổng hợp lực")
def tong_luc(r):
    F1, F2 = r.so(3, 40), r.so(3, 40)
    g = r.chon([60, 90, 120, 90, 45])
    kq = math.sqrt(F1 * F1 + F2 * F2 + 2 * F1 * F2 * math.cos(math.radians(g)))
    de = "Hai lực $\\vec{F_1}$, $\\vec{F_2}$ cùng tác động vào một vật, có độ lớn lần lượt $%d$ N và $%d$ N, hợp với nhau góc $%d^\\circ$. Tính độ lớn hợp lực (đơn vị: N, \\textit{làm tròn kết quả đến hàng phần mười})." % (F1, F2, g)
    lg = "$|\\vec F|^2=%d^2+%d^2+2\\cdot %d\\cdot %d\\cos %d^\\circ$, suy ra $|\\vec F|\\approx %s$ (N)." % (F1, F2, F1, F2, g, tp(kq, 1))
    if len(tp(kq, 1).replace("{,}", ",")) > 4:
        raise Lai()
    return TLN(de, kq, lg, n=1)


# ================================================================ BÀI 3 — TÍCH CỦA MỘT SỐ VỚI VECTƠ
@dang("0H5-3-1", muc="N", loai="tn", ten="Tích của một số với vectơ (trung điểm, trọng tâm)")
def k_vecto(r):
    toa, mo = hinh_affine(r, r.chon(["tg", "hbh"]))
    cap = cac_cap(toa)
    for _ in range(100):
        c1, c2 = r.chon_k(cap, 2)
        k = _ti_so(vec(toa, c1), vec(toa, c2))
        if k is not None and abs(k) != 1:
            break
    else:
        raise Lai()
    dung = "%s=%s%s" % (VT(c1), L(k) if k != -1 else "-", VT(c2))
    sai = ["%s=%s%s" % (VT(c1), L(x), VT(c2)) for x in {-k, 1 / k, -1 / k, 2 * k, k / 2, 3 * k} if x != k and abs(x) != 1]
    de = mo + " Khẳng định nào sau đây đúng?"
    return TN(de, dung, sai, "Hai vectơ cùng phương, so sánh hướng và độ dài ta được $%s$." % dung)


@dang("0H5-3-2", muc="H", loai="tn", ten="Biến đổi đẳng thức vectơ (trung điểm, trọng tâm)")
def bien_doi(r):
    ten = r.diem(3, tru=("M", "I", "G"))
    A, B, C = ten
    bo = [
        ("$I$ là trung điểm của đoạn $%s%s$, $M$ là điểm bất kì" % (A, B), "%s+%s=2%s" % (VT("M" + A), VT("M" + B), VT("MI")),
         ["%s+%s=%s" % (VT("M" + A), VT("M" + B), VT("MI")), "%s+%s=\\dfrac{1}{2}%s" % (VT("M" + A), VT("M" + B), VT("MI")), "%s-%s=2%s" % (VT("M" + A), VT("M" + B), VT("MI")),
          "%s+%s=2%s" % (VT("M" + A), VT("M" + B), VT("IM"))]),
        ("$G$ là trọng tâm tam giác $%s%s%s$, $M$ là điểm bất kì" % (A, B, C), "%s+%s+%s=3%s" % (VT("M" + A), VT("M" + B), VT("M" + C), VT("MG")),
         ["%s+%s+%s=%s" % (VT("M" + A), VT("M" + B), VT("M" + C), VT("MG")), "%s+%s+%s=2%s" % (VT("M" + A), VT("M" + B), VT("M" + C), VT("MG")),
          "%s+%s+%s=3%s" % (VT("M" + A), VT("M" + B), VT("M" + C), VT("GM")), "%s+%s+%s=\\dfrac{1}{3}%s" % (VT("M" + A), VT("M" + B), VT("M" + C), VT("MG"))]),
        ("$G$ là trọng tâm tam giác $%s%s%s$" % (A, B, C), "%s+%s+%s=%s" % (VT("G" + A), VT("G" + B), VT("G" + C), KHONG),
         ["%s+%s+%s=%s" % (VT(A + "G"), VT(B + "G"), VT("G" + C), KHONG), "%s+%s=%s" % (VT("G" + A), VT("G" + B), VT("G" + C)), "%s+%s+%s=3%s" % (VT("G" + A), VT("G" + B), VT("G" + C), VT(A + B)),
          "%s+%s=2%s" % (VT("G" + A), VT("G" + B), VT("G" + C))]),
        ("$I$ là trung điểm của đoạn $%s%s$" % (A, B), "%s+%s=%s" % (VT("I" + A), VT("I" + B), KHONG),
         ["%s=%s" % (VT("I" + A), VT("I" + B)), "%s+%s=%s" % (VT(A + "I"), VT("I" + B), KHONG), "%s=2%s" % (VT(A + B), VT("I" + B)) if False else "%s=2%s" % (VT(A + B), VT(B + "I")),
          "%s-%s=%s" % (VT("I" + A), VT("I" + B), KHONG)]),
    ]
    gt, dung, sai = r.chon(bo)
    return TN("Cho %s. Khẳng định nào sau đây đúng?" % gt, dung, r.tron(sai), "Theo tính chất trung điểm, trọng tâm: $%s$." % dung)


@dang("0H5-3-3", muc="V", loai="tn", ten="Xác định điểm thoả mãn đẳng thức vectơ (tích với số)")
def tim_diem_k(r):
    A, B = r.diem(2, tru=("I",))
    p, q = r.chon([(1, 2), (2, 1), (1, 3), (3, 1), (2, 3), (3, 2), (1, 4)])
    am = r.dung()
    if not am:
        # p IA + q IB = 0  ⇒ I nằm giữa A, B, AI = q/(p+q) AB
        bt = "%s%s+%s%s=%s" % ("" if p == 1 else p, VT("I" + A), "" if q == 1 else q, VT("I" + B), KHONG)
        t = F(q, p + q)
        dung = "$I$ thuộc đoạn $%s%s$ và $%sI=%s%s%s$" % (A, B, A, L(t), A, B)
        sai = ["$I$ thuộc đoạn $%s%s$ và $%sI=%s%s%s$" % (A, B, A, L(1 - t), A, B), "$I$ nằm ngoài đoạn $%s%s$ và $%sI=%s%s%s$" % (A, B, A, L(t), A, B),
               "$I$ thuộc đoạn $%s%s$ và $%sI=%s%s%s$" % (A, B, A, L(F(p, q)) if p != q else "2", A, B), "$I$ là trung điểm của $%s%s$" % (A, B)]
        lg = "$%s\\Leftrightarrow %s=%s%s$. Vậy %s." % (bt, VT(A + "I"), L(t), VT(A + B), dung)
    else:
        if p == q:
            raise Lai()
        bt = "%s%s-%s%s=%s" % ("" if p == 1 else p, VT("I" + A), "" if q == 1 else q, VT("I" + B), KHONG)
        t = F(-q, p - q)  # AI = t AB
        dung = "$I$ thuộc đường thẳng $%s%s$ và $%s=%s%s$" % (A, B, VT(A + "I"), L(t), VT(A + B))
        sai = ["$I$ thuộc đường thẳng $%s%s$ và $%s=%s%s$" % (A, B, VT(A + "I"), L(-t), VT(A + B)), "$I$ thuộc đường thẳng $%s%s$ và $%s=%s%s$" % (A, B, VT(A + "I"), L(1 - t), VT(A + B)),
               "$I$ thuộc đường thẳng $%s%s$ và $%s=%s%s$" % (A, B, VT(A + "I"), L(1 / t), VT(A + B)), "$I$ là trung điểm của $%s%s$" % (A, B)]
        lg = "$%s\\Leftrightarrow %s=%s%s$." % (bt, VT(A + "I"), L(t), VT(A + B))
    de = "Cho đoạn thẳng $%s%s$. Điểm $I$ thoả mãn $%s$. Khẳng định nào sau đây đúng?" % (A, B, bt)
    return TN(de, dung, [s for s in sai if s != dung], lg, bao=False)


@dang("0H5-3-4", muc="V", loai="tln", ten="Hai vectơ cùng phương, ba điểm thẳng hàng")
def cung_phuong(r):
    a, b = r.vecto()
    p, q = r.so(-5, 5, khac0=True), r.so(-5, 5, khac0=True)
    t = r.chon([F(1, 2), 2, -2, 3, -3, F(-1, 2), F(3, 2), F(1, 3)])
    # u = p a + q b; v = k a + (t q) b cùng phương ⇔ k = t p
    k = t * p
    if (t * q).denominator != 1 or k.denominator != 1:
        raise Lai()
    tq = int(t * q)
    vb = lambda c, x: ("" if c == 1 else ("-" if c == -1 else L(c))) + "\\vec{%s}" % x
    u = vb(p, a) + ("+" if q > 0 else "") + vb(q, b)
    v = "k\\vec{%s}" % a + ("+" if tq > 0 else "") + vb(tq, b)
    de = "Cho hai vectơ $\\vec{%s}$, $\\vec{%s}$ không cùng phương. Tìm $k$ để hai vectơ $\\vec{x}=%s$ và $\\vec{y}=%s$ cùng phương." % (a, b, u, v)
    lg = "$\\vec y$ cùng phương $\\vec x$ $\\Leftrightarrow \\vec y=t\\vec x$; so sánh hệ số của $\\vec{%s}$: $%d=%d t\\Rightarrow t=%s$; khi đó $k=%s\\cdot %s=%s$." % (b, tq, q, L(t), L(t), L(p), L(k))
    return TLN(de, k, lg)


@dang("0H5-3-5", muc="H", loai="tln", ten="Phân tích một vectơ theo hai vectơ không cùng phương")
def phan_tich(r):
    A, B, C = r.diem(3, tru=("M", "N", "G", "K"))
    kieu = r.chon(["trung", "tam", "chia", "chia2"])
    if kieu == "trung":
        x, y, mo, v = F(1, 2), F(1, 2), "$M$ là trung điểm của $%s%s$" % (B, C), VT(A + "M")
    elif kieu == "tam":
        x, y, mo, v = F(1, 3), F(1, 3), "$G$ là trọng tâm tam giác $%s%s%s$" % (A, B, C), VT(A + "G")
    elif kieu == "chia":
        t = r.chon([F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(2, 5), F(3, 5)])
        x, y, mo, v = 1 - t, t, "$K$ thuộc cạnh $%s%s$ sao cho $%sK=%s%s%s$" % (B, C, B, L(t), B, C), VT(A + "K")
    else:
        t = r.chon([F(1, 3), F(2, 3), F(1, 2), F(1, 4), F(3, 4)])
        # BN với N trên AC: AN = t AC → BN = -AB + t AC
        x, y, mo, v = F(-1), t, "$N$ thuộc cạnh $%s%s$ sao cho $%sN=%s%s%s$" % (A, C, A, L(t), A, C), VT(B + "N")
    hoi = r.chon(["x+y", "x-y", "xy"])
    kq = {"x+y": x + y, "x-y": x - y, "xy": x * y}[hoi]
    try:
        dap_so(kq)
        n, lt = None, ""
    except Lai:
        n, lt = 2, " (\\textit{làm tròn kết quả đến hàng phần trăm})"
    de = "Cho tam giác $%s%s%s$, %s. Biết $%s=x%s+y%s$. Tính $%s$%s." % (A, B, C, mo, v, VT(A + B), VT(A + C), hoi.replace("xy", "x\\cdot y"), lt)
    lg = "Ta có $%s=%s%s%s%s$, suy ra $x=%s$, $y=%s$ và $%s=%s$." % (v, L(x) if x not in (1, -1) else ("" if x == 1 else "-"), VT(A + B), "+" if y > 0 else "", L(y) + VT(A + C), L(x), L(y),
                                                                     hoi.replace("xy", "x\\cdot y"), L(kq))
    return TLN(de, kq, lg, n=n)


@dang("0H5-3-6", muc="V", loai="tn", ten="Độ dài vectơ dạng tổng có hệ số")
def do_dai_k(r):
    g, k, mo, _ = hinh_so(r)
    cap = [a + b for a in g for b in g if a != b]
    for _ in range(60):
        c1, c2 = r.chon_k(cap, 2)
        p, q = r.chon([1, 2, 3, -2]), r.chon([1, -1, 2, -2, 3])
        v = cong(tuple(p * x for x in vec(g, c1)), vec(g, c2), q)
        if v != (0, 0) and not (abs(p) == 1 and abs(q) == 1):
            break
    else:
        raise Lai()
    d = do_dai(v, k)
    bt = bieu_thuc([(p, c1), (q, c2)])
    return tn_so(mo + " Tính $\\left|%s\\right|$." % bt, d, "Biểu diễn theo hai vectơ vuông góc (hoặc dùng quy tắc hình bình hành) ta được $\\left|%s\\right|=%s$." % (bt, L(d)))


@dang("0H5-3-7", muc="V", loai="tn", ten="Tập hợp điểm thoả mãn đẳng thức vectơ")
def tap_hop(r):
    A, B, C = r.diem(3, tru=("M", "I", "G"))
    k = r.so(2, 6)
    bo = [
        ("\\left|%s+%s\\right|=\\left|%s-%s\\right|" % (VT("M" + A), VT("M" + B), VT("M" + A), VT("M" + B)), "đường tròn đường kính $%s%s$" % (A, B),
         ["đường trung trực của đoạn $%s%s$" % (A, B), "đường thẳng $%s%s$" % (A, B), "đường tròn tâm $%s$ bán kính $%s%s$" % (A, A, B)], "Gọi $I$ là trung điểm $%s%s$: $2MI=%s%s$, tức $MI=\\dfrac{%s%s}{2}$." % (A, B, A, B, A, B)),
        ("\\left|%s\\right|=\\left|%s\\right|" % (VT("M" + A), VT("M" + B)), "đường trung trực của đoạn $%s%s$" % (A, B),
         ["đường tròn đường kính $%s%s$" % (A, B), "trung điểm của đoạn $%s%s$" % (A, B), "đường thẳng $%s%s$" % (A, B)], "$MA=MB$ nên $M$ thuộc đường trung trực của $%s%s$." % (A, B)),
        ("\\left|%s+%s\\right|=%d" % (VT("M" + A), VT("M" + B), 2 * k), "đường tròn tâm $I$ bán kính $%d$ với $I$ là trung điểm của $%s%s$" % (k, A, B),
         ["đường tròn tâm $I$ bán kính $%d$ với $I$ là trung điểm của $%s%s$" % (2 * k, A, B), "đường tròn tâm $%s$ bán kính $%d$" % (A, k), "đường trung trực của đoạn $%s%s$" % (A, B)],
         "$%s+%s=2%s$ nên $MI=%d$." % (VT("M" + A), VT("M" + B), VT("MI"), k)),
        ("\\left|%s+%s+%s\\right|=%d" % (VT("M" + A), VT("M" + B), VT("M" + C), 3 * k), "đường tròn tâm $G$ bán kính $%d$ với $G$ là trọng tâm tam giác $%s%s%s$" % (k, A, B, C),
         ["đường tròn tâm $G$ bán kính $%d$ với $G$ là trọng tâm tam giác $%s%s%s$" % (3 * k, A, B, C), "đường tròn ngoại tiếp tam giác $%s%s%s$" % (A, B, C), "điểm $G$ là trọng tâm tam giác $%s%s%s$" % (A, B, C)],
         "$%s+%s+%s=3%s$ nên $MG=%d$." % (VT("M" + A), VT("M" + B), VT("M" + C), VT("MG"), k)),
        ("\\left|%s+%s\\right|=\\left|%s+%s\\right|" % (VT("M" + A), VT("M" + B), VT("M" + A), VT("M" + C)), "đường trung trực của đoạn $IJ$ với $I$, $J$ lần lượt là trung điểm của $%s%s$, $%s%s$" % (A, B, A, C),
         ["đường tròn đường kính $IJ$ với $I$, $J$ lần lượt là trung điểm của $%s%s$, $%s%s$" % (A, B, A, C), "đường trung trực của đoạn $%s%s$" % (B, C), "đường thẳng $%s%s$" % (B, C)], "$2MI=2MJ$ nên $MI=MJ$."),
    ]
    bt, dung, sai, lg = r.chon(bo)
    de = "Cho tam giác $%s%s%s$. Tập hợp các điểm $M$ thoả mãn $%s$ là" % (A, B, C, bt)
    return TN(de, dung, sai, lg, bao=False)


@dang("0H5-3-8", muc="C", loai="tln", ten="Cực trị hình học (tích của số với vectơ)")
def cuc_tri_k(r):
    a = r.so(2, 10)
    # D(0,0), C(a,0), B(a,a), A(0,a); khoảng cách có dấu tới từng đường thẳng
    toa = {"A": (0, a), "B": (a, a), "C": (a, 0), "D": (0, 0)}
    duong = {"CD": lambda p: p[1], "AB": lambda p: a - p[1], "BC": lambda p: a - p[0], "AD": lambda p: p[0]}
    dt = r.chon(list(duong))
    for _ in range(40):
        diem = r.chon_k("ABCD", 3)
        w = [r.chon([1, 1, 2, 3, -1]) for _ in diem]
        s = sum(w)
        kq = abs(sum(wi * duong[dt](toa[p]) for wi, p in zip(w, diem)))
        if s > 0 and kq > 0:
            break
    else:
        raise Lai()
    hs = lambda c: "" if c == 1 else ("-" if c == -1 else str(c))
    bt = lambda X: "".join(("" if i == 0 or wi < 0 else "+") + hs(wi) + VT(X + p) for i, (wi, p) in enumerate(zip(w, diem)))
    de = "Cho hình vuông $ABCD$ cạnh $%d$. Điểm $M$ di động trên đường thẳng $%s$. Tìm giá trị nhỏ nhất của $\\left|%s\\right|$." % (a, dt, bt("M"))
    lg = "Gọi $I$ là điểm thoả mãn $%s=%s$ thì $%s=%s%s$. Giá trị nhỏ nhất bằng $%d$ lần khoảng cách từ $I$ đến $%s$ (đạt khi $M$ là hình chiếu của $I$ trên $%s$), tức bằng $%s$." % (
        bt("I"), KHONG, bt("M"), hs(s), VT("MI"), s, dt, dt, L(kq))
    return TLN(de, kq, lg)


@dang("0H5-3-9", muc="V", loai="tln", ten="Toán thực tế: cân bằng lực")
def can_bang_luc(r):
    F1 = r.so(5, 60)
    g = r.chon([60, 90, 120])
    F2 = F1 if g == 120 else r.so(5, 60)
    kq = math.sqrt(F1 * F1 + F2 * F2 + 2 * F1 * F2 * math.cos(math.radians(g)))
    de = "Một vật chịu tác động của ba lực $\\vec{F_1}$, $\\vec{F_2}$, $\\vec{F_3}$ và đứng yên. Biết $|\\vec{F_1}|=%d$ N, $|\\vec{F_2}|=%d$ N và góc giữa $\\vec{F_1}$, $\\vec{F_2}$ bằng $%d^\\circ$. Tính $|\\vec{F_3}|$ (đơn vị: N%s)." % (
        F1, F2, g, "" if g == 120 else ", \\textit{làm tròn kết quả đến hàng phần mười}")
    lg = "Vật đứng yên nên $\\vec{F_3}=-(\\vec{F_1}+\\vec{F_2})$, $|\\vec{F_3}|=\\sqrt{%d^2+%d^2+2\\cdot %d\\cdot %d\\cos %d^\\circ}%s$." % (F1, F2, F1, F2, g, "=%d" % F1 if g == 120 else "\\approx " + tp(kq, 1))
    if len(tp(kq, 1).replace("{,}", ",")) > 4:
        raise Lai()
    return TLN(de, kq, lg, n=None if g == 120 else 1)


# ================================================================ BÀI 4 — TÍCH VÔ HƯỚNG
@dang("0H5-4-1", muc="H", loai="tn", ten="Tích vô hướng của hai vectơ trong hình")
def tich_vh(r):
    g, k, mo, _ = hinh_so(r)
    cap = [a + b for a in g for b in g if a != b]
    c1, c2 = r.chon_k(cap, 2)
    t = tich(vec(g, c1), vec(g, c2), k)
    de = mo + " Tính $%s\\cdot %s$." % (VT(c1), VT(c2))
    sai = [-t if t else 1, 2 * t if t else 2, F(t, 2) if t else -1, t + 4]
    return TN(de, t, sai, "Phân tích theo hai vectơ có tích vô hướng đã biết (hoặc dùng $\\vec u\\cdot\\vec v=|\\vec u|\\,|\\vec v|\\cos(\\vec u,\\vec v)$) ta được $%s\\cdot %s=%s$." % (VT(c1), VT(c2), L(t)))


@dang("0H5-4-1", muc="V", loai="tln", ten="Tích vô hướng (trả lời ngắn)")
def tich_vh_tln(r):
    g, k, mo, _ = hinh_so(r)
    cap = [a + b for a in g for b in g if a != b]
    c1, c2 = r.chon_k(cap, 2)
    t = tich(vec(g, c1), vec(g, c2), k)
    dap_so(t)
    return TLN(mo + " Tính $%s\\cdot %s$." % (VT(c1), VT(c2)), t, "$%s\\cdot %s=%s$." % (VT(c1), VT(c2), L(t)))


@dang("0H5-4-2", muc="H", loai="tln", ten="Tìm góc giữa hai vectơ")
def tim_goc(r):
    g_ = r.chon([30, 45, 60, 90, 120, 135, 150])
    a, b = r.so(1, 8), r.so(1, 8)
    tvh = a * b * COS[g_]
    de = "Cho hai vectơ $\\vec a$, $\\vec b$ có $|\\vec a|=%d$, $|\\vec b|=%d$ và $\\vec a\\cdot\\vec b=%s$. Tính số đo góc giữa hai vectơ $\\vec a$, $\\vec b$ (đơn vị: độ)." % (a, b, L(tvh))
    lg = "$\\cos(\\vec a,\\vec b)=\\dfrac{\\vec a\\cdot\\vec b}{|\\vec a|\\,|\\vec b|}=%s$, suy ra góc bằng $%d^\\circ$." % (L(COS[g_]), g_)
    return TLN(de, g_, lg)


@dang("0H5-4-2", muc="H", loai="tn", ten="Góc giữa hai vectơ trong hình")
def goc_hinh(r):
    loai = r.chon(["vuong", "deu"])
    if loai == "vuong":
        A, B, C, D = r.diem(4)
        bo = [(VT(A + B), VT(A + C), 45), (VT(A + B), VT(C + A), 135), (VT(A + B), VT(B + C), 90), (VT(A + B), VT(C + D), 180), (VT(A + B), VT(D + C), 0), (VT(A + C), VT(B + D), 90),
              (VT(A + B), VT(D + B), 135) if False else (VT(A + B), VT(B + D), 135)]
        mo = "Cho hình vuông $%s%s%s%s$." % (A, B, C, D)
    else:
        A, B, C = r.diem(3)
        bo = [(VT(A + B), VT(A + C), 60), (VT(A + B), VT(B + C), 120), (VT(A + B), VT(C + A), 120), (VT(B + A), VT(B + C), 60), (VT(A + B), VT(C + B), 60)]
        mo = "Cho tam giác đều $%s%s%s$." % (A, B, C)
    u, v, g_ = r.chon(bo)
    de = mo + " Góc giữa hai vectơ $%s$ và $%s$ bằng" % (u, v)
    sai = [x for x in (0, 30, 45, 60, 90, 120, 135, 150, 180) if x != g_]
    return TN(de, "%d^\\circ" % g_, ["%d^\\circ" % x for x in r.chon_k(sai, 4)], "Đưa hai vectơ về chung điểm đầu rồi xác định góc: $(%s,%s)=%d^\\circ$." % (u, v, g_))


@dang("0H5-4-3", muc="V", loai="tln", ten="Độ dài vectơ dùng tích vô hướng")
def do_dai_vh(r):
    a, b = r.so(1, 8), r.so(1, 8)
    g_ = r.chon([60, 120, 90, 0, 180])
    p, q = r.chon([1, 2, 3]), r.chon([1, -1, 2, -2, 3])
    bp = p * p * a * a + q * q * b * b + 2 * p * q * a * b * COS[g_]
    try:
        d = can(bp)
    except Exception:
        raise Lai()
    v = math.sqrt(float(bp))
    vb = lambda c, x: ("" if c == 1 else ("-" if c == -1 else str(c))) + "\\vec %s" % x
    bt = vb(p, "a") + ("+" if q > 0 else "") + vb(q, "b")
    try:
        dap_so(d)
        n, lt = None, ""
    except Lai:
        n, lt = 2, " (\\textit{làm tròn kết quả đến hàng phần trăm})"
    de = "Cho hai vectơ $\\vec a$, $\\vec b$ có $|\\vec a|=%d$, $|\\vec b|=%d$ và góc giữa chúng bằng $%d^\\circ$. Tính $|%s|$%s." % (a, b, g_, bt, lt)
    hs = lambda c: "" if c == 1 else str(c)
    lg = "$|%s|^2=%s|\\vec a|^2+%s|\\vec b|^2%s%s\\,\\vec a\\cdot\\vec b=%s$, suy ra $|%s|=%s%s$." % (bt, hs(p * p), hs(q * q), "+" if p * q > 0 else "-", hs(abs(2 * p * q)), L(bp), bt, L(d),
                                                                                                   "" if n is None else "\\approx " + tp(v, 2))
    return TLN(de, d, lg, n=n)


@dang("0H5-4-4", muc="V", loai="tln", ten="Điều kiện vuông góc của hai vectơ")
def vuong_goc(r):
    a, b = r.so(1, 9), r.so(1, 9)
    g_ = r.chon([60, 120, 90, 0, 180])
    ab = a * b * COS[g_]
    if not isinstance(ab, (int, Fraction)):
        raise Lai()
    # (a + k b) ⊥ (a - b): a² - a·b + k a·b - k b² = 0 → k = (a² - ab)/(b² - ab)
    mau = b * b - ab
    if mau == 0:
        raise Lai()
    k = (a * a - ab) / mau
    dap_so(k)
    de = "Cho hai vectơ $\\vec a$, $\\vec b$ có $|\\vec a|=%d$, $|\\vec b|=%d$ và góc giữa chúng bằng $%d^\\circ$. Tìm $k$ để $\\vec a+k\\vec b$ vuông góc với $\\vec a-\\vec b$." % (a, b, g_)
    lg = "$\\vec a\\cdot\\vec b=%s$. $(\\vec a+k\\vec b)\\cdot(\\vec a-\\vec b)=0\\Leftrightarrow %d-%s+k\\left(%s-%d\\right)=0\\Leftrightarrow k=%s$." % (L(ab), a * a, L(ab) if ab >= 0 else "(%s)" % L(ab), L(ab), b * b, L(k))
    return TLN(de, k, lg)


@dang("0H5-4-5", muc="V", loai="tn", ten="Tập hợp điểm dùng tích vô hướng")
def tap_hop_vh(r):
    A, B, C = r.diem(3, tru=("M", "I"))
    k = r.so(1, 5)
    bo = [
        ("%s\\cdot %s=0" % (VT("M" + A), VT("M" + B)), "đường tròn đường kính $%s%s$" % (A, B),
         ["đường trung trực của đoạn $%s%s$" % (A, B), "đường thẳng $%s%s$" % (A, B), "đường thẳng qua $%s$ vuông góc với $%s%s$" % (A, A, B)], "$\\widehat{%sM%s}=90^\\circ$ hoặc $M$ trùng $%s$, $%s$." % (A, B, A, B)),
        ("%s\\cdot %s=0" % (VT(A + "M"), VT(B + C)), "đường thẳng qua $%s$ vuông góc với $%s%s$" % (A, B, C),
         ["đường thẳng qua $%s$ song song với $%s%s$" % (A, B, C), "đường tròn đường kính $%s%s$" % (B, C), "đường trung trực của đoạn $%s%s$" % (B, C)], "$%s\\perp %s$." % (VT(A + "M"), VT(B + C))),
        ("%s\\cdot %s=%d" % (VT("M" + A), VT("M" + B), k * k), "đường tròn tâm $I$ (trung điểm $%s%s$) bán kính $\\sqrt{%d+\\dfrac{%s%s^2}{4}}$" % (A, B, k * k, A, B),
         ["đường tròn đường kính $%s%s$" % (A, B), "đường tròn tâm $I$ (trung điểm $%s%s$) bán kính $%d$" % (A, B, k), "đường thẳng vuông góc với $%s%s$" % (A, B)],
         "$%s\\cdot %s=MI^2-\\dfrac{%s%s^2}{4}$." % (VT("M" + A), VT("M" + B), A, B)),
        ("%s\\cdot %s=%s\\cdot %s" % (VT("M" + A), VT(A + B), VT("M" + A), VT(A + C)), "đường thẳng qua $%s$ vuông góc với $%s%s$" % (A, B, C),
         ["đường thẳng qua $%s$ song song với $%s%s$" % (A, B, C), "đường tròn đường kính $%s%s$" % (A, B), "đường trung trực của đoạn $%s%s$" % (B, C)],
         "$%s\\cdot\\left(%s-%s\\right)=0\\Leftrightarrow %s\\cdot %s=0$." % (VT("M" + A), VT(A + B), VT(A + C), VT("M" + A), VT(C + B))),
    ]
    bt, dung, sai, lg = r.chon(bo)
    return TN("Cho tam giác $%s%s%s$. Tập hợp các điểm $M$ thoả mãn $%s$ là" % (A, B, C, bt), dung, sai, lg, bao=False)


@dang("0H5-4-6", muc="C", loai="tln", ten="Cực trị dùng tích vô hướng")
def cuc_tri_vh(r):
    a = r.so(2, 12)
    kieu = r.dung()
    if kieu:
        de = "Cho đoạn thẳng $AB=%d$. Tìm giá trị nhỏ nhất của $%s\\cdot %s$ khi $M$ thay đổi." % (a, VT("MA"), VT("MB"))
        kq = -F(a * a, 4)
        lg = "Gọi $I$ là trung điểm $AB$: $%s\\cdot %s=MI^2-\\dfrac{AB^2}{4}\\ge -\\dfrac{%d}{4}=%s$, dấu bằng khi $M\\equiv I$." % (VT("MA"), VT("MB"), a * a, L(kq))
        return TLN(de, kq, lg)
    h = r.so(1, 8)
    de = "Cho đoạn thẳng $AB=%d$ và đường thẳng $d$ song song với $AB$, cách $AB$ một khoảng bằng $%d$. Tìm giá trị nhỏ nhất của $%s\\cdot %s$ khi $M$ di động trên $d$." % (a, h, VT("MA"), VT("MB"))
    kq = h * h - F(a * a, 4)
    lg = "$%s\\cdot %s=MI^2-\\dfrac{AB^2}{4}$ với $I$ là trung điểm $AB$; $MI\\ge %d$ nên giá trị nhỏ nhất là $%d-\\dfrac{%d}{4}=%s$." % (VT("MA"), VT("MB"), h, h * h, a * a, L(kq))
    return TLN(de, kq, lg)


@dang("0H5-4-7", muc="V", loai="tln", ten="Toán thực tế: công của lực")
def cong_luc(r):
    Fl = r.so(5, 100)
    d = r.so(2, 50)
    g_ = r.chon([0, 30, 45, 60, 120])
    A = Fl * d * math.cos(math.radians(g_))
    exact = g_ in (0, 60, 120)
    de = "Một lực $\\vec F$ có độ lớn $%d$ N kéo một vật di chuyển một đoạn thẳng dài $%d$ m, hướng của lực hợp với hướng di chuyển góc $%d^\\circ$. Tính công của lực $\\vec F$ (đơn vị: J%s)." % (
        Fl, d, g_, "" if exact else ", \\textit{làm tròn kết quả đến hàng đơn vị}")
    lg = "$A=\\vec F\\cdot\\vec d=%d\\cdot %d\\cdot\\cos %d^\\circ%s%s$ (J)." % (Fl, d, g_, "=" if exact else "\\approx ", tp(A, 0))
    if len(tp(A, 0)) > 4:
        raise Lai()
    return TLN(de, A if not exact else int(round(A)), lg, n=None if exact else 0)
