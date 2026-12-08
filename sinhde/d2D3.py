# -*- coding: utf-8 -*-
"""Chương 2D3 — Các số đặc trưng đo mức độ phân tán cho mẫu số liệu ghép nhóm."""
import math
from fractions import Fraction
from kmath_sinh import dang, ten_dang, TN, DS, TLN, Lai, L, T, tp, dap_so
from ham import bang_ghep, tu_phan_vi, trung_binh, phuong_sai

# (đại lượng, đơn vị đếm, đầu mút đầu, độ rộng nhóm, mở đầu câu)
BOI_CANH = [
    ("Thời gian (phút)", "Số học sinh", [0, 10, 20], [5, 10], "Khảo sát thời gian tự học mỗi ngày của một nhóm học sinh"),
    ("Chiều cao (cm)", "Số học sinh", [150, 155, 160], [5], "Đo chiều cao của một nhóm học sinh"),
    ("Cân nặng (kg)", "Số học sinh", [40, 45, 50], [5], "Ghi lại cân nặng của một nhóm học sinh"),
    ("Quãng đường (km)", "Số ngày", [0, 2, 4], [2, 4], "Thống kê quãng đường chạy bộ mỗi ngày của một vận động viên nghiệp dư"),
    ("Tuổi thọ (năm)", "Số bóng đèn", [2, 3, 4], [1, 2], "Thống kê tuổi thọ của một lô bóng đèn"),
    ("Thời gian (giây)", "Số lượt", [10, 12, 14], [2], "Ghi lại thời gian hoàn thành một bài kiểm tra kỹ năng của một nhóm học sinh"),
    ("Doanh thu (triệu đồng)", "Số ngày", [5, 10, 15], [5], "Thống kê doanh thu bán hàng mỗi ngày của một cửa hàng"),
    ("Số giờ sử dụng điện thoại", "Số học sinh", [0, 1, 2], [1, 2], "Khảo sát số giờ sử dụng điện thoại mỗi ngày của một nhóm học sinh"),
]


def mau(r, k=None, toi_thieu=1):
    """Sinh một mẫu số liệu ghép nhóm: trả (ten_x, ten_n, dau, rong, tan_so, mo)."""
    ten_x, ten_n, daus, rongs, mo = r.chon(BOI_CANH)
    dau, rong = r.chon(daus), r.chon(rongs)
    k = k or r.chon([5, 5, 6])
    tan_so = [r.so(toi_thieu, 20) for _ in range(k)]
    return ten_x, ten_n, dau, rong, tan_so, mo


def de_bang(mo, ten_x, ten_n, dau, rong, tan_so):
    return mo + ", ta được mẫu số liệu ghép nhóm sau:\n" + bang_ghep(dau, rong, tan_so, ten_x, ten_n)


def nhom(dau, rong, i):
    return "[%s;%s)" % (L(dau + i * rong), L(dau + (i + 1) * rong))


def gan(x, n=2):
    """'=' hoặc '\\approx' kèm giá trị làm tròn."""
    x = Fraction(x)
    if (x * 10 ** n).denominator == 1:
        return "=" + L(x) if x.denominator == 1 else "=" + tp(x)
    return "\\approx " + tp(x, n)


def giai_tu_phan_vi(dau, rong, tan_so, k):
    """Lời giải tính Q_k."""
    n = sum(tan_so)
    q, i, C = tu_phan_vi(dau, rong, tan_so, k)
    vt = Fraction(k * n, 4)
    ten = {1: "Q_1", 2: "Q_2", 3: "Q_3"}[k]
    return q, T(r"Vị trí $@t$: $\dfrac{@kn}{4}=@v$, thuộc nhóm $@g$ (tần số tích luỹ trước nhóm là $@C$).\\ $@t=@u+\dfrac{@v-@C}{@m}\cdot @h@q$.",
                t=ten, kn="n" if k == 1 else ("%dn" % k if k != 2 else "2n"), v=vt, g=nhom(dau, rong, i), C=C, u=dau + i * rong, m=tan_so[i], h=rong, q=gan(q))


# ================================================================ BÀI 1
@dang("2D3-1-1", muc="N", loai="tn", ten="Công thức khoảng biến thiên, khoảng tứ phân vị")
def ly_thuyet_R(r):
    MAU = r"Cho mẫu số liệu ghép nhóm có các nhóm $[u_1;u_2)$, $[u_2;u_3)$, $\ldots$, $[u_k;u_{k+1})$ (các nhóm đầu và cuối đều có tần số khác $0$)."
    TPV = r"Cho mẫu số liệu ghép nhóm có tứ phân vị thứ nhất $Q_1$, trung vị $Q_2$ và tứ phân vị thứ ba $Q_3$."
    bo = [
        (MAU + " Khoảng biến thiên $R$ của mẫu số liệu là", "$R=u_{k+1}-u_1$",
         ["$R=u_k-u_1$", "$R=u_{k+1}-u_k$", "$R=\\dfrac{u_{k+1}-u_1}{2}$", "$R=u_{k+1}+u_1$", "$R=u_2-u_1$"],
         "Khoảng biến thiên bằng hiệu giữa đầu mút phải của nhóm cuối và đầu mút trái của nhóm đầu: $R=u_{k+1}-u_1$."),
        (TPV + " Khoảng tứ phân vị $\\Delta_Q$ của mẫu số liệu được tính bởi công thức", "$\\Delta_Q=Q_3-Q_1$",
         ["$\\Delta_Q=Q_3-Q_2$", "$\\Delta_Q=Q_2-Q_1$", "$\\Delta_Q=\\dfrac{Q_3-Q_1}{2}$", "$\\Delta_Q=Q_3+Q_1$", "$\\Delta_Q=\\dfrac{Q_1+Q_3}{2}$"],
         "Khoảng tứ phân vị: $\\Delta_Q=Q_3-Q_1$."),
        (TPV + " Giá trị $x$ của mẫu được xem là giá trị ngoại lệ nếu", "$x>Q_3+1{,}5\\Delta_Q$ hoặc $x<Q_1-1{,}5\\Delta_Q$",
         ["$x>Q_3+\\Delta_Q$ hoặc $x<Q_1-\\Delta_Q$", "$x>Q_3$ hoặc $x<Q_1$", "$x>Q_2+1{,}5\\Delta_Q$ hoặc $x<Q_2-1{,}5\\Delta_Q$", "$x>1{,}5Q_3$ hoặc $x<1{,}5Q_1$",
          "$Q_1<x<Q_3$"], "Theo quy tắc xác định giá trị ngoại lệ dựa vào khoảng tứ phân vị."),
        ("Khoảng tứ phân vị của mẫu số liệu ghép nhóm dùng để đo", "mức độ phân tán của khoảng $50\\%$ số liệu nằm ở giữa mẫu",
         ["giá trị trung bình của mẫu", "mức độ phân tán của toàn bộ mẫu", "giá trị xuất hiện nhiều nhất", "giá trị nằm chính giữa mẫu", "tổng các tần số của mẫu"],
         "Khoảng tứ phân vị là độ dài khoảng chứa $50\\%$ số liệu ở giữa, phản ánh độ phân tán của nửa giữa mẫu."),
        ("Khẳng định nào sau đây về khoảng biến thiên $R$ của mẫu số liệu ghép nhóm là đúng?", "$R$ chỉ là giá trị xấp xỉ của khoảng biến thiên của mẫu số liệu gốc",
         ["$R$ luôn bằng khoảng biến thiên của mẫu số liệu gốc", "$R$ không bị ảnh hưởng bởi giá trị ngoại lệ", "$R$ luôn nhỏ hơn khoảng tứ phân vị", "$R$ có thể âm",
          "$R$ bằng hiệu giữa tần số lớn nhất và tần số nhỏ nhất"],
         "Khoảng biến thiên của mẫu ghép nhóm là giá trị xấp xỉ, nó lớn hơn hoặc bằng khoảng biến thiên của mẫu gốc."),
        ("Với cùng một mẫu số liệu ghép nhóm, khẳng định nào sau đây đúng?", "$\\Delta_Q\\le R$",
         ["$\\Delta_Q>R$", "$\\Delta_Q=R$", "$\\Delta_Q=\\dfrac{R}{2}$", "$\\Delta_Q=2R$", "$\\Delta_Q+R=0$"],
         "Khoảng $[Q_1;Q_3]$ nằm trong khoảng $[u_1;u_{k+1}]$ nên $\\Delta_Q\\le R$."),
    ]
    de, d, sai, lg = r.chon(bo)
    return TN(de, d, r.tron(sai), lg, bao=False)


@dang("2D3-1-2", muc="N", loai="tn", ten="Khoảng biến thiên của mẫu ghép nhóm")
def khoang_bien_thien(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r)
    k = len(ts)
    R = k * rong
    de = de_bang(mo, ten_x, ten_n, dau, rong, ts) + "\nKhoảng biến thiên của mẫu số liệu ghép nhóm trên là"
    lg = T(r"Khoảng biến thiên $R=@b-@a=@R$.", a=dau, b=dau + R, R=R)
    return TN(de, R, [(k - 1) * rong, rong, max(ts) - min(ts), dau + R, R + rong], lg)


@dang("2D3-1-3", muc="H", loai="tn", ten="Tứ phân vị Q1, Q3, trung vị của mẫu ghép nhóm")
def tu_phan_vi_tn(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r, toi_thieu=2)
    k = r.chon([1, 2, 3])
    q, lg = giai_tu_phan_vi(dau, rong, ts, k)
    ten = {1: "tứ phân vị thứ nhất $Q_1$", 2: "trung vị $M_e$", 3: "tứ phân vị thứ ba $Q_3$"}[k]
    de = de_bang(mo, ten_x, ten_n, dau, rong, ts) + T(r"\nTính @t của mẫu số liệu (\textit{làm tròn kết quả đến hàng phần trăm}).", t=ten)
    lg = T(r"Cỡ mẫu $n=@n$. ", n=sum(ts)) + lg
    khac = [tu_phan_vi(dau, rong, ts, j)[0] for j in (1, 2, 3) if j != k]
    # nhiễu: dùng nhầm đầu mút phải / nhầm tần số
    n = sum(ts)
    _, i, C = tu_phan_vi(dau, rong, ts, k)
    sai = khac + [dau + (i + 1) * rong - (Fraction(k * n, 4) - C) / ts[i] * rong, dau + i * rong + Fraction(k * n, 4) / ts[i] * rong]
    return TN(de, tp(q, 2), [tp(x, 2) for x in sai], lg)


@dang("2D3-1-3", muc="H", loai="tln", ten="Khoảng tứ phân vị (trả lời ngắn)")
def khoang_tu_phan_vi(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r, toi_thieu=2)
    q1, l1 = giai_tu_phan_vi(dau, rong, ts, 1)
    q3, l3 = giai_tu_phan_vi(dau, rong, ts, 3)
    dq = q3 - q1
    n = None
    try:
        dap_so(dq)
    except Lai:
        n = 1 if len(tp(dq, 2).replace("{,}", ",")) > 4 else 2
        try:
            dap_so(dq, n)
        except Lai:
            n = 1
    de = de_bang(mo, ten_x, ten_n, dau, rong, ts) + T(r"\nTính khoảng tứ phân vị của mẫu số liệu@lt.",
                                                      lt="" if n is None else (r" (\textit{làm tròn kết quả đến hàng phần trăm})" if n == 2 else r" (\textit{làm tròn kết quả đến hàng phần mười})"))
    lg = T(r"Cỡ mẫu $n=@n$.\\ ", n=sum(ts)) + l1 + "\\\\ " + l3 + "\\\\ " + T(r"Khoảng tứ phân vị $\Delta_Q=Q_3-Q_1@g$.", g=gan(dq, n or 2))
    return TLN(de, dq, lg, n=n)


@dang("2D3-1-4", muc="V", loai="ds", ten="Đúng/Sai: khoảng biến thiên, tứ phân vị")
def ds_tu_phan_vi(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r, toi_thieu=2)
    k = len(ts)
    R = k * rong
    q1, i1, _ = tu_phan_vi(dau, rong, ts, 1)
    q3, i3, _ = tu_phan_vi(dau, rong, ts, 3)
    y = []
    d1 = r.dung()
    y.append((T(r"Khoảng biến thiên của mẫu số liệu bằng $@R$", R=R if d1 else R - rong), d1, T(r"$R=@b-@a=@R$.", a=dau, b=dau + R, R=R)))
    d2 = r.dung()
    gi = i1 if d2 else (i1 + 1 if i1 + 1 < k else i1 - 1)
    y.append((T(r"Tứ phân vị thứ nhất thuộc nhóm $@g$", g=nhom(dau, rong, gi)), d2, T(r"$\dfrac{n}{4}=@v$ nên $Q_1$ thuộc nhóm $@g$.", v=Fraction(sum(ts), 4), g=nhom(dau, rong, i1))))
    q3_, l3 = giai_tu_phan_vi(dau, rong, ts, 3)
    d3 = r.dung()
    y.append((T(r"Tứ phân vị thứ ba xấp xỉ bằng $@q$", q=tp(q3 if d3 else q3 + rong / 2, 2)), d3, l3))
    dq = q3 - q1
    d4 = r.dung()
    y.append((T(r"Khoảng tứ phân vị lớn hơn $@m$", m=math.floor(dq) - 1 if d4 else math.ceil(dq) + 1), d4, T(r"$\Delta_Q=Q_3-Q_1\approx @a-@b=@c$.", a=tp(q3, 2), b=tp(q1, 2), c=tp(dq, 2))))
    return DS(de_bang(mo, ten_x, ten_n, dau, rong, ts), y, T(r"Cỡ mẫu $n=@n$.", n=sum(ts)))


# ================================================================ BÀI 2
@dang("2D3-2-1", muc="N", loai="tn", ten="Công thức phương sai, độ lệch chuẩn")
def ly_thuyet_s(r):
    MAU = r"Cho mẫu số liệu ghép nhóm có $k$ nhóm, giá trị đại diện của nhóm thứ $i$ là $x_i$ với tần số $n_i$, cỡ mẫu $n=n_1+n_2+\cdots+n_k$ và số trung bình $\overline{x}$."
    S2 = "s^2=\\dfrac{1}{n}\\left[n_1\\left(x_1-\\overline{x}\\right)^2+\\cdots+n_k\\left(x_k-\\overline{x}\\right)^2\\right]"
    bo = [
        (MAU + " Phương sai $s^2$ của mẫu số liệu là", "$" + S2 + "$",
         ["$s^2=\\dfrac{1}{n}\\left[n_1\\left(x_1-\\overline{x}\\right)+\\cdots+n_k\\left(x_k-\\overline{x}\\right)\\right]$",
          "$s^2=\\dfrac{1}{n}\\left[\\left(x_1-\\overline{x}\\right)^2+\\cdots+\\left(x_k-\\overline{x}\\right)^2\\right]$",
          "$s^2=\\sqrt{\\dfrac{1}{n}\\left[n_1\\left(x_1-\\overline{x}\\right)^2+\\cdots+n_k\\left(x_k-\\overline{x}\\right)^2\\right]}$",
          "$s^2=\\dfrac{1}{k}\\left[n_1\\left(x_1-\\overline{x}\\right)^2+\\cdots+n_k\\left(x_k-\\overline{x}\\right)^2\\right]$",
          "$s^2=n_1\\left(x_1-\\overline{x}\\right)^2+\\cdots+n_k\\left(x_k-\\overline{x}\\right)^2$"],
         "Theo định nghĩa: $" + S2 + "$."),
        (MAU + " Công thức nào sau đây cũng dùng để tính phương sai $s^2$?", "$s^2=\\dfrac{1}{n}\\left(n_1x_1^2+\\cdots+n_kx_k^2\\right)-\\overline{x}^2$",
         ["$s^2=\\dfrac{1}{n}\\left(n_1x_1^2+\\cdots+n_kx_k^2\\right)+\\overline{x}^2$", "$s^2=\\dfrac{1}{n}\\left(n_1x_1+\\cdots+n_kx_k\\right)-\\overline{x}^2$",
          "$s^2=\\dfrac{1}{n}\\left(x_1^2+\\cdots+x_k^2\\right)-\\overline{x}^2$", "$s^2=\\left(n_1x_1^2+\\cdots+n_kx_k^2\\right)-\\overline{x}^2$",
          "$s^2=\\overline{x}^2-\\dfrac{1}{n}\\left(n_1x_1^2+\\cdots+n_kx_k^2\\right)$"],
         "Khai triển định nghĩa ta được $s^2=\\dfrac{1}{n}\\sum n_ix_i^2-\\overline{x}^2$."),
        ("Cho mẫu số liệu ghép nhóm có phương sai $s^2$. Độ lệch chuẩn $s$ của mẫu số liệu là", "$s=\\sqrt{s^2}$",
         ["$s=\\dfrac{s^2}{2}$", "$s=\\left(s^2\\right)^2$", "$s=\\dfrac{s^2}{n}$", "$s=s^2$", "$s=2s^2$"],
         "Độ lệch chuẩn là căn bậc hai số học của phương sai: $s=\\sqrt{s^2}$."),
        ("Khẳng định nào sau đây về độ lệch chuẩn của mẫu số liệu ghép nhóm là đúng?", "Độ lệch chuẩn có cùng đơn vị đo với số liệu",
         ["Độ lệch chuẩn có đơn vị là bình phương đơn vị của số liệu", "Độ lệch chuẩn có thể nhận giá trị âm", "Độ lệch chuẩn càng lớn thì số liệu càng tập trung",
          "Độ lệch chuẩn luôn bằng phương sai", "Độ lệch chuẩn không phụ thuộc vào số liệu"],
         "$s=\\sqrt{s^2}$ nên có cùng đơn vị với số liệu."),
        ("Khẳng định nào sau đây đúng?", "Phương sai càng lớn thì số liệu càng phân tán quanh số trung bình",
         ["Phương sai càng lớn thì số liệu càng tập trung quanh số trung bình", "Phương sai luôn nhỏ hơn độ lệch chuẩn", "Phương sai có thể nhận giá trị âm",
          "Phương sai bằng $0$ khi số trung bình bằng $0$", "Phương sai luôn bằng khoảng biến thiên"],
         "Phương sai, độ lệch chuẩn đo mức độ phân tán của số liệu quanh số trung bình."),
    ]
    de, d, sai, lg = r.chon(bo)
    return TN(de, d, r.tron(sai), lg, bao=False)


def giai_tb_ps(dau, rong, ts):
    n = sum(ts)
    xs = [Fraction(dau) + (i + Fraction(1, 2)) * rong for i in range(len(ts))]
    tb = trung_binh(dau, rong, ts)
    ps = phuong_sai(dau, rong, ts)
    lg = T(r"Giá trị đại diện các nhóm: @x. Cỡ mẫu $n=@n$.\\ $\overline{x}=\dfrac{@s}{@n}@tb$.\\ $s^2=\dfrac{1}{n}\sum n_ix_i^2-\overline{x}^2@ps$.",
           x=", ".join("$%s$" % tp(x) for x in xs), n=n, s="+".join("%d\\cdot %s" % (m, tp(x)) for m, x in zip(ts, xs)), tb=gan(tb), ps=gan(ps))
    return tb, ps, lg


@dang("2D3-2-2", muc="H", loai="tn", ten="Số trung bình, phương sai, độ lệch chuẩn (trắc nghiệm)")
def tb_ps_tn(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r, k=r.chon([4, 5]))
    tb, ps, lg = giai_tb_ps(dau, rong, ts)
    s = math.sqrt(ps)
    kieu = r.chon([0, 1, 2])
    if kieu == 0:
        hoi, kq, sai = "số trung bình", tp(tb, 2), [tp(tb + rong / 2, 2), tp(trung_binh(dau, rong, ts) - Fraction(rong, 2), 2), tp(sum(ts) / len(ts), 2)]
    elif kieu == 1:
        hoi, kq, sai = "phương sai", tp(ps, 2), [tp(s, 2), tp(ps * sum(ts) / (sum(ts) - 1), 2), tp(ps + rong, 2)]
    else:
        hoi, kq, sai = "độ lệch chuẩn", tp(s, 2), [tp(ps, 2), tp(s + 1, 2), tp(math.sqrt(ps * sum(ts) / (sum(ts) - 1)), 2)]
        lg += T(r"\\ Độ lệch chuẩn $s=\sqrt{s^2}\approx @s$.", s=tp(s, 2))
    de = de_bang(mo, ten_x, ten_n, dau, rong, ts) + T(r"\nTính @h của mẫu số liệu (\textit{làm tròn kết quả đến hàng phần trăm}).", h=hoi)
    return TN(de, kq, sai, lg)


@dang("2D3-2-2", muc="H", loai="tln", ten="Độ lệch chuẩn (trả lời ngắn)")
def do_lech_chuan(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r, k=r.chon([4, 5]))
    tb, ps, lg = giai_tb_ps(dau, rong, ts)
    s = math.sqrt(ps)
    hoi_ps = r.dung(0.4)
    x = float(ps) if hoi_ps else s
    n = 2
    try:
        dap_so(x, 2)
    except Lai:
        n = 1
    de = de_bang(mo, ten_x, ten_n, dau, rong, ts) + T(r"\nTính @h của mẫu số liệu (\textit{làm tròn kết quả đến @l}).", h="phương sai" if hoi_ps else "độ lệch chuẩn",
                                                      l="hàng phần trăm" if n == 2 else "hàng phần mười")
    if not hoi_ps:
        lg += T(r"\\ Độ lệch chuẩn $s=\sqrt{s^2}\approx @s$.", s=tp(s, n))
    return TLN(de, x, lg, n=n)


@dang("2D3-2-3", muc="V", loai="ds", ten="Đúng/Sai: so sánh độ phân tán hai mẫu")
def ds_so_sanh(r):
    ten_x, ten_n, dau, rong, ts, mo = mau(r, k=5)
    ts2 = [r.so(1, 20) for _ in ts]
    tb1, ps1, _ = giai_tb_ps(dau, rong, ts)
    tb2, ps2, _ = giai_tb_ps(dau, rong, ts2)
    if ps1 == ps2:
        raise Lai()
    hai = ("Nhóm A", "Nhóm B")
    bang = ("\\begin{center}\n\\begin{tabular}{|c|%s}\n\\hline\n%s & %s \\\\\n\\hline\n%s & %s \\\\\n\\hline\n%s & %s \\\\\n\\hline\n\\end{tabular}\n\\end{center}" % (
        "c|" * 5, ten_x, " & ".join("$" + nhom(dau, rong, i) + "$" for i in range(5)),
        ten_n + " nhóm A", " & ".join("$%d$" % x for x in ts), ten_n + " nhóm B", " & ".join("$%d$" % x for x in ts2)))
    de = mo.rsplit(" của ", 1)[0] + " của hai nhóm A và B, ta được kết quả sau:\n" + bang
    y = []
    d1 = r.dung()
    y.append((T(r"Số trung bình của nhóm A xấp xỉ $@t$", t=tp(tb1 if d1 else tb1 + Fraction(rong, 2), 2)), d1, T(r"$\overline{x}_A@t$.", t=gan(tb1))))
    d2 = r.dung()
    y.append((T(r"Phương sai của nhóm B xấp xỉ $@t$", t=tp(ps2 if d2 else ps2 + rong, 2)), d2, T(r"$s_B^2@t$.", t=gan(ps2))))
    d3 = r.dung()
    y.append((T(r"Độ lệch chuẩn của nhóm A xấp xỉ $@t$", t=tp(math.sqrt(ps1) if d3 else float(ps1), 2)), d3 or tp(math.sqrt(ps1), 2) == tp(ps1, 2),
              T(r"$s_A^2@a$, $s_A\approx @b$.", a=gan(ps1), b=tp(math.sqrt(ps1), 2))))
    phan_tan = "A" if ps1 > ps2 else "B"
    hoi = r.chon("AB")
    y.append((T(r"Nếu dùng độ lệch chuẩn thì số liệu của nhóm @h phân tán hơn", h=hoi), hoi == phan_tan,
              T(r"$s_A\approx @a$, $s_B\approx @b$ nên nhóm @p có độ phân tán lớn hơn.", a=tp(math.sqrt(ps1), 2), b=tp(math.sqrt(ps2), 2), p=phan_tan)))
    return DS(de, y)


for _k, _t in [("2D3-1-1", "Công thức lý thuyết (khoảng biến thiên, tứ phân vị)"), ("2D3-1-2", "Tìm khoảng biến thiên"), ("2D3-1-3", "Tìm khoảng tứ phân vị"),
               ("2D3-1-4", "Câu hỏi tổng hợp (khoảng biến thiên, tứ phân vị)"), ("2D3-2-1", "Công thức lý thuyết (phương sai, độ lệch chuẩn)"),
               ("2D3-2-2", "Tìm phương sai, độ lệch chuẩn"), ("2D3-2-3", "Câu hỏi tổng hợp (phương sai, độ lệch chuẩn)")]:
    ten_dang(_k, _t)
