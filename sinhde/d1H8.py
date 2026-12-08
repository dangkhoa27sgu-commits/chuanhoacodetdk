# -*- coding: utf-8 -*-
"""Chương 1H8 — Quan hệ vuông góc trong không gian (lớp 11).

Độ dài, khoảng cách tính chính xác dưới dạng bình phương hệ số (Fraction) rồi rút căn:
giá trị = a·√(hệ số). Góc lấy trong 30°, 45°, 60°.
"""
from fractions import Fraction
from kmath_sinh import DANG, dang, ten_dang, TN, DS, TLN, Lai, L, T, F, Can, can, dap_so
from d1H4 import menh_de


# ---------------------------------------------------------------- tiện ích
def ka(sq, bien="a", mu=1):
    """bien^mu · √sq  →  LaTeX, ví dụ \\dfrac{a\\sqrt{3}}{3}."""
    sq = Fraction(sq)
    if sq <= 0:
        raise Lai()
    v = can(sq)
    if isinstance(v, Can):
        c, rr = v.c, v.r
    else:
        c, rr = Fraction(v), 1
    p, q = c.numerator, c.denominator
    b = (bien + ("^%d" % mu if mu > 1 else "")) if bien else ""
    tu = ("" if p == 1 and (b or rr > 1) else str(p)) + b + ("\\sqrt{%d}" % rr if rr > 1 else "")
    return tu if q == 1 else "\\dfrac{%s}{%d}" % (tu, q)


HE = [2, F(1, 2), 3, F(1, 3), F(4, 3), F(3, 4), F(3, 2), F(2, 3), 4, F(1, 4)]


def pa(r, sq, bien="a", mu=1, them=()):
    """(đáp án, 3 nhiễu) cho giá trị bien^mu·√sq."""
    d = ka(sq, bien, mu)
    ds, thay = [], set([d])
    for s in list(them) + r.tron([sq * k for k in HE]):
        s = Fraction(s)
        if s <= 0:
            continue
        x = ka(s, bien, mu)
        if x not in thay:
            thay.add(x)
            ds.append(x)
        if len(ds) == 3:
            break
    return d, ds


def goc_tn(de, phi, lg):
    return TN(de, "%d^\\circ" % phi, ["%d^\\circ" % x for x in (30, 45, 60, 90) if x != phi], lg)


TAN2 = {30: F(1, 3), 45: F(1), 60: F(3)}
SIN2 = {30: F(1, 4), 45: F(1, 2), 60: F(3, 4)}
TANT = {30: "\\dfrac{\\sqrt{3}}{3}", 45: "1", 60: "\\sqrt{3}"}
BO_BA = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10), (9, 12, 15), (20, 21, 29)]
BO_BON = [(1, 2, 2, 3), (2, 3, 6, 7), (1, 4, 8, 9), (4, 4, 7, 9), (2, 6, 9, 11), (6, 6, 7, 11), (3, 4, 12, 13), (2, 5, 14, 15), (2, 10, 11, 15)]

HSA = "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA\\perp(ABCD)$ và $SA=@h$."
DEU4 = "Cho hình chóp tứ giác đều $S.ABCD$ có cạnh đáy bằng $a$, $O$ là tâm của đáy và chiều cao $SO=@h$."
HTG = "Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác đều cạnh $a$, $SA\\perp(ABC)$ và $SA=@h$."
DEU3 = "Cho hình chóp tam giác đều $S.ABC$ có cạnh đáy bằng $a$, $O$ là tâm của đáy và chiều cao $SO=@h$."
LP = "Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$."


# ---------------------------------------------------------------- bộ khẳng định lý thuyết
LT_HAI_DT = (
    ["Góc giữa hai đường thẳng luôn nằm trong đoạn $[0^\\circ;90^\\circ]$", "Hai đường thẳng vuông góc với nhau nếu góc giữa chúng bằng $90^\\circ$",
     "Nếu $a\\parallel b$ và $c\\perp a$ thì $c\\perp b$",
     "Góc giữa hai đường thẳng $a$, $b$ bằng góc giữa hai đường thẳng cắt nhau $a'$, $b'$ lần lượt song song (hoặc trùng) với $a$, $b$"],
    ["Hai đường thẳng vuông góc thì luôn cắt nhau", "Hai đường thẳng cùng vuông góc với đường thẳng thứ ba thì song song với nhau",
     "Góc giữa hai đường thẳng có thể là góc tù", "Nếu $a\\perp b$ và $b\\perp c$ thì $a\\perp c$"])

LT_DT_MP = (
    ["Nếu đường thẳng $d$ vuông góc với hai đường thẳng cắt nhau nằm trong $(P)$ thì $d\\perp(P)$",
     "Nếu $d\\perp(P)$ thì $d$ vuông góc với mọi đường thẳng nằm trong $(P)$",
     "Hai đường thẳng phân biệt cùng vuông góc với một mặt phẳng thì song song với nhau",
     "Qua một điểm có duy nhất một mặt phẳng vuông góc với một đường thẳng cho trước",
     "Hai mặt phẳng phân biệt cùng vuông góc với một đường thẳng thì song song với nhau"],
    ["Nếu $d$ vuông góc với hai đường thẳng nằm trong $(P)$ thì $d\\perp(P)$", "Hai đường thẳng phân biệt cùng vuông góc với một mặt phẳng thì chéo nhau",
     "Qua một điểm có vô số mặt phẳng vuông góc với một đường thẳng cho trước", "Nếu $a\\perp(P)$ và $b\\perp a$ thì $b\\perp(P)$",
     "Hai đường thẳng cùng vuông góc với một đường thẳng thì song song với nhau"])

LT_CHIEU = (
    ["Hình chiếu vuông góc của một đường thẳng không vuông góc với $(P)$ lên $(P)$ là một đường thẳng",
     "Nếu đa giác có diện tích $S$ nằm trong mặt phẳng tạo với $(P)$ góc $\\varphi$ thì hình chiếu vuông góc của nó lên $(P)$ có diện tích $S'=S\\cos\\varphi$",
     "Đường thẳng $a$ nằm trong $(P)$ vuông góc với đường thẳng $b$ khi và chỉ khi $a$ vuông góc với hình chiếu $b'$ của $b$ trên $(P)$",
     "Phép chiếu vuông góc là một trường hợp đặc biệt của phép chiếu song song"],
    ["Hình chiếu vuông góc của một đường thẳng lên một mặt phẳng luôn là một đường thẳng",
     "Nếu đa giác có diện tích $S$ nằm trong mặt phẳng tạo với $(P)$ góc $\\varphi$ thì hình chiếu vuông góc của nó lên $(P)$ có diện tích $S'=S\\sin\\varphi$",
     "Phép chiếu vuông góc luôn bảo toàn độ dài đoạn thẳng", "Hình chiếu vuông góc của một đa giác luôn có diện tích lớn hơn diện tích đa giác đó"])

LT_HAI_MP = (
    ["Nếu một mặt phẳng chứa một đường thẳng vuông góc với một mặt phẳng khác thì hai mặt phẳng đó vuông góc với nhau",
     "Nếu hai mặt phẳng vuông góc thì đường thẳng nằm trong mặt phẳng này và vuông góc với giao tuyến sẽ vuông góc với mặt phẳng kia",
     "Nếu hai mặt phẳng cắt nhau cùng vuông góc với mặt phẳng thứ ba thì giao tuyến của chúng vuông góc với mặt phẳng thứ ba",
     "Hai mặt phẳng vuông góc với nhau khi góc giữa chúng bằng $90^\\circ$"],
    ["Hai mặt phẳng cùng vuông góc với mặt phẳng thứ ba thì song song với nhau",
     "Nếu hai mặt phẳng vuông góc thì mọi đường thẳng nằm trong mặt phẳng này đều vuông góc với mặt phẳng kia",
     "Qua một đường thẳng bất kì có duy nhất một mặt phẳng vuông góc với một mặt phẳng cho trước",
     "Hai mặt phẳng vuông góc thì mọi đường thẳng của mặt phẳng này vuông góc với mọi đường thẳng của mặt phẳng kia"])

LT_KC = (
    ["Khoảng cách giữa đường thẳng $a$ và mặt phẳng $(P)$ song song với $a$ bằng khoảng cách từ một điểm bất kì trên $a$ đến $(P)$",
     "Khoảng cách giữa hai mặt phẳng song song bằng khoảng cách từ một điểm bất kì trên mặt phẳng này đến mặt phẳng kia",
     "Khoảng cách giữa hai đường thẳng chéo nhau bằng độ dài đoạn vuông góc chung của chúng",
     "Khoảng cách giữa hai đường thẳng chéo nhau bằng khoảng cách giữa một trong hai đường thẳng đó và mặt phẳng song song với nó, chứa đường thẳng còn lại",
     "Khoảng cách từ điểm $M$ đến $(P)$ bằng $MH$ với $H$ là hình chiếu vuông góc của $M$ trên $(P)$"],
    ["Đường vuông góc chung của hai đường thẳng chéo nhau là mọi đường thẳng vuông góc với cả hai đường thẳng đó",
     "Khoảng cách từ điểm $M$ đến $(P)$ là độ dài lớn nhất của đoạn nối $M$ với một điểm của $(P)$",
     "Hai đường thẳng chéo nhau có vô số đường vuông góc chung",
     "Khoảng cách giữa hai đường thẳng chéo nhau bằng khoảng cách từ một điểm bất kì trên đường thẳng này đến đường thẳng kia"])

LT_HINH = (
    ["Hình lăng trụ đứng có các mặt bên là các hình chữ nhật", "Hình chóp đều có đáy là đa giác đều và chân đường cao trùng với tâm của đáy",
     "Các mặt bên của hình chóp đều là các tam giác cân bằng nhau", "Hình hộp chữ nhật là hình lăng trụ đứng có đáy là hình chữ nhật",
     "Hình lăng trụ đều là hình lăng trụ đứng có đáy là đa giác đều"],
    ["Hình lăng trụ đứng có các mặt bên là các hình vuông", "Hình chóp có đáy là đa giác đều là hình chóp đều",
     "Các mặt bên của hình chóp đều là các tam giác đều", "Hình lăng trụ có đáy là đa giác đều là hình lăng trụ đều",
     "Hình hộp đứng có đáy là hình bình hành là hình hộp chữ nhật"])

LT_THUC_TE = (
    ["Mặt tường dựng thẳng đứng vuông góc với mặt sàn nằm ngang", "Dây dọi treo tự do vuông góc với mặt sàn nằm ngang",
     "Hai bức tường kề nhau cùng vuông góc với mặt sàn nên cạnh tường (giao tuyến của chúng) vuông góc với mặt sàn",
     "Cánh cửa quay quanh bản lề thẳng đứng nên luôn vuông góc với mặt sàn"],
    ["Hai bức tường kề nhau của căn phòng song song với nhau vì cùng vuông góc với mặt sàn", "Mặt mái nhà nghiêng vuông góc với mặt sàn",
     "Mọi đường thẳng kẻ trên mặt tường đều vuông góc với mặt sàn", "Cánh cửa khi mở luôn song song với mặt tường"])

SA_VUONG = "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông tâm $O$, $SA\\perp(ABCD)$."
SA_DT_MP = (["$BC\\perp(SAB)$", "$CD\\perp(SAD)$", "$BD\\perp(SAC)$", "$AB\\perp(SAD)$", "$AD\\perp(SAB)$"],
            ["$BC\\perp(SAC)$", "$AC\\perp(SBD)$", "$CD\\perp(SAC)$", "$BD\\perp(SAB)$", "$SB\\perp(ABCD)$"])
SA_HAI_DT = (["$BC\\perp SB$", "$CD\\perp SD$", "$BD\\perp SC$", "$SA\\perp BD$", "$AB\\perp SD$"],
             ["$BC\\perp SC$", "$CD\\perp SC$", "$AC\\perp SB$", "$SB\\perp SD$", "$BD\\perp SB$"])
SA_HAI_MP = (["$(SAB)\\perp(SBC)$", "$(SAD)\\perp(SCD)$", "$(SAC)\\perp(SBD)$", "$(SAB)\\perp(ABCD)$", "$(SAC)\\perp(ABCD)$"],
             ["$(SBC)\\perp(SCD)$", "$(SBC)\\perp(ABCD)$", "$(SBD)\\perp(ABCD)$", "$(SAB)\\perp(SCD)$", "$(SCD)\\perp(ABCD)$"])

# hình lập phương: (đường 1, đường 2, góc, lí do)
LP_GOC = [
    ("AC", "BD", 90, "$AC$, $BD$ là hai đường chéo của hình vuông $ABCD$"),
    ("AC", "B'D'", 90, "$B'D'\\parallel BD$ và $AC\\perp BD$"),
    ("AB", "CC'", 90, "$CC'\\parallel BB'$ và $AB\\perp BB'$"),
    ("AD", "BB'", 90, "$BB'\\parallel AA'$ và $AD\\perp AA'$"),
    ("AB'", "CD'", 90, "$CD'\\parallel BA'$ và $AB'\\perp A'B$ (hai đường chéo của hình vuông $ABB'A'$)"),
    ("BD", "AC'", 90, "$BD\\perp AC$, $BD\\perp AA'$ nên $BD\\perp(ACC'A')$"),
    ("BC", "A'B'", 90, "$A'B'\\parallel AB$ và $AB\\perp BC$"),
    ("AA'", "BD", 90, "$AA'\\perp(ABCD)$"),
    ("AD'", "B'C", 90, "$B'C\\parallel A'D$ và $AD'\\perp A'D$ (hai đường chéo của hình vuông $ADD'A'$)"),
    ("AA'", "B'D'", 90, "$AA'\\perp(A'B'C'D')$"),
    ("BC'", "A'D", 90, "$BC'\\parallel AD'$ và $AD'\\perp A'D$"),
    ("A'B", "AD", 90, "$AD\\perp(ABB'A')$"),
    ("AB", "A'C'", 45, "$A'C'\\parallel AC$ và $\\widehat{BAC}=45^\\circ$"),
    ("AD", "B'D'", 45, "$B'D'\\parallel BD$ và $\\widehat{ADB}=45^\\circ$"),
    ("AB", "CD'", 45, "$CD'\\parallel BA'$ và $\\widehat{ABA'}=45^\\circ$"),
    ("AD", "A'C'", 45, "$A'C'\\parallel AC$ và $\\widehat{DAC}=45^\\circ$"),
    ("DC'", "BB'", 45, "$BB'\\parallel CC'$ và $\\widehat{DC'C}=45^\\circ$"),
    ("BD", "A'D'", 45, "$A'D'\\parallel AD$ và $\\widehat{ADB}=45^\\circ$"),
    ("AC", "A'B", 60, "$A'B\\parallel D'C$ và tam giác $ACD'$ đều"),
    ("AB'", "BC'", 60, "$BC'\\parallel AD'$ và tam giác $AB'D'$ đều"),
    ("AC", "B'C", 60, "tam giác $AB'C$ đều (các cạnh là đường chéo của các mặt)"),
    ("BD", "CD'", 60, "$CD'\\parallel BA'$ và tam giác $A'BD$ đều"),
    ("AC", "CD'", 60, "tam giác $ACD'$ đều (các cạnh là đường chéo của các mặt)"),
    ("B'D'", "CD'", 60, "tam giác $B'CD'$ đều (các cạnh là đường chéo của các mặt)"),
    ("AB'", "AD'", 60, "tam giác $AB'D'$ đều (các cạnh là đường chéo của các mặt)"),
]


# ================================================================ BÀI 1
@dang("1H8-1-1", muc="N", loai="tn")
def lt_hai_dt(r):
    return menh_de(r, "", *LT_HAI_DT)


@dang("1H8-1-2", muc="H", loai="tn")
def xd_vuong_goc(r):
    d = r.chon([x for x in LP_GOC if x[2] == 90])
    sai = r.chon_k([x for x in LP_GOC if x[2] != 90], 3)
    cap = lambda x: "$%s$ và $%s$" % (x[0], x[1])
    lg = T(r"Ta có @l nên $@p\perp @q$.", l=d[3], p=d[0], q=d[1])
    return TN("Cho hình lập phương $ABCD.A'B'C'D'$. Cặp đường thẳng nào sau đây vuông góc với nhau?", cap(d), [cap(x) for x in sai], lg, bao=False)


@dang("1H8-1-3", muc="H", loai="tn")
def goc_hai_dt(r):
    k = r.so(0, 9)
    if k == 0:
        de = "Cho tứ diện đều $ABCD$. Góc giữa hai đường thẳng $%s$ và $%s$ bằng" % r.chon([("AB", "CD"), ("AC", "BD"), ("AD", "BC")])
        lg = "Gọi $M$ là trung điểm của một cạnh, hai tam giác đều chung cạnh đó cho hai trung tuyến vuông góc với cạnh, suy ra cạnh đó vuông góc với mặt phẳng chứa cạnh đối diện. Vậy hai cạnh đối vuông góc."
        return goc_tn(de, 90, lg)
    if k <= 2:
        n = r.so(1, 6)
        s = r.chon([1, 2, 3])
        g = {1: 60, 2: 90, 3: 60}[s]
        de = T(r"Cho tứ diện $ABCD$ có $AB=CD=@d$. Gọi $M$, $N$ lần lượt là trung điểm của $BC$, $AD$; biết $MN=@m$. Góc giữa hai đường thẳng $AB$ và $CD$ bằng", d=2 * n, m=ka(n * n * s, ""))
        lg = T(r"Gọi $P$ là trung điểm $AC$. Ta có $PM\parallel AB$, $PN\parallel CD$, $PM=PN=@n$. $\cos\widehat{MPN}=\dfrac{PM^2+PN^2-MN^2}{2PM\cdot PN}=@c$ nên góc giữa $AB$ và $CD$ bằng $@g^\circ$.",
               n=n, c=F(2 - s, 2), g=g)
        return goc_tn(de, g, lg)
    if k <= 4:
        x = r.chon(CHOP_GOC)
        de = T(r"Cho hình chóp tứ giác đều $S.ABCD$ có tất cả các cạnh bằng $a$, $O$ là tâm của đáy. Góc giữa hai đường thẳng $@p$ và $@q$ bằng", p=x[0], q=x[1])
        lg = T(r"Ta có @l, nên góc giữa $@p$ và $@q$ bằng $@g^\circ$.", l=x[3], p=x[0], q=x[1], g=x[2])
        return goc_tn(de, x[2], lg)
    x = r.chon(LP_GOC)
    if r.dung():
        x = (x[1], x[0], x[2], x[3])
    de = T(r"Cho hình lập phương $ABCD.A'B'C'D'$. Góc giữa hai đường thẳng $@p$ và $@q$ bằng", p=x[0], q=x[1])
    lg = T(r"Ta có @l, nên góc giữa $@p$ và $@q$ bằng $@g^\circ$.", l=x[3], p=x[0], q=x[1], g=x[2])
    return goc_tn(de, x[2], lg)


@dang("1H8-1-4", muc="N", loai="tn")
def thuc_te_hai_dt(r):
    vat = r.chon(["Một hộp quà", "Một khối rubik", "Một thùng carton", "Một viên xúc xắc", "Một bể kính", "Một chiếc hộp đựng bánh"])
    hoi = r.chon([("Góc giữa một đường chéo của mặt đáy và một cạnh đứng của nó bằng", 90,
                   "Cạnh đứng vuông góc với mặt đáy nên vuông góc với mọi đường thẳng nằm trong mặt đáy."),
                  ("Từ một đỉnh, kẻ hai đường chéo của hai mặt bên kề nhau. Góc giữa hai đường chéo đó bằng", 60,
                   "Nối hai đầu mút còn lại được tam giác có ba cạnh là ba đường chéo mặt, tức là tam giác đều; góc bằng $60^\\circ$."),
                  ("Góc giữa một đường chéo của một mặt và một cạnh của mặt đó (xuất phát từ cùng một đỉnh) bằng", 45, "Đường chéo hình vuông là phân giác của góc vuông."),
                  ("Góc giữa hai đường chéo của cùng một mặt bằng", 90, "Hai đường chéo của hình vuông vuông góc với nhau."),
                  ("Góc giữa một cạnh đứng và một cạnh của mặt đáy bằng", 90, "Cạnh đứng vuông góc với mặt đáy."),
                  ("Góc giữa một đường chéo của mặt đáy và một đường chéo của mặt trên (hai đường chéo không song song) bằng", 90,
                   "Đường chéo mặt trên song song với một đường chéo mặt đáy, mà hai đường chéo của hình vuông đáy vuông góc."),
                  ("Góc giữa một cạnh của mặt đáy và một đường chéo của mặt trên bằng", 45, "Đường chéo mặt trên song song với đường chéo mặt đáy, tạo với cạnh đáy góc $45^\\circ$.")])
    de = vat + " có dạng hình lập phương. " + hoi[0]
    return goc_tn(de, hoi[1], hoi[2])


# ================================================================ BÀI 2
@dang("1H8-2-1", muc="N", loai="tn")
def lt_dt_mp(r):
    return menh_de(r, "Cho các đường thẳng $a$, $b$, $d$ và mặt phẳng $(P)$.", *LT_DT_MP)


@dang("1H8-2-2", muc="H", loai="tn")
def cm_dt_mp(r):
    return menh_de(r, SA_VUONG, *SA_DT_MP, ly_do="Dùng điều kiện: đường thẳng vuông góc với hai đường thẳng cắt nhau trong mặt phẳng.")


@dang("1H8-2-3", muc="H", loai="tn")
def cm_hai_dt(r):
    return menh_de(r, SA_VUONG, *SA_HAI_DT, ly_do="Chứng minh đường thẳng này vuông góc với một mặt phẳng chứa đường thẳng kia.")


DUNG_MP = [
    ("Cho tứ diện $OABC$ có $OA$, $OB$, $OC$ đôi một vuông góc. Mặt phẳng đi qua $O$ và vuông góc với $OA$ là", "$(OBC)$",
     ["$(OAB)$", "$(OAC)$", "$(ABC)$", "mặt phẳng trung trực của $BC$", "$(OAM)$ với $M$ là trung điểm $BC$"], "$OA\\perp OB$, $OA\\perp OC$ nên $OA\\perp(OBC)$."),
    ("Cho tứ diện $OABC$ có $OA$, $OB$, $OC$ đôi một vuông góc. Mặt phẳng đi qua $O$ và vuông góc với $OC$ là", "$(OAB)$",
     ["$(OBC)$", "$(OAC)$", "$(ABC)$", "mặt phẳng trung trực của $AB$"], "$OC\\perp OA$, $OC\\perp OB$ nên $OC\\perp(OAB)$."),
    (SA_VUONG + " Mặt phẳng đi qua $A$ và vuông góc với $BD$ là", "$(SAC)$", ["$(SAB)$", "$(SAD)$", "$(SBD)$", "$(ABCD)$", "$(SBC)$"],
     "$BD\\perp AC$, $BD\\perp SA$ nên $BD\\perp(SAC)$."),
    (SA_VUONG + " Mặt phẳng đi qua $S$ và vuông góc với $BC$ là", "$(SAB)$", ["$(SAC)$", "$(SAD)$", "$(SBC)$", "$(SCD)$", "$(SBD)$"],
     "$BC\\perp AB$, $BC\\perp SA$ nên $BC\\perp(SAB)$."),
    (SA_VUONG + " Mặt phẳng đi qua $S$ và vuông góc với $CD$ là", "$(SAD)$", ["$(SAC)$", "$(SAB)$", "$(SCD)$", "$(SBC)$", "$(SBD)$"],
     "$CD\\perp AD$, $CD\\perp SA$ nên $CD\\perp(SAD)$."),
    (SA_VUONG + " Mặt phẳng đi qua $C$ và vuông góc với $SA$ là", "$(ABCD)$",
     ["$(SBC)$", "$(SCD)$", "$(SAC)$", "$(SBD)$", "mặt phẳng trung trực của $SA$"], "$SA\\perp(ABCD)$ và $C\\in(ABCD)$ nên mặt phẳng cần tìm là $(ABCD)$."),
    ("Cho hình chóp $S.ABC$ có $SA\\perp(ABC)$ và tam giác $ABC$ vuông tại $B$. Mặt phẳng đi qua $S$ và vuông góc với $BC$ là", "$(SAB)$",
     ["$(SAC)$", "$(SBC)$", "$(ABC)$", "mặt phẳng trung trực của $BC$", "$(SBM)$ với $M$ là trung điểm $AC$"], "$BC\\perp AB$, $BC\\perp SA$ nên $BC\\perp(SAB)$."),
    ("Cho hình lập phương $ABCD.A'B'C'D'$. Mặt phẳng đi qua $A$ và vuông góc với $BD$ là", "$(ACC'A')$",
     ["$(ABB'A')$", "$(ADD'A')$", "$(AB'D')$", "$(A'BD)$", "$(ABC'D')$"], "$BD\\perp AC$, $BD\\perp AA'$ nên $BD\\perp(ACC'A')$."),
    ("Cho hình lập phương $ABCD.A'B'C'D'$. Mặt phẳng đi qua $A$ và vuông góc với $A'C$ là", "$(AB'D')$",
     ["$(ACC'A')$", "$(ABB'A')$", "$(A'BD)$", "$(ABC'D')$", "$(AB'C)$"], "$B'D'\\perp(AA'C'C)$ nên $B'D'\\perp A'C$; tương tự $AB'\\perp A'C$. Vậy $A'C\\perp(AB'D')$."),
    ("Cho hình lập phương $ABCD.A'B'C'D'$. Mặt phẳng đi qua $B$ và vuông góc với $AC'$ là", "$(A'BD)$",
     ["$(BB'D')$", "$(ABC')$", "$(BCD')$", "$(BDC')$", "$(ABB'A')$"], "$BD\\perp(ACC'A')$ nên $BD\\perp AC'$; tương tự $A'B\\perp AC'$. Vậy $AC'\\perp(A'BD)$."),
    ("Cho hình chóp tứ giác đều $S.ABCD$ có $O$ là tâm của đáy. Mặt phẳng đi qua $S$ và vuông góc với $AC$ là", "$(SBD)$",
     ["$(SAC)$", "$(SAB)$", "$(SCD)$", "$(ABCD)$", "$(SBC)$"], "$AC\\perp BD$, $AC\\perp SO$ nên $AC\\perp(SBD)$."),
    ("Cho hình chóp tam giác đều $S.ABC$, $M$ là trung điểm của $BC$. Mặt phẳng đi qua $S$ và vuông góc với $BC$ là", "$(SAM)$",
     ["$(SBC)$", "$(SAB)$", "$(SAC)$", "$(ABC)$", "$(SBM)$"], "$BC\\perp AM$, $BC\\perp SM$ nên $BC\\perp(SAM)$."),
    ("Cho tứ diện đều $ABCD$, $M$ là trung điểm của $CD$. Mặt phẳng chứa $AB$ và vuông góc với $CD$ là", "$(ABM)$",
     ["$(ABC)$", "$(ABD)$", "$(ACD)$", "$(BCD)$", "$(ACM)$"], "$CD\\perp AM$, $CD\\perp BM$ nên $CD\\perp(ABM)$."),
    ("Tập hợp các điểm trong không gian cách đều hai điểm phân biệt $A$, $B$ là", "mặt phẳng trung trực của đoạn $AB$",
     ["đường trung trực của đoạn $AB$", "mặt cầu đường kính $AB$", "đường thẳng $AB$", "đường tròn đường kính $AB$", "trung điểm của đoạn $AB$"],
     "Đó là mặt phẳng vuông góc với $AB$ tại trung điểm của $AB$."),
]


@dang("1H8-2-4", muc="V", loai="tn")
def dung_mp(r):
    x = r.chon(DUNG_MP)
    return TN(x[0], x[1], r.tron(x[2]), x[3], bao=False)


HINH_CHIEU = [
    ("Cho hình chóp $S.ABC$ có $SA\\perp(ABC)$. Hình chiếu vuông góc của $S$ trên mặt phẳng $(ABC)$ là", "điểm $A$",
     ["điểm $B$", "điểm $C$", "trọng tâm tam giác $ABC$", "trung điểm của $BC$", "trực tâm tam giác $ABC$"], "$SA\\perp(ABC)$ tại $A$."),
    ("Cho hình chóp $S.ABC$ có $SA\\perp(ABC)$. Hình chiếu vuông góc của đường thẳng $SB$ trên mặt phẳng $(ABC)$ là", "đường thẳng $AB$",
     ["đường thẳng $BC$", "đường thẳng $AC$", "đường thẳng $SA$", "đường thẳng $SB$", "điểm $B$"], "Hình chiếu của $S$ là $A$, của $B$ là $B$."),
    ("Cho hình chóp $S.ABC$ có $SA\\perp(ABC)$. Hình chiếu vuông góc của đường thẳng $SC$ trên mặt phẳng $(ABC)$ là", "đường thẳng $AC$",
     ["đường thẳng $BC$", "đường thẳng $AB$", "đường thẳng $SA$", "đường thẳng $SC$", "điểm $C$"], "Hình chiếu của $S$ là $A$, của $C$ là $C$."),
    ("Cho hình chóp $S.ABC$ có $SA\\perp(ABC)$. Hình chiếu vuông góc của tam giác $SBC$ trên mặt phẳng $(ABC)$ là", "tam giác $ABC$",
     ["tam giác $SAB$", "đoạn thẳng $BC$", "tam giác $SAC$", "tam giác $SBC$", "đoạn thẳng $AB$"], "Hình chiếu của $S$, $B$, $C$ lần lượt là $A$, $B$, $C$."),
    ("Cho hình chóp đều $S.ABCD$ có $O$ là tâm của đáy. Hình chiếu vuông góc của $S$ trên mặt phẳng $(ABCD)$ là", "điểm $O$",
     ["điểm $A$", "trung điểm của $AB$", "trung điểm của $SO$", "điểm $C$", "trung điểm của $CD$"], "Chân đường cao của hình chóp đều là tâm của đáy."),
    ("Cho hình chóp đều $S.ABCD$ có $O$ là tâm của đáy. Hình chiếu vuông góc của đường thẳng $SA$ trên mặt phẳng $(ABCD)$ là", "đường thẳng $AC$",
     ["đường thẳng $AB$", "đường thẳng $AD$", "đường thẳng $BD$", "đường thẳng $SO$", "đường thẳng $SC$"], "Hình chiếu của $S$ là $O$, của $A$ là $A$, mà $O\\in AC$."),
    ("Cho hình chóp tam giác đều $S.ABC$ có $G$ là trọng tâm tam giác $ABC$. Hình chiếu vuông góc của $S$ trên mặt phẳng $(ABC)$ là", "điểm $G$",
     ["điểm $A$", "trung điểm của $BC$", "trung điểm của $SG$", "điểm $B$", "trung điểm của $AB$"], "Chân đường cao của hình chóp đều là tâm của đáy, tức trọng tâm $G$."),
    ("Cho hình lập phương $ABCD.A'B'C'D'$. Hình chiếu vuông góc của đoạn thẳng $A'C$ trên mặt phẳng $(ABCD)$ là", "đoạn thẳng $AC$",
     ["đoạn thẳng $BD$", "đoạn thẳng $A'C'$", "đoạn thẳng $AB$", "đoạn thẳng $BC$", "điểm $C$"], "Hình chiếu của $A'$ là $A$, của $C$ là $C$."),
    ("Cho hình lập phương $ABCD.A'B'C'D'$. Hình chiếu vuông góc của đoạn thẳng $B'D$ trên mặt phẳng $(ABCD)$ là", "đoạn thẳng $BD$",
     ["đoạn thẳng $AC$", "đoạn thẳng $B'D'$", "đoạn thẳng $AD$", "đoạn thẳng $CD$", "điểm $D$"], "Hình chiếu của $B'$ là $B$, của $D$ là $D$."),
    ("Cho hình lập phương $ABCD.A'B'C'D'$. Hình chiếu vuông góc của tam giác $A'BD$ trên mặt phẳng $(ABCD)$ là", "tam giác $ABD$",
     ["tam giác $BCD$", "tam giác $A'B'D'$", "đoạn thẳng $BD$", "tam giác $ABC$", "hình vuông $ABCD$"], "Hình chiếu của $A'$ là $A$, của $B$, $D$ là chính nó."),
    ("Cho hình lăng trụ đứng $ABC.A'B'C'$. Hình chiếu vuông góc của tam giác $A'B'C$ trên mặt phẳng $(ABC)$ là", "tam giác $ABC$",
     ["tam giác $A'B'C'$", "đoạn thẳng $AB$", "tam giác $AB'C$", "đoạn thẳng $BC$", "tam giác $A'BC$"], "Lăng trụ đứng có cạnh bên vuông góc với đáy nên hình chiếu của $A'$, $B'$ là $A$, $B$."),
]


@dang("1H8-2-5", muc="H", loai="tn")
def hinh_chieu(r):
    x = r.chon(HINH_CHIEU)
    return TN(x[0], x[1], r.tron(x[2]), x[3], bao=False)


@dang("1H8-2-5", muc="H", loai="tln")
def hinh_chieu_dt(r):
    p, q = r.so(2, 12), r.so(2, 12)
    h = r.so(2, 12)
    dt = F(p * q, 2)
    de = T(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, $SA=@h$, tam giác $ABC$ vuông tại $B$ với $AB=@p$, $BC=@q$. Tính diện tích hình chiếu vuông góc của tam giác $SBC$ trên mặt phẳng $(ABC)$.",
           h=h, p=p, q=q)
    lg = T(r"Hình chiếu của tam giác $SBC$ trên $(ABC)$ là tam giác $ABC$, có diện tích $\dfrac{1}{2}\cdot @p\cdot @q=@s$.", p=p, q=q, s=dt)
    return TLN(de, dt, lg)


def _ba(r):
    a, b, c = r.chon(BO_BA)
    k = r.chon([1, 1, 2, 3]) if c <= 13 else 1
    return a * k, b * k, c * k


@dang("1H8-2-6", muc="H", loai="tln")
def thuc_te_dt_mp(r):
    h, d, l = _ba(r)
    if r.dung():
        h, d = d, h
    if r.dung():
        de = T(r"Một cột cờ cao $@h$ m được dựng vuông góc với mặt đất. Người ta căng một sợi dây thẳng từ đỉnh cột đến điểm $A$ trên mặt đất cách chân cột $@d$ m. Tính độ dài sợi dây (m).", h=h, d=d)
        lg = T(r"Cột vuông góc với mặt đất nên vuông góc với đoạn nối chân cột và $A$. Độ dài dây: $\sqrt{@h^2+@d^2}=@l$ (m).", h=h, d=d, l=l)
        return TLN(de, l, lg)
    de = T(r"Một cột điện được dựng vuông góc với mặt đất. Một sợi dây cáp dài $@l$ m căng thẳng từ đỉnh cột đến điểm $A$ trên mặt đất cách chân cột $@d$ m. Tính chiều cao của cột điện (m).", l=l, d=d)
    lg = T(r"Cột vuông góc với mặt đất nên tam giác tạo bởi cột, dây và mặt đất vuông tại chân cột. Chiều cao: $\sqrt{@l^2-@d^2}=@h$ (m).", l=l, d=d, h=h)
    return TLN(de, h, lg)


# ================================================================ BÀI 3
@dang("1H8-3-1", muc="N", loai="tn")
def lt_chieu(r):
    return menh_de(r, "", *LT_CHIEU)


@dang("1H8-3-2", muc="H", loai="tln")
def dt_hinh_chieu(r):
    p, q = r.chon([(1, 2), (1, 3), (2, 3), (3, 4), (1, 4), (3, 5), (4, 5), (2, 5)])
    c = F(p, q)
    k = r.so(2, 20)
    if r.dung():
        S = k * q
        S1 = c * S
        de = T(r"Một đa giác có diện tích bằng $@S$ nằm trong mặt phẳng $(Q)$. Biết góc $\varphi$ giữa hai mặt phẳng $(Q)$ và $(P)$ thỏa mãn $\cos\varphi=@c$. Tính diện tích hình chiếu vuông góc của đa giác đó trên $(P)$.",
               S=S, c=c)
        lg = T(r"$S'=S\cos\varphi=@S\cdot @c=@k$.", S=S, c=c, k=S1)
        return TLN(de, S1, lg)
    S1 = k * p
    S = S1 / c
    de = T(r"Hình chiếu vuông góc trên mặt phẳng $(P)$ của một đa giác nằm trong mặt phẳng $(Q)$ có diện tích bằng $@S$. Biết góc $\varphi$ giữa $(Q)$ và $(P)$ thỏa mãn $\cos\varphi=@c$. Tính diện tích của đa giác ban đầu.",
           S=S1, c=c)
    lg = T(r"$S'=S\cos\varphi\Rightarrow S=\dfrac{S'}{\cos\varphi}=@S:@c=@k$.", S=S1, c=c, k=S)
    return TLN(de, S, lg)


@dang("1H8-3-3", muc="H", loai="tln")
def thuc_te_chieu(r):
    a, b = r.so(1, 6), r.so(2, 8)
    phi = r.chon([60, 60, 30, 45])
    if phi == 60:
        S1 = F(a * b, 2)
        de = T(r"Một tấm pin mặt trời hình chữ nhật kích thước $@a$ m $\times$ $@b$ m được đặt nghiêng, tạo với mặt đất nằm ngang một góc $60^\circ$. Khi ánh nắng chiếu thẳng đứng, bóng của tấm pin trên mặt đất có diện tích bao nhiêu mét vuông?",
               a=a, b=b)
        lg = T(r"Bóng là hình chiếu vuông góc của tấm pin trên mặt đất: $S'=S\cos60^\circ=@s\cdot\dfrac{1}{2}=@k$ (m$^2$).", s=a * b, k=S1)
        return TLN(de, S1, lg)
    # cho bóng, tính diện tích mái (làm tròn)
    S1 = a * b
    import math
    S = S1 / math.cos(math.radians(phi))
    de = T(r"Mái che của một nhà xe là một tấm phẳng, tạo với mặt đất nằm ngang một góc $@p^\circ$. Hình chiếu vuông góc của mái che trên mặt đất là hình chữ nhật kích thước $@a$ m $\times$ $@b$ m. Tính diện tích mái che (m$^2$, làm tròn đến hàng phần mười).",
           p=phi, a=a, b=b)
    lg = T(r"$S'=S\cos\varphi\Rightarrow S=\dfrac{S'}{\cos @p^\circ}=\dfrac{@s}{\cos @p^\circ}\approx @k$ (m$^2$).", p=phi, s=S1, k=__import__("kmath_sinh").tp(S, 1))
    return TLN(de, S, lg, n=1)


# ================================================================ BÀI 4
@dang("1H8-4-1", muc="N", loai="tn")
def lt_hai_mp(r):
    return menh_de(r, "", *LT_HAI_MP)


@dang("1H8-4-2", muc="H", loai="tn")
def cm_hai_mp(r):
    if r.dung(0.3):
        return menh_de(r, SA_VUONG, *SA_DT_MP)
    return menh_de(r, SA_VUONG, *SA_HAI_MP, ly_do="Một mặt phẳng chứa một đường thẳng vuông góc với mặt phẳng kia thì hai mặt phẳng vuông góc.")


# (mở đầu, câu hỏi góc mặt phẳng, câu hỏi nhị diện, k2 = (cạnh kề/a)^2, lời giải với @t = tan)
GOC_MP = [
    (HSA, "góc giữa hai mặt phẳng $(SBC)$ và $(ABCD)$", "góc nhị diện $[S,BC,A]$", F(1),
     r"$BC\perp AB$, $BC\perp SA$ nên $BC\perp SB$. Góc cần tìm là $\widehat{SBA}$ với $\tan\widehat{SBA}=\dfrac{SA}{AB}=@t$."),
    (HSA, "góc giữa hai mặt phẳng $(SCD)$ và $(ABCD)$", "góc nhị diện $[S,CD,A]$", F(1),
     r"$CD\perp AD$, $CD\perp SA$ nên $CD\perp SD$. Góc cần tìm là $\widehat{SDA}$ với $\tan\widehat{SDA}=\dfrac{SA}{AD}=@t$."),
    (HSA, "góc giữa hai mặt phẳng $(SBD)$ và $(ABCD)$", "góc nhị diện $[S,BD,A]$", F(1, 2),
     r"Gọi $O$ là tâm hình vuông. $BD\perp(SAC)$ nên $BD\perp SO$, $BD\perp AO$. Góc cần tìm là $\widehat{SOA}$ với $AO=\dfrac{a\sqrt{2}}{2}$, $\tan\widehat{SOA}=\dfrac{SA}{AO}=@t$."),
    (DEU4, "góc giữa mặt bên và mặt đáy", "góc nhị diện $[S,CD,O]$", F(1, 4),
     r"Gọi $M$ là trung điểm $CD$ thì $OM=\dfrac{a}{2}$ và $CD\perp(SOM)$. Góc cần tìm là $\widehat{SMO}$ với $\tan\widehat{SMO}=\dfrac{SO}{OM}=@t$."),
    (HTG, "góc giữa hai mặt phẳng $(SBC)$ và $(ABC)$", "góc nhị diện $[S,BC,A]$", F(3, 4),
     r"Gọi $M$ là trung điểm $BC$ thì $AM=\dfrac{a\sqrt{3}}{2}$ và $BC\perp(SAM)$. Góc cần tìm là $\widehat{SMA}$ với $\tan\widehat{SMA}=\dfrac{SA}{AM}=@t$."),
    (DEU3, "góc giữa mặt bên và mặt đáy", "góc nhị diện $[S,BC,O]$", F(1, 12),
     r"Gọi $M$ là trung điểm $BC$ thì $OM=\dfrac{a\sqrt{3}}{6}$ và $BC\perp(SOM)$. Góc cần tìm là $\widehat{SMO}$ với $\tan\widehat{SMO}=\dfrac{SO}{OM}=@t$."),
]

# (mở đầu, câu hỏi, k2, lời giải)
GOC_DT = [
    (HSA, "góc giữa đường thẳng $SB$ và mặt phẳng $(ABCD)$", F(1),
     r"Hình chiếu vuông góc của $SB$ trên $(ABCD)$ là $AB$ nên góc cần tìm là $\widehat{SBA}$ với $\tan\widehat{SBA}=\dfrac{SA}{AB}=@t$."),
    (HSA, "góc giữa đường thẳng $SD$ và mặt phẳng $(ABCD)$", F(1),
     r"Hình chiếu vuông góc của $SD$ trên $(ABCD)$ là $AD$ nên góc cần tìm là $\widehat{SDA}$ với $\tan\widehat{SDA}=\dfrac{SA}{AD}=@t$."),
    (HSA, "góc giữa đường thẳng $SC$ và mặt phẳng $(ABCD)$", F(2),
     r"Hình chiếu vuông góc của $SC$ trên $(ABCD)$ là $AC=a\sqrt{2}$ nên góc cần tìm là $\widehat{SCA}$ với $\tan\widehat{SCA}=\dfrac{SA}{AC}=@t$."),
    (DEU4, "góc giữa cạnh bên $SA$ và mặt đáy", F(1, 2),
     r"$SO\perp(ABCD)$ nên góc cần tìm là $\widehat{SAO}$, với $AO=\dfrac{a\sqrt{2}}{2}$, $\tan\widehat{SAO}=\dfrac{SO}{AO}=@t$."),
    (HTG, "góc giữa đường thẳng $SB$ và mặt phẳng $(ABC)$", F(1),
     r"Hình chiếu vuông góc của $SB$ trên $(ABC)$ là $AB$ nên góc cần tìm là $\widehat{SBA}$ với $\tan\widehat{SBA}=\dfrac{SA}{AB}=@t$."),
    (DEU3, "góc giữa cạnh bên $SA$ và mặt đáy", F(1, 3),
     r"$SO\perp(ABC)$ nên góc cần tìm là $\widehat{SAO}$, với $AO=\dfrac{a\sqrt{3}}{3}$, $\tan\widehat{SAO}=\dfrac{SO}{AO}=@t$."),
]


def _goc(r, mo, hoi, k2, lg):
    phi = r.chon([30, 45, 60])
    h = ka(k2 * TAN2[phi])
    de = T(mo, h=h) + " " + hoi[0].upper() + hoi[1:] + " bằng"
    return goc_tn(de, phi, T(lg, t=TANT[phi]) + T(r" Vậy góc cần tìm bằng $@p^\circ$.", p=phi))


@dang("1H8-4-3", muc="H", loai="tn")
def goc_hai_mp(r):
    return _goc_hinh(r, "mp")


@dang("1H8-4-4", muc="V", loai="tn")
def dung_mp_4(r):
    return dung_mp(r)


@dang("1H8-4-5", muc="H", loai="tn")
def hinh_thong_dung(r):
    return menh_de(r, "", *LT_HINH)


@dang("1H8-4-6", muc="V", loai="tn")
def cho_goc_dt(r):
    phi = r.chon([30, 45, 60])
    t2 = 2 * TAN2[phi]
    mo = T(r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA\perp(ABCD)$, góc giữa đường thẳng $SC$ và mặt phẳng $(ABCD)$ bằng $@p^\circ$.", p=phi)
    g = T(r"Góc giữa $SC$ và $(ABCD)$ là $\widehat{SCA}=@p^\circ$, $AC=a\sqrt{2}$ nên $SA=AC\tan@p^\circ=@h$.", p=phi, h=ka(t2))
    if r.dung():
        d, ds = pa(r, t2, them=[TAN2[phi]])
        return TN(mo + " Độ dài cạnh $SA$ bằng", d, ds, g)
    d, ds = pa(r, t2 / 9, mu=3, them=[t2, t2 / 4])
    return TN(mo + " Thể tích khối chóp $S.ABCD$ bằng", d, ds, g + T(r" $V=\dfrac{1}{3}SA\cdot a^2=@v$.", v=ka(t2 / 9, mu=3)))


@dang("1H8-4-7", muc="N", loai="tn")
def thuc_te_hai_mp(r):
    return menh_de(r, "Xét các hình ảnh trong thực tế.", *LT_THUC_TE)


# ================================================================ BÀI 5
@dang("1H8-5-1", muc="N", loai="tn")
def lt_kc(r):
    return menh_de(r, "", *LT_KC)


def _t2(r):
    return r.chon([F(1), F(2), F(3), F(1, 3), F(1, 2), F(4), F(3, 4)])


# (câu hỏi, hàm k2 theo t2 = (SA/a)^2, lời giải với @d)
KC_DIEM = [
    ("độ dài đoạn $SC$", lambda t: t + 2, r"$SC=\sqrt{SA^2+AC^2}=\sqrt{SA^2+2a^2}=@d$."),
    ("khoảng cách từ $A$ đến đường thẳng $SB$", lambda t: t / (t + 1),
     r"Kẻ $AH\perp SB$ thì $AH$ là đường cao của tam giác $SAB$ vuông tại $A$: $\dfrac{1}{AH^2}=\dfrac{1}{SA^2}+\dfrac{1}{AB^2}$ nên $AH=@d$."),
    ("khoảng cách từ $A$ đến đường thẳng $SC$", lambda t: 2 * t / (t + 2),
     r"Kẻ $AH\perp SC$, tam giác $SAC$ vuông tại $A$ có $AC=a\sqrt{2}$: $\dfrac{1}{AH^2}=\dfrac{1}{SA^2}+\dfrac{1}{AC^2}$ nên $AH=@d$."),
    ("khoảng cách từ $B$ đến đường thẳng $SA$", lambda t: F(1), r"$AB\perp SA$ nên khoảng cách bằng $AB=@d$."),
]
KC_LP = [
    ("độ dài đường chéo $AC'$", F(3), r"$AC'=\sqrt{AB^2+AD^2+AA'^2}=@d$."),
    ("khoảng cách từ $A$ đến đường thẳng $CC'$", F(2), r"$AC\perp CC'$ nên khoảng cách bằng $AC=@d$."),
    ("khoảng cách từ $A$ đến đường thẳng $BD$", F(1, 2), r"Gọi $O$ là tâm $ABCD$, $AO\perp BD$ nên khoảng cách bằng $AO=@d$."),
    ("khoảng cách từ $A'$ đến đường thẳng $BD$", F(3, 2), r"Gọi $O$ là tâm $ABCD$, $BD\perp(AA'O)$ nên $A'O\perp BD$; $A'O=\sqrt{AA'^2+AO^2}=@d$."),
    ("khoảng cách từ $A$ đến đường thẳng $A'C$", F(2, 3), r"Tam giác $AA'C$ vuông tại $A$, $AC=a\sqrt{2}$: $\dfrac{1}{AH^2}=\dfrac{1}{AA'^2}+\dfrac{1}{AC^2}$ nên $AH=@d$."),
]


@dang("1H8-5-2", muc="H", loai="tn")
def kc_diem_dt(r):
    if r.dung(0.45):
        h, k, lg = r.chon(KC_LP)
        d, ds = pa(r, k)
        return TN(LP + " " + h[0].upper() + h[1:] + " bằng", d, ds, T(lg, d=d))
    t2 = _t2(r)
    h, f, lg = r.chon(KC_DIEM)
    d, ds = pa(r, f(t2))
    return TN(T(HSA, h=ka(t2)) + " " + h[0].upper() + h[1:] + " bằng", d, ds, T(lg, d=d))


KC_MP = [
    ("khoảng cách từ $A$ đến mặt phẳng $(SBC)$", lambda t: t / (t + 1),
     r"Kẻ $AH\perp SB$. Vì $BC\perp(SAB)$ nên $BC\perp AH$, suy ra $AH\perp(SBC)$. $\dfrac{1}{AH^2}=\dfrac{1}{SA^2}+\dfrac{1}{AB^2}$ nên $AH=@d$."),
    ("khoảng cách từ $A$ đến mặt phẳng $(SCD)$", lambda t: t / (t + 1),
     r"Kẻ $AH\perp SD$. Vì $CD\perp(SAD)$ nên $CD\perp AH$, suy ra $AH\perp(SCD)$. $\dfrac{1}{AH^2}=\dfrac{1}{SA^2}+\dfrac{1}{AD^2}$ nên $AH=@d$."),
    ("khoảng cách từ $B$ đến mặt phẳng $(SCD)$", lambda t: t / (t + 1),
     r"$AB\parallel CD$ nên $AB\parallel(SCD)$, do đó $d\left(B,(SCD)\right)=d\left(A,(SCD)\right)=AH$ với $AH\perp SD$. $\dfrac{1}{AH^2}=\dfrac{1}{SA^2}+\dfrac{1}{AD^2}$ nên $AH=@d$."),
    ("khoảng cách từ $A$ đến mặt phẳng $(SBD)$", lambda t: t / (1 + 2 * t),
     r"Gọi $O$ là tâm đáy, kẻ $AH\perp SO$. Vì $BD\perp(SAC)$ nên $BD\perp AH$, suy ra $AH\perp(SBD)$. $\dfrac{1}{AH^2}=\dfrac{1}{SA^2}+\dfrac{1}{AO^2}=\dfrac{1}{SA^2}+\dfrac{2}{a^2}$ nên $AH=@d$."),
    ("khoảng cách từ $O$ đến mặt phẳng $(SBC)$, với $O$ là tâm của đáy", lambda t: t / (4 * (t + 1)),
     r"$O$ là trung điểm $AC$ nên $d\left(O,(SBC)\right)=\dfrac{1}{2}d\left(A,(SBC)\right)=\dfrac{1}{2}AH$ với $AH\perp SB$, $\dfrac{1}{AH^2}=\dfrac{1}{SA^2}+\dfrac{1}{a^2}$. Vậy khoảng cách bằng $@d$."),
]


@dang("1H8-5-3", muc="V", loai="tn")
def kc_diem_mp(r):
    k = r.so(0, 9)
    if k < 2:
        m, n = r.so(1, 3), r.so(1, 3)
        sq = 1 / (1 + F(1, m * m) + F(1, n * n))
        tx = lambda v: "a" if v == 1 else "%da" % v
        de = T(r"Cho tứ diện $OABC$ có $OA$, $OB$, $OC$ đôi một vuông góc, $OA=a$, $OB=@m$, $OC=@n$. Khoảng cách từ $O$ đến mặt phẳng $(ABC)$ bằng", m=tx(m), n=tx(n))
        d, ds = pa(r, sq)
        lg = T(r"Với $H$ là hình chiếu của $O$ trên $(ABC)$: $\dfrac{1}{OH^2}=\dfrac{1}{OA^2}+\dfrac{1}{OB^2}+\dfrac{1}{OC^2}$ nên $OH=@d$.", d=d)
        return TN(de, d, ds, lg)
    if k < 4:
        t2 = _t2(r)
        sq = t2 * F(3, 4) / (t2 + F(3, 4))
        d, ds = pa(r, sq)
        lg = T(r"Gọi $M$ là trung điểm $BC$, $AM=\dfrac{a\sqrt{3}}{2}$, $BC\perp(SAM)$. Kẻ $AH\perp SM$ thì $AH\perp(SBC)$; $\dfrac{1}{AH^2}=\dfrac{1}{SA^2}+\dfrac{1}{AM^2}$ nên $AH=@d$.", d=d)
        return TN(T(HTG, h=ka(t2)) + " Khoảng cách từ $A$ đến mặt phẳng $(SBC)$ bằng", d, ds, lg)
    t2 = _t2(r)
    h, f, lg = r.chon(KC_MP)
    d, ds = pa(r, f(t2))
    return TN(T(HSA, h=ka(t2)) + " " + h[0].upper() + h[1:] + " bằng", d, ds, T(lg, d=d))


@dang("1H8-5-3", muc="V", loai="ds")
def ds_chop(r):
    phi = r.chon([30, 45, 60])
    t2 = TAN2[phi]
    mo = T(HSA, h=ka(t2))
    y = []
    if r.dung():
        y.append(("$BC\\perp(SAB)$", True, "$BC\\perp AB$, $BC\\perp SA$ nên $BC\\perp(SAB)$."))
    else:
        y.append(("$BC\\perp(SAC)$", False, "$BC$ không vuông góc với $AC$ nên $BC$ không vuông góc với $(SAC)$; thực tế $BC\\perp(SAB)$."))
    g = phi if r.dung() else r.chon([x for x in (30, 45, 60) if x != phi])
    y.append((T(r"Góc giữa đường thẳng $SB$ và mặt phẳng $(ABCD)$ bằng $@g^\circ$", g=g), g == phi,
              T(r"Góc cần tìm là $\widehat{SBA}$, $\tan\widehat{SBA}=\dfrac{SA}{AB}=@t$ nên góc bằng $@p^\circ$.", t=TANT[phi], p=phi)))
    dd = t2 / (t2 + 1)
    ok = r.dung()
    y.append((T(r"Khoảng cách từ $A$ đến mặt phẳng $(SBC)$ bằng $@d$", d=ka(dd if ok else dd * r.chon([2, F(1, 2), 3]))), ok,
              T(r"Kẻ $AH\perp SB$ thì $AH\perp(SBC)$, $\dfrac{1}{AH^2}=\dfrac{1}{SA^2}+\dfrac{1}{a^2}$ nên $AH=@d$.", d=ka(dd))))
    ok = r.dung()
    y.append((T(r"Thể tích khối chóp $S.ABCD$ bằng $@v$", v=ka(t2 / 9 if ok else t2, mu=3)), ok,
              T(r"$V=\dfrac{1}{3}SA\cdot S_{ABCD}=\dfrac{1}{3}\cdot @h\cdot a^2=@v$.", h=ka(t2), v=ka(t2 / 9, mu=3))))
    return DS(mo, y)


KC_CHEO = [
    ("khoảng cách giữa hai đường thẳng $AB$ và $SC$", lambda t: t / (t + 1),
     r"$AB\parallel CD$ nên $AB\parallel(SCD)$, do đó $d(AB,SC)=d\left(A,(SCD)\right)=AH$ với $AH\perp SD$; $\dfrac{1}{AH^2}=\dfrac{1}{SA^2}+\dfrac{1}{AD^2}$ nên $AH=@d$."),
    ("khoảng cách giữa hai đường thẳng $SA$ và $BD$", lambda t: F(1, 2),
     r"Gọi $O$ là tâm đáy. $AO\perp SA$ và $AO\perp BD$ nên $d(SA,BD)=AO=@d$."),
    ("khoảng cách giữa hai đường thẳng $SA$ và $CD$", lambda t: F(1), r"$AD\perp SA$ và $AD\perp CD$ nên $d(SA,CD)=AD=@d$."),
    ("khoảng cách giữa hai đường thẳng $BD$ và $SC$", lambda t: t / (2 * (t + 2)),
     r"Gọi $O$ là tâm đáy, kẻ $OK\perp SC$. Vì $BD\perp(SAC)$ nên $BD\perp OK$, $OK$ là đoạn vuông góc chung. $OK=OC\cdot\dfrac{SA}{SC}=\dfrac{a\sqrt{2}}{2}\cdot\dfrac{SA}{\sqrt{SA^2+2a^2}}=@d$."),
]
KC_CHEO_LP = [
    ("khoảng cách giữa hai đường thẳng $AB$ và $CC'$", F(1), r"$BC\perp AB$, $BC\perp CC'$ nên khoảng cách bằng $BC=@d$."),
    ("khoảng cách giữa hai đường thẳng $AA'$ và $BD$", F(1, 2), r"Gọi $O$ là tâm $ABCD$, $AO\perp AA'$, $AO\perp BD$ nên khoảng cách bằng $AO=@d$."),
    ("khoảng cách giữa hai đường thẳng $AC$ và $B'D'$", F(1), r"$AC\subset(ABCD)$, $B'D'\subset(A'B'C'D')$, hai mặt phẳng song song cách nhau $AA'=@d$."),
    ("khoảng cách giữa hai đường thẳng $BB'$ và $AC$", F(1, 2), r"Gọi $O$ là tâm $ABCD$, $BO\perp BB'$, $BO\perp AC$ nên khoảng cách bằng $BO=@d$."),
]


@dang("1H8-5-4", muc="V", loai="tn")
def kc_cheo(r):
    if r.dung(0.35):
        h, k, lg = r.chon(KC_CHEO_LP)
        d, ds = pa(r, k)
        return TN(LP + " " + h[0].upper() + h[1:] + " bằng", d, ds, T(lg, d=d))
    t2 = _t2(r)
    h, f, lg = r.chon(KC_CHEO)
    d, ds = pa(r, f(t2))
    return TN(T(HSA, h=ka(t2)) + " " + h[0].upper() + h[1:] + " bằng", d, ds, T(lg, d=d))


VG_CHUNG = [
    (SA_VUONG, [("SA", "BD", "AO"), ("SA", "BC", "AB"), ("SA", "CD", "AD")], ["SO", "SB", "AC", "BD", "SD"]),
    ("Cho hình lập phương $ABCD.A'B'C'D'$, $O$ là tâm của $ABCD$.", [("AB", "CC'", "BC"), ("AA'", "BD", "AO"), ("BB'", "AD", "AB"), ("AD", "CC'", "CD")],
     ["AC", "BD'", "A'O", "AC'", "B'C"]),
]


@dang("1H8-5-5", muc="V", loai="tn")
def vg_chung(r):
    mo, cap, khac = r.chon(VG_CHUNG)
    a, b, d = r.chon(cap)
    nhieu = [x[2] for x in cap if x[2] != d] + khac
    ds = []
    for x in r.tron(nhieu):
        if x not in ds and x not in (a, b, d):
            ds.append(x)
    de = T(r"@m Đường vuông góc chung của hai đường thẳng $@a$ và $@b$ là", m=mo, a=a, b=b)
    lg = T(r"$@d$ vuông góc với cả $@a$ và $@b$, đồng thời cắt cả hai đường thẳng đó nên là đường vuông góc chung.", d=d, a=a, b=b)
    return TN(de, "$%s$" % d, ["$%s$" % x for x in ds[:3]], lg, bao=False)


@dang("1H8-5-6", muc="H", loai="tln")
def thuc_te_kc(r):
    k, a, b, c, d = r.chon(PHONG)
    if k == "goc":
        de = T(r"Một căn phòng có dạng hình hộp chữ nhật với chiều dài $@a$ m, chiều rộng $@b$ m và chiều cao $@c$ m. Tính khoảng cách (m) từ một góc trần nhà đến góc sàn nhà đối diện xa nhất.",
               a=a, b=b, c=c)
        lg = T(r"Khoảng cách cần tìm là độ dài đường chéo của hình hộp chữ nhật: $\sqrt{@{a}^2+@{b}^2+@{c}^2}=@d$ (m).", a=a, b=b, c=c, d=d)
    else:
        de = T(r"Một căn phòng có dạng hình hộp chữ nhật với chiều dài $@a$ m, chiều rộng $@b$ m và chiều cao $@c$ m. Một bóng đèn được treo sát trần tại tâm của trần nhà. Tính khoảng cách (m) từ bóng đèn đến một góc sàn nhà.",
               a=a, b=b, c=c)
        lg = T(r"Hình chiếu của bóng đèn xuống sàn là tâm $O$ của sàn, $O$ cách góc sàn $\sqrt{@{x}^2+@{y}^2}$. Khoảng cách cần tìm: $\sqrt{@{x}^2+@{y}^2+@{c}^2}=@d$ (m).",
               x=a // 2, y=b // 2, c=c, d=d)
    return TLN(de, d, lg)


# ================================================================ BÀI 6
@dang("1H8-6-1", muc="H", loai="tn")
def goc_dt_mp(r):
    return _goc_hinh(r, "dt")


@dang("1H8-6-2", muc="H", loai="tn")
def goc_nhi_dien(r):
    return _goc_hinh(r, "nd")


@dang("1H8-6-3", muc="V", loai="tn")
def goc_mp_biet_goc(r):
    phi = r.chon([30, 45, 60])
    if r.dung():
        mo = T(r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA\perp(ABCD)$, góc giữa $SC$ và $(ABCD)$ bằng $@p^\circ$. Gọi $\alpha$ là góc giữa hai mặt phẳng $(SBC)$ và $(ABCD)$. Giá trị $\tan\alpha$ bằng", p=phi)
        sq = 2 * TAN2[phi]
        lg = T(r"$SA=AC\tan@p^\circ=@h$. Góc giữa $(SBC)$ và $(ABCD)$ là $\widehat{SBA}$ nên $\tan\alpha=\dfrac{SA}{AB}=@d$.", p=phi, h=ka(sq), d=ka(sq, ""))
    else:
        mo = T(r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA\perp(ABCD)$, góc giữa hai mặt phẳng $(SBC)$ và $(ABCD)$ bằng $@p^\circ$. Gọi $\alpha$ là góc giữa đường thẳng $SC$ và mặt phẳng $(ABCD)$. Giá trị $\tan\alpha$ bằng", p=phi)
        sq = TAN2[phi] / 2
        lg = T(r"Góc giữa $(SBC)$ và $(ABCD)$ là $\widehat{SBA}$ nên $SA=AB\tan@p^\circ=@h$. Góc giữa $SC$ và $(ABCD)$ là $\widehat{SCA}$, $\tan\alpha=\dfrac{SA}{AC}=\dfrac{SA}{a\sqrt{2}}=@d$.",
               p=phi, h=ka(TAN2[phi]), d=ka(sq, ""))
    d, ds = pa(r, sq, "")
    return TN(mo, d, ds, lg)


@dang("1H8-6-4", muc="V", loai="tn")
def kc_biet_goc_dt(r):
    phi = r.chon([30, 45, 60])
    mo = T(r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA\perp(ABCD)$, góc giữa đường thẳng $SB$ và mặt phẳng $(ABCD)$ bằng $@p^\circ$.", p=phi)
    t2 = TAN2[phi]
    g = T(r"Góc giữa $SB$ và $(ABCD)$ là $\widehat{SBA}=@p^\circ$ nên $SA=a\tan@p^\circ=@h$.", p=phi, h=ka(t2))
    k = r.so(0, 2)
    if k == 0:
        d, ds = pa(r, SIN2[phi])
        return TN(mo + " Khoảng cách từ $A$ đến đường thẳng $SB$ bằng", d, ds, g + T(r" Kẻ $AH\perp SB$ thì $AH=AB\sin @p^\circ=@d$.", p=phi, d=d))
    if k == 1:
        d, ds = pa(r, t2 + 2)
        return TN(mo + " Độ dài đoạn $SC$ bằng", d, ds, g + T(r" $SC=\sqrt{SA^2+AC^2}=\sqrt{SA^2+2a^2}=@d$.", d=d))
    d, ds = pa(r, 2 * t2 / (t2 + 2))
    return TN(mo + " Khoảng cách từ $A$ đến đường thẳng $SC$ bằng", d, ds,
              g + T(r" Kẻ $AH\perp SC$: $\dfrac{1}{AH^2}=\dfrac{1}{SA^2}+\dfrac{1}{AC^2}$ nên $AH=@d$.", d=d))


@dang("1H8-6-5", muc="V", loai="tn")
def kc_mp_biet_goc(r):
    phi = r.chon([30, 45, 60])
    if r.dung():
        t2 = 2 * TAN2[phi]
        mo = T(r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA\perp(ABCD)$, góc giữa đường thẳng $SC$ và mặt phẳng $(ABCD)$ bằng $@p^\circ$.", p=phi)
        g = T(r"$\widehat{SCA}=@p^\circ$ nên $SA=AC\tan@p^\circ=@h$.", p=phi, h=ka(t2))
    else:
        t2 = TAN2[phi]
        mo = T(r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA\perp(ABCD)$, góc giữa đường thẳng $SB$ và mặt phẳng $(ABCD)$ bằng $@p^\circ$.", p=phi)
        g = T(r"$\widehat{SBA}=@p^\circ$ nên $SA=AB\tan@p^\circ=@h$.", p=phi, h=ka(t2))
    h, f, lg = r.chon(KC_MP)
    d, ds = pa(r, f(t2))
    return TN(mo + " " + h[0].upper() + h[1:] + " bằng", d, ds, g + " " + T(lg, d=d))


@dang("1H8-6-6", muc="V", loai="tn")
def kc_cheo_biet_goc(r):
    phi = r.chon([30, 45, 60])
    t2 = 2 * TAN2[phi]
    mo = T(r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA\perp(ABCD)$, góc giữa đường thẳng $SC$ và mặt phẳng $(ABCD)$ bằng $@p^\circ$.", p=phi)
    g = T(r"$\widehat{SCA}=@p^\circ$ nên $SA=AC\tan@p^\circ=@h$.", p=phi, h=ka(t2))
    h, f, lg = r.chon([KC_CHEO[0], KC_CHEO[3]])
    d, ds = pa(r, f(t2))
    return TN(mo + " " + h[0].upper() + h[1:] + " bằng", d, ds, g + " " + T(lg, d=d))


@dang("1H8-6-7", muc="H", loai="tln")
def thuc_te_goc(r):
    if r.dung():
        L_ = r.so(2, 9) * 2 + r.chon([0, 1])
        phi = r.chon([30, 60])
        if phi == 30:
            de = T(r"Một chiếc thang dài $@L$ m dựa vào một bức tường thẳng đứng, thang tạo với mặt đất nằm ngang một góc $30^\circ$. Đầu trên của thang cách mặt đất bao nhiêu mét?", L=L_)
            lg = T(r"Độ cao $h=@L\sin30^\circ=@h$ (m).", L=L_, h=F(L_, 2))
        else:
            de = T(r"Một chiếc thang dài $@L$ m dựa vào một bức tường thẳng đứng, thang tạo với mặt đất nằm ngang một góc $60^\circ$. Chân thang cách chân tường bao nhiêu mét?", L=L_)
            lg = T(r"Khoảng cách $d=@L\cos60^\circ=@h$ (m).", L=L_, h=F(L_, 2))
        return TLN(de, F(L_, 2), lg)
    h = r.so(2, 30)
    import math
    phi = r.chon([30, 45, 60])
    x = h / math.tan(math.radians(phi))
    de = T(r"Một cột đèn cao $@h$ m dựng vuông góc với mặt đất. Tia nắng mặt trời tạo với mặt đất một góc $@p^\circ$. Tính độ dài bóng của cột đèn trên mặt đất (m, làm tròn đến hàng phần mười).", h=h, p=phi)
    lg = T(r"Bóng dài $\dfrac{@h}{\tan@p^\circ}\approx @x$ (m).", h=h, p=phi, x=__import__("kmath_sinh").tp(x, 1))
    return TLN(de, x, lg, n=1)


# ================================================================ BÀI 7
CONG_THUC = [
    ("Thể tích của khối chóp có diện tích đáy $S$ và chiều cao $h$ là", "V=\\dfrac{1}{3}Sh", ["V=Sh", "V=\\dfrac{1}{2}Sh", "V=3Sh"]),
    ("Thể tích của khối lăng trụ có diện tích đáy $S$ và chiều cao $h$ là", "V=Sh", ["V=\\dfrac{1}{3}Sh", "V=\\dfrac{1}{2}Sh", "V=2Sh"]),
    ("Thể tích của khối chóp cụt đều có chiều cao $h$, diện tích hai đáy $S$ và $S'$ là", "V=\\dfrac{h}{3}\\left(S+S'+\\sqrt{SS'}\\right)",
     ["V=h\\left(S+S'+\\sqrt{SS'}\\right)", "V=\\dfrac{h}{3}\\left(S+S'\\right)", "V=\\dfrac{h}{2}\\left(S+S'\\right)"]),
    ("Thể tích của khối lập phương cạnh $a$ là", "V=a^3", ["V=3a", "V=\\dfrac{a^3}{3}", "V=a^2"]),
    ("Thể tích của khối hộp chữ nhật có ba kích thước $a$, $b$, $c$ là", "V=abc", ["V=\\dfrac{1}{3}abc", "V=a+b+c", "V=2(ab+bc+ca)"]),
]


@dang("1H8-7-1", muc="N", loai="tn")
def cong_thuc_v(r):
    if r.dung(0.3):
        return menh_de(r, "", *LT_HINH)
    q, d, ds = r.chon(CONG_THUC)
    return TN(q, d, ds, "Công thức: $" + d + "$.")


@dang("1H8-7-2", muc="H", loai="tln")
def v_chop_tg(r):
    if r.dung():
        p, q, h = r.so(2, 12), r.so(2, 12), r.so(2, 12)
        V = F(p * q * h, 6)
        de = T(r"Cho hình chóp $S.ABC$ có $SA\perp(ABC)$, $SA=@h$, tam giác $ABC$ vuông tại $B$ với $AB=@p$, $BC=@q$. Tính thể tích khối chóp $S.ABC$.", h=h, p=p, q=q)
        lg = T(r"$V=\dfrac{1}{3}SA\cdot S_{ABC}=\dfrac{1}{3}\cdot @h\cdot\dfrac{1}{2}\cdot @p\cdot @q=@v$.", h=h, p=p, q=q, v=V)
        return TLN(de, V, lg)
    p, q, h = r.so(2, 12), r.so(2, 12), r.so(2, 12)
    V = F(p * q * h, 6)
    de = T(r"Cho tứ diện $OABC$ có $OA$, $OB$, $OC$ đôi một vuông góc và $OA=@p$, $OB=@q$, $OC=@h$. Tính thể tích khối tứ diện $OABC$.", p=p, q=q, h=h)
    lg = T(r"$V=\dfrac{1}{6}OA\cdot OB\cdot OC=\dfrac{@p\cdot @q\cdot @h}{6}=@v$.", p=p, q=q, h=h, v=V)
    return TLN(de, V, lg)


@dang("1H8-7-2", muc="H", loai="tn")
def v_chop_tg_a(r):
    t2 = _t2(r)
    sq = t2 / 48
    d, ds = pa(r, sq, mu=3, them=[t2 / 16, t2 * 3 / 16])
    lg = T(r"$S_{ABC}=\dfrac{a^2\sqrt{3}}{4}$, $V=\dfrac{1}{3}SA\cdot S_{ABC}=\dfrac{1}{3}\cdot @h\cdot\dfrac{a^2\sqrt{3}}{4}=@d$.", h=ka(t2), d=d)
    return TN(T(HTG, h=ka(t2)) + " Thể tích khối chóp $S.ABC$ bằng", d, ds, lg)


CHOP_DEU = [(4, 1, 3), (8, 7, 9), (12, 7, 11)]


@dang("1H8-7-3", muc="H", loai="tln")
def v_chop_tu_giac(r):
    if r.dung():
        a, b, h = r.so(2, 12), r.so(2, 12), r.so(2, 15)
        V = F(a * b * h, 3)
        de = T(r"Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật với $AB=@a$, $AD=@b$, $SA\perp(ABCD)$ và $SA=@h$. Tính thể tích khối chóp $S.ABCD$.", a=a, b=b, h=h)
        lg = T(r"$V=\dfrac{1}{3}SA\cdot AB\cdot AD=\dfrac{1}{3}\cdot @h\cdot @a\cdot @b=@v$.", a=a, b=b, h=h, v=V)
        return TLN(de, V, lg)
    a, h, b = r.chon(CHOP_DEU)
    k = r.chon([1, 1, 2]) if a <= 8 else 1
    a, h, b = a * k, h * k, b * k
    V = F(a * a * h, 3)
    de = T(r"Cho hình chóp tứ giác đều $S.ABCD$ có cạnh đáy bằng $@a$ và cạnh bên bằng $@b$. Tính thể tích khối chóp $S.ABCD$.", a=a, b=b)
    lg = T(r"Gọi $O$ là tâm đáy, $OA=\dfrac{@a\sqrt{2}}{2}$, $SO=\sqrt{SA^2-OA^2}=\sqrt{@{b}^2-\dfrac{@{a}^2}{2}}=@h$. $V=\dfrac{1}{3}\cdot @{a}^2\cdot @h=@v$.", a=a, b=b, h=h, v=V)
    return TLN(de, V, lg)


@dang("1H8-7-3", muc="H", loai="tn")
def v_chop_deu_a(r):
    c = r.chon([F(1), F(2), F(3), F(3, 2)])
    h2 = c - F(1, 2)
    d, ds = pa(r, h2 / 9, mu=3, them=[h2, c / 9])
    lg = T(r"$OA=\dfrac{a\sqrt{2}}{2}$, $SO=\sqrt{SA^2-OA^2}=@h$, $V=\dfrac{1}{3}\cdot a^2\cdot SO=@d$.", h=ka(h2), d=d)
    return TN(T(r"Cho hình chóp tứ giác đều $S.ABCD$ có cạnh đáy bằng $a$ và cạnh bên bằng $@b$. Thể tích khối chóp $S.ABCD$ bằng", b=ka(c)), d, ds, lg)


@dang("1H8-7-4", muc="H", loai="tln")
def v_lang_tru_tg(r):
    p, q, l = _ba(r)
    h = r.so(2, 12)
    V = F(p * q * h, 2)
    if r.dung():
        de = T(r"Cho hình lăng trụ đứng $ABC.A'B'C'$ có đáy là tam giác $ABC$ vuông tại $A$ với $AB=@p$, $AC=@q$ và $AA'=@h$. Tính thể tích khối lăng trụ.", p=p, q=q, h=h)
        lg = T(r"$V=S_{ABC}\cdot AA'=\dfrac{1}{2}\cdot @p\cdot @q\cdot @h=@v$.", p=p, q=q, h=h, v=V)
    else:
        de = T(r"Cho hình lăng trụ đứng $ABC.A'B'C'$ có đáy là tam giác $ABC$ vuông tại $A$ với $AB=@p$, $BC=@l$ và $AA'=@h$. Tính thể tích khối lăng trụ.", p=p, l=l, h=h)
        lg = T(r"$AC=\sqrt{@{l}^2-@{p}^2}=@q$, $V=\dfrac{1}{2}\cdot @p\cdot @q\cdot @h=@v$.", p=p, q=q, l=l, h=h, v=V)
    return TLN(de, V, lg)


@dang("1H8-7-4", muc="H", loai="tn")
def v_lang_tru_deu(r):
    t2 = _t2(r)
    sq = F(3, 16) * t2
    d, ds = pa(r, sq, mu=3, them=[sq / 9])
    lg = T(r"$V=S_{ABC}\cdot AA'=\dfrac{a^2\sqrt{3}}{4}\cdot @h=@d$.", h=ka(t2), d=d)
    return TN(T(r"Cho hình lăng trụ tam giác đều $ABC.A'B'C'$ có cạnh đáy bằng $a$ và cạnh bên bằng $@h$. Thể tích khối lăng trụ bằng", h=ka(t2)), d, ds, lg)


@dang("1H8-7-5", muc="H", loai="tln")
def v_lang_tru_tu_giac(r):
    if r.dung():
        a, b, c, d = r.chon(BO_BON)
        k = r.chon([1, 2]) if d <= 9 else 1
        a, b, c, d = a * k, b * k, c * k, d * k
        V = a * b * c
        de = T(r"Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB=@a$, $AD=@b$ và đường chéo $AC'=@d$. Tính thể tích khối hộp chữ nhật.", a=a, b=b, d=d)
        lg = T(r"$AA'=\sqrt{AC'^2-AB^2-AD^2}=\sqrt{@{d}^2-@{a}^2-@{b}^2}=@c$, $V=@a\cdot @b\cdot @c=@v$.", a=a, b=b, c=c, d=d, v=V)
        return TLN(de, V, lg)
    x = r.so(2, 9)
    de = T(r"Cho hình lập phương $ABCD.A'B'C'D'$ có đường chéo $AC'=@x\sqrt{3}$. Tính thể tích khối lập phương.", x=x)
    lg = T(r"Cạnh hình lập phương $a=\dfrac{AC'}{\sqrt{3}}=@x$, $V=a^3=@v$.", x=x, v=x ** 3)
    return TLN(de, x ** 3, lg)


@dang("1H8-7-6", muc="V", loai="tln")
def v_chop_cut(r):
    a = r.so(3, 12)
    b = r.so(1, a - 1)
    h = r.so(1, 10)
    V = F(h * (a * a + a * b + b * b), 3)
    de = T(r"Cho khối chóp cụt tứ giác đều có cạnh đáy lớn bằng $@a$, cạnh đáy nhỏ bằng $@b$ và chiều cao bằng $@h$. Tính thể tích khối chóp cụt.", a=a, b=b, h=h)
    lg = T(r"$S=@S$, $S'=@s$, $V=\dfrac{h}{3}\left(S+S'+\sqrt{SS'}\right)=\dfrac{@h}{3}\left(@S+@s+@m\right)=@v$.", h=h, S=a * a, s=b * b, m=a * b, v=V)
    return TLN(de, V, lg)


@dang("1H8-7-7", muc="V", loai="tn")
def ti_so_v(r):
    ds_ = [F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(2, 5), F(3, 5)]
    x, y, z = r.chon(ds_), r.chon(ds_), r.chon(ds_ + [F(1)])
    k = x * y * z
    nh = []
    for v in [x * y, x + y + z - 2 * k, k * 2, k / 2, (x + y + z) / 3, 1 - k, x * y * z * 3]:
        if 0 < v < 1 and v != k and v not in nh:
            nh.append(v)
    if len(nh) < 3:
        raise Lai()
    if z == 1:
        de = T(r"Cho hình chóp $S.ABC$. Các điểm $M$, $N$ lần lượt thuộc các cạnh $SA$, $SB$ sao cho $\dfrac{SM}{SA}=@x$, $\dfrac{SN}{SB}=@y$. Tỉ số $\dfrac{V_{S.MNC}}{V_{S.ABC}}$ bằng", x=x, y=y)
        lg = T(r"$\dfrac{V_{S.MNC}}{V_{S.ABC}}=\dfrac{SM}{SA}\cdot\dfrac{SN}{SB}=@x\cdot @y=@k$.", x=x, y=y, k=k)
    else:
        de = T(r"Cho hình chóp $S.ABC$. Các điểm $M$, $N$, $P$ lần lượt thuộc các cạnh $SA$, $SB$, $SC$ sao cho $\dfrac{SM}{SA}=@x$, $\dfrac{SN}{SB}=@y$, $\dfrac{SP}{SC}=@z$. Tỉ số $\dfrac{V_{S.MNP}}{V_{S.ABC}}$ bằng",
               x=x, y=y, z=z)
        lg = T(r"$\dfrac{V_{S.MNP}}{V_{S.ABC}}=\dfrac{SM}{SA}\cdot\dfrac{SN}{SB}\cdot\dfrac{SP}{SC}=@x\cdot @y\cdot @z=@k$.", x=x, y=y, z=z, k=k)
    return TN(de, L(k), [L(v) for v in r.chon_k(nh, 3)], lg)


@dang("1H8-7-7", muc="V", loai="tln")
def ti_so_v_so(r):
    ds_ = [F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4)]
    x, y, z = r.chon(ds_), r.chon(ds_), r.chon(ds_)
    k = x * y * z
    V0 = k.denominator * r.so(1, 12)
    V = k * V0
    de = T(r"Cho khối chóp $S.ABC$ có thể tích bằng $@V$. Các điểm $M$, $N$, $P$ lần lượt thuộc các cạnh $SA$, $SB$, $SC$ sao cho $\dfrac{SM}{SA}=@x$, $\dfrac{SN}{SB}=@y$, $\dfrac{SP}{SC}=@z$. Tính thể tích khối chóp $S.MNP$.",
           V=V0, x=x, y=y, z=z)
    lg = T(r"$V_{S.MNP}=@x\cdot @y\cdot @z\cdot @V=@v$.", x=x, y=y, z=z, V=V0, v=V)
    return TLN(de, V, lg)


def _ts(n):
    p, kq = 2, []
    while n > 1:
        while n % p == 0:
            kq.append(p)
            n //= p
        p += 1
    return kq


def _tu_dien_dep():
    kq = []
    for a in range(1, 31):
        for b in range(a, 31):
            for c in range(b, 31):
                D = b * b * c * c + a * a * c * c + a * a * b * b
                s = int(round(D ** 0.5))
                if s * s == D and all(p in (2, 5) for p in _ts(F(a * b * c, s).denominator)):
                    kq.append((a, b, c, F(a * b * c, s)))
    return kq


TU_DIEN_DEP = _tu_dien_dep()


@dang("1H8-7-8", muc="V", loai="tln")
def v_tinh_kc(r):
    if r.dung() and TU_DIEN_DEP:
        a, b, c, d = r.chon(TU_DIEN_DEP)
        V = F(a * b * c, 6)
        S = 3 * V / d
        de = T(r"Cho tứ diện $OABC$ có $OA$, $OB$, $OC$ đôi một vuông góc, $OA=@a$, $OB=@b$, $OC=@c$. Tính khoảng cách từ $O$ đến mặt phẳng $(ABC)$.", a=a, b=b, c=c)
        lg = T(r"$\dfrac{1}{d^2}=\dfrac{1}{@{a}^2}+\dfrac{1}{@{b}^2}+\dfrac{1}{@{c}^2}$ (hoặc $d=\dfrac{3V_{OABC}}{S_{ABC}}$ với $V_{OABC}=@V$), suy ra $d=@d$.", a=a, b=b, c=c, V=V, d=d)
        return TLN(de, d, lg)
    S = r.so(2, 30)
    d = r.so(2, 12)
    V = F(S * d, 3)
    de = T(r"Cho khối chóp $S.ABC$ có thể tích bằng $@V$ và tam giác $SBC$ có diện tích bằng $@S$. Tính khoảng cách từ $A$ đến mặt phẳng $(SBC)$.", V=V, S=S)
    lg = T(r"$V=\dfrac{1}{3}d\left(A,(SBC)\right)\cdot S_{SBC}\Rightarrow d=\dfrac{3V}{S_{SBC}}=\dfrac{3\cdot @V}{@S}=@d$.", V=V, S=S, d=d)
    if V.denominator != 1:
        raise Lai()
    return TLN(de, d, lg)


@dang("1H8-7-9", muc="H", loai="tln")
def thuc_te_v(r):
    k = r.so(0, 2)
    if k == 0:
        a, b, c = r.so(2, 9), r.so(2, 9), r.so(1, 5)
        de = T(r"Một bể nước có dạng hình hộp chữ nhật với kích thước trong lòng bể là $@a$ dm, $@b$ dm, $@c$ dm. Bể chứa được tối đa bao nhiêu lít nước?", a=a * 10, b=b * 10, c=c * 10)
        V = a * b * c
        lg = T(r"$V=@a\cdot @b\cdot @c=@v$ (dm$^3$) $=@v$ lít.", a=a * 10, b=b * 10, c=c * 10, v=V * 1000)
        if V * 1000 > 9999:
            raise Lai()
        return TLN(de, V * 1000, lg)
    if k == 1:
        a, h = r.so(2, 20), r.so(3, 30)
        V = F(a * a * h, 3)
        de = T(r"Một khối gỗ trang trí có dạng hình chóp tứ giác đều với cạnh đáy $@a$ cm và chiều cao $@h$ cm. Tính thể tích khối gỗ (cm$^3$).", a=a, h=h)
        lg = T(r"$V=\dfrac{1}{3}\cdot @{a}^2\cdot @h=@v$ (cm$^3$).", a=a, h=h, v=V)
        return TLN(de, V, lg)
    a, b, h = r.so(2, 12), r.so(2, 12), r.so(2, 9)
    V = F(a * b * h, 2)
    de = T(r"Một chiếc lều có dạng hình lăng trụ đứng, đáy là tam giác vuông với hai cạnh góc vuông $@a$ dm và $@b$ dm, chiều dài lều $@h$ dm. Tính thể tích không gian bên trong lều (dm$^3$).", a=a, b=b, h=h)
    lg = T(r"$V=\dfrac{1}{2}\cdot @a\cdot @b\cdot @h=@v$ (dm$^3$).", a=a, b=b, h=h, v=V)
    return TLN(de, V, lg)


for _k, _t in [
    ("1H8-1-1", "Câu hỏi lí thuyết"), ("1H8-1-2", "Xác định hai đường thẳng vuông góc"), ("1H8-1-3", "Tìm góc giữa hai đường thẳng"),
    ("1H8-1-4", "Toán thực tế áp dụng hai đường thẳng vuông góc"), ("1H8-2-1", "Câu hỏi lí thuyết"),
    ("1H8-2-2", "Xác định hoặc chứng minh đường thẳng và mặt phẳng vuông góc"), ("1H8-2-3", "Xác định hoặc chứng minh hai đường thẳng vuông góc"),
    ("1H8-2-4", "Dựng mặt phẳng, tìm thiết diện"), ("1H8-2-5", "Hình chiếu vuông góc của một hình trên mặt phẳng"),
    ("1H8-2-6", "Toán thực tế áp dụng đường thẳng vuông góc mặt phẳng"), ("1H8-3-1", "Lý thuyết về phép chiếu vuông góc"),
    ("1H8-3-2", "Hình chiếu vuông góc của đa giác trên mặt phẳng"), ("1H8-3-3", "Các bài toán thực tế áp dụng phép chiếu vuông góc"),
    ("1H8-4-1", "Câu hỏi lí thuyết"), ("1H8-4-2", "Xác định/chứng minh đường thẳng vuông góc mặt phẳng, mặt phẳng vuông góc"),
    ("1H8-4-3", "Xác định góc giữa hai mặt phẳng"), ("1H8-4-4", "Dựng mặt phẳng, thiết diện"), ("1H8-4-5", "Nhận dạng và tính toán liên quan các hình thông dụng"),
    ("1H8-4-6", "Bài toán cho trước góc giữa d và (P)"), ("1H8-4-7", "Toán thực tế áp dụng hai mặt phẳng vuông góc"), ("1H8-5-1", "Câu hỏi lí thuyết"),
    ("1H8-5-2", "Khoảng cách giữa 2 điểm, từ 1 điểm đến 1 đường thẳng"), ("1H8-5-3", "Khoảng cách từ một điểm đến một mặt phẳng"),
    ("1H8-5-4", "Khoảng cách giữa hai đường thẳng chéo nhau"), ("1H8-5-5", "Đường vuông góc chung của hai đường thẳng chéo nhau"),
    ("1H8-5-6", "Toán thực tế áp dụng khoảng cách"), ("1H8-6-1", "Góc giữa đường thẳng và mặt phẳng"), ("1H8-6-2", "Góc nhị diện, góc phẳng nhị diện"),
    ("1H8-6-3", "Góc giữa 2 mặt phẳng, biết trước góc (d,(P))"), ("1H8-6-4", "Khoảng cách giữa điểm, đường, biết trước góc (d,(P))"),
    ("1H8-6-5", "Khoảng cách giữa điểm - mặt phẳng, biết trước góc (d,(P))"), ("1H8-6-6", "Khoảng cách giữa 2 đường chéo nhau, biết trước góc (d,(P))"),
    ("1H8-6-7", "Toán thực tế về góc đường thẳng, mặt phẳng, góc nhị diện"), ("1H8-7-1", "Câu hỏi lí thuyết, công thức"),
    ("1H8-7-2", "Thể tích khối chóp tam giác"), ("1H8-7-3", "Thể tích khối chóp tứ giác"), ("1H8-7-4", "Thể tích khối lăng trụ tam giác"),
    ("1H8-7-5", "Thể tích khối lăng trụ tứ giác"), ("1H8-7-6", "Thể tích khối chóp cụt và các khối khác"), ("1H8-7-7", "Tỉ số thể tích"),
    ("1H8-7-8", "Ứng dụng thể tích tính góc, khoảng cách"), ("1H8-7-9", "Toán thực tế hình lăng trụ đứng, chóp đều, thể tích")]:
    ten_dang(_k, _t)
    for _c in DANG.get(_k, []):
        if _c["ten"] == _c["fn"].__name__:
            _c["ten"] = _t + {"tn": "", "tln": " (trả lời ngắn)", "ds": " (đúng/sai)"}.get(_c["loai"], "")


CHOP_GOC = [
    ("SA", "CD", 60, "$CD\\parallel AB$ và tam giác $SAB$ đều"), ("SA", "BC", 60, "$BC\\parallel AD$ và tam giác $SAD$ đều"),
    ("SC", "AB", 60, "$AB\\parallel CD$ và tam giác $SCD$ đều"), ("SD", "AB", 60, "$AB\\parallel CD$ và tam giác $SCD$ đều"),
    ("SA", "SC", 90, "$SA^2+SC^2=2a^2=AC^2$ nên tam giác $SAC$ vuông tại $S$"), ("SB", "SD", 90, "$SB^2+SD^2=2a^2=BD^2$ nên tam giác $SBD$ vuông tại $S$"),
    ("AC", "SB", 90, "$AC\\perp BD$, $AC\\perp SO$ nên $AC\\perp(SBD)$"), ("BD", "SA", 90, "$BD\\perp AC$, $BD\\perp SO$ nên $BD\\perp(SAC)$"),
    ("SB", "AD", 60, "$AD\\parallel BC$ và tam giác $SBC$ đều"),
]


def _phong():
    ds = []
    for a in range(2, 21):
        for b in range(2, a + 1):
            for c in range(2, 7):
                d2 = a * a + b * b + c * c
                d = int(round(d2 ** 0.5))
                if d * d == d2:
                    ds.append(("goc", a, b, c, d))
                if a % 2 == 0 and b % 2 == 0:
                    e2 = (a // 2) ** 2 + (b // 2) ** 2 + c * c
                    e = int(round(e2 ** 0.5))
                    if e * e == e2:
                        ds.append(("tam", a, b, c, e))
    return ds


PHONG = _phong()


MO_HINH = {
    "vuong": "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $@x$, $SA\\perp(ABCD)$ và $SA=@h$.",
    "cn": "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình chữ nhật với $AB=@x$, $AD=@y$, $SA\\perp(ABCD)$ và $SA=@h$.",
    "tgv": "Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác vuông tại $B$ với $AB=@x$, $BC=@y$, $SA\\perp(ABC)$ và $SA=@h$.",
    "tgd": "Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác đều cạnh $@x$, $SA\\perp(ABC)$ và $SA=@h$.",
    "deu4": "Cho hình chóp tứ giác đều $S.ABCD$ có cạnh đáy bằng $@x$, $O$ là tâm của đáy và chiều cao $SO=@h$.",
    "deu3": "Cho hình chóp tam giác đều $S.ABC$ có cạnh đáy bằng $@x$, $O$ là tâm của đáy và chiều cao $SO=@h$.",
}


_CN = [
    ("dt", "góc giữa đường thẳng $SB$ và mặt phẳng $(ABCD)$", None, lambda x, y: x, "SBA", "AB", "Hình chiếu vuông góc của $SB$ trên $(ABCD)$ là $AB$", "SA"),
    ("dt", "góc giữa đường thẳng $SD$ và mặt phẳng $(ABCD)$", None, lambda x, y: y, "SDA", "AD", "Hình chiếu vuông góc của $SD$ trên $(ABCD)$ là $AD$", "SA"),
    ("dt", "góc giữa đường thẳng $SC$ và mặt phẳng $(ABCD)$", None, lambda x, y: x + y, "SCA", "AC", "Hình chiếu vuông góc của $SC$ trên $(ABCD)$ là $AC$", "SA"),
    ("mp", "góc giữa hai mặt phẳng $(SBC)$ và $(ABCD)$", "góc nhị diện $[S,BC,A]$", lambda x, y: x, "SBA", "AB", "$BC\\perp AB$, $BC\\perp SA$ nên $BC\\perp SB$", "SA"),
    ("mp", "góc giữa hai mặt phẳng $(SCD)$ và $(ABCD)$", "góc nhị diện $[S,CD,A]$", lambda x, y: y, "SDA", "AD", "$CD\\perp AD$, $CD\\perp SA$ nên $CD\\perp SD$", "SA"),
]


GOC_HINH = {
    "vuong": _CN + [("mp", "góc giữa hai mặt phẳng $(SBD)$ và $(ABCD)$", "góc nhị diện $[S,BD,A]$", lambda x, y: x / 2, "SOA", "AO",
                     "Gọi $O$ là tâm hình vuông; $BD\\perp(SAC)$ nên $BD\\perp SO$, $BD\\perp AO$", "SA")],
    "cn": _CN,
    "tgv": [("dt", "góc giữa đường thẳng $SB$ và mặt phẳng $(ABC)$", None, lambda x, y: x, "SBA", "AB", "Hình chiếu vuông góc của $SB$ trên $(ABC)$ là $AB$", "SA"),
            ("dt", "góc giữa đường thẳng $SC$ và mặt phẳng $(ABC)$", None, lambda x, y: x + y, "SCA", "AC", "Hình chiếu vuông góc của $SC$ trên $(ABC)$ là $AC$", "SA"),
            ("mp", "góc giữa hai mặt phẳng $(SBC)$ và $(ABC)$", "góc nhị diện $[S,BC,A]$", lambda x, y: x, "SBA", "AB", "$BC\\perp AB$, $BC\\perp SA$ nên $BC\\perp SB$", "SA")],
    "tgd": [("dt", "góc giữa đường thẳng $SB$ và mặt phẳng $(ABC)$", None, lambda x, y: x, "SBA", "AB", "Hình chiếu vuông góc của $SB$ trên $(ABC)$ là $AB$", "SA"),
            ("dt", "góc giữa đường thẳng $SC$ và mặt phẳng $(ABC)$", None, lambda x, y: x, "SCA", "AC", "Hình chiếu vuông góc của $SC$ trên $(ABC)$ là $AC$", "SA"),
            ("mp", "góc giữa hai mặt phẳng $(SBC)$ và $(ABC)$", "góc nhị diện $[S,BC,A]$", lambda x, y: x * F(3, 4), "SMA", "AM",
             "Gọi $M$ là trung điểm $BC$; $BC\\perp AM$, $BC\\perp SA$ nên $BC\\perp SM$", "SA")],
    "deu4": [("dt", "góc giữa cạnh bên $SA$ và mặt đáy", None, lambda x, y: x / 2, "SAO", "AO", "$SO\\perp(ABCD)$ nên hình chiếu của $SA$ trên mặt đáy là $AO$", "SO"),
             ("mp", "góc giữa mặt bên $(SCD)$ và mặt đáy", "góc nhị diện $[S,CD,O]$", lambda x, y: x / 4, "SMO", "OM",
              "Gọi $M$ là trung điểm $CD$; $CD\\perp OM$, $CD\\perp SO$ nên $CD\\perp SM$", "SO")],
    "deu3": [("dt", "góc giữa cạnh bên $SA$ và mặt đáy", None, lambda x, y: x / 3, "SAO", "AO", "$SO\\perp(ABC)$ nên hình chiếu của $SA$ trên mặt đáy là $AO$", "SO"),
             ("mp", "góc giữa mặt bên $(SBC)$ và mặt đáy", "góc nhị diện $[S,BC,O]$", lambda x, y: x / 12, "SMO", "OM",
              "Gọi $M$ là trung điểm $BC$; $BC\\perp OM$, $BC\\perp SO$ nên $BC\\perp SM$", "SO")],
}


def _goc_hinh(r, loai):
    VAL = [F(1), F(2), F(3), F(4), F(9)]
    while True:
        k = r.chon(list(GOC_HINH))
        ds = [e for e in GOC_HINH[k] if (e[0] == loai if loai != "nd" else e[2])]
        if ds:
            break
    if k == "cn":
        x2, y2 = r.chon_k(VAL, 2)
    elif k == "vuong":
        x2 = y2 = r.chon(VAL)
    else:
        x2, y2 = r.chon(VAL), r.chon(VAL)
    e = r.chon(ds)
    _, hoi, nd, f, goc, canh, lydo, cao = e
    l2 = Fraction(f(x2, y2))
    phi = r.chon([30, 45, 60])
    mo = T(MO_HINH[k], x=ka(x2), y=ka(y2), h=ka(l2 * TAN2[phi]))
    cau = "số đo của " + nd if loai == "nd" else hoi
    de = mo + " " + cau[0].upper() + cau[1:] + " bằng"
    lg = T(r"@l nên góc cần tìm là $\widehat{@g}$, với $@c=@e$, $\tan\widehat{@g}=\dfrac{@s}{@c}=@t$. Vậy góc cần tìm bằng $@p^\circ$.",
           l=lydo, g=goc, c=canh, e=ka(l2), s=cao, t=TANT[phi], p=phi)
    return goc_tn(de, phi, lg)
