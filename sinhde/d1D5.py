# -*- coding: utf-8 -*-
"""Chương 1D5 — Các số đặc trưng đo xu thế trung tâm cho mẫu số liệu ghép nhóm (lớp 11)."""
from fractions import Fraction
from kmath_sinh import dang, ten_dang, TN, DS, TLN, Lai, L, T, tp, dap_so
from ham import tu_phan_vi, trung_binh
from d2D3 import mau, de_bang, nhom, gan, giai_tu_phan_vi


def so_le(x, n=2):
    """Số chữ số làm tròn hợp lệ cho đáp án ngắn."""
    try:
        dap_so(x)
        return None
    except Lai:
        pass
    for k in (n, 1, 0):
        try:
            dap_so(x, k)
            return k
        except Lai:
            continue
    raise Lai()


LT = {None: "", 2: r" (\textit{làm tròn kết quả đến hàng phần trăm})", 1: r" (\textit{làm tròn kết quả đến hàng phần mười})", 0: r" (\textit{làm tròn kết quả đến hàng đơn vị})"}


def mot(dau, rong, ts):
    """Mốt (Fraction), chỉ số nhóm chứa mốt; yêu cầu nhóm có tần số lớn nhất là duy nhất."""
    m = max(ts)
    if ts.count(m) != 1:
        raise Lai()
    i = ts.index(m)
    a = m - (ts[i - 1] if i > 0 else 0)
    b = m - (ts[i + 1] if i + 1 < len(ts) else 0)
    return Fraction(dau) + i * rong + Fraction(a, a + b) * rong, i, a, b


def giai_mot(dau, rong, ts):
    M, i, a, b = mot(dau, rong, ts)
    lg = T(r"Nhóm có tần số lớn nhất là $@g$ (tần số $@m$). Mốt $M_o=@u+\dfrac{@a}{@a+@b}\cdot @h@q$.", g=nhom(dau, rong, i), m=ts[i], u=dau + i * rong, a=a, b=b, h=rong, q=gan(M))
    return M, i, lg


def giai_tb(dau, rong, ts):
    n = sum(ts)
    xs = [Fraction(dau) + (i + Fraction(1, 2)) * rong for i in range(len(ts))]
    tb = trung_binh(dau, rong, ts)
    lg = T(r"Giá trị đại diện các nhóm: @x. Cỡ mẫu $n=@n$.\\ $\overline{x}=\dfrac{@s}{@n}@tb$.", x=", ".join("$%s$" % tp(x) for x in xs), n=n,
           s="+".join("%d\\cdot %s" % (m, tp(x)) for m, x in zip(ts, xs)), tb=gan(tb))
    return tb, lg


# ================================================================ BÀI 1
@dang("1D5-1-1", muc="N", loai="tn", ten="Giá trị đại diện, công thức số trung bình, mốt")
def lt_tb(r):
    a, b = r.chon([(0, 10), (10, 20), (20, 30), (5, 10), (40, 50), (150, 155), (160, 165), (2, 4), (6, 8), (1, 1.5), (30, 40), (50, 60)])
    tx = lambda v: tp(v)
    bo = [
        (T(r"Trong mẫu số liệu ghép nhóm, giá trị đại diện của nhóm $[@a;@b)$ là", a=tx(a), b=tx(b)), "$%s$" % tp((a + b) / 2),
         ["$%s$" % tp(b - a), "$%s$" % tx(a), "$%s$" % tp((b - a) / 2), "$%s$" % tx(b), "$%s$" % tp(a + b)],
         T(r"Giá trị đại diện của nhóm là trung điểm $\dfrac{@a+@b}{2}=@c$.", a=tx(a), b=tx(b), c=tp((a + b) / 2))),
        ("Trong mẫu số liệu ghép nhóm, giá trị đại diện của nhóm $[a;b)$ là", "$\\dfrac{a+b}{2}$", ["$b-a$", "$a$", "$\\dfrac{b-a}{2}$", "$b$", "$a+b$"],
         "Giá trị đại diện của nhóm là trung điểm $\\dfrac{a+b}{2}$."),
        ("Cho mẫu số liệu ghép nhóm có $k$ nhóm với giá trị đại diện $x_i$ và tần số $n_i$, cỡ mẫu $n$. Số trung bình của mẫu là",
         "$\\overline{x}=\\dfrac{n_1x_1+n_2x_2+\\cdots+n_kx_k}{n}$",
         ["$\\overline{x}=\\dfrac{x_1+x_2+\\cdots+x_k}{k}$", "$\\overline{x}=\\dfrac{n_1+n_2+\\cdots+n_k}{k}$", "$\\overline{x}=\\dfrac{n_1x_1+n_2x_2+\\cdots+n_kx_k}{k}$",
          "$\\overline{x}=n_1x_1+n_2x_2+\\cdots+n_kx_k$", "$\\overline{x}=\\dfrac{x_1+x_2+\\cdots+x_k}{n}$"], "Theo công thức tính số trung bình của mẫu ghép nhóm."),
        ("Mốt của mẫu số liệu ghép nhóm thuộc nhóm", "có tần số lớn nhất",
         ["có tần số nhỏ nhất", "đứng giữa bảng số liệu", "có giá trị đại diện lớn nhất", "đầu tiên của bảng", "có tần số tích lũy lớn nhất"], "Mốt nằm trong nhóm có tần số lớn nhất."),
        ("Nhóm chứa mốt $[u_m;u_{m+1})$ có tần số $n_m$; $n_{m-1}$, $n_{m+1}$ là tần số các nhóm liền trước, liền sau; $h$ là độ dài nhóm. Mốt được tính theo công thức",
         "$M_o=u_m+\\dfrac{n_m-n_{m-1}}{(n_m-n_{m-1})+(n_m-n_{m+1})}\\cdot h$",
         ["$M_o=u_m+\\dfrac{n_m-n_{m+1}}{(n_m-n_{m-1})+(n_m-n_{m+1})}\\cdot h$", "$M_o=u_m+\\dfrac{n_m-n_{m-1}}{n_m}\\cdot h$",
          "$M_o=u_{m+1}-\\dfrac{n_m-n_{m-1}}{(n_m-n_{m-1})+(n_m-n_{m+1})}\\cdot h$", "$M_o=u_m+\\dfrac{n_m}{n_{m-1}+n_{m+1}}\\cdot h$",
          "$M_o=u_m+\\dfrac{n_m-n_{m-1}}{(n_m+n_{m-1})+(n_m+n_{m+1})}\\cdot h$"],
         "Theo công thức tính mốt của mẫu ghép nhóm."),
        ("Số trung bình của mẫu số liệu ghép nhóm là", "giá trị xấp xỉ của số trung bình của mẫu số liệu gốc",
         ["giá trị chính xác của số trung bình của mẫu số liệu gốc", "trung bình cộng các đầu mút trái của các nhóm", "giá trị đại diện của nhóm có tần số lớn nhất",
          "trung bình cộng các tần số", "luôn bằng trung vị của mẫu"], "Ghép nhóm làm mất thông tin chi tiết nên số trung bình tính được chỉ là giá trị xấp xỉ."),
    ]
    de, d, sai, lg = r.chon(bo)
    return TN(de, d, r.tron(sai), lg, bao=False)


@dang("1D5-1-2", muc="N", loai="tn", ten="Đọc bảng: cỡ mẫu, giá trị đại diện, nhóm")
def doc_bang(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r)
    k = r.chon([0, 1, 2])
    de = de_bang(mo, ten_x, ten_n, dau, rong, ts)
    if k == 0:
        n = sum(ts)
        return TN(de + "\nCỡ mẫu của mẫu số liệu trên là", n, [len(ts), max(ts), n - ts[0], n + ts[-1]], T(r"Cỡ mẫu $n=@s=@n$.", s="+".join(map(str, ts)), n=n))
    if k == 1:
        i = r.so(0, len(ts) - 1)
        x = Fraction(dau) + (i + Fraction(1, 2)) * rong
        g = nhom(dau, rong, i)
        return TN(de + T(r"\nGiá trị đại diện của nhóm $@g$ là", g=g), tp(x), [tp(dau + i * rong), tp(dau + (i + 1) * rong), tp(x + rong), tp(Fraction(rong, 2))],
                  T(r"Giá trị đại diện là $\dfrac{@a+@b}{2}=@x$.", a=dau + i * rong, b=dau + (i + 1) * rong, x=tp(x)))
    m = max(ts)
    if ts.count(m) != 1:
        raise Lai()
    i = ts.index(m)
    khac = [j for j in range(len(ts)) if j != i]
    return TN(de + "\nNhóm có tần số lớn nhất là", "$" + nhom(dau, rong, i) + "$", ["$" + nhom(dau, rong, j) + "$" for j in r.chon_k(khac, 3)],
              T(r"Nhóm $@g$ có tần số lớn nhất ($@m$).", g=nhom(dau, rong, i), m=m), bao=False)


@dang("1D5-1-3", muc="H", loai="tn", ten="Số trung bình của mẫu ghép nhóm (trắc nghiệm)")
def tb_tn(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r, k=r.chon([4, 5]))
    tb, lg = giai_tb(dau, rong, ts)
    de = de_bang(mo, ten_x, ten_n, dau, rong, ts) + "\nSố trung bình của mẫu số liệu trên (\\textit{làm tròn đến hàng phần trăm}) là"
    sai = [tb + Fraction(rong, 2), tb - Fraction(rong, 2), Fraction(sum(ts), len(ts)), sum(Fraction(dau) + (i + Fraction(1, 2)) * rong for i in range(len(ts))) / len(ts)]
    return TN(de, tp(tb, 2), [tp(x, 2) for x in sai], lg)


@dang("1D5-1-3", muc="H", loai="tln", ten="Số trung bình của mẫu ghép nhóm (trả lời ngắn)")
def tb_tln(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r, k=r.chon([4, 5, 6]))
    tb, lg = giai_tb(dau, rong, ts)
    n = so_le(tb)
    de = de_bang(mo, ten_x, ten_n, dau, rong, ts) + "\nTính số trung bình của mẫu số liệu trên" + LT[n] + "."
    return TLN(de, tb, lg, n=n)


@dang("1D5-1-4", muc="H", loai="tn", ten="Mốt của mẫu ghép nhóm (trắc nghiệm)")
def mot_tn(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r, toi_thieu=2)
    M, i, lg = giai_mot(dau, rong, ts)
    de = de_bang(mo, ten_x, ten_n, dau, rong, ts) + "\nMốt của mẫu số liệu trên (\\textit{làm tròn đến hàng phần trăm}) là"
    _, _, a, b = mot(dau, rong, ts)
    sai = [Fraction(dau) + i * rong + Fraction(b, a + b) * rong, Fraction(dau) + (i + Fraction(1, 2)) * rong, Fraction(dau) + (i + 1) * rong - Fraction(a, a + b) * rong if a != b else M + rong,
           Fraction(dau) + i * rong + Fraction(a, ts[i]) * rong]
    return TN(de, tp(M, 2), [tp(x, 2) for x in sai], lg)


@dang("1D5-1-4", muc="H", loai="tln", ten="Mốt của mẫu ghép nhóm (trả lời ngắn)")
def mot_tln(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r, toi_thieu=2)
    M, i, lg = giai_mot(dau, rong, ts)
    n = so_le(M)
    de = de_bang(mo, ten_x, ten_n, dau, rong, ts) + "\nTính mốt của mẫu số liệu trên" + LT[n] + "."
    return TLN(de, M, lg, n=n)


@dang("1D5-1-4", muc="V", loai="ds", ten="Đúng/Sai: số trung bình, mốt")
def ds_tb_mot(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r, k=5, toi_thieu=2)
    M, i, lgm = giai_mot(dau, rong, ts)
    tb, lgt = giai_tb(dau, rong, ts)
    y = []
    n = sum(ts)
    d1 = r.dung()
    y.append((T(r"Cỡ mẫu là $@n$", n=n if d1 else n + r.chon([-2, -1, 1, 2])), d1, T(r"$n=@s=@n$.", s="+".join(map(str, ts)), n=n)))
    d2 = r.dung()
    j = i if d2 else r.chon([x for x in range(5) if x != i])
    y.append((T(r"Nhóm chứa mốt là $@g$", g=nhom(dau, rong, j)), d2, T(r"Nhóm $@g$ có tần số lớn nhất nên chứa mốt.", g=nhom(dau, rong, i))))
    d3 = r.dung()
    y.append((T(r"Số trung bình xấp xỉ $@t$", t=tp(tb if d3 else tb + Fraction(rong, 2), 2)), d3, lgt))
    d4 = r.dung()
    y.append((T(r"Mốt của mẫu số liệu xấp xỉ $@m$", m=tp(M if d4 else M + Fraction(rong, 3), 2)), d4, lgm))
    return DS(de_bang(mo, ten_x, ten_n, dau, rong, ts), y)


# ================================================================ BÀI 2
@dang("1D5-2-1", muc="N", loai="tn", ten="Công thức trung vị, tứ phân vị")
def lt_trung_vi(r):
    bo = [
        ("Cho mẫu số liệu ghép nhóm cỡ $n$; nhóm chứa trung vị là $[u_m;u_{m+1})$ có tần số $n_m$, $C$ là tổng tần số các nhóm đứng trước, $h$ là độ dài nhóm. Trung vị là",
         "$M_e=u_m+\\dfrac{\\frac{n}{2}-C}{n_m}\\cdot h$",
         ["$M_e=u_m+\\dfrac{\\frac{n}{4}-C}{n_m}\\cdot h$", "$M_e=u_m+\\dfrac{\\frac{n}{2}-C}{n}\\cdot h$", "$M_e=u_{m+1}+\\dfrac{\\frac{n}{2}-C}{n_m}\\cdot h$",
          "$M_e=u_m+\\dfrac{\\frac{n}{2}+C}{n_m}\\cdot h$", "$M_e=u_m+\\dfrac{n-C}{n_m}\\cdot h$"],
         "Theo công thức tính trung vị của mẫu ghép nhóm."),
        ("Cho mẫu số liệu ghép nhóm cỡ $n$; nhóm chứa $Q_1$ là $[u_m;u_{m+1})$ có tần số $n_m$, $C$ là tổng tần số các nhóm đứng trước, $h$ là độ dài nhóm. Khi đó",
         "$Q_1=u_m+\\dfrac{\\frac{n}{4}-C}{n_m}\\cdot h$",
         ["$Q_1=u_m+\\dfrac{\\frac{n}{2}-C}{n_m}\\cdot h$", "$Q_1=u_m+\\dfrac{\\frac{3n}{4}-C}{n_m}\\cdot h$", "$Q_1=u_m+\\dfrac{\\frac{n}{4}-C}{n}\\cdot h$",
          "$Q_1=u_{m+1}-\\dfrac{\\frac{n}{4}-C}{n_m}\\cdot h$", "$Q_1=u_m+\\dfrac{\\frac{n}{4}+C}{n_m}\\cdot h$"],
         "Theo công thức tính tứ phân vị thứ nhất của mẫu ghép nhóm."),
        ("Cho mẫu số liệu ghép nhóm cỡ $n$; nhóm chứa $Q_3$ là $[u_m;u_{m+1})$ có tần số $n_m$, $C$ là tổng tần số các nhóm đứng trước, $h$ là độ dài nhóm. Khi đó",
         "$Q_3=u_m+\\dfrac{\\frac{3n}{4}-C}{n_m}\\cdot h$",
         ["$Q_3=u_m+\\dfrac{\\frac{n}{4}-C}{n_m}\\cdot h$", "$Q_3=u_m+\\dfrac{\\frac{n}{2}-C}{n_m}\\cdot h$", "$Q_3=u_m+\\dfrac{\\frac{3n}{4}-C}{n}\\cdot h$",
          "$Q_3=u_m+\\dfrac{\\frac{3n}{4}+C}{n_m}\\cdot h$", "$Q_3=u_{m+1}+\\dfrac{\\frac{3n}{4}-C}{n_m}\\cdot h$"],
         "Theo công thức tính tứ phân vị thứ ba của mẫu ghép nhóm."),
        ("Đối với mẫu số liệu ghép nhóm, tứ phân vị thứ hai $Q_2$ bằng", "trung vị $M_e$",
         ["số trung bình $\\overline{x}$", "mốt $M_o$", "$\\dfrac{Q_1+Q_3}{2}$", "$Q_3-Q_1$", "giá trị đại diện của nhóm giữa"], "Tứ phân vị thứ hai chính là trung vị."),
        ("Cho mẫu số liệu ghép nhóm cỡ $n$. Tứ phân vị thứ nhất $Q_1$ thuộc nhóm đầu tiên có tần số tích lũy", "lớn hơn hoặc bằng $\\dfrac{n}{4}$",
         ["lớn hơn hoặc bằng $\\dfrac{n}{2}$", "lớn hơn hoặc bằng $\\dfrac{3n}{4}$", "nhỏ hơn $\\dfrac{n}{4}$", "bằng $n$", "nhỏ hơn $\\dfrac{n}{2}$"],
         "$Q_1$ thuộc nhóm đầu tiên có tần số tích lũy $\\ge\\dfrac{n}{4}$."),
        ("Cho mẫu số liệu ghép nhóm cỡ $n$. Trung vị $M_e$ thuộc nhóm đầu tiên có tần số tích lũy", "lớn hơn hoặc bằng $\\dfrac{n}{2}$",
         ["lớn hơn hoặc bằng $\\dfrac{n}{4}$", "lớn hơn hoặc bằng $\\dfrac{3n}{4}$", "nhỏ hơn $\\dfrac{n}{2}$", "bằng $n$", "lớn nhất"],
         "$M_e$ thuộc nhóm đầu tiên có tần số tích lũy $\\ge\\dfrac{n}{2}$."),
        ("Cho mẫu số liệu ghép nhóm cỡ $n$. Tứ phân vị thứ ba $Q_3$ thuộc nhóm đầu tiên có tần số tích lũy", "lớn hơn hoặc bằng $\\dfrac{3n}{4}$",
         ["lớn hơn hoặc bằng $\\dfrac{n}{4}$", "lớn hơn hoặc bằng $\\dfrac{n}{2}$", "nhỏ hơn $\\dfrac{3n}{4}$", "bằng $n$", "nhỏ hơn $\\dfrac{n}{4}$"],
         "$Q_3$ thuộc nhóm đầu tiên có tần số tích lũy $\\ge\\dfrac{3n}{4}$."),
    ]
    de, d, sai, lg = r.chon(bo)
    return TN(de, d, r.tron(sai), lg, bao=False)


@dang("1D5-2-2", muc="H", loai="tn", ten="Trung vị của mẫu ghép nhóm (trắc nghiệm)")
def trung_vi_tn(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r, toi_thieu=2)
    q, lg = giai_tu_phan_vi(dau, rong, ts, 2)
    lg = lg.replace("Q_2", "M_e")
    _, i, C = tu_phan_vi(dau, rong, ts, 2)
    n = sum(ts)
    de = de_bang(mo, ten_x, ten_n, dau, rong, ts) + "\nTrung vị của mẫu số liệu trên (\\textit{làm tròn đến hàng phần trăm}) là"
    sai = [tu_phan_vi(dau, rong, ts, 1)[0], tu_phan_vi(dau, rong, ts, 3)[0], dau + i * rong + Fraction(n, 2) / ts[i] * rong, Fraction(dau) + (i + Fraction(1, 2)) * rong]
    return TN(de, tp(q, 2), [tp(x, 2) for x in sai], T(r"Cỡ mẫu $n=@n$. ", n=n) + lg)


@dang("1D5-2-2", muc="H", loai="tln", ten="Trung vị của mẫu ghép nhóm (trả lời ngắn)")
def trung_vi_tln(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r, toi_thieu=2)
    q, lg = giai_tu_phan_vi(dau, rong, ts, 2)
    lg = lg.replace("Q_2", "M_e")
    k = so_le(q)
    de = de_bang(mo, ten_x, ten_n, dau, rong, ts) + "\nTính trung vị của mẫu số liệu trên" + LT[k] + "."
    return TLN(de, q, T(r"Cỡ mẫu $n=@n$. ", n=sum(ts)) + lg, n=k)


@dang("1D5-2-3", muc="H", loai="tln", ten="Tứ phân vị Q1, Q3 (trả lời ngắn)")
def tu_phan_vi_tln(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r, toi_thieu=2)
    j = r.chon([1, 3])
    q, lg = giai_tu_phan_vi(dau, rong, ts, j)
    k = so_le(q)
    ten = "tứ phân vị thứ nhất $Q_1$" if j == 1 else "tứ phân vị thứ ba $Q_3$"
    de = de_bang(mo, ten_x, ten_n, dau, rong, ts) + T(r"\nTính @t của mẫu số liệu trên", t=ten) + LT[k] + "."
    return TLN(de, q, T(r"Cỡ mẫu $n=@n$. ", n=sum(ts)) + lg, n=k)


@dang("1D5-2-3", muc="V", loai="ds", ten="Đúng/Sai: trung vị, tứ phân vị")
def ds_tu_phan_vi(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r, k=5, toi_thieu=2)
    q1, l1 = giai_tu_phan_vi(dau, rong, ts, 1)
    q2, l2 = giai_tu_phan_vi(dau, rong, ts, 2)
    q3, l3 = giai_tu_phan_vi(dau, rong, ts, 3)
    _, i2, _ = tu_phan_vi(dau, rong, ts, 2)
    y = []
    d1 = r.dung()
    j = i2 if d1 else r.chon([x for x in range(5) if x != i2])
    y.append((T(r"Nhóm chứa trung vị là $@g$", g=nhom(dau, rong, j)), d1, T(r"$\dfrac{n}{2}=@v$ nên trung vị thuộc nhóm $@g$.", v=Fraction(sum(ts), 2), g=nhom(dau, rong, i2))))
    d2 = r.dung()
    y.append((T(r"Trung vị xấp xỉ $@t$", t=tp(q2 if d2 else q2 + Fraction(rong, 2), 2)), d2, l2.replace("Q_2", "M_e")))
    d3 = r.dung()
    y.append((T(r"Tứ phân vị thứ nhất xấp xỉ $@t$", t=tp(q1 if d3 else q1 - Fraction(rong, 2), 2)), d3, l1))
    d4 = r.dung()
    y.append((T(r"Tứ phân vị thứ ba xấp xỉ $@t$", t=tp(q3 if d4 else q3 + Fraction(rong, 4), 2)), d4, l3))
    return DS(de_bang(mo, ten_x, ten_n, dau, rong, ts), y, T(r"Cỡ mẫu $n=@n$.", n=sum(ts)))


for _k, _t in [
    ("1D5-1-1", "Câu hỏi lý thuyết"), ("1D5-1-2", "Mẫu số liệu ghép nhóm"), ("1D5-1-3", "Số trung bình"), ("1D5-1-4", "Mốt"),
    ("1D5-2-1", "Câu hỏi lý thuyết"), ("1D5-2-2", "Trung vị"), ("1D5-2-3", "Tứ phân vị")]:
    ten_dang(_k, _t)
