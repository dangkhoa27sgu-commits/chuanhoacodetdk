# -*- coding: utf-8 -*-
"""Chương 1H4 — Đường thẳng và mặt phẳng. Quan hệ song song trong không gian (lớp 11).

Tên điểm được đổi ngẫu nhiên mỗi câu: trong mẫu, dãy tên điểm đặt trong ‹…› (ví dụ ‹SABCD›)
sẽ được thay từng chữ cái theo bảng đổi tên của câu đó.
"""
import re
from fractions import Fraction
from kmath_sinh import dang, ten_dang, TN, DS, TLN, Lai, L, T, F, tp, dap_so

_BO_TEN = ["SABCDOMNPQEGHK", "SMNPQOEFHKIGJL", "SABCDOIJKLEGFH"]
_DAU = re.compile(r"‹([^›]+)›")


def doi_ten(r):
    return dict(zip(_BO_TEN[0], r.chon(_BO_TEN)))


def D(s, m):
    return _DAU.sub(lambda g: "".join(m.get(c, c) for c in g.group(1)), s)


def menh_de(r, mo, dung_, sai_, hoi_sai=None, ly_do=""):
    """TN chọn khẳng định đúng (hoặc sai) từ hai danh sách; tự đổi tên điểm."""
    m = doi_ten(r)
    if hoi_sai is None:
        hoi_sai = r.dung(0.35)
    if hoi_sai:
        d, ds = r.chon(sai_), r.chon_k(dung_, 3)
        de = (mo + " " if mo else "") + ("khẳng định" if mo.endswith(",") else "Khẳng định") + " nào sau đây sai?"
        lg = "Khẳng định sai là: " + d + "." + (" " + ly_do if ly_do else "")
    else:
        d, ds = r.chon(dung_), r.chon_k(sai_, 3)
        de = (mo + " " if mo else "") + ("khẳng định" if mo.endswith(",") else "Khẳng định") + " nào sau đây đúng?"
        lg = "Khẳng định đúng là: " + d + "." + (" " + ly_do if ly_do else "")
    return TN(D(de, m), D(d, m), [D(x, m) for x in ds], D(lg, m), bao=False)


# ---------------------------------------------------------------- các bộ khẳng định
TIEN_DE = (
    ["Qua ba điểm phân biệt không thẳng hàng xác định duy nhất một mặt phẳng",
     "Nếu hai mặt phẳng phân biệt có một điểm chung thì chúng có một đường thẳng chung duy nhất đi qua điểm chung ấy",
     "Một mặt phẳng hoàn toàn xác định khi biết một đường thẳng và một điểm không thuộc đường thẳng đó",
     "Hai đường thẳng cắt nhau xác định duy nhất một mặt phẳng",
     "Nếu một đường thẳng có hai điểm phân biệt thuộc một mặt phẳng thì mọi điểm của đường thẳng đều thuộc mặt phẳng đó"],
    ["Qua ba điểm phân biệt bất kì xác định duy nhất một mặt phẳng", "Hai mặt phẳng phân biệt có thể có đúng một điểm chung",
     "Một mặt phẳng hoàn toàn xác định khi biết hai điểm phân biệt thuộc nó", "Qua một điểm và một đường thẳng luôn xác định duy nhất một mặt phẳng",
     "Bốn điểm phân biệt bất kì luôn cùng nằm trên một mặt phẳng"])

HAI_DT = (
    ["Hai đường thẳng song song là hai đường thẳng cùng nằm trong một mặt phẳng và không có điểm chung",
     "Hai đường thẳng phân biệt cùng song song với đường thẳng thứ ba thì song song với nhau",
     "Nếu ba mặt phẳng đôi một cắt nhau theo ba giao tuyến phân biệt thì ba giao tuyến đó hoặc đồng quy hoặc đôi một song song",
     "Hai đường thẳng chéo nhau thì không cùng nằm trong một mặt phẳng nào"],
    ["Hai đường thẳng không có điểm chung thì song song với nhau", "Hai đường thẳng không cắt nhau thì chéo nhau",
     "Hai đường thẳng phân biệt cùng nằm trong một mặt phẳng thì chéo nhau",
     "Nếu ba mặt phẳng đôi một cắt nhau theo ba giao tuyến phân biệt thì ba giao tuyến đó luôn đôi một song song",
     "Hai đường thẳng phân biệt cùng cắt đường thẳng thứ ba thì cắt nhau"])

DT_MP = (
    ["Nếu đường thẳng $a$ không nằm trong $(P)$ và $a$ song song với một đường thẳng nằm trong $(P)$ thì $a\\parallel (P)$",
     "Nếu $a\\parallel (P)$ thì mọi mặt phẳng chứa $a$ và cắt $(P)$ đều cắt $(P)$ theo giao tuyến song song với $a$",
     "Nếu hai mặt phẳng cắt nhau cùng song song với đường thẳng $a$ thì giao tuyến của chúng song song hoặc trùng với $a$",
     "Nếu $a\\parallel (P)$ thì $a$ và $(P)$ không có điểm chung"],
    ["Nếu $a\\parallel (P)$ thì $a$ song song với mọi đường thẳng nằm trong $(P)$", "Nếu $a\\parallel (P)$ và $b\\subset (P)$ thì $a$ và $b$ chéo nhau",
     "Nếu $a\\parallel b$ và $b\\parallel (P)$ thì $a\\parallel (P)$", "Nếu $a\\parallel (P)$ và $b\\parallel (P)$ thì $a\\parallel b$"])

HAI_MP = (
    ["Nếu $(P)$ chứa hai đường thẳng cắt nhau cùng song song với $(Q)$ thì $(P)\\parallel (Q)$",
     "Qua một điểm nằm ngoài một mặt phẳng có duy nhất một mặt phẳng song song với mặt phẳng đó",
     "Nếu $(P)\\parallel (Q)$ thì mọi đường thẳng nằm trong $(P)$ đều song song với $(Q)$",
     "Hai mặt phẳng phân biệt cùng song song với mặt phẳng thứ ba thì song song với nhau"],
    ["Nếu $(P)$ chứa hai đường thẳng cùng song song với $(Q)$ thì $(P)\\parallel (Q)$",
     "Nếu $(P)\\parallel (Q)$ thì mọi đường thẳng nằm trong $(P)$ đều song song với mọi đường thẳng nằm trong $(Q)$",
     "Hai mặt phẳng cùng song song với một đường thẳng thì song song với nhau", "Qua một điểm nằm ngoài một mặt phẳng có vô số mặt phẳng song song với mặt phẳng đó"])

CHIEU = (
    ["Phép chiếu song song biến hai đường thẳng song song thành hai đường thẳng song song hoặc trùng nhau",
     "Phép chiếu song song không làm thay đổi tỉ số độ dài của hai đoạn thẳng nằm trên hai đường thẳng song song hoặc cùng nằm trên một đường thẳng",
     "Hình biểu diễn của một hình vuông có thể là một hình bình hành", "Hình biểu diễn của một tam giác đều có thể là một tam giác vuông",
     "Phép chiếu song song biến trung điểm của đoạn thẳng thành trung điểm của đoạn thẳng hình chiếu"],
    ["Phép chiếu song song biến hai đường thẳng cắt nhau thành hai đường thẳng song song", "Phép chiếu song song luôn bảo toàn độ dài đoạn thẳng",
     "Hình biểu diễn của một hình vuông luôn là một hình vuông", "Phép chiếu song song luôn bảo toàn độ lớn của góc",
     "Hình biểu diễn của một hình thang có thể là một hình bình hành"])

CHOP_HBH = ("Cho hình chóp $‹S›.‹ABCD›$ có đáy $‹ABCD›$ là hình bình hành tâm $‹O›$.",
            ["$(‹SAC›)\\cap(‹SBD›)=‹SO›$", "Giao tuyến của $(‹SAB›)$ và $(‹SCD›)$ là đường thẳng đi qua $‹S›$ và song song với $‹AB›$",
             "Giao tuyến của $(‹SAD›)$ và $(‹SBC›)$ song song với $‹BC›$", "$‹AB›\\parallel(‹SCD›)$", "$‹AD›\\parallel(‹SBC›)$", "$‹CD›\\parallel(‹SAB›)$"],
            ["$(‹SAC›)\\cap(‹SBD›)=‹SA›$", "Giao tuyến của $(‹SAB›)$ và $(‹SCD›)$ song song với $‹AD›$", "$‹AB›\\parallel(‹SBC›)$", "$‹AC›\\parallel(‹SBD›)$",
             "Giao tuyến của $(‹SAD›)$ và $(‹SBC›)$ là $‹SO›$", "$‹SA›\\parallel(‹SCD›)$"])

TU_DIEN = ("Cho tứ diện $‹ABCD›$. Gọi $‹M›$, $‹N›$, $‹P›$ lần lượt là trung điểm của $‹AB›$, $‹AC›$, $‹AD›$.",
           ["$‹MN›\\parallel ‹BC›$", "$‹MN›\\parallel(‹BCD›)$", "$(‹MNP›)\\parallel(‹BCD›)$", "$‹NP›\\parallel ‹CD›$", "$‹MP›\\parallel(‹BCD›)$"],
           ["$‹MN›\\parallel ‹CD›$", "$‹MN›\\parallel(‹ABD›)$", "$(‹MNP›)\\parallel(‹ABC›)$", "$‹MP›\\parallel ‹BC›$", "$‹NP›\\parallel ‹BD›$"])

CHOP_TD = ("Cho hình chóp $‹S›.‹ABCD›$ có đáy $‹ABCD›$ là hình bình hành tâm $‹O›$. Gọi $‹M›$, $‹N›$ lần lượt là trung điểm của $‹SA›$, $‹SB›$.",
           ["$‹OM›\\parallel ‹SC›$", "$‹MN›\\parallel ‹CD›$", "$‹MN›\\parallel(‹SCD›)$", "$(‹OMN›)\\parallel(‹SCD›)$", "$‹OM›\\parallel(‹SCD›)$", "$‹ON›\\parallel ‹SD›$"],
           ["$‹OM›\\parallel ‹SB›$", "$‹MN›\\parallel ‹SC›$", "$(‹OMN›)\\parallel(‹SAD›)$", "$‹ON›\\parallel ‹SC›$", "$‹MN›\\parallel(‹SAB›)$", "$‹OM›\\parallel(‹SAB›)$"])

HOP = ("Cho hình hộp $‹ABCD›.‹A'B'C'D'›$.",
       ["$(‹ABB'A'›)\\parallel(‹DCC'D'›)$", "$(‹A'BD›)\\parallel(‹CB'D'›)$", "Bốn đường thẳng $‹AC'›$, $‹BD'›$, $‹CA'›$, $‹DB'›$ đồng quy",
        "$‹A'C'›\\parallel(‹ABCD›)$", "Các mặt của hình hộp đều là hình bình hành"],
       ["$(‹A'BD›)\\parallel(‹C'BD›)$", "$‹AC'›\\parallel ‹BD'›$", "$‹A'C›\\parallel(‹ABCD›)$", "Các mặt của hình hộp đều là hình chữ nhật", "$(‹ABC'›)\\parallel(‹A'B'C›)$"])

LANG_TRU = ("Cho hình lăng trụ $‹ABC›.‹A'B'C'›$.",
            ["$(‹ABC›)\\parallel(‹A'B'C'›)$", "$‹AA'›\\parallel ‹BB'›$", "$‹AA'›\\parallel(‹BCC'B'›)$", "Các mặt bên của hình lăng trụ là hình bình hành", "$‹A'B'›\\parallel(‹ABC›)$"],
            ["$‹AB'›\\parallel ‹A'B›$", "$‹AA'›\\parallel ‹BC›$", "$(‹ABB'›)\\parallel(‹ACC'›)$", "$‹A'B›\\parallel(‹ABC›)$", "Các mặt bên của hình lăng trụ là hình chữ nhật"])

THUC_TE = (
    ["Chiếc ghế ba chân luôn đứng vững vì ba điểm không thẳng hàng xác định một mặt phẳng",
     "Mép trên và mép dưới của một cánh cửa đóng kín song song với nhau",
     "Các bậc thang của một cầu thang (mặt bậc) nằm trên các mặt phẳng song song với nhau",
     "Khi bóng đèn ở rất xa (ánh nắng mặt trời), bóng của một khung hình chữ nhật trên mặt đất là một hình bình hành"],
    ["Chiếc bàn bốn chân luôn đứng vững trên mọi mặt sàn vì bốn điểm luôn đồng phẳng",
     "Bóng nắng của một thước thẳng trên mặt đất luôn dài bằng thước",
     "Bóng nắng của một tấm bìa hình vuông luôn là một hình vuông",
     "Hai thanh ray của đường tàu thẳng là hai đường thẳng chéo nhau"])


# ================================================================ BÀI 1
@dang("1H4-1-1", muc="N", loai="tn", ten="Tính chất thừa nhận, cách xác định mặt phẳng")
def tien_de(r):
    return menh_de(r, "", *TIEN_DE)


@dang("1H4-1-2", muc="N", loai="tn", ten="Hình biểu diễn của hình không gian")
def hinh_bieu_dien(r):
    return menh_de(r, "Trong các khẳng định về cách vẽ hình biểu diễn của hình không gian,", CHIEU[0][2:4] + [
        "Hai đường thẳng song song được biểu diễn bởi hai đường thẳng song song", "Đường bị che khuất được vẽ bằng nét đứt"],
                   ["Đường bị che khuất được vẽ bằng nét liền", "Hai đường thẳng cắt nhau có thể được biểu diễn bởi hai đường thẳng song song",
                    "Hình biểu diễn của một hình vuông luôn là một hình vuông", "Trung điểm của đoạn thẳng có thể được biểu diễn bởi một điểm không là trung điểm"])


@dang("1H4-1-3", muc="H", loai="tn", ten="Giao tuyến của hai mặt phẳng (hình chóp)")
def giao_tuyen(r):
    m = doi_ten(r)
    if r.dung():
        de = "Cho hình chóp $‹S›.‹ABCD›$ có đáy $‹ABCD›$ là tứ giác lồi, $‹O›$ là giao điểm của $‹AC›$ và $‹BD›$. Giao tuyến của hai mặt phẳng $(‹SAC›)$ và $(‹SBD›)$ là"
        dung, sai = "$‹SO›$", ["$‹SA›$", "$‹SB›$", "$‹AC›$", "$‹BD›$"]
        lg = "$‹S›$ và $‹O›$ là hai điểm chung của $(‹SAC›)$ và $(‹SBD›)$ nên giao tuyến là $‹SO›$."
    else:
        de = "Cho hình chóp $‹S›.‹ABCD›$ có đáy $‹ABCD›$ là hình thang với $‹AB›\\parallel ‹CD›$. Gọi $‹E›$ là giao điểm của $‹AD›$ và $‹BC›$. Giao tuyến của hai mặt phẳng $(‹SAD›)$ và $(‹SBC›)$ là"
        dung, sai = "$‹SE›$", ["$‹SA›$", "$‹SC›$", "đường thẳng qua $‹S›$ song song với $‹AB›$", "$‹SO›$ với $‹O›$ là giao điểm của $‹AC›$ và $‹BD›$"]
        lg = "$‹E›\\in ‹AD›\\subset(‹SAD›)$ và $‹E›\\in ‹BC›\\subset(‹SBC›)$ nên $‹S›$, $‹E›$ là hai điểm chung. Giao tuyến là $‹SE›$."
    return TN(D(de, m), D(dung, m), [D(x, m) for x in r.chon_k(sai, 3)], D(lg, m), bao=False)


@dang("1H4-1-4", muc="H", loai="tn", ten="Giao điểm của đường thẳng và mặt phẳng")
def giao_diem(r):
    m = doi_ten(r)
    de = "Cho hình chóp $‹S›.‹ABCD›$ có đáy $‹ABCD›$ là hình bình hành tâm $‹O›$, $‹M›$ là trung điểm của $‹SC›$. Gọi $‹G›$ là giao điểm của $‹AM›$ với mặt phẳng $(‹SBD›)$. Khẳng định nào sau đây đúng?"
    dung = "$‹G›$ là giao điểm của $‹AM›$ và $‹SO›$, đồng thời $‹AG›=\\dfrac{2}{3}‹AM›$"
    sai = ["$‹G›$ là giao điểm của $‹AM›$ và $‹SB›$", "$‹G›$ là trung điểm của $‹AM›$", "$‹G›$ là giao điểm của $‹AM›$ và $‹BD›$", "$‹G›$ là giao điểm của $‹AM›$ và $‹SO›$, đồng thời $‹AG›=\\dfrac{1}{3}‹AM›$"]
    lg = "$‹AM›$ và $‹SO›$ cùng nằm trong $(‹SAC›)$, cắt nhau tại $‹G›$, mà $‹SO›\\subset(‹SBD›)$ nên $‹G›=‹AM›\\cap(‹SBD›)$. Trong tam giác $‹SAC›$, $‹G›$ là giao của hai trung tuyến $‹AM›$, $‹SO›$ nên là trọng tâm, $‹AG›=\\dfrac{2}{3}‹AM›$."
    return TN(D(de, m), D(dung, m), [D(x, m) for x in r.chon_k(sai, 3)], D(lg, m), bao=False)


THIET_DIEN = [
    ("Cho tứ diện $‹ABCD›$. Gọi $‹M›$, $‹N›$, $‹P›$ lần lượt là trung điểm của $‹AB›$, $‹AC›$, $‹AD›$. Thiết diện của tứ diện cắt bởi mặt phẳng $(‹MNP›)$ là",
     "tam giác", "Mặt phẳng $(‹MNP›)$ cắt các mặt $(‹ABC›)$, $(‹ACD›)$, $(‹ABD›)$ theo các đoạn $‹MN›$, $‹NP›$, $‹PM›$ nên thiết diện là tam giác $‹MNP›$."),
    ("Cho tứ diện $‹ABCD›$. Gọi $‹M›$ là trung điểm của $‹AB›$. Mặt phẳng $(\\alpha)$ qua $‹M›$, song song với $‹AC›$ và $‹BD›$. Thiết diện của tứ diện cắt bởi $(\\alpha)$ là",
     "hình bình hành", "$(\\alpha)$ cắt các mặt theo các đoạn song song với $‹AC›$ hoặc $‹BD›$ và bằng nửa các cạnh đó nên thiết diện là hình bình hành."),
    ("Cho hình chóp $‹S›.‹ABCD›$ có đáy $‹ABCD›$ là hình bình hành, $‹M›$ là trung điểm của $‹SA›$. Thiết diện của hình chóp cắt bởi mặt phẳng $(‹MCD›)$ là",
     "hình thang", "Vì $‹CD›\\parallel ‹AB›$ nên $(‹MCD›)$ cắt $(‹SAB›)$ theo $‹MN›\\parallel ‹AB›$ ($‹N›$ là trung điểm $‹SB›$). Thiết diện $‹MNCD›$ có $‹MN›\\parallel ‹CD›$, $‹MN›\\ne ‹CD›$ nên là hình thang."),
    ("Cho hình chóp $‹S›.‹ABCD›$ có đáy $‹ABCD›$ là hình bình hành. Mặt phẳng $(\\alpha)$ đi qua trung điểm $‹M›$ của $‹SA›$ và song song với mặt phẳng $(‹ABCD›)$. Thiết diện của hình chóp cắt bởi $(\\alpha)$ là",
     "hình bình hành", "$(\\alpha)\\parallel(‹ABCD›)$ cắt các mặt bên theo các đường trung bình song song với các cạnh đáy nên thiết diện là hình bình hành."),
    ("Cho hình chóp $‹S›.‹ABCD›$ có đáy $‹ABCD›$ là hình bình hành. Thiết diện của hình chóp cắt bởi mặt phẳng $(‹SAC›)$ là",
     "tam giác", "$(‹SAC›)$ cắt hình chóp theo tam giác $‹SAC›$."),
]
HINH = ["tam giác", "hình bình hành", "hình thang", "ngũ giác", "lục giác", "tứ giác không có cặp cạnh nào song song"]


@dang("1H4-1-5", muc="H", loai="tn", ten="Hình dạng của thiết diện")
def thiet_dien(r):
    m = doi_ten(r)
    de, d, lg = r.chon(THIET_DIEN)
    return TN(D(de, m), d, r.chon_k([h for h in HINH if h != d], 3), D(lg, m), bao=False)


@dang("1H4-1-6", muc="V", loai="tn", ten="Ba điểm thẳng hàng, ba đường thẳng đồng quy")
def thang_hang(r):
    m = doi_ten(r)
    if r.dung():
        de = "Cho hình chóp $‹S›.‹ABCD›$ có đáy là hình bình hành tâm $‹O›$, $‹M›$ là điểm thuộc cạnh $‹SC›$ ($‹M›$ khác $‹S›$, $‹C›$). Gọi $‹G›$ là giao điểm của $‹AM›$ và $(‹SBD›)$. Ba điểm nào sau đây thẳng hàng?"
        dung = "$‹S›$, $‹G›$, $‹O›$"
        sai = ["$‹B›$, $‹G›$, $‹D›$", "$‹S›$, $‹G›$, $‹B›$", "$‹C›$, $‹G›$, $‹O›$", "$‹S›$, $‹G›$, $‹D›$"]
        lg = "$‹G›$ thuộc $(‹SAC›)$ và $(‹SBD›)$ nên $‹G›$ thuộc giao tuyến $‹SO›$ của hai mặt phẳng này. Vậy $‹S›$, $‹G›$, $‹O›$ thẳng hàng."
    else:
        de = "Cho tứ diện $‹ABCD›$. Các điểm $‹M›$, $‹N›$, $‹P›$ lần lượt thuộc các cạnh $‹AB›$, $‹AC›$, $‹BD›$ sao cho $‹MN›$ cắt $‹BC›$ tại $‹E›$, $‹MP›$ cắt $‹AD›$ tại $‹K›$. Khẳng định nào sau đây đúng?"
        dung = "Giao điểm của $(‹MNP›)$ với $‹CD›$ nằm trên đường thẳng $‹EP›$"
        sai = ["Giao điểm của $(‹MNP›)$ với $‹CD›$ nằm trên đường thẳng $‹EK›$", "$‹E›$, $‹K›$, $‹P›$ thẳng hàng", "$‹M›$, $‹E›$, $‹P›$ thẳng hàng", "Giao điểm của $(‹MNP›)$ với $‹CD›$ là $‹E›$"]
        lg = "$‹E›$, $‹P›$ cùng thuộc $(‹MNP›)$ và $(‹BCD›)$ nên $(‹MNP›)\\cap(‹BCD›)=‹EP›$; do đó $(‹MNP›)$ cắt $‹CD›$ tại giao điểm của $‹EP›$ với $‹CD›$."
    return TN(D(de, m), D(dung, m), [D(x, m) for x in r.chon_k(sai, 3)], D(lg, m), bao=False)


@dang("1H4-1-7", muc="N", loai="tn", ten="Thực tế: điểm, đường thẳng, mặt phẳng")
def thuc_te_1(r):
    return menh_de(r, "Xét các hiện tượng trong thực tế.", *THUC_TE)


# ================================================================ BÀI 2
@dang("1H4-2-1", muc="N", loai="tn", ten="Vị trí tương đối của hai đường thẳng")
def lt_hai_dt(r):
    return menh_de(r, "", *HAI_DT)


@dang("1H4-2-2", muc="H", loai="tn", ten="Chứng minh hai đường thẳng song song")
def hai_dt_ss(r):
    return menh_de(r, TU_DIEN[0], TU_DIEN[1][:2] + [TU_DIEN[1][3]], [TU_DIEN[2][0], TU_DIEN[2][3], TU_DIEN[2][4], "$‹MN›$ và $‹CD›$ cắt nhau"],
                   hoi_sai=False, ly_do="Dùng tính chất đường trung bình của tam giác.")


@dang("1H4-2-2", muc="H", loai="tln", ten="Đoạn nối hai trọng tâm (tính độ dài)")
def hai_trong_tam(r):
    m = doi_ten(r)
    a = r.so(2, 15) * 3
    de = T(r"Cho tứ diện $‹ABCD›$ có $‹CD›=@a$ cm. Gọi $‹G›$, $‹K›$ lần lượt là trọng tâm các tam giác $‹ABC›$ và $‹ABD›$. Tính độ dài đoạn $‹GK›$ (cm).", a=a)
    lg = T(r"Gọi $‹M›$ là trung điểm $‹AB›$. Ta có $\dfrac{‹MG›}{‹MC›}=\dfrac{‹MK›}{‹MD›}=\dfrac{1}{3}$ nên $‹GK›\parallel ‹CD›$ và $‹GK›=\dfrac{1}{3}‹CD›=@k$ (cm).", k=a // 3)
    return TLN(D(de, m), a // 3, D(lg, m))


@dang("1H4-2-3", muc="H", loai="tn", ten="Giao tuyến bằng cách kẻ song song")
def giao_tuyen_ss(r):
    m = doi_ten(r)
    cap = r.chon([("‹SAB›", "‹SCD›", "‹AB›", "‹AD›"), ("‹SAD›", "‹SBC›", "‹AD›", "‹AB›")])
    de = T(r"Cho hình chóp $‹S›.‹ABCD›$ có đáy $‹ABCD›$ là hình bình hành. Giao tuyến của hai mặt phẳng $(@p)$ và $(@q)$ là", p=cap[0], q=cap[1])
    dung = T(r"đường thẳng đi qua $‹S›$ và song song với $@a$", a=cap[2])
    sai = [T(r"đường thẳng đi qua $‹S›$ và song song với $@a$", a=cap[3]), "đường thẳng $‹SO›$ với $‹O›$ là tâm của đáy", "đường thẳng đi qua $‹S›$ và song song với $‹AC›$",
           "đường thẳng đi qua $‹S›$ và song song với $‹BD›$"]
    lg = T(r"Hai mặt phẳng có điểm chung $‹S›$ và lần lượt chứa hai đường thẳng song song nên giao tuyến đi qua $‹S›$ và song song với $@a$.", a=cap[2])
    return TN(D(de, m), D(dung, m), [D(x, m) for x in r.chon_k(sai, 3)], D(lg, m), bao=False)


@dang("1H4-2-4", muc="H", loai="tn", ten="Giao điểm của đường thẳng và mặt phẳng (dùng song song)")
def giao_diem_ss(r):
    return giao_diem(r)


@dang("1H4-2-5", muc="V", loai="tn", ten="Thiết diện tạo bởi mặt phẳng song song với một đường thẳng")
def thiet_dien_ss(r):
    m = doi_ten(r)
    de, d, lg = r.chon(THIET_DIEN[1:4])
    return TN(D(de, m), d, r.chon_k([h for h in HINH if h != d], 3), D(lg, m), bao=False)


@dang("1H4-2-6", muc="V", loai="tn", ten="Ba điểm thẳng hàng (dùng song song)")
def thang_hang_ss(r):
    return thang_hang(r)


@dang("1H4-2-7", muc="V", loai="tn", ten="Quỹ tích, điểm cố định")
def quy_tich(r):
    m = doi_ten(r)
    de = "Cho tứ diện $‹ABCD›$. Điểm $‹M›$ di động trên cạnh $‹AB›$. Mặt phẳng qua $‹M›$, song song với $‹BC›$ và $‹AD›$ cắt $‹CD›$ tại $‹N›$. Khi $‹M›$ di động thì trung điểm $‹K›$ của đoạn $‹MN›$ luôn thuộc"
    dung = "đoạn thẳng nối trung điểm của $‹AC›$ và trung điểm của $‹BD›$"
    sai = ["đoạn thẳng $‹BC›$", "đường tròn đường kính $‹AD›$", "đoạn thẳng nối trung điểm của $‹AB›$ và trung điểm của $‹CD›$", "mặt phẳng $(‹BCD›)$"]
    lg = "Thiết diện là hình bình hành; trung điểm $‹K›$ của $‹MN›$ là tâm hình bình hành, di động trên đoạn nối trung điểm $‹AC›$ và trung điểm $‹BD›$."
    return TN(D(de, m), D(dung, m), [D(x, m) for x in r.chon_k(sai, 3)], D(lg, m), bao=False)


@dang("1H4-2-8", muc="N", loai="tn", ten="Thực tế: hai đường thẳng song song")
def thuc_te_2(r):
    return menh_de(r, "Xét các hiện tượng trong thực tế.", *THUC_TE)


# ================================================================ BÀI 3
@dang("1H4-3-1", muc="N", loai="tn", ten="Điều kiện, tính chất đường thẳng song song mặt phẳng")
def lt_dt_mp(r):
    return menh_de(r, "Cho đường thẳng $a$, $b$ và mặt phẳng $(P)$.", *DT_MP)


@dang("1H4-3-2", muc="H", loai="tn", ten="Đường thẳng song song với mặt phẳng (hình chóp)")
def dt_ss_mp(r):
    return menh_de(r, *CHOP_TD)


@dang("1H4-3-3", muc="H", loai="tn", ten="Giao tuyến qua đường thẳng song song mặt phẳng")
def giao_tuyen_dt_mp(r):
    return menh_de(r, *CHOP_HBH)


@dang("1H4-3-4", muc="H", loai="tn", ten="Giao điểm (dùng đường thẳng song song mặt phẳng)")
def giao_diem_3(r):
    return giao_diem(r)


@dang("1H4-3-5", muc="V", loai="tln", ten="Chu vi thiết diện song song với hai cạnh")
def chu_vi_thiet_dien(r):
    m = doi_ten(r)
    a, b = r.so(3, 15), r.so(3, 15)
    k = r.chon([F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(2, 5), F(3, 5)])
    cv = 2 * (k * a + (1 - k) * b)
    dap_so(cv)
    de = T(r"Cho tứ diện $‹ABCD›$ có $‹BC›=@a$ cm, $‹AD›=@b$ cm. Điểm $‹M›$ thuộc cạnh $‹AB›$ sao cho $‹AM›=@k ‹AB›$. Mặt phẳng $(\alpha)$ qua $‹M›$, song song với $‹BC›$ và $‹AD›$. Tính chu vi (cm) của thiết diện của tứ diện cắt bởi $(\alpha)$.",
           a=a, b=b, k=k)
    lg = T(r"$(\alpha)$ cắt $‹AC›$, $‹CD›$, $‹BD›$ lần lượt tại $‹N›$, $‹P›$, $‹Q›$; $‹MNPQ›$ là hình bình hành với $‹MN›=@k\cdot ‹BC›=@x$, $‹MQ›=@h\cdot ‹AD›=@y$.\\ Chu vi: $2(@x+@y)=@c$ (cm).",
           k=k, x=k * a, h=1 - k, y=(1 - k) * b, c=cv)
    return TLN(D(de, m), cv, D(lg, m))


@dang("1H4-3-6", muc="V", loai="tn", ten="Ba điểm thẳng hàng")
def thang_hang_3(r):
    return thang_hang(r)


@dang("1H4-3-7", muc="V", loai="tn", ten="Quỹ tích, điểm cố định")
def quy_tich_3(r):
    return quy_tich(r)


@dang("1H4-3-8", muc="N", loai="tn", ten="Thực tế: đường thẳng song song mặt phẳng")
def thuc_te_3(r):
    return menh_de(r, "Xét các hiện tượng trong thực tế.", *THUC_TE)


# ================================================================ BÀI 4
@dang("1H4-4-1", muc="N", loai="tn", ten="Điều kiện, tính chất hai mặt phẳng song song")
def lt_hai_mp(r):
    return menh_de(r, "Cho hai mặt phẳng $(P)$, $(Q)$.", *HAI_MP)


@dang("1H4-4-2", muc="H", loai="tn", ten="Hai mặt phẳng song song (hình chóp, tứ diện)")
def hai_mp_ss(r):
    if r.dung():
        return menh_de(r, *CHOP_TD)
    return menh_de(r, *TU_DIEN)


@dang("1H4-4-3", muc="H", loai="tn", ten="Chứng minh đường thẳng song song mặt phẳng")
def cm_dt_mp(r):
    return menh_de(r, *CHOP_HBH)


@dang("1H4-4-4", muc="H", loai="tn", ten="Mặt phẳng qua một điểm, song song với mặt phẳng cho trước")
def mp_qua_diem(r):
    m = doi_ten(r)
    de = "Cho hình chóp $‹S›.‹ABCD›$ có đáy là hình bình hành tâm $‹O›$, $‹M›$ là trung điểm của $‹SA›$. Mặt phẳng đi qua $‹M›$ và song song với $(‹SCD›)$ là"
    dung = "$(‹MOK›)$ với $‹K›$ là trung điểm của $‹SB›$"
    sai = ["$(‹MBC›)$", "$(‹MCD›)$", "$(‹MOB›)$", "$(‹MAC›)$"]
    lg = "$‹OM›\\parallel ‹SC›$ (đường trung bình tam giác $‹SAC›$), $‹OK›\\parallel ‹SD›$ (đường trung bình tam giác $‹SBD›$) nên $(‹MOK›)\\parallel(‹SCD›)$."
    return TN(D(de, m), D(dung, m), [D(x, m) for x in r.chon_k(sai, 3)], D(lg, m), bao=False)


@dang("1H4-4-5", muc="V", loai="tln", ten="Định lí Thalès trong không gian")
def thales(r):
    m = doi_ten(r)
    a, b = r.so(2, 9), r.so(2, 9)
    c = r.so(3, 15)
    # AB/BC = A'B'/B'C' ⇒ B'C' = c·b/a
    v = Fraction(c * b, a)
    dap_so(v)
    de = T(r"Ba mặt phẳng đôi một song song $(P)$, $(Q)$, $(R)$ cắt đường thẳng $d$ lần lượt tại $‹A›$, $‹B›$, $‹C›$ và cắt đường thẳng $d'$ lần lượt tại $‹A'›$, $‹B'›$, $‹C'›$. Biết $‹AB›=@a$, $‹BC›=@b$, $‹A'B'›=@c$. Tính $‹B'C'›$.", a=a, b=b, c=c)
    lg = T(r"Theo định lí Thalès: $\dfrac{‹AB›}{‹A'B'›}=\dfrac{‹BC›}{‹B'C'›}\Rightarrow ‹B'C'›=\dfrac{@c\cdot @b}{@a}=@v$.", a=a, b=b, c=c, v=v)
    return TLN(D(de, m), v, D(lg, m))


@dang("1H4-4-6", muc="V", loai="ds", ten="Đúng/Sai: tổng hợp quan hệ song song")
def ds_tong_hop(r):
    m = doi_ten(r)
    mo, dung_, sai_ = CHOP_TD
    y = []
    tron = r.chon_k(dung_, 2) + r.chon_k(sai_, 2)
    tron = r.tron(tron)
    for s in tron:
        d = s in dung_
        y.append((D(s, m), d, "Khẳng định đúng." if d else "Khẳng định sai."))
    lg = D("$‹OM›$, $‹ON›$, $‹MN›$ lần lượt là đường trung bình của các tam giác $‹SAC›$, $‹SBD›$, $‹SAB›$ nên $‹OM›\\parallel ‹SC›$, $‹ON›\\parallel ‹SD›$, $‹MN›\\parallel ‹AB›\\parallel ‹CD›$.", m)
    return DS(D(mo, m), y, lg)


@dang("1H4-4-7", muc="N", loai="tn", ten="Thực tế: hai mặt phẳng song song")
def thuc_te_4(r):
    return menh_de(r, "Xét các hiện tượng trong thực tế.", *THUC_TE)


# ================================================================ BÀI 5
@dang("1H4-5-1", muc="N", loai="tn", ten="Tính chất hình lăng trụ, hình hộp")
def lt_lang_tru(r):
    if r.dung():
        return menh_de(r, *LANG_TRU)
    return menh_de(r, *HOP)


@dang("1H4-5-2", muc="H", loai="tn", ten="Hình lăng trụ: quan hệ song song")
def lang_tru(r):
    return menh_de(r, *LANG_TRU)


@dang("1H4-5-3", muc="H", loai="tln", ten="Hình hộp: giao điểm của đường chéo với mặt phẳng")
def hop_duong_cheo(r):
    m = doi_ten(r)
    a = r.so(2, 20) * 3
    de = T(r"Cho hình hộp $‹ABCD›.‹A'B'C'D'›$ có $‹AC'›=@a$ cm. Đường chéo $‹AC'›$ cắt mặt phẳng $(‹A'BD›)$ tại $‹G›$. Tính độ dài $‹AG›$ (cm).", a=a)
    lg = T(r"Gọi $‹O›$ là tâm hình bình hành $‹ABCD›$. Trong mặt phẳng $(‹ACC'A'›)$, $‹G›=‹AC'›\cap ‹A'O›$ và $‹G›$ là trọng tâm tam giác $‹A'BD›$; đồng thời $\dfrac{‹AG›}{‹GC'›}=\dfrac{‹AO›}{‹A'C'›}=\dfrac{1}{2}$. Do đó $‹AG›=\dfrac{1}{3}‹AC'›=@k$ (cm).", k=a // 3)
    return TLN(D(de, m), a // 3, D(lg, m))


@dang("1H4-5-3", muc="H", loai="tn", ten="Hình hộp: quan hệ song song")
def hop_tn(r):
    return menh_de(r, *HOP)


@dang("1H4-5-4", muc="N", loai="tn", ten="Thực tế: hình lăng trụ, hình hộp")
def thuc_te_5(r):
    m = doi_ten(r)
    de = r.chon([("Một viên gạch có dạng hình hộp. Số mặt, số cạnh, số đỉnh của viên gạch lần lượt là", "$6$; $12$; $8$", ["$6$; $8$; $12$", "$8$; $12$; $6$", "$4$; $12$; $8$"]),
                 ("Một chiếc lều có dạng hình lăng trụ tam giác. Số mặt, số cạnh, số đỉnh của chiếc lều (kể cả mặt đáy) lần lượt là", "$5$; $9$; $6$", ["$6$; $9$; $5$", "$5$; $6$; $9$", "$6$; $12$; $8$"])])
    return TN(de[0], de[1], de[2], "Đếm trực tiếp số mặt, số cạnh, số đỉnh.", bao=False)


# ================================================================ BÀI 6
@dang("1H4-6-1", muc="N", loai="tn", ten="Tính chất của phép chiếu song song")
def lt_chieu(r):
    return menh_de(r, "", *CHIEU)


@dang("1H4-6-2", muc="N", loai="tn", ten="Hình biểu diễn qua phép chiếu song song")
def bieu_dien_chieu(r):
    hinh = r.chon([("hình vuông", "hình bình hành", ["hình thang không là hình bình hành", "tứ giác bất kì", "ngũ giác"]),
                   ("hình thang", "hình thang", ["hình bình hành", "tam giác", "ngũ giác"]),
                   ("tam giác đều", "tam giác", ["hình bình hành", "đoạn thẳng có độ dài bằng cạnh tam giác", "tứ giác"]),
                   ("hình chữ nhật", "hình bình hành", ["hình thang không là hình bình hành", "tam giác", "ngũ giác"])])
    de = T(r"Qua phép chiếu song song (phương chiếu không song song với mặt phẳng chứa hình), hình biểu diễn của một @h là một", h=hinh[0])
    lg = T(r"Phép chiếu song song giữ nguyên tính song song và tỉ số độ dài trên các đường thẳng song song, nên hình biểu diễn của @h là @k.", h=hinh[0], k=hinh[1])
    return TN(de, hinh[1], hinh[2], lg, bao=False)


@dang("1H4-6-3", muc="H", loai="tn", ten="Xác định yếu tố song song qua phép chiếu")
def yeu_to_ss(r):
    return menh_de(r, "Cho phép chiếu song song lên mặt phẳng $(P)$ theo phương $\\ell$.", *CHIEU, hoi_sai=r.dung(0.5))


@dang("1H4-6-4", muc="V", loai="tn", ten="Xác định phương chiếu")
def phuong_chieu(r):
    m = doi_ten(r)
    de = "Cho hình hộp $‹ABCD›.‹A'B'C'D'›$. Phép chiếu song song lên mặt phẳng $(‹ABCD›)$ biến điểm $‹A'›$ thành điểm $‹A›$. Khi đó phép chiếu biến điểm $‹C'›$ thành điểm"
    dung, sai = "$‹C›$", ["$‹A›$", "$‹B›$", "$‹D›$", "$‹B'›$"]
    lg = "Phương chiếu là phương $‹AA'›$; vì $‹CC'›\\parallel ‹AA'›$ nên ảnh của $‹C'›$ là $‹C›$."
    return TN(D(de, m), D(dung, m), [D(x, m) for x in r.chon_k(sai, 3)], D(lg, m), bao=False)


@dang("1H4-6-5", muc="V", loai="tln", ten="Tỉ số đoạn thẳng qua phép chiếu song song")
def ti_so_chieu(r):
    m = doi_ten(r)
    p, q = r.so(1, 5), r.so(1, 5)
    L_ = r.so(2, 12) * (p + q)
    v = Fraction(L_ * p, p + q)
    de = T(r"Điểm $‹M›$ thuộc đoạn $‹AB›$ sao cho $\dfrac{‹AM›}{‹MB›}=\dfrac{@p}{@q}$. Qua một phép chiếu song song, các điểm $‹A›$, $‹B›$, $‹M›$ lần lượt có hình chiếu là $‹A'›$, $‹B'›$, $‹M'›$ với $‹A'B'›=@L$ cm. Tính $‹A'M'›$ (cm).",
           p=p, q=q, L=L_)
    lg = T(r"Phép chiếu song song bảo toàn tỉ số: $\dfrac{‹A'M'›}{‹A'B'›}=\dfrac{‹AM›}{‹AB›}=\dfrac{@p}{@s}$, nên $‹A'M'›=@v$ (cm).", p=p, s=p + q, v=v)
    if p == q:
        raise Lai()
    return TLN(D(de, m), v, D(lg, m))


for _k, _t in [
    ("1H4-1-1", "Câu hỏi lý thuyết"), ("1H4-1-2", "Hình biểu diễn của một hình không gian"), ("1H4-1-3", "Tìm giao tuyến của hai mặt phẳng"),
    ("1H4-1-4", "Tìm giao điểm của đường thẳng và mặt phẳng"), ("1H4-1-5", "Xác định thiết diện"), ("1H4-1-6", "Ba điểm thẳng hàng, ba đường thẳng đồng quy"),
    ("1H4-1-7", "Toán thực tế áp dụng điểm, đường thẳng và mặt phẳng"), ("1H4-2-1", "Câu hỏi lý thuyết"), ("1H4-2-2", "Hai đường thẳng song song"),
    ("1H4-2-3", "Tìm giao tuyến bằng cách kẻ song song"), ("1H4-2-4", "Tìm giao điểm của đường thẳng và mặt phẳng"), ("1H4-2-5", "Xác định thiết diện bằng cách kẻ song song"),
    ("1H4-2-6", "Ba điểm thẳng hàng"), ("1H4-2-7", "Bài toán quỹ tích và điểm cố định"), ("1H4-2-8", "Toán thực tế áp dụng hai đường thẳng song song"),
    ("1H4-3-1", "Câu hỏi lý thuyết"), ("1H4-3-2", "Đường thẳng song song với mặt phẳng"), ("1H4-3-3", "Tìm giao tuyến bằng cách kẻ song song"),
    ("1H4-3-4", "Tìm giao điểm của đường thẳng và mặt phẳng"), ("1H4-3-5", "Xác định thiết diện bằng cách kẻ song song"), ("1H4-3-6", "Ba điểm thẳng hàng"),
    ("1H4-3-7", "Bài toán quỹ tích và điểm cố định"), ("1H4-3-8", "Toán thực tế áp dụng đường thẳng song song mặt phẳng"), ("1H4-4-1", "Câu hỏi lý thuyết"),
    ("1H4-4-2", "Hai mặt phẳng song song"), ("1H4-4-3", "Chứng minh đường thẳng song song mặt phẳng"),
    ("1H4-4-4", "Xác định mặt phẳng đi qua một điểm và song song với một mặt phẳng"),
    ("1H4-4-5", "Xác định mặt phẳng chứa đường thẳng (hoặc đi qua hai điểm) và song song với một mặt phẳng"), ("1H4-4-6", "Bài toán tổng hợp"),
    ("1H4-4-7", "Toán thực tế áp dụng hai mặt phẳng song song"), ("1H4-5-1", "Câu hỏi lý thuyết"), ("1H4-5-2", "Bài toán về hình lăng trụ (xiên)"),
    ("1H4-5-3", "Bài toán về hình hộp (xiên)"), ("1H4-5-4", "Toán thực tế áp dụng hình lăng trụ và hình hộp"), ("1H4-6-1", "Câu hỏi lý thuyết"),
    ("1H4-6-2", "Hình biểu diễn của một hình không gian"), ("1H4-6-3", "Xác định yếu tố song song"), ("1H4-6-4", "Xác định phương chiếu"),
    ("1H4-6-5", "Tính tỉ số đoạn thẳng, diện tích qua phép chiếu")]:
    ten_dang(_k, _t)
