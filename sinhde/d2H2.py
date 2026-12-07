# -*- coding: utf-8 -*-
"""Chương 2H2 — Toạ độ của véc-tơ trong không gian (Toán 12).
Mỗi hàm = một cách hỏi; đổi số + đổi tên điểm/vectơ theo seed."""
from kmath_sinh import (dang, ten_dang, TN, DS, TLN, Lai, L, T, F, Fraction, can, Can, COS, SIN,
                        td, vt, to_hop, ng, tp, lam_tron, dap_so)
import math

# ---------------------------------------------------------------- tiện ích toạ độ


def cong(u, v):
    return tuple(a + b for a, b in zip(u, v))


def tru(u, v):
    return tuple(a - b for a, b in zip(u, v))


def nhan(k, u):
    return tuple(k * a for a in u)


def vh(u, v):
    return sum(a * b for a, b in zip(u, v))


def ch(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def bp(u):
    return vh(u, u)


def chia(u, k):
    return tuple(Fraction(a, k) if isinstance(a, int) else a / k for a in u)


def nguyen(u):
    return all(Fraction(a).denominator == 1 for a in u)


def pt(u, ten=""):
    """Toạ độ có sẵn số âm trong ngoặc khi cần: (1;-2;3)."""
    return td(u)


def dai(u):
    return can(bp(u))


I3 = ("\\overrightarrow{i}", "\\overrightarrow{j}", "\\overrightarrow{k}")


# ================================================================ BÀI 1 — VÉC-TƠ TRONG KHÔNG GIAN
ten_dang("2H2-1-1", "Công thức lý thuyết")
ten_dang("2H2-1-2", "Tổng, hiệu, tích một số với véc-tơ")
ten_dang("2H2-1-3", "Tích vô hướng và ứng dụng")
ten_dang("2H2-1-4", "Toán thực tế áp dụng các phép toán véc-tơ")


@dang("2H2-1-1", muc="N", loai="tn", ten="Quy tắc hình hộp")
def hinh_hop_dang_thuc(r):
    A, B, C, D = r.diem(4)
    a, b, c, d = A + "'", B + "'", C + "'", D + "'"
    dung = [T(r"$@x+@y+@z=@w$", x=vt(A + B), y=vt(A + D), z=vt(A + a), w=vt(A + c)),
            T(r"$@x+@y=@w$", x=vt(A + B), y=vt(A + D), w=vt(A + C)),
            T(r"$@x=@y$", x=vt(A + a), y=vt(C + c)),
            T(r"$@x=@y$", x=vt(A + B), y=vt(d + c))]
    sai = [T(r"$@x+@y+@z=@w$", x=vt(A + B), y=vt(A + D), z=vt(A + a), w=vt(a + C)),
           T(r"$@x+@y=@w$", x=vt(A + B), y=vt(A + D), w=vt(B + D)),
           T(r"$@x=@y$", x=vt(A + a), y=vt(c + C)),
           T(r"$@x=@y$", x=vt(A + B), y=vt(C + D)),
           T(r"$@x+@y=@w$", x=vt(A + B), y=vt(A + C), w=vt(A + D)),
           T(r"$@x+@y+@z=@w$", x=vt(A + B), y=vt(A + D), z=vt(A + a), w=vt(A + C))]
    k = r.so(0, 3)
    de = T(r"Cho hình hộp $@A@B@C@D.@a@b@c@d$. Khẳng định nào sau đây \textbf{đúng}?", A=A, B=B, C=C, D=D, a=a, b=b, c=c, d=d)
    lg = [T(r"Theo quy tắc hình hộp, $@x+@y+@z=@w$.", x=vt(A + B), y=vt(A + D), z=vt(A + a), w=vt(A + c)),
          T(r"$@A@B@C@D$ là hình bình hành nên $@x+@y=@w$ (quy tắc hình bình hành).", A=A, B=B, C=C, D=D, x=vt(A + B), y=vt(A + D), w=vt(A + C)),
          T(r"$@A@C@c@a$ là hình bình hành nên $@x=@y$.", A=A, C=C, c=c, a=a, x=vt(A + a), y=vt(C + c)),
          T(r"$@A@B@c@d$ là hình bình hành nên $@x=@y$.", A=A, B=B, c=c, d=d, x=vt(A + B), y=vt(d + c))][k]
    return TN(de, dung[k], r.tron(sai), lg, bao=False)


@dang("2H2-1-1", muc="N", loai="tn", ten="Định nghĩa tích vô hướng, góc giữa hai vectơ")
def ly_thuyet_tich_vo_huong(r):
    a, b = r.vecto()
    u, v = vt(a), vt(b)
    kieu = r.so(0, 1)
    if kieu == 0:
        de = T(r"Trong không gian, cho hai vectơ $@u$ và $@v$ khác vectơ-không. Khẳng định nào sau đây \textbf{đúng}?", u=u, v=v)
        dung = T(r"$@u\cdot @v=\left|@u\right|\cdot\left|@v\right|\cdot\cos\left(@u,@v\right)$", u=u, v=v)
        sai = [T(r"$@u\cdot @v=\left|@u\right|\cdot\left|@v\right|\cdot\sin\left(@u,@v\right)$", u=u, v=v),
               T(r"$@u\cdot @v=\left|@u\right|\cdot\left|@v\right|$", u=u, v=v),
               T(r"$@u\cdot @v=\left|@u\right|+\left|@v\right|\cdot\cos\left(@u,@v\right)$", u=u, v=v),
               T(r"$@u\cdot @v=\left|@u\right|\cdot\left|@v\right|\cdot\left|\cos\left(@u,@v\right)\right|$", u=u, v=v)]
        lg = T(r"Theo định nghĩa tích vô hướng: $@u\cdot @v=\left|@u\right|\cdot\left|@v\right|\cdot\cos\left(@u,@v\right)$.", u=u, v=v)
    else:
        de = T(r"Trong không gian, gọi $\varphi$ là góc giữa hai vectơ $@u$ và $@v$ khác vectơ-không. Khẳng định nào sau đây \textbf{đúng}?", u=u, v=v)
        dung = r"$0^\circ\le\varphi\le 180^\circ$"
        sai = [r"$0^\circ<\varphi<180^\circ$", r"$0^\circ\le\varphi\le 90^\circ$", r"$0^\circ<\varphi<90^\circ$", r"$0^\circ\le\varphi<360^\circ$"]
        lg = r"Góc giữa hai vectơ khác vectơ-không luôn thoả mãn $0^\circ\le\varphi\le 180^\circ$."
    return TN(de, dung, r.tron(sai), lg, bao=False)


@dang("2H2-1-2", muc="N", loai="tn", ten="Quy tắc ba điểm, hiệu hai vectơ")
def ba_diem(r):
    X, Y, Z = r.diem(3)
    kieu = r.so(0, 2)
    if kieu == 0:
        dung = T(r"$@a-@b=@c$", a=vt(X + Y), b=vt(X + Z), c=vt(Z + Y))
        sai = [T(r"$@a-@b=@c$", a=vt(X + Y), b=vt(X + Z), c=vt(Y + Z)),
               T(r"$@a+@b=@c$", a=vt(X + Y), b=vt(X + Z), c=vt(Y + Z)),
               T(r"$@a-@b=@c$", a=vt(X + Y), b=vt(X + Z), c=vt(X + Y)),
               T(r"$@a+@b=@c$", a=vt(X + Y), b=vt(Z + Y), c=vt(X + Z))]
        lg = T(r"Theo quy tắc hiệu: $@a-@b=@c$.", a=vt(X + Y), b=vt(X + Z), c=vt(Z + Y))
    elif kieu == 1:
        dung = T(r"$@a+@b=@c$", a=vt(X + Y), b=vt(Y + Z), c=vt(X + Z))
        sai = [T(r"$@a+@b=@c$", a=vt(X + Y), b=vt(Y + Z), c=vt(Z + X)),
               T(r"$@a+@b=@c$", a=vt(X + Y), b=vt(X + Z), c=vt(Y + Z)),
               T(r"$@a-@b=@c$", a=vt(X + Y), b=vt(Y + Z), c=vt(X + Z)),
               T(r"$@a+@b=@c$", a=vt(Y + X), b=vt(Y + Z), c=vt(X + Z))]
        lg = T(r"Theo quy tắc ba điểm: $@a+@b=@c$.", a=vt(X + Y), b=vt(Y + Z), c=vt(X + Z))
    else:
        dung = T(r"$@a+@b=\overrightarrow{0}$", a=vt(X + Y), b=vt(Y + X))
        sai = [T(r"$@a-@b=\overrightarrow{0}$", a=vt(X + Y), b=vt(Y + X)),
               T(r"$@a=@b$", a=vt(X + Y), b=vt(Y + X)),
               T(r"$@a+@b=@c$", a=vt(X + Y), b=vt(Y + X), c=vt(X + X))]
        lg = T(r"$@a$ và $@b$ là hai vectơ đối nhau nên $@a+@b=\overrightarrow{0}$.", a=vt(X + Y), b=vt(Y + X))
    de = T(r"Trong không gian, cho ba điểm $@X$, $@Y$, $@Z$ phân biệt. Khẳng định nào sau đây \textbf{đúng}?", X=X, Y=Y, Z=Z)
    return TN(de, dung, r.tron(sai), lg, bao=False)


@dang("2H2-1-2", muc="H", loai="tn", ten="Trọng tâm tam giác trong tứ diện")
def trong_tam_tu_dien(r):
    Q, P, A, G, B = r.diem(5)
    hoi_sai = r.dung()
    tong = T(r"@a+@b+@c", a=vt(Q + P), b=vt(Q + A), c=vt(Q + B))
    qg, gq = vt(Q + G), vt(G + Q)
    dung_ds = [T(r"$@t=3@g$", t=tong, g=qg),
               T(r"$@g=\dfrac{1}{3}\left(@t\right)$", t=tong, g=qg),
               T(r"$@t=-3@g$", t=tong, g=gq),
               T(r"$@t-3@g=\overrightarrow{0}$", t=tong, g=qg)]
    sai_ds = [T(r"$@t=@g$", t=tong, g=qg),
              T(r"$@t=-3@g$", t=tong, g=qg),
              T(r"$@t=3@g$", t=tong, g=gq),
              T(r"$@g=3\left(@t\right)$", t=tong, g=qg)]
    de = T(r"Cho tam giác $@P@A@B$ có $@G$ là trọng tâm và $@Q$ là một điểm bất kỳ trong không gian. Khẳng định nào sau đây là \textbf{@k}?",
           P=P, A=A, B=B, G=G, Q=Q, k="sai" if hoi_sai else "đúng")
    lg = T(r"Vì $@G$ là trọng tâm tam giác $@P@A@B$ nên $@a+@b+@c=\overrightarrow{0}$. Do đó $@t=3@g+\left(@a+@b+@c\right)=3@g$, hay $@g=\dfrac{1}{3}\left(@t\right)$.",
           G=G, P=P, A=A, B=B, a=vt(G + P), b=vt(G + A), c=vt(G + B), t=tong, g=vt(Q + G))
    if hoi_sai:
        return TN(de, r.chon(sai_ds), r.tron(dung_ds), lg, bao=False)
    return TN(de, r.chon(dung_ds), r.tron(sai_ds), lg, bao=False)


@dang("2H2-1-2", muc="H", loai="tln", ten="Tìm hệ số k trong đẳng thức vectơ")
def he_so_k(r):
    A, B, C, D = r.diem(4)
    M, N = r.diem(2, tru=(A, B, C, D))
    kieu = r.so(0, 3)
    if kieu == 0:
        de = T(r"Cho tứ diện $@A@B@C@D$. Gọi $@M$, $@N$ lần lượt là trung điểm của $@A@B$ và $@C@D$. Tìm số $k$ thoả mãn $@mn=k\left(@ac+@bd\right)$.",
               A=A, B=B, C=C, D=D, M=M, N=N, mn=vt(M + N), ac=vt(A + C), bd=vt(B + D))
        k = F(1, 2)
        lg = T(r"$@mn=@ma+@ac+@cn$ và $@mn=@mb+@bd+@dn$. Cộng vế theo vế, do $@ma+@mb=\overrightarrow{0}$, $@cn+@dn=\overrightarrow{0}$ nên $2@mn=@ac+@bd$. Vậy $k=0{,}5$.",
               mn=vt(M + N), ma=vt(M + A), ac=vt(A + C), cn=vt(C + N), mb=vt(M + B), bd=vt(B + D), dn=vt(D + N))
    elif kieu == 1:
        de = T(r"Cho tứ diện $@A@B@C@D$. Gọi $@M$, $@N$ lần lượt là trung điểm của $@A@B$ và $@C@D$. Tìm số $k$ thoả mãn $@ac+@bd=k\,@mn$.",
               A=A, B=B, C=C, D=D, M=M, N=N, mn=vt(M + N), ac=vt(A + C), bd=vt(B + D))
        k = 2
        lg = T(r"Ta có $2@mn=@ac+@bd$ (cộng $@mn=@ma+@ac+@cn$ với $@mn=@mb+@bd+@dn$). Vậy $k=2$.",
               mn=vt(M + N), ma=vt(M + A), ac=vt(A + C), cn=vt(C + N), mb=vt(M + B), bd=vt(B + D), dn=vt(D + N))
    elif kieu == 2:
        de = T(r"Cho tứ diện $@A@B@C@D$ có $@M$ là trọng tâm tam giác $@B@C@D$. Tìm số $k$ thoả mãn $@ab+@ac+@ad=k\,@am$.",
               A=A, B=B, C=C, D=D, M=M, ab=vt(A + B), ac=vt(A + C), ad=vt(A + D), am=vt(A + M))
        k = 3
        lg = T(r"Vì $@M$ là trọng tâm tam giác $@B@C@D$ nên $@mb+@mc+@md=\overrightarrow{0}$. Do đó $@ab+@ac+@ad=3@am$. Vậy $k=3$.",
               M=M, B=B, C=C, D=D, mb=vt(M + B), mc=vt(M + C), md=vt(M + D), ab=vt(A + B), ac=vt(A + C), ad=vt(A + D), am=vt(A + M))
    else:
        de = T(r"Cho tứ diện $@A@B@C@D$ có $@M$ là trọng tâm của tứ diện. Tìm số $k$ thoả mãn $@ab+@ac+@ad=k\,@am$.",
               A=A, B=B, C=C, D=D, M=M, ab=vt(A + B), ac=vt(A + C), ad=vt(A + D), am=vt(A + M))
        k = 4
        lg = T(r"Vì $@M$ là trọng tâm tứ diện nên $@ma+@mb+@mc+@md=\overrightarrow{0}$. Suy ra $@ab+@ac+@ad=\left(@mb+@mc+@md\right)-3@ma=-@ma-3@ma=4@am$. Vậy $k=4$.",
               M=M, ma=vt(M + A), mb=vt(M + B), mc=vt(M + C), md=vt(M + D), ab=vt(A + B), ac=vt(A + C), ad=vt(A + D), am=vt(A + M))
    return TLN(de, k, lg)


@dang("2H2-1-2", muc="V", loai="tln", ten="Độ dài đường chéo hình hộp chữ nhật")
def duong_cheo_hop(r):
    A, B, C, D = r.diem(4)
    a, b, c = r.chon([(1, 2, 2), (2, 3, 6), (1, 4, 8), (2, 6, 9), (4, 4, 7), (3, 4, 12), (2, 10, 11), (6, 6, 7), (4, 8, 8), (2, 5, 14), (3, 6, 6), (4, 4, 2), (6, 9, 2), (8, 4, 1)])
    a, b, c = r.tron([a, b, c])
    k = r.chon([1, 1, 2])
    a, b, c = a * k, b * k, c * k
    tong = T(r"@x+@y+@z", x=vt(A + B), y=vt(A + D), z=vt(A + A + "'"))
    de = T(r"Cho hình hộp chữ nhật $@A@B@C@D.@A'@B'@C'@D'$ có $@A@B=@a$, $@A@D=@b$, $@A@A'=@c$. Tính độ dài của vectơ $@t$.",
           A=A, B=B, C=C, D=D, a=a, b=b, c=c, t=tong)
    d = int(math.isqrt(a * a + b * b + c * c))
    lg = T(r"Theo quy tắc hình hộp, $@t=@ac$. Do đó $\left|@t\right|=@A@C'=\sqrt{@a^2+@b^2+@c^2}=@d$.",
           t=tong, ac=vt(A + C + "'"), A=A, C=C, a=a, b=b, c=c, d=d)
    return TLN(de, d, lg)


# ---------------------------------------------------------------- 2H2-1-3 tích vô hướng
GOC_DEP = [30, 45, 60, 90, 120, 135, 150]


@dang("2H2-1-3", muc="N", loai="tn", ten="Tích vô hướng khi biết độ dài và góc")
def tvh_do_dai_goc(r):
    a, b = r.vecto()
    u, v = vt(a), vt(b)
    m, n = r.so(2, 9), r.so(2, 9)
    g = r.chon(GOC_DEP)
    kq = m * n * COS[g]
    sai = [m * n * SIN[g], -kq, m * n, m * n * COS[180 - g] * 2 if g != 90 else m + n, F(m * n, 2)]
    de = T(r"Trong không gian, cho hai vectơ $@u$, $@v$ thoả mãn $\left|@u\right|=@m$, $\left|@v\right|=@n$ và $\left(@u,@v\right)=@g^\circ$. Tính $@u\cdot @v$.",
           u=u, v=v, m=m, n=n, g=g)
    lg = T(r"$@u\cdot @v=\left|@u\right|\cdot\left|@v\right|\cdot\cos\left(@u,@v\right)=@m\cdot @n\cdot\cos @g^\circ=@k$.",
           u=u, v=v, m=m, n=n, g=g, k=kq)
    return TN(de, kq, sai, lg)


@dang("2H2-1-3", muc="H", loai="tn", ten="Tích vô hướng trong tứ diện đều")
def tvh_tu_dien_deu(r):
    A, B, C, D = r.diem(4)
    K = r.diem(1, tru=(A, B, C, D))[0]
    a = r.chon([2, 3, 4, 5, 6, 8, 10])
    kieu = r.so(0, 3)
    if kieu == 0:
        hoi = T(r"@x\cdot @y", x=vt(A + B), y=vt(A + C))
        kq = F(a * a, 2)
        lg = T(r"Tam giác $@A@B@C$ đều nên $\left(@x,@y\right)=60^\circ$. Do đó $@h=@a\cdot @a\cdot\cos 60^\circ=@k$.", A=A, B=B, C=C, x=vt(A + B), y=vt(A + C), h=hoi, a=a, k=kq)
        them = ""
    elif kieu == 1:
        hoi = T(r"@x\cdot @y", x=vt(A + B), y=vt(C + D))
        kq = 0
        lg = T(r"$@h=@x\cdot\left(@z-@y2\right)=@x\cdot @z-@x\cdot @y2=@a^2\cos 60^\circ-@a^2\cos 60^\circ=0$.",
               h=hoi, x=vt(A + B), z=vt(A + D), y2=vt(A + C), a=a)
        them = ""
    elif kieu == 2:
        hoi = T(r"@x\cdot @y", x=vt(A + K), y=vt(A + B))
        kq = F(a * a, 4)
        them = T(r" Gọi $@K$ là trung điểm của $@A@D$.", K=K, A=A, D=D)
        lg = T(r"Tam giác $@A@B@D$ đều nên $\left(@x,@y\right)=60^\circ$ và $@A@K=@nua$. Do đó $@h=@nua\cdot @a\cdot\cos 60^\circ=@k$.",
               A=A, B=B, D=D, K=K, x=vt(A + K), y=vt(A + B), a=a, nua=F(a, 2), h=hoi, k=kq)
    else:
        hoi = T(r"@x\cdot @y", x=vt(A + B), y=vt(B + C))
        kq = F(-a * a, 2)
        them = ""
        lg = T(r"$\left(@x,@y\right)=180^\circ-\widehat{@A@B@C}=120^\circ$. Do đó $@h=@a\cdot @a\cdot\cos 120^\circ=@k$.",
               x=vt(A + B), y=vt(B + C), A=A, B=B, C=C, a=a, h=hoi, k=kq)
    de = T(r"Cho tứ diện đều $@A@B@C@D$ có cạnh bằng $@a$.", A=A, B=B, C=C, D=D, a=a) + them + T(r" Tính $@h$.", h=hoi)
    sai = [F(a * a, 2), F(-a * a, 2), F(a * a, 4), a * a, 0, Can(F(a * a, 2), 3), F(-a * a, 4)]
    return TN(de, kq, r.tron([s for s in sai if s != kq]), lg)


@dang("2H2-1-3", muc="H", loai="tln", ten="Góc giữa hai đường thẳng từ tích vô hướng")
def goc_hai_duong_thang(r):
    A, B, C, D = r.diem(4)
    m, n = r.so(3, 10), r.so(3, 10)
    t = r.so(-(m * n - 1), m * n - 1, khac0=True)
    c = abs(t) / (m * n)
    if c > 0.97 or c < 0.05:
        raise Lai()
    g = math.degrees(math.acos(c))
    de = T(r"Cho tứ diện $@A@B@C@D$ có $@A@B=@m$, $@C@D=@n$ và $@x\cdot @y=@t$. Tính góc giữa hai đường thẳng $@A@B$ và $@C@D$ theo đơn vị độ (\textit{làm tròn kết quả đến hàng phần mười}).",
           A=A, B=B, C=C, D=D, m=m, n=n, t=t, x=vt(A + B), y=vt(C + D))
    lg = T(r"$\cos\left(@A@B,@C@D\right)=\left|\cos\left(@x,@y\right)\right|=\dfrac{\left|@x\cdot @y\right|}{@A@B\cdot @C@D}=\dfrac{@ta}{@m\cdot @n}$. Suy ra $\left(@A@B,@C@D\right)\approx @g^\circ$.",
           A=A, B=B, C=C, D=D, x=vt(A + B), y=vt(C + D), ta=abs(t), m=m, n=n, g=tp(g, 1))
    return TLN(de, g, lg, n=1)


@dang("2H2-1-3", muc="V", loai="tln", ten="Tích vô hướng từ độ dài tổng/hiệu")
def tvh_tu_do_dai(r):
    a, b = r.vecto()
    u, v = vt(a), vt(b)
    m, n = r.so(2, 9), r.so(2, 9)
    p = r.so(-(m * n - 1), m * n - 1)
    cong_ = r.dung()
    s2 = m * m + n * n + (2 * p if cong_ else -2 * p)
    if s2 <= 0:
        raise Lai()
    s = can(s2)
    dau = "+" if cong_ else "-"
    de = T(r"Trong không gian, cho hai vectơ $@u$, $@v$ thoả mãn $\left|@u\right|=@m$, $\left|@v\right|=@n$ và $\left|@u@d@v\right|=@s$. Tính $@u\cdot @v$.",
           u=u, v=v, m=m, n=n, d=dau, s=s)
    lg = T(r"$\left|@u@d@v\right|^2=\left|@u\right|^2+\left|@v\right|^2@d 2@u\cdot @v\Leftrightarrow @s2=@m2+@n2@d 2@u\cdot @v$. Suy ra $@u\cdot @v=@p$.",
           u=u, v=v, d=dau, s2=s2, m2=m * m, n2=n * n, p=p)
    return TLN(de, p, lg)


@dang("2H2-1-3", muc="V", loai="ds", ten="Đúng/Sai: tích vô hướng, độ dài tổng hiệu")
def ds_tich_vo_huong(r):
    a, b = r.vecto()
    u, v = vt(a), vt(b)
    m, n = r.so(1, 6), r.so(1, 6)
    g = r.chon([60, 90, 120])
    p = m * n * COS[g]                         # hữu tỉ
    y = []
    # ý a: u·v
    d = r.dung()
    gt = p if d else r.chon([x for x in [-p, m * n, p + 1, 2 * p] if x != p])
    y.append((T(r"$@u\cdot @v=@k$", u=u, v=v, k=gt), d, T(r"$@u\cdot @v=@m\cdot @n\cdot\cos @g^\circ=@p$.", u=u, v=v, m=m, n=n, g=g, p=p)))
    # ý b: |u+v|
    t2 = m * m + n * n + 2 * p
    d = r.dung()
    gt = can(t2) if d else r.chon([can(m * m + n * n), m + n, can(m * m + n * n - 2 * p)])
    if not d and gt == can(t2):
        gt = can(t2 + 1)
    y.append((T(r"$\left|@u+@v\right|=@k$", u=u, v=v, k=gt), d,
              T(r"$\left|@u+@v\right|^2=@m2+@n2+2\cdot @p2=@t2$ nên $\left|@u+@v\right|=@k$.", u=u, v=v, m2=m * m, n2=n * n, p2=ng(p), t2=t2, k=can(t2))))
    # ý c: |u-v|
    h2 = m * m + n * n - 2 * p
    d = r.dung()
    gt = can(h2) if d else can(h2 + r.chon([1, 2, 3]))
    y.append((T(r"$\left|@u-@v\right|=@k$", u=u, v=v, k=gt), d,
              T(r"$\left|@u-@v\right|^2=@m2+@n2-2\cdot @p2=@h2$ nên $\left|@u-@v\right|=@k$.", u=u, v=v, m2=m * m, n2=n * n, p2=ng(p), h2=h2, k=can(h2))))
    # ý d: (u + k v)·(u - v)
    k = r.so(2, 4)
    q = m * m - p + k * p - k * n * n
    d = r.dung()
    gt = q if d else q + r.chon([-2, -1, 1, 2]) * (1 if p == 0 else 1)
    y.append((T(r"$\left(@u+@k@v\right)\cdot\left(@u-@v\right)=@q$", u=u, v=v, k=k, q=gt), d,
              T(r"$\left(@u+@k@v\right)\cdot\left(@u-@v\right)=\left|@u\right|^2+@k1\,@u\cdot @v-@k\left|@v\right|^2=@m2+@k1\cdot @p2-@k\cdot @n2=@q$.",
                u=u, v=v, k=k, k1=k - 1, m2=m * m, p2=ng(p), n2=n * n, q=q)))
    de = T(r"Trong không gian, cho hai vectơ $@u$, $@v$ có $\left|@u\right|=@m$, $\left|@v\right|=@n$ và góc giữa hai vectơ bằng $@g^\circ$.", u=u, v=v, m=m, n=n, g=g)
    return DS(de, y)


# ---------------------------------------------------------------- 2H2-1-4 thực tế
@dang("2H2-1-4", muc="V", loai="tln", ten="Hợp lực của hai lực")
def hop_luc_hai(r):
    a, b = r.so(2, 30) * 5, r.so(2, 30) * 5
    g = r.chon([30, 45, 60, 90, 120, 135])
    t2 = a * a + b * b + 2 * a * b * float(COS[g])
    f = math.sqrt(t2)
    n = 1 if f < 100 else 0
    de = T(r"Hai lực $\overrightarrow{F_1}$, $\overrightarrow{F_2}$ cùng tác động vào một vật, có độ lớn lần lượt là $@a$ N và $@b$ N, góc giữa hai lực bằng $@g^\circ$. Tính độ lớn hợp lực của hai lực đó (đơn vị: N, \textit{làm tròn kết quả đến @lt}).",
           a=a, b=b, g=g, lt="hàng phần mười" if n else "hàng đơn vị")
    lg = T(r"$\left|\overrightarrow{F_1}+\overrightarrow{F_2}\right|^2=@a^2+@b^2+2\cdot @a\cdot @b\cdot\cos @g^\circ$. Suy ra $\left|\overrightarrow{F_1}+\overrightarrow{F_2}\right|\approx @f$ (N).",
           a=a, b=b, g=g, f=tp(f, n))
    return TLN(de, f, lg, n=n)


@dang("2H2-1-4", muc="V", loai="tln", ten="Hợp lực ba lực (hai lực tạo góc, lực thứ ba vuông góc)")
def hop_luc_ba(r):
    a = r.so(2, 16) * 5
    c = r.so(2, 16) * 5
    g = r.chon([60, 90, 120])
    if r.dung():
        b = a
    else:
        b = r.so(2, 16) * 5
    f2 = a * a + b * b + 2 * a * b * float(COS[g])
    f = math.sqrt(f2 + c * c)
    n = 1 if f < 100 else 0
    de = T(r"Ba lực $\overrightarrow{F_1}$, $\overrightarrow{F_2}$, $\overrightarrow{F_3}$ cùng tác động vào một vật. Hai lực $\overrightarrow{F_1}$, $\overrightarrow{F_2}$ có độ lớn lần lượt $@a$ N, $@b$ N và hợp với nhau góc $@g^\circ$; lực $\overrightarrow{F_3}$ vuông góc với mặt phẳng chứa hai lực kia và có độ lớn $@c$ N. Tính độ lớn hợp lực của ba lực (đơn vị: N, \textit{làm tròn kết quả đến @lt}).",
           a=a, b=b, c=c, g=g, lt="hàng phần mười" if n else "hàng đơn vị")
    lg = T(r"Đặt $\overrightarrow{F}=\overrightarrow{F_1}+\overrightarrow{F_2}$, ta có $\left|\overrightarrow{F}\right|^2=@a^2+@b^2+2\cdot @a\cdot @b\cdot\cos @g^\circ=@f2$.\\ Vì $\overrightarrow{F_3}\perp\overrightarrow{F}$ nên $\left|\overrightarrow{F}+\overrightarrow{F_3}\right|=\sqrt{@f2+@c^2}\approx @f$ (N).",
           a=a, b=b, c=c, g=g, f2=tp(f2), f=tp(f, n))
    return TLN(de, f, lg, n=n)


@dang("2H2-1-4", muc="H", loai="tln", ten="Công của lực kéo")
def cong_luc(r):
    F_ = r.so(4, 40) * 5
    s = r.so(2, 20) * 5
    g = r.chon([30, 45, 60])
    A_ = F_ * s * float(COS[g])
    if A_ >= 10000:
        raise Lai()
    n = 0
    de = T(r"Một người kéo một thùng hàng di chuyển thẳng một quãng đường $@s$ m bằng một lực có độ lớn $@F$ N, hướng của lực hợp với hướng chuyển động một góc $@g^\circ$. Tính công sinh bởi lực đó (đơn vị: J, \textit{làm tròn kết quả đến hàng đơn vị}).",
           s=s, F=F_, g=g)
    lg = T(r"Công của lực: $A=\overrightarrow{F}\cdot\overrightarrow{d}=\left|\overrightarrow{F}\right|\cdot\left|\overrightarrow{d}\right|\cdot\cos @g^\circ=@F\cdot @s\cdot\cos @g^\circ@xx @A$ (J).",
           F=F_, s=s, g=g, A=tp(A_, 0), xx="=" if abs(A_ - round(A_)) < 1e-9 else "\\approx")
    return TLN(de, A_, lg, n=n)


# ================================================================ BÀI 2 — TOẠ ĐỘ CỦA VÉC-TƠ
ten_dang("2H2-2-1", "Công thức lý thuyết")
ten_dang("2H2-2-2", "Tìm tọa độ điểm")
ten_dang("2H2-2-3", "Tìm tọa độ véc-tơ")
ten_dang("2H2-2-4", "Công thức toạ độ của tích vô hướng và ứng dụng")
ten_dang("2H2-2-5", "Công thức toạ độ của tích có hướng và ứng dụng")
ten_dang("2H2-2-6", "Toán thực tế áp dụng các phép toán toạ độ hoá véc-tơ")

OXYZ = r"Trong không gian $Oxyz$, "


@dang("2H2-2-1", muc="N", loai="tn", ten="Toạ độ vectơ theo i, j, k")
def toa_do_ijk(r):
    a, _ = r.vecto()
    u = r.toa_do(-9, 9)
    if sum(1 for x in u if x == 0) > 1:
        raise Lai()
    bt = to_hop(list(zip(u, I3)))
    de = OXYZ + T(r"cho $@v=@bt$. Toạ độ của vectơ $@v$ là", v=vt(a), bt=bt)
    sai = [td(-u[0], -u[1], -u[2]), td(u[0], -u[1], u[2]), td(-u[0], u[1], -u[2]), td(u[1], u[0], u[2]), td(u[0], u[2], u[1]), td(abs(u[0]), abs(u[1]), abs(u[2]))]
    lg = T(r"$@v=@bt$ nên $@v=@t$.", v=vt(a), bt=bt, t=td(u))
    return TN(de, td(u), r.tron(sai), lg)


@dang("2H2-2-1", muc="N", loai="tn", ten="Hình chiếu, điểm đối xứng qua trục/mặt toạ độ")
def hinh_chieu(r):
    M = r.diem(1)[0]
    x, y, z = r.toa_do(-9, 9, khac0=True)
    if len({abs(x), abs(y), abs(z)}) < 3:
        raise Lai()
    kieu = r.chon(["Oxy", "Oyz", "Oxz", "Ox", "Oy", "Oz"])
    TEN_TD = {"x": "hoành độ", "y": "tung độ", "z": "cao độ"}
    giu = " và ".join(TEN_TD[c] for c in kieu[1:])
    if r.dung(0.65):
        hoi = "Hình chiếu vuông góc của điểm $@M$ lên " + ("mặt phẳng $(" + kieu + ")$" if len(kieu) == 3 else "trục $" + kieu + "$") + " có toạ độ là"
        bang = {"Oxy": (x, y, 0), "Oyz": (0, y, z), "Oxz": (x, 0, z), "Ox": (x, 0, 0), "Oy": (0, y, 0), "Oz": (0, 0, z)}
        kq = bang[kieu]
        sai = [bang[k] for k in bang if k != kieu] + [(-x, -y, -z)]
        lg = "Hình chiếu vuông góc lên " + ("mặt phẳng toạ độ" if len(kieu) == 3 else "trục toạ độ") + T(r" giữ nguyên @k, các toạ độ còn lại bằng $0$. Vậy toạ độ cần tìm là $@t$.", k=giu, t=td(kq))
    else:
        hoi = "Điểm đối xứng với điểm $@M$ qua " + ("mặt phẳng $(" + kieu + ")$" if len(kieu) == 3 else "trục $" + kieu + "$") + " có toạ độ là"
        bang = {"Oxy": (x, y, -z), "Oyz": (-x, y, z), "Oxz": (x, -y, z), "Ox": (x, -y, -z), "Oy": (-x, y, -z), "Oz": (-x, -y, z)}
        kq = bang[kieu]
        sai = [bang[k] for k in bang if k != kieu] + [(-x, -y, -z)]
        lg = "Đối xứng qua " + ("mặt phẳng toạ độ" if len(kieu) == 3 else "trục toạ độ") + T(r" thì @k giữ nguyên, các toạ độ còn lại đổi dấu. Vậy toạ độ cần tìm là $@t$.", k=giu, t=td(kq))
    de = OXYZ + T("cho điểm $@M@t$. ", M=M, t=td(x, y, z)) + T(hoi, M=M, t=td(x, y, z)) + "."
    de = de.replace("là.", "là")
    return TN(de, td(kq), r.tron([td(s) for s in sai]), lg)


@dang("2H2-2-1", muc="N", loai="tn", ten="Khoảng cách từ điểm đến trục, mặt toạ độ")
def khoang_cach_truc(r):
    A = r.diem(1)[0]
    x, y, z = r.toa_do(-8, 8, khac0=True)
    k = r.chon(["Ox", "Oy", "Oz", "Oxy", "Oyz", "Oxz"])
    if len(k) == 2:
        con = {"Ox": (y, z), "Oy": (x, z), "Oz": (x, y)}[k]
        kq = can(con[0] ** 2 + con[1] ** 2)
        ten = {"Ox": "trục hoành", "Oy": "trục tung", "Oz": "trục cao"}[k]
        hoi = T(r"Khoảng cách từ điểm $@A$ đến trục $@k$ bằng", A=A, k=k)
        bien = {"Ox": "y_@A^2+z_@A^2", "Oy": "x_@A^2+z_@A^2", "Oz": "x_@A^2+y_@A^2"}[k].replace("@A", A)
        lg = T(r"$d\left(@A,@k\right)=\sqrt{@b}=\sqrt{@p^2+@q^2}=@kq$.", A=A, k=k, b=bien, p=ng(con[0]), q=ng(con[1]), kq=kq)
    else:
        v = {"Oxy": z, "Oyz": x, "Oxz": y}[k]
        kq = abs(v)
        hoi = T(r"Khoảng cách từ điểm $@A$ đến mặt phẳng $(@k)$ bằng", A=A, k=k)
        lg = T(r"$d\left(@A,(@k)\right)=\left|@v\right|=@kq$.", A=A, k=k, v=v, kq=kq)
    sai = [can(y * y + z * z), can(x * x + z * z), can(x * x + y * y), abs(x), abs(y), abs(z), can(x * x + y * y + z * z)]
    de = OXYZ + T(r"cho điểm $@A@t$. ", A=A, t=td(x, y, z)) + hoi
    return TN(de, kq, r.tron(sai), lg)


# ---------------------------------------------------------------- 2H2-2-2 tìm toạ độ điểm
@dang("2H2-2-2", muc="N", loai="tn", ten="Trung điểm đoạn thẳng")
def trung_diem(r):
    A, B, M = r.diem(3)
    a = r.toa_do(-7, 7)
    m = r.toa_do(-5, 5)
    b = tru(nhan(2, m), a)          # trung điểm nguyên — hợp mức Nhận biết
    if a == b or max(abs(x) for x in b) > 9:
        raise Lai()
    de = OXYZ + T(r"cho hai điểm $@A@a$ và $@B@b$. Toạ độ trung điểm $@M$ của đoạn thẳng $@A@B$ là", A=A, B=B, M=M, a=td(a), b=td(b))
    sai = [td(cong(a, b)), td(chia(tru(b, a), 2)), td(tru(b, a)), td(chia(tru(a, b), 2))]
    lg = T(r"$@M\left(\dfrac{@a1+@b1}{2};\dfrac{@a2+@b2}{2};\dfrac{@a3+@b3}{2}\right)$ hay $@M@m$.",
           M=M, a1=a[0], b1=ng(b[0]), a2=a[1], b2=ng(b[1]), a3=a[2], b3=ng(b[2]), m=td(m))
    return TN(de, T(r"$@M@m$", M=M, m=td(m)), [T(r"$@M@s$", M=M, s=s) for s in sai], lg, bao=False)


@dang("2H2-2-2", muc="N", loai="tn", ten="Trọng tâm tam giác")
def trong_tam(r):
    A, B, C, G = r.diem(4)
    g = r.toa_do(-5, 5)
    a = r.toa_do(-7, 7)
    b = r.toa_do(-7, 7)
    c = tru(nhan(3, g), cong(a, b))
    if max(abs(x) for x in c) > 12 or len({a, b, c}) < 3:
        raise Lai()
    de = OXYZ + T(r"cho tam giác $@A@B@C$ có $@A@a$, $@B@b$, $@C@c$. Toạ độ trọng tâm $@G$ của tam giác $@A@B@C$ là",
                  A=A, B=B, C=C, G=G, a=td(a), b=td(b), c=td(c))
    s = cong(cong(a, b), c)
    sai = [td(s), td(chia(s, 2)), td(nhan(-1, g)), td(chia(cong(a, b), 2))]
    lg = T(r"$x_@G=\dfrac{@a1+@b1+@c1}{3}=@g1$, $y_@G=\dfrac{@a2+@b2+@c2}{3}=@g2$, $z_@G=\dfrac{@a3+@b3+@c3}{3}=@g3$. Vậy $@G@g$.",
           G=G, a1=a[0], b1=ng(b[0]), c1=ng(c[0]), a2=a[1], b2=ng(b[1]), c2=ng(c[1]), a3=a[2], b3=ng(b[2]), c3=ng(c[2]),
           g1=g[0], g2=g[1], g3=g[2], g=td(g))
    return TN(de, T(r"$@G@g$", G=G, g=td(g)), [T(r"$@G@s$", G=G, s=x) for x in sai], lg, bao=False)


@dang("2H2-2-2", muc="H", loai="tn", ten="Đỉnh thứ tư của hình bình hành")
def hinh_binh_hanh(r):
    A, B, C, D = r.diem(4)
    a, b, c = r.toa_do(-6, 6), r.toa_do(-6, 6), r.toa_do(-6, 6)
    ab, ac = tru(b, a), tru(c, a)
    if ch(ab, ac) == (0, 0, 0):
        raise Lai()
    d = tru(cong(a, c), b)
    de = OXYZ + T(r"cho ba điểm $@A@a$, $@B@b$, $@C@c$. Toạ độ điểm $@D$ để tứ giác $@A@B@C@D$ là hình bình hành là",
                  A=A, B=B, C=C, D=D, a=td(a), b=td(b), c=td(c))
    sai = [tru(cong(b, c), a), tru(cong(a, b), c), cong(cong(a, b), c), tru(cong(a, b), d)]
    lg = T(r"$@A@B@C@D$ là hình bình hành $\Leftrightarrow @ad=@bc$. Ta có $@bc=@v$, suy ra $x_@D=@a1+@v1$, $y_@D=@a2+@v2$, $z_@D=@a3+@v3$. Vậy $@D@d$.",
           A=A, B=B, C=C, D=D, ad=vt(A + D), bc=vt(B + C), v=td(tru(c, b)), a1=a[0], a2=a[1], a3=a[2],
           v1=ng(c[0] - b[0]), v2=ng(c[1] - b[1]), v3=ng(c[2] - b[2]), d=td(d))
    return TN(de, T(r"$@D@d$", D=D, d=td(d)), [T(r"$@D@s$", D=D, s=td(s)) for s in sai], lg, bao=False)


@dang("2H2-2-2", muc="V", loai="tln", ten="Điểm chia đoạn thẳng theo tỉ số")
def chia_doan(r):
    A, B, M = r.diem(3)
    k = r.chon([2, 3, F(1, 2)])
    dd = r.toa_do(-3, 3)
    if dd == (0, 0, 0):
        raise Lai()
    a = r.toa_do(-6, 6)
    # M = A + k/(k+1)·AB ; chọn AB = (k+1)·dd·q để M nguyên
    q = Fraction(k).denominator
    ab = nhan((k + 1) * q, dd)
    if not nguyen(ab):
        raise Lai()
    ab = tuple(int(x) for x in ab)
    b = cong(a, ab)
    m = cong(a, nhan(k * q, dd))
    m = tuple(int(x) for x in m)
    hoi = r.chon(["tong", "tich"])
    kq = sum(m) if hoi == "tong" else m[0] * m[1] * m[2]
    if abs(kq) > 999:
        raise Lai()
    tile = T(r"@M@A=@k@M@B", M=M, A=A, B=B, k=("" if k == 1 else L(k) if not isinstance(k, Fraction) else "\\dfrac{1}{2}"))
    de = OXYZ + T(r"cho hai điểm $@A@a$, $@B@b$. Điểm $@M(x;y;z)$ thuộc đoạn thẳng $@A@B$ sao cho $@tl$. Tính $@h$.",
                  A=A, B=B, M=M, a=td(a), b=td(b), tl=tile, h="x+y+z" if hoi == "tong" else "x\\cdot y\\cdot z")
    lg = T(r"Vì $@M$ thuộc đoạn $@A@B$ và $@tl$ nên $@am=@k2@ab$, với $@ab=@vab$.\\ Suy ra $@M@m$. Vậy $@h=@kq$.",
           M=M, A=A, B=B, tl=tile, am=vt(A + M), k2=L(Fraction(k) / (Fraction(k) + 1)), ab=vt(A + B), vab=td(ab), m=td(m),
           h="x+y+z" if hoi == "tong" else "x\\cdot y\\cdot z", kq=kq)
    return TLN(de, kq, lg)


@dang("2H2-2-2", muc="H", loai="tln", ten="Điểm trên trục cách đều hai điểm")
def cach_deu_truc(r):
    A, B, M = r.diem(3)
    a, b = r.toa_do(-6, 6), r.toa_do(-6, 6)
    i = r.so(0, 2)
    if a[i] == b[i]:
        raise Lai()
    t = Fraction(bp(b) - bp(a), 2 * (b[i] - a[i]))
    try:
        dap_so(t)
    except Lai:
        raise
    truc = ["Ox", "Oy", "Oz"][i]
    m = [0, 0, 0]
    m[i] = t
    bien = "xyz"[i]
    de = OXYZ + T(r"cho hai điểm $@A@a$ và $@B@b$. Điểm $@M$ thuộc trục $@tr$ và cách đều hai điểm $@A$, $@B$. Tìm @tl của điểm $@M$.",
                  A=A, B=B, M=M, a=td(a), b=td(b), tr=truc, tl=["hoành độ", "tung độ", "cao độ"][i])
    mm = ["0", "0", "0"]
    mm[i] = bien
    lg = T(r"Gọi $@M(@mm)$. Ta có $@M@A^2=@M@B^2\Leftrightarrow @pa=@pb\Leftrightarrow @bien=@t$.",
           M=M, A=A, B=B, mm=";".join(mm), bien=bien,
           pa="+".join(("(" + bien + ("-" if a[j] >= 0 else "+") + str(abs(a[j])) + ")^2") if j == i else (ng(a[j]) + "^2") for j in range(3)),
           pb="+".join(("(" + bien + ("-" if b[j] >= 0 else "+") + str(abs(b[j])) + ")^2") if j == i else (ng(b[j]) + "^2") for j in range(3)),
           t=t)
    return TLN(de, t, lg)


@dang("2H2-2-2", muc="H", loai="ds", ten="Đúng/Sai: toạ độ điểm trong tam giác")
def ds_tam_giac(r):
    A, B, C, D, G, I_ = r.diem(6)
    while True:
        a, b, c = r.toa_do(-6, 6), r.toa_do(-6, 6), r.toa_do(-6, 6)
        if ch(tru(b, a), tru(c, a)) != (0, 0, 0):
            break
    y = []
    # a) vectơ AB
    ab = tru(b, a)
    d = r.dung()
    gt = ab if d else r.chon([tru(a, b), cong(a, b), (ab[0], -ab[1], ab[2])])
    if not d and gt == ab:
        gt = tru(a, b)
    y.append((T(r"$@v=@t$", v=vt(A + B), t=td(gt)), d, T(r"$@v=@t$.", v=vt(A + B), t=td(ab))))
    # b) trung điểm BC
    m = chia(cong(b, c), 2)
    d = r.dung()
    gt = m if d else chia(tru(c, b), 2)
    if not d and gt == m:
        gt = cong(m, (1, 0, 0))
    y.append((T(r"Trung điểm của đoạn thẳng $@B@C$ là $@I@t$", B=B, C=C, I=I_, t=td(gt)), d,
              T(r"Trung điểm của $@B@C$ là $@I@t$.", B=B, C=C, I=I_, t=td(m))))
    # c) trọng tâm
    g = chia(cong(cong(a, b), c), 3)
    d = r.dung()
    gt = g if d else cong(cong(a, b), c)
    y.append((T(r"Trọng tâm tam giác $@A@B@C$ là $@G@t$", A=A, B=B, C=C, G=G, t=td(gt)), d,
              T(r"Trọng tâm $@G@t$.", G=G, t=td(g))))
    # d) đỉnh D của hình bình hành ABCD
    dd = tru(cong(a, c), b)
    d = r.dung()
    gt = dd if d else tru(cong(b, c), a)
    if not d and gt == dd:
        gt = cong(dd, (0, 1, 0))
    y.append((T(r"Nếu $@A@B@C@D$ là hình bình hành thì $@D@t$", A=A, B=B, C=C, D=D, t=td(gt)), d,
              T(r"$@A@B@C@D$ là hình bình hành $\Leftrightarrow @ad=@bc$, suy ra $@D@t$.", A=A, B=B, C=C, D=D, ad=vt(A + D), bc=vt(B + C), t=td(dd))))
    de = OXYZ + T(r"cho tam giác $@A@B@C$ với $@A@a$, $@B@b$, $@C@c$.", A=A, B=B, C=C, a=td(a), b=td(b), c=td(c))
    return DS(de, y)


# ---------------------------------------------------------------- 2H2-2-3 toạ độ vectơ
@dang("2H2-2-3", muc="N", loai="tn", ten="Toạ độ vectơ AB")
def toa_do_ab(r):
    A, B = r.diem(2)
    a, b = r.toa_do(-8, 8), r.toa_do(-8, 8)
    if a == b:
        raise Lai()
    de = OXYZ + T(r"cho hai điểm $@A@a$ và $@B@b$. Toạ độ của vectơ $@v$ là", A=A, B=B, a=td(a), b=td(b), v=vt(A + B))
    kq = tru(b, a)
    sai = [tru(a, b), cong(a, b), chia(cong(a, b), 2), (kq[0], kq[1], -kq[2])]
    lg = T(r"$@v=\left(@b1-@a1;@b2-@a2;@b3-@a3\right)=@t$.", v=vt(A + B), b1=b[0], a1=ng(a[0]), b2=b[1], a2=ng(a[1]), b3=b[2], a3=ng(a[2]), t=td(kq))
    return TN(de, td(kq), [td(s) for s in sai], lg)


@dang("2H2-2-3", muc="H", loai="tn", ten="Toạ độ của tổ hợp vectơ")
def to_hop_vecto(r):
    p, q = r.vecto()
    w = r.chon(["w", "c"]) if p != "c" else "w"
    u, v = r.toa_do(-5, 5), r.toa_do(-5, 5)
    m, n = r.so(-3, 3, khac0=True), r.so(-3, 3, khac0=True)
    kq = cong(nhan(m, u), nhan(n, v))
    bt = to_hop([(m, vt(p)), (n, vt(q))])
    de = OXYZ + T(r"cho hai vectơ $@p=@u$ và $@q=@v$. Toạ độ của vectơ $@w=@bt$ là", p=vt(p), q=vt(q), u=td(u), v=td(v), w=vt(w), bt=bt)
    sai = [cong(nhan(m, u), nhan(-n, v)), cong(nhan(n, u), nhan(m, v)), cong(u, v), cong(nhan(m, u), v), nhan(-1, kq)]
    lg = T(r"$@w=@bt=@t$.", w=vt(w), bt=bt, t=td(kq))
    return TN(de, td(kq), r.tron([td(s) for s in sai]), lg)


@dang("2H2-2-3", muc="H", loai="tln", ten="Toạ độ vectơ AM với M chia đoạn BC")
def vecto_am(r):
    A, B, C, M = r.diem(4)
    k = r.chon([1, 2, 3])
    w = r.toa_do(-3, 3)
    if w == (0, 0, 0):
        raise Lai()
    am = r.toa_do(-5, 5)
    ab = tru(am, nhan(k, w))
    ac = cong(am, w)
    if max(abs(x) for x in ab + ac) > 12:
        raise Lai()
    dau = r.chon([(1, 1, 1), (1, 1, -1), (1, -1, 1), (2, 1, -1)])
    kq = vh(dau, am)
    bt = to_hop(list(zip(dau, ["a", "b", "c"])))
    tl = T(r"@B@M=@k@M@C", B=B, M=M, C=C, k="" if k == 1 else k)
    de = OXYZ + T(r"cho ba điểm $@A$, $@B$, $@C$ thoả mãn $@ab=@vab$, $@ac=@vac$. Điểm $@M$ thuộc đoạn thẳng $@B@C$ sao cho $@tl$. Gọi $(a;b;c)$ là toạ độ của vectơ $@am$. Tính $@bt$.",
                  A=A, B=B, C=C, M=M, ab=vt(A + B), vab=td(ab), ac=vt(A + C), vac=td(ac), tl=tl, am=vt(A + M), bt=bt)
    lg = T(r"Vì $@M$ thuộc đoạn $@B@C$ và $@tl$ nên $@bm=@f@bc$. Suy ra $@am=@ab+@f\left(@ac-@ab\right)=@vam$.\\ Vậy $@bt=@kq$.",
           M=M, B=B, C=C, tl=tl, bm=vt(B + M), f=L(F(k, k + 1)), bc=vt(B + C), am=vt(A + M), ab=vt(A + B), ac=vt(A + C), vam=td(am), bt=bt, kq=kq)
    return TLN(de, kq, lg)


@dang("2H2-2-3", muc="H", loai="ds", ten="Đúng/Sai: phép toán toạ độ vectơ")
def ds_vecto(r):
    p, q = r.vecto()
    u, v = r.toa_do(-5, 5), r.toa_do(-5, 5)
    if u == (0, 0, 0) or v == (0, 0, 0):
        raise Lai()
    P, Q = vt(p), vt(q)
    y = []
    s = cong(u, v)
    d = r.dung()
    gt = s if d else tru(u, v)
    if not d and gt == s:
        gt = cong(s, (1, 0, 0))
    y.append((T(r"$@P+@Q=@t$", P=P, Q=Q, t=td(gt)), d, T(r"$@P+@Q=@t$.", P=P, Q=Q, t=td(s))))
    m = r.so(2, 3)
    s2 = tru(nhan(m, u), v)
    d = r.dung()
    gt = s2 if d else tru(nhan(m, u), nhan(-1, v))
    if not d and gt == s2:
        gt = cong(s2, (0, 0, 1))
    y.append((T(r"$@m@P-@Q=@t$", m=m, P=P, Q=Q, t=td(gt)), d, T(r"$@m@P-@Q=@t$.", m=m, P=P, Q=Q, t=td(s2))))
    d = r.dung()
    gt = dai(u) if d else can(abs(u[0]) + abs(u[1]) + abs(u[2])) if can(abs(u[0]) + abs(u[1]) + abs(u[2])) != dai(u) else can(bp(u) + 1)
    y.append((T(r"$\left|@P\right|=@k$", P=P, k=gt), d, T(r"$\left|@P\right|=\sqrt{@a^2+@b^2+@c^2}=@k$.", P=P, a=ng(u[0]), b=ng(u[1]), c=ng(u[2]), k=dai(u))))
    k = r.so(-3, 3, khac0=True)
    w = nhan(k, u) if r.dung() else cong(nhan(k, u), (1, 0, 0))
    cp = ch(u, w) == (0, 0, 0)
    if cp and w != nhan(k, u):
        raise Lai()
    W = vt("w")
    y.append((T(r"Vectơ $@W=@t$ cùng phương với vectơ $@P$", W=W, t=td(w), P=P), cp,
              (T(r"$@W=@k@P$ nên hai vectơ cùng phương.", W=W, k=k, P=P) if cp else T(r"Các toạ độ của $@W$ và $@P$ không tỉ lệ nên hai vectơ không cùng phương.", W=W, P=P))))
    de = OXYZ + T(r"cho hai vectơ $@P=@u$ và $@Q=@v$.", P=P, Q=Q, u=td(u), v=td(v))
    return DS(de, y)


# ---------------------------------------------------------------- 2H2-2-4 tích vô hướng toạ độ
@dang("2H2-2-4", muc="N", loai="tn", ten="Độ dài vectơ")
def do_dai(r):
    a, _ = r.vecto()
    u = r.toa_do(-6, 6)
    if sum(1 for x in u if x == 0) > 1:
        raise Lai()
    kq = dai(u)
    sai = [can(abs(u[0]) + abs(u[1]) + abs(u[2])), abs(u[0] + u[1] + u[2]), bp(u), can(abs(bp(u) - 2 * u[0] * u[0])), can(bp(u) + 2)]
    de = OXYZ + T(r"cho vectơ $@v=@t$. Độ dài của vectơ $@v$ bằng", v=vt(a), t=td(u))
    lg = T(r"$\left|@v\right|=\sqrt{@a^2+@b^2+@c^2}=@k$.", v=vt(a), a=ng(u[0]), b=ng(u[1]), c=ng(u[2]), k=kq)
    return TN(de, kq, r.tron(sai), lg)


@dang("2H2-2-4", muc="N", loai="tn", ten="Tích vô hướng theo toạ độ")
def tich_vo_huong_td(r):
    p, q = r.vecto()
    u, v = r.toa_do(-6, 6), r.toa_do(-6, 6)
    kq = vh(u, v)
    sai = [u[0] * v[0] + u[1] * v[1] - u[2] * v[2], -kq, sum(u) + sum(v), u[0] * v[1] + u[1] * v[2] + u[2] * v[0], kq + 2]
    de = OXYZ + T(r"cho hai vectơ $@p=@u$ và $@q=@v$. Tích vô hướng $@p\cdot @q$ bằng", p=vt(p), q=vt(q), u=td(u), v=td(v))
    lg = T(r"$@p\cdot @q=@a\cdot @d+@b\cdot @e+@c\cdot @f=@k$.", p=vt(p), q=vt(q), a=u[0], d=ng(v[0]), b=ng(u[1]), e=ng(v[1]), c=ng(u[2]), f=ng(v[2]), k=kq)
    return TN(de, kq, r.tron(sai), lg)


# cặp vectơ có góc đẹp; xoay bằng hoán vị toạ độ + đổi dấu cùng lúc (giữ nguyên góc)
CAP_GOC = [((1, 1, 0), (0, 1, 1), 60), ((1, 0, 0), (1, 1, 0), 45), ((1, 1, 0), (-1, 0, 1), 120),
           ((1, 0, 0), (0, 1, 0), 90), ((1, 0, 0), (-1, 1, 0), 135), ((1, 2, 2), (2, 1, -2), 90),
           ((2, 1, -2), (0, 3, -3), 45), ((1, -1, 0), (1, 0, -1), 60), ((1, 2, 2), (-2, -1, -2), None)]


@dang("2H2-2-4", muc="H", loai="tn", ten="Góc giữa hai vectơ theo toạ độ")
def goc_hai_vecto(r):
    p, q = r.vecto()
    u0, v0, g = r.chon([c for c in CAP_GOC if c[2]])
    hv = r.tron([0, 1, 2])
    dau = [r.chon([1, -1]) for _ in range(3)]
    k1, k2 = r.so(1, 3), r.so(1, 3)
    u = tuple(k1 * dau[i] * u0[hv[i]] for i in range(3))
    v = tuple(k2 * dau[i] * v0[hv[i]] for i in range(3))
    c = Fraction(vh(u, v)) / (dai(u) * dai(v)) if not isinstance(dai(u) * dai(v), Can) else (vh(u, v) / (dai(u) * dai(v)))
    de = OXYZ + T(r"cho hai vectơ $@p=@u$ và $@q=@v$. Góc giữa hai vectơ $@p$ và $@q$ bằng", p=vt(p), q=vt(q), u=td(u), v=td(v))
    sai = [x for x in [30, 45, 60, 90, 120, 135, 150] if x != g]
    lg = T(r"$\cos\left(@p,@q\right)=\dfrac{@p\cdot @q}{\left|@p\right|\cdot\left|@q\right|}=\dfrac{@t}{@m\cdot @n}=@c$. Suy ra $\left(@p,@q\right)=@g^\circ$.",
           p=vt(p), q=vt(q), t=vh(u, v), m=dai(u), n=dai(v), c=c, g=g)
    gan = [x for x in sai if x in (180 - g, 90 if g != 90 else 60, g + 15 if g + 15 <= 150 else g - 15)]
    return TN(de, "$" + str(g) + r"^\circ$", ["$" + str(x) + r"^\circ$" for x in gan + r.tron(sai)], lg, bao=False)


@dang("2H2-2-4", muc="H", loai="tln", ten="Tìm tham số để hai vectơ vuông góc")
def tim_m_vuong_goc(r):
    p, q = r.chon([("a", "b"), ("u", "v")])      # tránh trùng tên với tham số m
    u = r.toa_do(-5, 5)
    v = list(r.toa_do(-5, 5))
    i = r.so(0, 2)
    if u[i] == 0:
        raise Lai()
    # u·v = 0, v[i] = m: m = -(Σ_{j≠i} u_j v_j)/u_i
    s = sum(u[j] * v[j] for j in range(3) if j != i)
    m = Fraction(-s, u[i])
    dap_so(m)
    vv = [L(x) for x in v]
    vv[i] = "m"
    de = OXYZ + T(r"cho hai vectơ $@p=@u$ và $@q=(@v)$. Tìm $m$ để hai vectơ $@p$ và $@q$ vuông góc với nhau.", p=vt(p), q=vt(q), u=td(u), v=";".join(vv))
    hang = [(T(r"@a\cdot @b", a=u[j], b=ng(v[j])) if j != i else (L(u[i]) + "m")) for j in range(3)]
    lg = T(r"$@p\perp @q\Leftrightarrow @p\cdot @q=0\Leftrightarrow @bt=0\Leftrightarrow m=@m$.", p=vt(p), q=vt(q), bt="+".join(hang).replace("+-", "-"), m=m)
    return TLN(de, m, lg)


@dang("2H2-2-4", muc="V", loai="tln", ten="Số đo góc của tam giác (làm tròn)")
def goc_tam_giac(r):
    A, B, C = r.diem(3)
    a, b, c = r.toa_do(-5, 5), r.toa_do(-5, 5), r.toa_do(-5, 5)
    ba, bc = tru(a, b), tru(c, b)
    if ch(ba, bc) == (0, 0, 0) or bp(ba) == 0 or bp(bc) == 0:
        raise Lai()
    cs = vh(ba, bc) / math.sqrt(bp(ba) * bp(bc))
    g = math.degrees(math.acos(cs))
    n = 1 if g < 100 else 0
    de = OXYZ + T(r"cho tam giác $@A@B@C$ có $@A@a$, $@B@b$, $@C@c$. Tính số đo góc $\widehat{@A@B@C}$ (đơn vị: độ, \textit{làm tròn kết quả đến @lt}).",
                  A=A, B=B, C=C, a=td(a), b=td(b), c=td(c), lt="hàng phần mười" if n else "hàng đơn vị")
    lg = T(r"$@x=@vx$, $@y=@vy$. $\cos\widehat{@A@B@C}=\dfrac{@x\cdot @y}{\left|@x\right|\cdot\left|@y\right|}=\dfrac{@t}{@m\cdot @k}$. Suy ra $\widehat{@A@B@C}\approx @g^\circ$.",
           x=vt(B + A), y=vt(B + C), vx=td(ba), vy=td(bc), A=A, B=B, C=C, t=vh(ba, bc), m=dai(ba), k=dai(bc), g=tp(g, n))
    return TLN(de, g, lg, n=n)


@dang("2H2-2-4", muc="H", loai="ds", ten="Đúng/Sai: tích vô hướng, độ dài, góc")
def ds_tvh_td(r):
    p, q = r.vecto()
    u, v = r.toa_do(-4, 4), r.toa_do(-4, 4)
    if bp(u) == 0 or bp(v) == 0:
        raise Lai()
    P, Q = vt(p), vt(q)
    y = []
    t = vh(u, v)
    d = r.dung()
    gt = t if d else t + r.chon([-2, -1, 1, 2])
    y.append((T(r"$@P\cdot @Q=@k$", P=P, Q=Q, k=gt), d, T(r"$@P\cdot @Q=@k$.", P=P, Q=Q, k=t)))
    d = r.dung()
    gt = dai(v) if d else can(bp(v) + r.chon([1, 2, 3]))
    y.append((T(r"$\left|@Q\right|=@k$", Q=Q, k=gt), d, T(r"$\left|@Q\right|=@k$.", Q=Q, k=dai(v))))
    cs = t / (dai(u) * dai(v)) if isinstance(dai(u) * dai(v), Can) else Fraction(t) / (dai(u) * dai(v))
    d = r.dung()
    gt = cs if d else -cs if t != 0 else F(1, 2)
    y.append((T(r"$\cos\left(@P,@Q\right)=@k$", P=P, Q=Q, k=gt), d, T(r"$\cos\left(@P,@Q\right)=\dfrac{@t}{@m\cdot @n}=@k$.", P=P, Q=Q, t=t, m=dai(u), n=dai(v), k=cs)))
    # ý d: P ⊥ (Q + k P)?  (u·v + k|u|^2 = 0)
    k = Fraction(-t, bp(u))
    W = vt("w")
    if k.denominator == 1 and k != 0 and r.dung():
        w = cong(v, nhan(int(k), u))
        dd = True
    else:
        kk = r.so(1, 3)
        w = cong(v, nhan(kk, u))
        dd = vh(u, w) == 0
    y.append((T(r"Vectơ $@P$ vuông góc với vectơ $@W=@t$", P=P, W=W, t=td(w)), dd,
              T(r"$@P\cdot @W=@k$ nên hai vectơ @x.", P=P, W=W, k=vh(u, w), x="vuông góc" if dd else "không vuông góc")))
    de = OXYZ + T(r"cho hai vectơ $@P=@u$ và $@Q=@v$.", P=P, Q=Q, u=td(u), v=td(v))
    return DS(de, y)


# ---------------------------------------------------------------- 2H2-2-5 tích có hướng
@dang("2H2-2-5", muc="N", loai="tn", ten="Toạ độ tích có hướng")
def tich_co_huong(r):
    p, q = r.vecto()
    u, v = r.toa_do(-4, 4), r.toa_do(-4, 4)
    w = ch(u, v)
    if w == (0, 0, 0):
        raise Lai()
    sai = [(w[0], -w[1], w[2]), nhan(-1, w), (u[1] * v[2] + u[2] * v[1], u[2] * v[0] + u[0] * v[2], u[0] * v[1] + u[1] * v[0]), (w[1], w[0], w[2])]
    de = OXYZ + T(r"cho hai vectơ $@p=@u$ và $@q=@v$. Toạ độ của vectơ $\left[@p,@q\right]$ là", p=vt(p), q=vt(q), u=td(u), v=td(v))
    lg = T(r"$\left[@p,@q\right]=\left(\begin{vmatrix}@u2&@u3\\@v2&@v3\end{vmatrix};\begin{vmatrix}@u3&@u1\\@v3&@v1\end{vmatrix};\begin{vmatrix}@u1&@u2\\@v1&@v2\end{vmatrix}\right)=@t$.",
           p=vt(p), q=vt(q), u1=u[0], u2=u[1], u3=u[2], v1=v[0], v2=v[1], v3=v[2], t=td(w))
    return TN(de, td(w), [td(s) for s in sai], lg)


@dang("2H2-2-5", muc="H", loai="tln", ten="Diện tích tam giác")
def dien_tich(r):
    A, B, C = r.diem(3)
    a, b, c = r.toa_do(-4, 4), r.toa_do(-4, 4), r.toa_do(-4, 4)
    w = ch(tru(b, a), tru(c, a))
    if w == (0, 0, 0):
        raise Lai()
    s = math.sqrt(bp(w)) / 2
    sc = can(bp(w)) / 2
    n = None if isinstance(sc, Fraction) and (sc * 10).denominator == 1 else (1 if s < 100 else 0)
    lt = "" if n is None else T(r" (\textit{làm tròn kết quả đến @x})", x="hàng phần mười" if n else "hàng đơn vị")
    de = OXYZ + T(r"cho ba điểm $@A@a$, $@B@b$, $@C@c$. Tính diện tích tam giác $@A@B@C$@lt.", A=A, B=B, C=C, a=td(a), b=td(b), c=td(c), lt=lt)
    lg = T(r"$@x=@vx$, $@y=@vy$, $\left[@x,@y\right]=@w$.\\ $S_{@A@B@C}=\dfrac{1}{2}\left|\left[@x,@y\right]\right|=\dfrac{1}{2}\sqrt{@bw}@kq$.",
           x=vt(A + B), y=vt(A + C), vx=td(tru(b, a)), vy=td(tru(c, a)), w=td(w), A=A, B=B, C=C, bw=bp(w),
           kq=("=" + L(sc)) if n is None else ("\\approx " + tp(s, n)))
    return TLN(de, s if n is not None else sc, lg, n=n)


@dang("2H2-2-5", muc="V", loai="tln", ten="Thể tích tứ diện")
def the_tich(r):
    A, B, C, D = r.diem(4)
    a, b, c, d = (r.toa_do(-4, 4) for _ in range(4))
    ab, ac, ad = tru(b, a), tru(c, a), tru(d, a)
    t = vh(ch(ab, ac), ad)
    if t == 0:
        raise Lai()
    V = Fraction(abs(t), 6)
    n = None if (V * 10).denominator == 1 else 1
    lt = "" if n is None else r" (\textit{làm tròn kết quả đến hàng phần mười})"
    de = OXYZ + T(r"cho bốn điểm $@A@a$, $@B@b$, $@C@c$, $@D@d$. Tính thể tích khối tứ diện $@A@B@C@D$@lt.",
                  A=A, B=B, C=C, D=D, a=td(a), b=td(b), c=td(c), d=td(d), lt=lt)
    lg = T(r"$\left[@x,@y\right]=@w$, $@z=@vz$, $\left[@x,@y\right]\cdot @z=@t$.\\ $V=\dfrac{1}{6}\left|\left[@x,@y\right]\cdot @z\right|=@kq$.",
           x=vt(A + B), y=vt(A + C), z=vt(A + D), w=td(ch(ab, ac)), vz=td(ad), t=t, kq=(L(V) if n is None else L(V) + "\\approx " + tp(V, 1)))
    return TLN(de, V, lg, n=n)


# ---------------------------------------------------------------- 2H2-2-6 thực tế
@dang("2H2-2-6", muc="V", loai="tln", ten="Máy bay bay thẳng đều — vị trí sau t phút")
def may_bay(r):
    a = r.toa_do(-20, 20)
    v = r.toa_do(-6, 6)
    if v == (0, 0, 0):
        raise Lai()
    a = (a[0], a[1], abs(a[2]) + 5)
    if v[2] < -1:
        v = (v[0], v[1], -v[2])
    b = cong(a, v)
    k = r.so(2, 5)
    c = cong(b, nhan(k, v))
    kq = sum(c)
    if abs(kq) > 999 or c[2] <= 0:
        raise Lai()
    de = T(r"Trong không gian với hệ trục toạ độ $Oxyz$ (đơn vị: km), một máy bay đang ở vị trí $A@a$ và sau $1$ phút thì ở vị trí $B@b$. Giả sử máy bay giữ nguyên hướng và vận tốc bay. Sau $@k$ phút tiếp theo, máy bay ở vị trí $C(x;y;z)$. Tính $x+y+z$.",
           a=td(a), b=td(b), k=k)
    lg = T(r"Máy bay chuyển động thẳng đều nên $\overrightarrow{BC}=@k\overrightarrow{AB}$, với $\overrightarrow{AB}=@v$.\\ Suy ra $C=@b+@k\cdot @v$, tức $C@c$. Vậy $x+y+z=@kq$.",
           k=k, v=td(v), b=td(b), c=td(c), kq=kq)
    return TLN(de, kq, lg)


@dang("2H2-2-6", muc="V", loai="tln", ten="Khoảng cách trong căn phòng (gắn hệ trục)")
def can_phong(r):
    d = r.so(4, 12)
    w = r.so(3, 10)
    h = r.chon([3, F(7, 2), 4, F(9, 2), 5])
    kieu = r.so(0, 1)
    if kieu == 0:
        # đèn treo cách trần 0,5 m tại tâm trần; camera ở góc sàn đối diện gốc
        den = (F(d, 2), F(w, 2), Fraction(h) - F(1, 2))
        cam = (d, w, 0)
        de = T(r"Một căn phòng dạng hình hộp chữ nhật dài $@d$ m, rộng $@w$ m, cao $@h$ m. Chọn hệ trục $Oxyz$ có gốc $O$ là một góc sàn, các trục $Ox$, $Oy$, $Oz$ lần lượt theo chiều dài, chiều rộng, chiều cao của phòng. Một bóng đèn treo thẳng phía dưới tâm trần nhà và cách trần $0{,}5$ m. Một con kiến ở góc sàn đối diện với góc $O$. Tính khoảng cách từ con kiến đến bóng đèn (đơn vị: m, \textit{làm tròn kết quả đến hàng phần mười}).",
               d=d, w=w, h=tp(h))
        lg = T(r"Bóng đèn ở vị trí $D@den$, con kiến ở vị trí $K@cam$.\\ $DK=\sqrt{@a^2+@b^2+@c^2}\approx @kq$ (m).",
               den=td(den), cam=td(cam), a=ng(cam[0] - den[0]), b=ng(cam[1] - den[1]), c=ng(cam[2] - den[2]), kq=tp(math.sqrt(float(bp(tru(cam, den)))), 1))
    else:
        den = (d, F(w, 2), h)
        cam = (0, 0, Fraction(h) - 1)
        de = T(r"Một căn phòng dạng hình hộp chữ nhật dài $@d$ m, rộng $@w$ m, cao $@h$ m. Chọn hệ trục $Oxyz$ có gốc $O$ là một góc sàn, các trục $Ox$, $Oy$, $Oz$ lần lượt theo chiều dài, chiều rộng, chiều cao của phòng. Một camera gắn trên cạnh tường thẳng đứng qua $O$, cách trần $1$ m; một cảm biến gắn ở trung điểm mép trần của bức tường đối diện (bức tường có hoành độ bằng $@d$). Tính khoảng cách giữa camera và cảm biến (đơn vị: m, \textit{làm tròn kết quả đến hàng phần mười}).",
               d=d, w=w, h=tp(h))
        lg = T(r"Camera ở $M@cam$, cảm biến ở $N@den$.\\ $MN=\sqrt{@a^2+@b^2+@c^2}\approx @kq$ (m).",
               cam=td(cam), den=td(den), a=ng(den[0] - cam[0]), b=ng(den[1] - cam[1]), c=ng(den[2] - cam[2]), kq=tp(math.sqrt(float(bp(tru(cam, den)))), 1))
    kq = math.sqrt(float(bp(tru(cam, den))))
    return TLN(de, kq, lg, n=1)


@dang("2H2-2-6", muc="V", loai="tln", ten="Khoảng cách giữa hai flycam")
def flycam(r):
    a = r.toa_do(-30, 30)
    b = r.toa_do(-30, 30)
    a = (a[0], a[1], abs(a[2]) + 10)
    b = (b[0], b[1], abs(b[2]) + 10)
    dd = math.sqrt(bp(tru(a, b)))
    if dd < 5:
        raise Lai()
    n = 1 if dd < 100 else 0
    de = T(r"Trong không gian với hệ trục toạ độ $Oxyz$ (đơn vị trên mỗi trục là mét), hai chiếc flycam đang bay ở các vị trí $A@a$ và $B@b$. Tính khoảng cách giữa hai flycam (đơn vị: m, \textit{làm tròn kết quả đến @lt}).",
           a=td(a), b=td(b), lt="hàng phần mười" if n else "hàng đơn vị")
    lg = T(r"$AB=\sqrt{@x^2+@y^2+@z^2}=\sqrt{@s}\approx @kq$ (m).", x=ng(b[0] - a[0]), y=ng(b[1] - a[1]), z=ng(b[2] - a[2]), s=bp(tru(a, b)), kq=tp(dd, n))
    return TLN(de, dd, lg, n=n)


@dang("2H2-2-6", muc="V", loai="ds", ten="Đúng/Sai: hai máy bay bay thẳng đều")
def ds_may_bay(r):
    a = r.toa_do(-10, 10)
    a = (a[0], a[1], abs(a[2]) + 3)
    v = r.toa_do(-4, 4)
    if v == (0, 0, 0):
        raise Lai()
    b = cong(a, nhan(2, v))
    y = []
    d = r.dung()
    gt = nhan(2, v) if d else v
    y.append((T(r"$\overrightarrow{AB}=@t$", t=td(gt)), d, T(r"$\overrightarrow{AB}=@t$.", t=td(nhan(2, v)))))
    vt_ = dai(v)
    d = r.dung()
    gt = vt_ if d else dai(nhan(2, v))
    if not d and gt == vt_:
        gt = can(bp(v) + 1)
    y.append((T(r"Quãng đường máy bay bay được trong $1$ phút là $@k$ km", k=gt), d,
              T(r"Trong $2$ phút máy bay đi được $AB=@ab$ km nên mỗi phút đi được $@k$ km.", ab=dai(nhan(2, v)), k=vt_)))
    k = r.so(1, 4)
    c = cong(b, nhan(k, v))
    d = r.dung()
    gt = c if d else cong(b, nhan(k, nhan(2, v)))
    if c[2] <= 0 or gt[2] <= 0:
        raise Lai()
    y.append((T(r"Sau $@k$ phút kể từ lúc ở $B$, máy bay ở vị trí $@t$", k=k, t=td(gt)), d,
              T(r"Vị trí sau $@k$ phút là $B+@k\cdot @v=@t$.", k=k, v=td(v), t=td(c))))
    # độ cao lớn nhất trong 5 phút đầu: z tăng nếu v[2]>0
    z5 = a[2] + 5 * v[2]
    cao = v[2] > 0
    y.append((T(r"Độ cao của máy bay tăng dần trong suốt quá trình bay"), cao,
              T(r"Cao độ thay đổi $@z$ km mỗi phút nên độ cao @x.", z=v[2], x="tăng dần" if cao else ("giảm dần" if v[2] < 0 else "không đổi"))))
    de = T(r"Trong không gian $Oxyz$ (đơn vị: km), một máy bay bay thẳng đều, tại thời điểm ban đầu ở vị trí $A@a$ và sau $2$ phút ở vị trí $B@b$.",
           a=td(a), b=td(b))
    return DS(de, y)
