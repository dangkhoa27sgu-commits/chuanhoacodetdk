# -*- coding: utf-8 -*-
"""Chương 0D1 — Mệnh đề. Tập hợp (lớp 10)."""
import math
from fractions import Fraction
from kmath_sinh import dang, TN, DS, TLN, Lai, L, T, F, tp

INF = math.inf


def nt(n):
    return n >= 2 and all(n % p for p in range(2, int(n ** 0.5) + 1))


def cp(n):
    return n >= 0 and int(round(n ** 0.5)) ** 2 == n


def tap(ds):
    ds = list(ds)
    return "\\left\\{" + ";".join(L(x) for x in ds) + "\\right\\}" if ds else "\\varnothing"


def uoc(n):
    return [d for d in range(1, n + 1) if n % d == 0]


# ---------------------------------------------------------------- mệnh đề về số (nội dung, đúng?)
def md_so(r, muon=None):
    """Một mệnh đề về số có tính đúng sai xác định. muon=True/False: ép tính đúng sai."""
    for _ in range(60):
        k = r.so(0, 9)
        if k == 0:
            n = r.so(2, 99)
            s, d = "$%d$ là số nguyên tố" % n, nt(n)
        elif k == 1:
            a, b = r.so(2, 9), r.so(10, 99)
            s, d = "$%d$ chia hết cho $%d$" % (b, a), b % a == 0
        elif k == 2:
            n = r.chon([4, 9, 16, 25, 36, 49, 2, 3, 5, 6, 7, 8, 10, 12])
            s, d = "$\\sqrt{%d}$ là số vô tỉ" % n, not cp(n)
        elif k == 3:
            n = r.so(10, 99)
            s, d = "$%d$ là số chẵn" % n, n % 2 == 0
        elif k == 4:
            p, q = r.so(2, 30), r.so(2, 9)
            s, d = "$\\dfrac{%d}{%d}$ là số nguyên" % (p, q), p % q == 0
        elif k == 5:
            b, c = r.so(-6, 6), r.so(-9, 9)
            s, d = "Phương trình $x^2%sx%s=0$ có nghiệm" % (("+%d" % b if b > 0 else ("%d" % b if b else "+0")), ("+%d" % c if c > 0 else ("%d" % c if c else "+0"))), b * b - 4 * c >= 0
            s = s.replace("+0x", "").replace("+0=", "=").replace("+1x", "+x").replace("-1x", "-x")
        elif k == 6:
            a, b = r.so(2, 12), r.so(2, 60)
            s, d = "$%d$ là ước của $%d$" % (a, b), b % a == 0
        elif k == 7:
            a, b = r.so(2, 9), r.so(5, 80)
            s, d = "$%d^2>%d$" % (a, b), a * a > b
        elif k == 8:
            a, b = r.so(1, 9), r.so(1, 9)
            s, d = "$%d$ là bội của $%d$" % (a * r.so(1, 9), b), None
            x = int(s.split("$")[1])
            d = x % b == 0
        else:
            n = r.so(2, 40)
            s, d = "$%d$ là số chính phương" % n, cp(n)
        if muon is None or d == muon:
            return s, d
    raise Lai()


KHONG_MD = ["Hôm nay trời đẹp quá!", "Bạn có thích học Toán không?", "Hãy đóng cửa lại!", "Mấy giờ rồi?", "Toán học thật là thú vị!",
            "Bạn học lớp mấy?", "Các bạn hãy giữ trật tự!", "Ôi, bông hoa này đẹp quá!", "Mai bạn có đi học không?", "Đi nhanh lên!"]


def md_bien(r):
    a, b = r.so(1, 9), r.so(2, 15)
    return r.chon(["$x+%d>%d$" % (a, b), "$x^2-%dx+%d=0$" % (a + b, a * b), "$%dx-%d$ là số nguyên" % (a, b), "$n$ chia hết cho $%d$" % a,
                   "$x$ là số nguyên tố", "$x^2\\ge %d$" % b, "$2n+%d$ là số lẻ" % a, "$y-%d<%d$" % (a, b)])


# ================================================================ BÀI 1 — MỆNH ĐỀ
@dang("0D1-1-1", muc="N", loai="tn", ten="Nhận biết mệnh đề")
def nhan_biet_md(r):
    kieu = r.chon(["la", "khong", "bien"])
    if kieu == "la":
        dung = md_so(r)[0]
        sai = r.chon_k(KHONG_MD, 2) + [md_bien(r), md_bien(r), r.chon(KHONG_MD)]
        de = "Câu nào sau đây là một mệnh đề?"
        lg = "Câu “" + dung + "” là câu khẳng định có tính đúng hoặc sai xác định nên là mệnh đề. Câu cảm thán, câu hỏi, câu mệnh lệnh và câu chứa biến chưa xác định không là mệnh đề."
    elif kieu == "khong":
        dung = r.chon([r.chon(KHONG_MD), md_bien(r)])
        sai = [md_so(r)[0] for _ in range(5)]
        de = "Câu nào sau đây \\textbf{không} là mệnh đề?"
        lg = "Câu “" + dung + "” không phải là câu khẳng định có tính đúng sai xác định nên không là mệnh đề."
    else:
        dung = md_bien(r)
        sai = [md_so(r)[0], md_so(r)[0], r.chon(KHONG_MD), r.chon(KHONG_MD), md_so(r)[0]]
        de = "Câu nào sau đây là mệnh đề chứa biến?"
        lg = "Câu “" + dung + "” chứa biến, chưa khẳng định được đúng hay sai; khi thay biến bởi giá trị cụ thể ta được mệnh đề."
    return TN(de, dung, sai, lg, bao=False)


@dang("0D1-1-1", muc="H", loai="tln", ten="Đếm số mệnh đề trong các câu")
def dem_md(r):
    cau = []
    so = 0
    for _ in range(5):
        k = r.so(0, 2)
        if k == 0:
            cau.append(md_so(r)[0])
            so += 1
        elif k == 1:
            cau.append(r.chon(KHONG_MD))
        else:
            cau.append(md_bien(r))
    if len(set(cau)) < 5:
        raise Lai()
    de = "Cho các câu sau:\\\\\n" + "\\\\\n".join("(%d) %s" % (i + 1, c) for i, c in enumerate(cau)) + "\\\\\nCó bao nhiêu câu là mệnh đề?"
    lg = "Mệnh đề là câu khẳng định có tính đúng hoặc sai xác định (không phải câu hỏi, câu cảm thán, câu mệnh lệnh hay câu chứa biến). Có $%d$ mệnh đề." % so
    return TLN(de, so, lg)


@dang("0D1-1-2", muc="N", loai="tn", ten="Mệnh đề nào đúng (sai)")
def md_dung_sai(r):
    hoi = r.dung()
    dung = md_so(r, hoi)[0]
    sai = []
    for _ in range(20):
        s = md_so(r, not hoi)[0]
        if s not in sai and s != dung:
            sai.append(s)
        if len(sai) == 3:
            break
    de = "Mệnh đề nào sau đây %s?" % ("đúng" if hoi else "\\textbf{sai}")
    lg = "Mệnh đề “" + dung + "” là mệnh đề " + ("đúng" if hoi else "sai") + "; các mệnh đề còn lại " + ("sai" if hoi else "đúng") + "."
    return TN(de, dung, sai, lg, bao=False)


@dang("0D1-1-2", muc="H", loai="ds", ten="Đúng/Sai: tính đúng sai của mệnh đề")
def ds_md(r):
    y = []
    gap = set()
    while len(y) < 4:
        s, d = md_so(r)
        if s in gap:
            continue
        gap.add(s)
        y.append(("Mệnh đề “" + s + "” là mệnh đề đúng.", d, "Mệnh đề “" + s + "” " + ("đúng" if d else "sai") + "."))
    return DS("Xét tính đúng sai của các khẳng định sau.", y)


@dang("0D1-1-2", muc="H", loai="tln", ten="Đếm số mệnh đề đúng")
def dem_md_dung(r):
    ds = []
    while len(ds) < 5:
        s = md_so(r)
        if s[0] not in [x[0] for x in ds]:
            ds.append(s)
    k = sum(1 for _, d in ds if d)
    de = "Cho các mệnh đề sau:\\\\\n" + "\\\\\n".join("(%d) %s;" % (i + 1, s) for i, (s, _) in enumerate(ds)) + "\\\\\nCó bao nhiêu mệnh đề đúng?"
    lg = "Các mệnh đề đúng: " + (", ".join("(%d)" % (i + 1) for i, (_, d) in enumerate(ds) if d) or "không có") + ". Có $%d$ mệnh đề đúng." % k
    return TLN(de, k, lg)


# ---------------------------------------------------------------- phủ định
SS = {">": ("\\le", ["<", "\\ge", "="]), "<": ("\\ge", [">", "\\le", "="]), "\\ge": ("<", ["\\le", ">", "="]), "\\le": (">", ["\\ge", "<", "="]),
      "=": ("\\ne", ["<", ">", "\\ge"]), "\\ne": ("=", ["<", ">", "\\le"])}


def phu_dinh(r):
    k = r.so(0, 5)
    if k == 0:
        a, b = r.chon(["\\pi", "\\sqrt{2}", "\\sqrt{3}", "2^{%d}" % r.so(3, 9), "%d" % r.so(2, 50)]), r.so(1, 30)
        ss = r.chon(list(SS))
        p = "$%s%s%d$" % (a, ss if ss in "<>=" else " " + ss + " ", b)
        nd, sai = SS[ss]
        f = lambda s: "$%s%s%d$" % (a, s if s in "<>=" else " " + s + " ", b)
        return p, f(nd), [f(x) for x in sai]
    if k == 1:
        n = r.so(10, 99)
        return ("$%d$ là số nguyên tố" % n, "$%d$ không phải là số nguyên tố" % n,
                ["$%d$ là số chẵn" % n, "$%d$ là số nguyên tố lẻ" % n, "$%d$ là số lẻ" % n, "$%d$ là số nguyên tố chẵn" % n])
    if k == 2:
        a, b = r.so(2, 9), r.so(10, 99)
        return ("$%d$ chia hết cho $%d$" % (b, a), "$%d$ không chia hết cho $%d$" % (b, a),
                ["$%d$ chia hết cho $%d$" % (a, b), "$%d$ là bội của $%d$" % (b, a), "$%d$ không là ước của $%d$" % (b, a), "$%d$ chia hết cho $%d$" % (b + 1, a)])
    if k == 3:
        A, B, C = r.diem(3)
        t = r.chon(["đều", "cân", "vuông", "nhọn"])
        tg = "$%s%s%s$" % (A, B, C)
        return ("Tam giác " + tg + " là tam giác " + t, "Tam giác " + tg + " không phải là tam giác " + t,
                ["Tam giác " + tg + " là tam giác " + x for x in ["đều", "cân", "vuông", "tù", "nhọn"] if x != t][:4])
    if k == 4:
        n = r.so(2, 9)
        return ("Phương trình $x^2+%d=0$ vô nghiệm" % n, "Phương trình $x^2+%d=0$ có nghiệm" % n,
                ["Phương trình $x^2+%d=0$ có hai nghiệm phân biệt" % n, "Phương trình $x^2-%d=0$ vô nghiệm" % n, "Phương trình $x^2+%d=0$ có nghiệm kép" % n,
                 "Phương trình $x^2+%d=0$ có đúng một nghiệm" % n])
    a = r.so(2, 9)
    return ("$%d$ là số chính phương" % (a * a + r.so(0, 1)), None, None)


@dang("0D1-1-3", muc="N", loai="tn", ten="Mệnh đề phủ định")
def md_phu_dinh(r):
    p, nd, sai = phu_dinh(r)
    if nd is None:
        n = int(p.split("$")[1])
        p, nd, sai = p, "$%d$ không phải là số chính phương" % n, ["$%d$ là số nguyên tố" % n, "$%d$ là số lẻ" % n, "$%d$ là số chẵn" % n, "$%d$ là lập phương của một số nguyên" % n]
    de = "Mệnh đề phủ định của mệnh đề “" + p + "” là"
    lg = "Phủ định của mệnh đề $P$ là mệnh đề “không phải $P$”: “" + nd + "”."
    return TN(de, nd, r.tron(sai), lg, bao=False)


@dang("0D1-1-3", muc="H", loai="tn", ten="Mệnh đề phủ định đúng / sai")
def phu_dinh_dung(r):
    hoi = r.dung()
    # phủ định đúng ⇔ mệnh đề gốc sai
    goc = md_so(r, not hoi)[0]
    sai = []
    while len(sai) < 4:
        s = md_so(r, hoi)[0]
        if s not in sai and s != goc:
            sai.append(s)
    de = "Mệnh đề nào sau đây có mệnh đề phủ định %s?" % ("đúng" if hoi else "\\textbf{sai}")
    lg = "Mệnh đề phủ định của $P$ đúng khi và chỉ khi $P$ sai. Mệnh đề “" + goc + "” là mệnh đề " + ("sai" if hoi else "đúng") + " nên phủ định của nó " + ("đúng" if hoi else "sai") + "."
    return TN(de, goc, sai, lg, bao=False)


# ---------------------------------------------------------------- kéo theo, đảo, tương đương
def cap_pq(r):
    """(P, Q, P⇒Q đúng?, Q⇒P đúng?)"""
    A, B, C, D = r.diem(4)
    tg, tu = "$%s%s%s$" % (A, B, C), "$%s%s%s%s$" % (A, B, C, D)
    a = r.chon([2, 3, 4, 5])
    b = r.chon([3, 5, 7, 9]) if a == 2 else 2
    x0 = r.so(2, 9)
    ds = [
        ("tứ giác " + tu + " là hình vuông", "tứ giác " + tu + " là hình chữ nhật", True, False),
        ("tứ giác " + tu + " là hình thoi", "tứ giác " + tu + " có hai đường chéo vuông góc", True, False),
        ("tam giác " + tg + " đều", "tam giác " + tg + " cân", True, False),
        ("tam giác " + tg + " có ba góc bằng nhau", "tam giác " + tg + " đều", True, True),
        ("$n$ chia hết cho $%d$" % (a * b), "$n$ chia hết cho $%d$" % a, True, False),
        ("$n$ chia hết cho $%d$ và $%d$" % (a, b), "$n$ chia hết cho $%d$" % (a * b), True, math.gcd(a, b) == 1),
        ("$x=%d$" % x0, "$x^2=%d$" % (x0 * x0), True, False),
        ("tam giác " + tg + " vuông tại $%s$" % A, "$%s%s^2+%s%s^2=%s%s^2$" % (A, B, A, C, B, C), True, True),
        ("tứ giác " + tu + " là hình bình hành", "tứ giác " + tu + " có hai cạnh đối song song", True, False),
        ("hai góc đối đỉnh", "hai góc bằng nhau", True, False),
        ("$a$ và $b$ cùng chia hết cho $%d$" % a, "$a+b$ chia hết cho $%d$" % a, True, False),
        ("tứ giác " + tu + " là hình chữ nhật", "tứ giác " + tu + " có ba góc vuông", True, True),
    ]
    return r.chon(ds)


@dang("0D1-1-4", muc="N", loai="tn", ten="Mệnh đề kéo theo, mệnh đề đảo")
def md_dao(r):
    P, Q, _, _ = cap_pq(r)
    nP = "không phải " + P
    kieu = r.chon(["dao", "keo", "tdg"])
    nd = {
        "keo": "Nếu " + P + " thì " + Q,
        "dao": "Nếu " + Q + " thì " + P,
        "ph": "Nếu " + nP + " thì không phải " + Q,
        "pd": "Nếu không phải " + Q + " thì " + nP,
        "tdg": P[0].upper() + P[1:] + " khi và chỉ khi " + Q,
    }
    if kieu == "dao":
        de = "Cho mệnh đề “Nếu " + P + " thì " + Q + "”. Mệnh đề đảo của mệnh đề đã cho là"
        dung, lg = nd["dao"], "Mệnh đề đảo của $P\\Rightarrow Q$ là $Q\\Rightarrow P$."
    elif kieu == "keo":
        de = "Cho hai mệnh đề $P$: “" + P + "” và $Q$: “" + Q + "”. Mệnh đề $P\\Rightarrow Q$ được phát biểu là"
        dung, lg = nd["keo"], "Mệnh đề $P\\Rightarrow Q$ được phát biểu “Nếu $P$ thì $Q$”."
    else:
        de = "Cho hai mệnh đề $P$: “" + P + "” và $Q$: “" + Q + "”. Mệnh đề $P\\Leftrightarrow Q$ được phát biểu là"
        dung, lg = nd["tdg"], "Mệnh đề $P\\Leftrightarrow Q$ được phát biểu “$P$ khi và chỉ khi $Q$”."
    sai = [v for k, v in nd.items() if v != dung]
    return TN(de, dung, r.tron(sai), lg, bao=False)


@dang("0D1-1-4", muc="H", loai="ds", ten="Đúng/Sai: kéo theo, đảo, tương đương")
def ds_keo_theo(r):
    P, Q, d1, d2 = cap_pq(r)
    de = "Cho hai mệnh đề $P$: “" + P + "” và $Q$: “" + Q + "”."
    y = [
        ("Mệnh đề $P\\Rightarrow Q$ là mệnh đề đúng.", d1, "“Nếu " + P + " thì " + Q + "” là mệnh đề " + ("đúng" if d1 else "sai") + "."),
        ("Mệnh đề $Q\\Rightarrow P$ là mệnh đề đúng.", d2, "“Nếu " + Q + " thì " + P + "” là mệnh đề " + ("đúng" if d2 else "sai") + "."),
        ("Mệnh đề $P\\Leftrightarrow Q$ là mệnh đề đúng.", d1 and d2, "$P\\Leftrightarrow Q$ đúng khi và chỉ khi cả $P\\Rightarrow Q$ và $Q\\Rightarrow P$ đều đúng."),
    ]
    if r.dung():
        y.append(("Mệnh đề đảo của $P\\Rightarrow Q$ là “Nếu " + Q + " thì " + P + "”.", True, "Mệnh đề đảo của $P\\Rightarrow Q$ là $Q\\Rightarrow P$."))
    else:
        y.append(("$P$ là điều kiện cần để có $Q$.", d2, "“$P$ là điều kiện cần để có $Q$” nghĩa là $Q\\Rightarrow P$, mệnh đề này " + ("đúng" if d2 else "sai") + "."))
    return DS(de, y)


# ---------------------------------------------------------------- với mọi, tồn tại
TAP = [("\\mathbb{R}", "R"), ("\\mathbb{N}", "N"), ("\\mathbb{Z}", "Z"), ("\\mathbb{Q}", "Q")]


@dang("0D1-1-5", muc="H", loai="tn", ten="Phủ định mệnh đề chứa ∀, ∃")
def phu_dinh_luong_tu(r):
    X = r.chon(TAP)[0]
    b, c = r.so(-5, 5), r.so(-9, 9, khac0=True)
    bt = r.chon(["x^2%s" % ((("+%dx" % b) if b > 0 else ("%dx" % b)) if b else ""), "x^2", "2x", "x^3", "|x|"])
    bt = bt.replace("+1x", "+x").replace("-1x", "-x")
    ss = r.chon(list(SS))
    vm = r.dung()
    q1, q2 = ("\\forall", "\\exists") if vm else ("\\exists", "\\forall")
    f = lambda q, s: "$%s x\\in %s,\\ %s%s%d$" % (q, X, bt, s if s in "<>=" else " " + s + " ", c)
    p = f(q1, ss)
    nd, sai_ss = SS[ss]
    dung = f(q2, nd)
    sai = [f(q1, nd), f(q2, ss), f(q2, sai_ss[0]), f(q1, sai_ss[0])]
    de = "Mệnh đề phủ định của mệnh đề “" + p + "” là"
    lg = "Phủ định của “$\\forall x\\in X, P(x)$” là “$\\exists x\\in X, \\overline{P(x)}$” và phủ định của “$\\exists x\\in X, P(x)$” là “$\\forall x\\in X, \\overline{P(x)}$”. Vậy mệnh đề phủ định là “" + dung + "”."
    return TN(de, dung, r.tron(sai), lg, bao=False)


def luong_tu(r):
    k = r.so(0, 7)
    a = r.so(1, 9)
    if k == 0:
        n = r.chon([a * a, a * a + 1, 2 * a * a])
        return "$\\exists n\\in\\mathbb{N},\\ n^2=%d$" % n, cp(n)
    if k == 1:
        s = r.chon([1, -1])
        return "$\\forall x\\in\\mathbb{R},\\ x^2%s%d>0$" % ("+" if s > 0 else "-", a), s > 0
    if k == 2:
        p, q = r.so(2, 9), r.so(2, 40)
        return "$\\exists x\\in\\mathbb{Z},\\ %dx=%d$" % (p, q), q % p == 0
    if k == 3:
        return r.chon([("$\\forall n\\in\\mathbb{N},\\ n^2+n$ chia hết cho $2$", True), ("$\\forall n\\in\\mathbb{N},\\ n^2+1$ chia hết cho $2$", False),
                       ("$\\forall n\\in\\mathbb{N},\\ n(n+1)(n+2)$ chia hết cho $6$", True), ("$\\forall n\\in\\mathbb{N},\\ n^2+n+1$ là số lẻ", True),
                       ("$\\forall n\\in\\mathbb{N},\\ 2n+1$ là số nguyên tố", False)])
    if k == 4:
        return r.chon([("$\\exists x\\in\\mathbb{R},\\ x^2<0$", False), ("$\\forall x\\in\\mathbb{R},\\ x^2\\ge 0$", True), ("$\\forall x\\in\\mathbb{R},\\ x^2>x$", False),
                       ("$\\exists x\\in\\mathbb{R},\\ x^2=x$", True), ("$\\forall x\\in\\mathbb{R},\\ |x|\\ge x$", True), ("$\\exists x\\in\\mathbb{R},\\ |x|<x$", False)])
    if k == 5:
        n = r.so(2, 9)
        return "$\\exists x\\in\\mathbb{Q},\\ x^2=%d$" % n, cp(n)
    if k == 6:
        return "$\\exists x\\in\\mathbb{Z},\\ x^2-%dx+%d=0$" % (a + 2, 2 * a), True
    m = r.so(1, 5)
    return "$\\forall x\\in\\mathbb{N},\\ x\\ge %d$" % m, False


@dang("0D1-1-5", muc="H", loai="tn", ten="Tính đúng sai của mệnh đề chứa ∀, ∃")
def luong_tu_dung(r):
    hoi = r.dung()
    for _ in range(40):
        s, d = luong_tu(r)
        if d == hoi:
            dung = s
            break
    else:
        raise Lai()
    sai = []
    for _ in range(60):
        s, d = luong_tu(r)
        if d != hoi and s not in sai:
            sai.append(s)
        if len(sai) == 3:
            break
    de = "Mệnh đề nào sau đây %s?" % ("đúng" if hoi else "\\textbf{sai}")
    lg = "Mệnh đề “" + dung + "” " + ("đúng" if hoi else "sai") + "; các mệnh đề còn lại " + ("sai" if hoi else "đúng") + "."
    return TN(de, dung, sai, lg, bao=False)


@dang("0D1-1-5", muc="V", loai="ds", ten="Đúng/Sai: mệnh đề chứa ∀, ∃")
def ds_luong_tu(r):
    y, gap = [], set()
    while len(y) < 4:
        s, d = luong_tu(r)
        if s in gap:
            continue
        gap.add(s)
        y.append(("Mệnh đề “" + s + "” đúng.", d, "Mệnh đề “" + s + "” " + ("đúng" if d else "sai") + "."))
    return DS("Xét tính đúng sai của các mệnh đề sau.", y)


# ---------------------------------------------------------------- điều kiện cần, đủ; suy luận
@dang("0D1-1-6", muc="H", loai="tn", ten="Điều kiện cần, điều kiện đủ")
def dk_can_du(r):
    for _ in range(30):
        P, Q, d1, d2 = cap_pq(r)
        if d1 and not d2:
            break
    else:
        raise Lai()
    kieu = r.dung()
    dung = ("“" + P[0].upper() + P[1:] + "” là điều kiện đủ để “" + Q + "”") if kieu else ("“" + Q[0].upper() + Q[1:] + "” là điều kiện cần để “" + P + "”")
    sai = ["“" + P[0].upper() + P[1:] + "” là điều kiện cần để “" + Q + "”", "“" + Q[0].upper() + Q[1:] + "” là điều kiện đủ để “" + P + "”",
           "“" + P[0].upper() + P[1:] + "” là điều kiện cần và đủ để “" + Q + "”", "“" + Q[0].upper() + Q[1:] + "” là điều kiện cần và đủ để “" + P + "”"]
    de = "Cho mệnh đề đúng “Nếu " + P + " thì " + Q + "” (mệnh đề đảo của nó sai). Khẳng định nào sau đây đúng?"
    lg = "Mệnh đề $P\\Rightarrow Q$ đúng thì $P$ là điều kiện đủ để có $Q$, $Q$ là điều kiện cần để có $P$. Mệnh đề đảo sai nên không có điều kiện cần và đủ."
    return TN(de, dung, r.tron(sai), lg, bao=False)


@dang("0D1-1-6", muc="V", loai="tn", ten="Suy luận có lí")
def suy_luan(r):
    ten = r.chon_k(["An", "Bình", "Cường", "Dũng", "Hà", "Lan", "Minh", "Nam"], 3)
    kieu = r.so(0, 2)
    if kieu == 0:
        mon = r.chon(["Toán", "Văn", "Anh"])
        de = ("Ba bạn %s, %s, %s có một bạn đạt giải môn %s. %s nói: “Tôi không đạt giải”. %s nói: “%s đạt giải”. %s nói: “Tôi không đạt giải”. "
              "Biết rằng chỉ có đúng một bạn nói sai. Bạn đạt giải là") % (ten[0], ten[1], ten[2], mon, ten[0], ten[1], ten[0], ten[2])
        # thử từng người
        kq = []
        for g in range(3):
            noi = [g != 0, g == 0, g != 2]
            if noi.count(False) == 1:
                kq.append(g)
        if len(kq) != 1:
            raise Lai()
        dung = ten[kq[0]]
        lg = "Thử lần lượt: chỉ khi %s đạt giải thì có đúng một bạn nói sai." % dung
        return TN(de, dung, [t for t in ten if t != dung] + ["Không xác định được"], lg, bao=False)
    if kieu == 1:
        P, Q, _, _ = cap_pq(r)
        de = "Biết mệnh đề “Nếu " + P + " thì " + Q + "” là mệnh đề đúng và “" + Q + "” là sai. Khẳng định nào sau đây đúng?"
        dung = "“" + P[0].upper() + P[1:] + "” là sai"
        sai = ["“" + P[0].upper() + P[1:] + "” là đúng", "Không kết luận được tính đúng sai của “" + P + "”", "Mệnh đề “Nếu " + Q + " thì " + P + "” sai"]
        lg = "Nếu $P$ đúng thì do $P\\Rightarrow Q$ đúng nên $Q$ đúng, mâu thuẫn. Vậy $P$ sai."
        return TN(de, dung, sai, lg, bao=False)
    n = r.so(20, 45)
    k = r.so(3, 6)
    can = (n - 1) // k + 1
    de = "Một lớp có $%d$ học sinh. Theo nguyên lí Dirichlet, nếu chia lớp thành $%d$ tổ thì chắc chắn có một tổ có ít nhất bao nhiêu học sinh?" % (n, k)
    lg = "Nếu mọi tổ có không quá $%d$ học sinh thì lớp có không quá $%d$ học sinh, mâu thuẫn. Vậy có tổ có ít nhất $%d$ học sinh." % (can - 1, k * (can - 1), can)
    return TN(de, can, [can - 1, can + 1, n // k + 2, k], lg)


# ================================================================ BÀI 2 — TẬP HỢP
def tap_mo_ta(r):
    """(mô tả, danh sách phần tử, lời giải)."""
    k = r.so(0, 4)
    if k == 0:
        a = r.so(-5, 3)
        b = a + r.so(3, 7)
        lc, rc = r.dung(), r.dung()
        ds = [x for x in range(a, b + 1) if (x > a or lc) and (x < b or rc)]
        mt = "\\left\\{x\\in\\mathbb{Z}\\mid %d%s x%s %d\\right\\}" % (a, "\\le" if lc else "<", "\\le" if rc else "<", b)
        return mt, ds, "Các số nguyên thoả mãn"
    if k == 1:
        n = r.chon([6, 8, 10, 12, 15, 16, 18, 20, 24, 28, 30, 36])
        return "\\left\\{x\\in\\mathbb{N}\\mid x \\text{ là ước của } %d\\right\\}" % n, uoc(n), "Các ước tự nhiên của $%d$" % n
    if k == 2:
        a = r.so(-5, 5)
        b = r.chon([1, 4, 9, 16])
        ds = sorted({a, -int(b ** 0.5), int(b ** 0.5)})
        return "\\left\\{x\\in\\mathbb{R}\\mid %s\\left(x^2-%d\\right)=0\\right\\}" % ("x" if a == 0 else "\\left(x%s%d\\right)" % ("-" if a > 0 else "+", abs(a)), b), ds, "Giải phương trình được các nghiệm"
    if k == 3:
        k1 = r.so(2, 5)
        n = r.so(15, 40)
        ds = [x for x in range(1, n + 1) if x % k1 == 0]
        if len(ds) > 9:
            raise Lai()
        return "\\left\\{x\\in\\mathbb{N}^*\\mid x\\le %d,\\ x \\text{ chia hết cho } %d\\right\\}" % (n, k1), ds, "Các số nguyên dương không vượt quá $%d$ và chia hết cho $%d$" % (n, k1)
    a = r.so(-3, 0)
    b = a + r.so(2, 4)
    ds = [2 * x + 1 for x in range(a, b + 1)]
    return "\\left\\{2k+1\\mid k\\in\\mathbb{Z},\\ %d\\le k\\le %d\\right\\}" % (a, b), ds, "Thay $k=%d;\\ldots;%d$ được" % (a, b)


@dang("0D1-2-1", muc="N", loai="tn", ten="Liệt kê phần tử của tập hợp")
def liet_ke(r):
    mt, ds, lg = tap_mo_ta(r)
    if len(ds) < 2:
        raise Lai()
    sai = [ds[1:], ds[:-1], [ds[0] - 1] + ds, ds + [ds[-1] + 1], [x for x in ds if x != ds[len(ds) // 2]]]
    de = T(r"Liệt kê các phần tử của tập hợp $A=@m$.", m=mt)
    return TN(de, "A=" + tap(ds), r.tron(["A=" + tap(s) for s in sai]), lg + ": $" + tap(ds) + "$.")


@dang("0D1-2-1", muc="H", loai="tln", ten="Số phần tử của tập hợp")
def so_pt(r):
    mt, ds, lg = tap_mo_ta(r)
    de = T(r"Tập hợp $A=@m$ có bao nhiêu phần tử?", m=mt)
    return TLN(de, len(ds), lg + ": $A=" + tap(ds) + "$. Vậy $A$ có $%d$ phần tử." % len(ds))


@dang("0D1-2-2", muc="H", loai="tln", ten="Đếm số tập con")
def dem_tap_con(r):
    kieu = r.so(0, 3)
    n = r.so(3, 7)
    A = sorted(r.chon_k(range(0, 15), n))
    if kieu == 0:
        de = T(r"Tập hợp $A=@a$ có bao nhiêu tập hợp con?", a=tap(A))
        return TLN(de, 2 ** n, T(r"Tập có $@n$ phần tử có $2^@n=@k$ tập con.", n=n, k=2 ** n))
    if kieu == 1:
        de = T(r"Tập hợp $A=@a$ có bao nhiêu tập hợp con khác rỗng?", a=tap(A))
        return TLN(de, 2 ** n - 1, T(r"Số tập con là $2^@n=@k$, bỏ tập rỗng còn $@h$.", n=n, k=2 ** n, h=2 ** n - 1))
    if kieu == 2:
        k = r.so(2, n - 1)
        de = T(r"Tập hợp $A=@a$ có bao nhiêu tập hợp con gồm đúng $@k$ phần tử?", a=tap(A), k=k)
        return TLN(de, math.comb(n, k), T(r"Số tập con có $@k$ phần tử là $\mathrm{C}_@n^@k=@s$.", k=k, n=n, s=math.comb(n, k)))
    m = r.so(1, n - 2)
    X = A[:m]
    de = T(r"Cho $A=@x$ và $B=@b$. Có bao nhiêu tập hợp $X$ thoả mãn $A\subset X\subset B$?", x=tap(X), b=tap(A))
    return TLN(de, 2 ** (n - m), T(r"$X=A\cup Y$ với $Y$ là tập con tuỳ ý của $B\setminus A$ (có $@h$ phần tử). Có $2^@h=@k$ tập $X$.", h=n - m, k=2 ** (n - m)))


@dang("0D1-2-2", muc="N", loai="tn", ten="Tập con, hai tập bằng nhau")
def tap_con(r):
    n = r.so(4, 6)
    A = sorted(r.chon_k(range(0, 12), n))
    con = sorted(r.chon_k(A, r.so(2, n - 1)))
    ngoai = [x for x in range(0, 14) if x not in A]
    sai = []
    for _ in range(3):
        s = sorted(r.chon_k(A, r.so(1, n - 1))[:-1] + [r.chon(ngoai)])
        sai.append(s)
    kieu = r.dung()
    if kieu:
        de = T(r"Cho tập hợp $A=@a$. Tập hợp nào sau đây là tập con của $A$?", a=tap(A))
        return TN(de, tap(con), [tap(s) for s in sai] + [tap(A + [r.chon(ngoai)])], T(r"Mọi phần tử của $@c$ đều thuộc $A$.", c=tap(con)))
    de = T(r"Cho tập hợp $A=@a$. Khẳng định nào sau đây đúng?", a=tap(A))
    x = r.chon(A)
    y = r.chon(ngoai)
    dung = r.chon(["%d\\in A" % x, "%s\\subset A" % tap(con), "\\varnothing\\subset A", "%d\\notin A" % y])
    sai = ["%d\\notin A" % x, "%d\\in A" % y, "%s\\in A" % tap(con), "\\left\\{%d\\right\\}\\in A" % x, "A\\subset %s" % tap(con)]
    return TN(de, dung, r.tron(sai), "Kiểm tra từng khẳng định theo định nghĩa thuộc ($\\in$) và tập con ($\\subset$).")


def mo_ta_kh(lo, lc, hi, hc):
    if lo == -INF:
        return "\\left\\{x\\in\\mathbb{R}\\mid x%s %s\\right\\}" % ("\\le" if hc else "<", L(hi))
    if hi == INF:
        return "\\left\\{x\\in\\mathbb{R}\\mid x%s %s\\right\\}" % ("\\ge" if lc else ">", L(lo))
    return "\\left\\{x\\in\\mathbb{R}\\mid %s%s x%s %s\\right\\}" % (L(lo), "\\le" if lc else "<", "\\le" if hc else "<", L(hi))


def kh(I):
    lo, lc, hi, hc = I
    a = "-\\infty" if lo == -INF else L(lo)
    b = "+\\infty" if hi == INF else L(hi)
    return ("[" if lc and lo != -INF else "(") + a + ";" + b + ("]" if hc and hi != INF else ")")


def kh_ngau(r, a=-9, b=9, nua=0.25):
    if r.dung(nua):
        x = r.so(a, b)
        return (-INF, False, x, r.dung()) if r.dung() else (x, r.dung(), INF, False)
    x = r.so(a, b - 2)
    y = r.so(x + 2, min(b + 3, x + 9))
    return (x, r.dung(), y, r.dung())


@dang("0D1-2-3", muc="N", loai="tn", ten="Viết tập hợp dưới dạng khoảng, đoạn")
def ki_hieu_kh(r):
    I = kh_ngau(r, nua=0.35)
    lo, lc, hi, hc = I
    sai = set()
    if lo != -INF:
        sai.add(kh((lo, not lc, hi, hc)))
    if hi != INF:
        sai.add(kh((lo, lc, hi, not hc)))
    if lo != -INF and hi != INF:
        sai.add(kh((lo, not lc, hi, not hc)))
        sai.add("[" + L(hi) + ";" + L(lo) + "]")
    else:
        x = lo if hi == INF else hi
        sai.add(kh((-INF, False, x, not lc)) if hi == INF else kh((x, not hc, INF, False)))
        sai.add(kh((-INF, False, x, lc)) if hi == INF else kh((x, hc, INF, False)))
    sai.discard(kh(I))
    de = T(r"Tập hợp $A=@m$ được viết dưới dạng", m=mo_ta_kh(*I))
    return TN(de, "A=" + kh(I), r.tron(["A=" + s for s in sai]), "Theo định nghĩa khoảng, đoạn, nửa khoảng: $A=" + kh(I) + "$.")


@dang("0D1-2-3", muc="H", loai="tln", ten="Số nguyên thuộc khoảng, đoạn")
def so_nguyen_kh(r):
    x = r.so(-9, 5)
    y = x + r.so(3, 12)
    lc, hc = r.dung(), r.dung()
    k = sum(1 for t in range(x, y + 1) if (t > x or lc) and (t < y or hc))
    de = T(r"Có bao nhiêu số nguyên thuộc tập hợp $@a$?", a=kh((x, lc, y, hc)))
    return TLN(de, k, T(r"Các số nguyên từ $@a$ đến $@b$. Có $@k$ số.", a=x if lc else x + 1, b=y if hc else y - 1, k=k))


# ================================================================ BÀI 3 — CÁC PHÉP TOÁN TẬP HỢP
def hai_tap(r):
    E = list(range(r.so(0, 2), r.so(9, 12)))
    A = sorted(r.chon_k(E, r.so(3, 6)))
    B = sorted(r.chon_k(E, r.so(3, 6)))
    if not (set(A) & set(B)) or set(A) <= set(B) or set(B) <= set(A):
        raise Lai()
    return E, A, B


@dang("0D1-3-1", muc="N", loai="tn", ten="Giao, hợp của hai tập hợp (liệt kê)")
def giao_hop_rr(r):
    E, A, B = hai_tap(r)
    g, h = sorted(set(A) & set(B)), sorted(set(A) | set(B))
    hoi = r.dung()
    dung = g if hoi else h
    sai = [h if hoi else g, sorted(set(A) - set(B)), sorted(set(B) - set(A)), sorted(set(A) ^ set(B))]
    sai = [s for s in sai if s]
    de = T(r"Cho hai tập hợp $A=@a$ và $B=@b$. Tập hợp $@p$ bằng", a=tap(A), b=tap(B), p="A\\cap B" if hoi else "A\\cup B")
    lg = ("$A\\cap B$ gồm các phần tử thuộc cả $A$ và $B$: " if hoi else "$A\\cup B$ gồm các phần tử thuộc $A$ hoặc thuộc $B$: ") + "$" + tap(dung) + "$."
    return TN(de, tap(dung), [tap(s) for s in sai], lg)


@dang("0D1-3-1", muc="H", loai="tln", ten="Số phần tử của giao, hợp")
def dem_giao_hop(r):
    a, b = r.so(3, 12), r.so(3, 12)
    m, n = r.so(-8, 0), r.so(1, 8)
    A = [x for x in range(m, m + 2 * a, 2)]
    B = [x for x in range(n - b, n + 1)]
    hoi = r.dung()
    kq = len(set(A) & set(B)) if hoi else len(set(A) | set(B))
    if hoi and kq == 0:
        raise Lai()
    de = T(r"Cho $A=\left\{x\in\mathbb{Z}\mid x=@m+2k,\ k\in\mathbb{Z},\ 0\le k\le @c\right\}$ và $B=\left\{x\in\mathbb{Z}\mid @p\le x\le @n\right\}$. Tập hợp $@t$ có bao nhiêu phần tử?",
           m=m, c=a - 1, p=n - b, n=n, t="A\\cap B" if hoi else "A\\cup B")
    lg = T(r"$A=@a$, $B=@b$, $@t=@k$. Có $@s$ phần tử.", a=tap(A), b=tap(B), t="A\\cap B" if hoi else "A\\cup B", k=tap(sorted(set(A) & set(B)) if hoi else sorted(set(A) | set(B))), s=kq)
    return TLN(de, kq, lg)


@dang("0D1-3-2", muc="N", loai="tn", ten="Hiệu, phần bù (liệt kê)")
def hieu_bu_rr(r):
    E, A, B = hai_tap(r)
    kieu = r.chon(["AB", "BA", "bu"])
    if kieu == "bu":
        dung = sorted(set(E) - set(A))
        de = T(r"Cho $E=@e$ và $A=@a$. Tập hợp $C_EA$ bằng", e=tap(E), a=tap(A))
        sai = [A, sorted(set(E) - set(A))[1:], sorted(list(set(E) - set(A)) + [A[0]]), E[: len(dung)]]
        lg = T(r"$C_EA=E\setminus A=@k$.", k=tap(dung))
    else:
        X, Y = (A, B) if kieu == "AB" else (B, A)
        dung = sorted(set(X) - set(Y))
        if not dung:
            raise Lai()
        de = T(r"Cho hai tập hợp $A=@a$ và $B=@b$. Tập hợp $@p$ bằng", a=tap(A), b=tap(B), p="A\\setminus B" if kieu == "AB" else "B\\setminus A")
        sai = [sorted(set(Y) - set(X)) or [99], sorted(set(A) & set(B)), sorted(set(A) | set(B)), sorted(set(A) ^ set(B))]
        lg = T(r"$@p$ gồm các phần tử thuộc $@x$ mà không thuộc $@y$: $@k$.", p="A\\setminus B" if kieu == "AB" else "B\\setminus A", x="A" if kieu == "AB" else "B",
               y="B" if kieu == "AB" else "A", k=tap(dung))
    return TN(de, tap(dung), [tap(s) for s in sai if s != dung], lg)


@dang("0D1-3-2", muc="H", loai="ds", ten="Đúng/Sai: các phép toán trên tập hợp (liệt kê)")
def ds_phep_toan_rr(r):
    E, A, B = hai_tap(r)
    ds = [("A\\cap B", sorted(set(A) & set(B))), ("A\\cup B", sorted(set(A) | set(B))), ("A\\setminus B", sorted(set(A) - set(B))),
          ("B\\setminus A", sorted(set(B) - set(A))), ("C_EA", sorted(set(E) - set(A))), ("C_EB", sorted(set(E) - set(B)))]
    y = []
    for ten, kq in r.chon_k(ds, 4):
        d = r.dung()
        hien = kq
        if not d:
            khac = [x for x in E if x not in kq]
            hien = sorted(kq[1:] + [r.chon(khac)]) if kq and khac else sorted(kq + [r.chon(khac)]) if khac else kq[1:]
            if hien == kq:
                d = True
        y.append(("$%s=%s$" % (ten, tap(hien)), d, "$%s=%s$." % (ten, tap(kq))))
    de = T(r"Cho các tập hợp $E=@e$, $A=@a$, $B=@b$.", e=tap(E), a=tap(A), b=tap(B))
    return DS(de, y)


def giao_kh(I, J):
    if I[0] > J[0] or (I[0] == J[0] and not I[1]):
        lo, lc = I[0], I[1]
    else:
        lo, lc = J[0], J[1]
    if I[0] == J[0]:
        lc = I[1] and J[1]
    if I[2] < J[2] or (I[2] == J[2] and not I[3]):
        hi, hc = I[2], I[3]
    else:
        hi, hc = J[2], J[3]
    if I[2] == J[2]:
        hc = I[3] and J[3]
    if lo > hi or lo == hi:
        return None
    return (lo, lc, hi, hc)


def hop_kh(I, J):
    if giao_kh(I, J) is None:
        cham = (I[2] == J[0] and (I[3] or J[1])) or (J[2] == I[0] and (J[3] or I[1]))
        if not cham:
            return None
    if I[0] < J[0]:
        lo, lc = I[0], I[1]
    elif J[0] < I[0]:
        lo, lc = J[0], J[1]
    else:
        lo, lc = I[0], I[1] or J[1]
    if I[2] > J[2]:
        hi, hc = I[2], I[3]
    elif J[2] > I[2]:
        hi, hc = J[2], J[3]
    else:
        hi, hc = I[2], I[3] or J[3]
    return (lo, lc, hi, hc)


def bu_kh(I):
    ra = []
    if I[0] != -INF:
        ra.append((-INF, False, I[0], not I[1]))
    if I[2] != INF:
        ra.append((I[2], not I[3], INF, False))
    return ra


def hieu_kh(I, J):
    return [K for K in (giao_kh(I, X) for X in bu_kh(J)) if K]


def tex_ds(ds):
    return "\\cup ".join(kh(I) for I in ds) if ds else "\\varnothing"


def lech(r, ds):
    """Phương án nhiễu: đổi một đầu mút đóng/mở."""
    ra = set()
    for i, I in enumerate(ds):
        lo, lc, hi, hc = I
        if lo != -INF:
            ra.add(tex_ds(ds[:i] + [(lo, not lc, hi, hc)] + ds[i + 1:]))
        if hi != INF:
            ra.add(tex_ds(ds[:i] + [(lo, lc, hi, not hc)] + ds[i + 1:]))
        if lo != -INF and hi != INF:
            ra.add(tex_ds(ds[:i] + [(lo, not lc, hi, not hc)] + ds[i + 1:]))
    return list(ra)


@dang("0D1-3-3", muc="H", loai="tn", ten="Giao, hợp của các khoảng, đoạn")
def giao_hop_kh(r):
    A, B = kh_ngau(r), kh_ngau(r)
    g, h = giao_kh(A, B), hop_kh(A, B)
    if g is None or h is None or g == A or g == B:
        raise Lai()
    hoi = r.dung()
    dung = [g] if hoi else [h]
    sai = lech(r, dung) + [tex_ds([h] if hoi else [g])]
    de = T(r"Cho hai tập hợp $A=@a$ và $B=@b$. Tập hợp $@p$ là", a=kh(A), b=kh(B), p="A\\cap B" if hoi else "A\\cup B")
    lg = T(r"Biểu diễn hai tập hợp trên trục số, ta được $@p=@k$.", p="A\\cap B" if hoi else "A\\cup B", k=tex_ds(dung))
    return TN(de, tex_ds(dung), r.tron(sai), lg)


@dang("0D1-3-3", muc="V", loai="tln", ten="Tham số để giao hai khoảng khác rỗng")
def tham_so_giao(r):
    a = r.so(-6, 6)
    k = r.so(2, 6)
    b = r.so(-8, 8)
    # A = (m; m+k), B = [a; b] với b > a ... đếm số nguyên m để A∩B ≠ ∅
    b = a + r.so(2, 8)
    ms = [m for m in range(a - k - 3, b + 4) if giao_kh((m, False, m + k, False), (a, True, b, True)) is not None]
    de = T(r"Cho $A=(m;m+@k)$ và $B=[@a;@b]$. Có bao nhiêu số nguyên $m$ để $A\cap B\ne\varnothing$?", k=k, a=a, b=b)
    lg = T(r"$A\cap B\ne\varnothing\Leftrightarrow m<@b$ và $m+@k>@a\Leftrightarrow @c<m<@b$. Có $@s$ số nguyên $m$.", b=b, k=k, a=a, c=a - k, s=len(ms))
    return TLN(de, len(ms), lg)


@dang("0D1-3-4", muc="H", loai="tn", ten="Hiệu, phần bù của khoảng, đoạn")
def hieu_bu_kh(r):
    kieu = r.chon(["bu", "hieu", "hieu"])
    if kieu == "bu":
        A = kh_ngau(r, nua=0.4)
        dung = bu_kh(A)
        de = T(r"Cho tập hợp $A=@a$. Tập hợp $C_{\mathbb{R}}A$ là", a=kh(A))
        lg = T(r"$C_{\mathbb{R}}A=\mathbb{R}\setminus A=@k$.", k=tex_ds(dung))
        sai = lech(r, dung) + [kh(A)]
    else:
        A, B = kh_ngau(r, nua=0.1), kh_ngau(r)
        dung = hieu_kh(A, B)
        if not dung or giao_kh(A, B) is None or len(dung) > 2:
            raise Lai()
        de = T(r"Cho hai tập hợp $A=@a$ và $B=@b$. Tập hợp $A\setminus B$ là", a=kh(A), b=kh(B))
        lg = T(r"$A\setminus B$ gồm các phần tử thuộc $A$ mà không thuộc $B$. Biểu diễn trên trục số ta được $A\setminus B=@k$.", k=tex_ds(dung))
        sai = lech(r, dung) + [tex_ds(hieu_kh(B, A))]
    return TN(de, tex_ds(dung), r.tron([s for s in sai if s != tex_ds(dung)]), lg)


@dang("0D1-3-4", muc="V", loai="ds", ten="Đúng/Sai: phép toán trên khoảng, đoạn")
def ds_kh(r):
    A, B = kh_ngau(r, nua=0.1), kh_ngau(r, nua=0.1)
    g, h = giao_kh(A, B), hop_kh(A, B)
    if g is None or h is None or g in (A, B):
        raise Lai()
    ds = [("A\\cap B", [g]), ("A\\cup B", [h]), ("A\\setminus B", hieu_kh(A, B)), ("C_{\\mathbb{R}}A", bu_kh(A))]
    y = []
    for ten, kq in ds:
        d = r.dung()
        hien = tex_ds(kq) if d or not kq else r.chon(lech(r, kq) or [tex_ds(kq)])
        d = hien == tex_ds(kq)
        y.append(("$%s=%s$" % (ten, hien), d, "$%s=%s$." % (ten, tex_ds(kq))))
    return DS(T(r"Cho hai tập hợp $A=@a$ và $B=@b$.", a=kh(A), b=kh(B)), y)


@dang("0D1-3-5", muc="V", loai="tln", ten="Bài toán thực tế dùng biểu đồ Ven")
def ven(r):
    kieu = r.so(0, 2)
    mon = r.chon([("bóng đá", "cầu lông"), ("môn Toán", "môn Văn"), ("tiếng Anh", "tiếng Pháp"), ("bơi", "chạy bộ"), ("vẽ", "hát")])
    n = r.so(30, 45)
    c = r.so(3, 10)
    a = c + r.so(5, 15)
    b = c + r.so(5, 15)
    if a + b - c > n:
        raise Lai()
    if kieu == 0:
        de = T(r"Lớp 10A có $@n$ học sinh, trong đó có $@a$ học sinh thích @x, $@b$ học sinh thích @y và $@c$ học sinh thích cả hai. Hỏi có bao nhiêu học sinh không thích cả hai?",
               n=n, a=a, b=b, c=c, x=mon[0], y=mon[1])
        kq = n - (a + b - c)
        lg = T(r"Số học sinh thích ít nhất một trong hai là $@a+@b-@c=@h$. Số học sinh không thích cả hai là $@n-@h=@k$.", a=a, b=b, c=c, h=a + b - c, n=n, k=kq)
    elif kieu == 1:
        d = n - (a + b - c)
        de = T(r"Lớp 10A có $@n$ học sinh, trong đó có $@a$ học sinh thích @x, $@b$ học sinh thích @y và $@d$ học sinh không thích môn nào trong hai môn trên. Hỏi có bao nhiêu học sinh thích cả hai?",
               n=n, a=a, b=b, d=d, x=mon[0], y=mon[1])
        kq = c
        lg = T(r"Số học sinh thích ít nhất một môn là $@n-@d=@h$. Số học sinh thích cả hai là $@a+@b-@h=@c$.", n=n, d=d, h=n - d, a=a, b=b, c=c)
    else:
        de = T(r"Trong một lớp, có $@a$ học sinh thích @x, $@b$ học sinh thích @y, trong đó $@c$ học sinh thích cả hai. Hỏi có bao nhiêu học sinh chỉ thích @x?",
               a=a, b=b, c=c, x=mon[0], y=mon[1])
        kq = a - c
        lg = T(r"Số học sinh chỉ thích @x là $@a-@c=@k$.", x=mon[0], a=a, c=c, k=kq)
    return TLN(de, kq, lg)


@dang("0D1-3-5", muc="C", loai="tln", ten="Biểu đồ Ven ba tập hợp")
def ven_ba(r):
    abc = r.so(1, 4)
    ab, bc, ca = abc + r.so(1, 5), abc + r.so(1, 5), abc + r.so(1, 5)
    a, b, c = ab + ca - abc + r.so(2, 10), ab + bc - abc + r.so(2, 10), bc + ca - abc + r.so(2, 10)
    hop = a + b + c - ab - bc - ca + abc
    n = hop + r.so(0, 8)
    de = T(r"Một lớp có $@n$ học sinh. Có $@a$ em giỏi Toán, $@b$ em giỏi Lý, $@c$ em giỏi Hoá; $@x$ em giỏi Toán và Lý, $@y$ em giỏi Lý và Hoá, $@z$ em giỏi Hoá và Toán; $@t$ em giỏi cả ba môn. Hỏi có bao nhiêu em không giỏi môn nào trong ba môn trên?",
           n=n, a=a, b=b, c=c, x=ab, y=bc, z=ca, t=abc)
    lg = T(r"Số em giỏi ít nhất một môn: $@a+@b+@c-@x-@y-@z+@t=@h$. Số em không giỏi môn nào: $@n-@h=@k$.", a=a, b=b, c=c, x=ab, y=bc, z=ca, t=abc, h=hop, n=n, k=n - hop)
    return TLN(de, n - hop, lg)
