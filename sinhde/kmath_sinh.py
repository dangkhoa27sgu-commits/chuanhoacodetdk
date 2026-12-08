# -*- coding: utf-8 -*-
"""kmath_sinh — lõi sinh câu hỏi theo dạng toán cho KMath (chạy bằng Pyodide trong trình duyệt).

Mỗi dạng toán là một hoặc nhiều hàm Python gắn @dang("2H2-1-3", muc="H", loai="tn").
Hàm nhận bộ ngẫu nhiên R (theo seed) và trả về TN(...), DS(...) hoặc TLN(...).
Hàm muốn bỏ bộ số đang bốc thì raise Lai() — bộ máy tự bốc lại với seed khác.
"""
import json
import math
import random
import re
from fractions import Fraction
from decimal import Decimal, ROUND_HALF_UP

# ====================================================================== số chính xác


class Lai(Exception):
    """Bộ số không đẹp — bốc lại."""


def _khong_chinh_phuong(n):
    """n = k^2 * m (m không chứa thừa số chính phương) → (k, m)."""
    n = int(n)
    k, m, p = 1, n, 2
    while p * p <= m:
        while m % (p * p) == 0:
            m //= p * p
            k *= p
        p += 1
    return k, m


class Can:
    """Số dạng c·√r (c hữu tỉ, r nguyên dương không chính phương)."""
    __slots__ = ("c", "r")

    def __new__(cls, c, r):
        c = Fraction(c)
        r = int(r)
        if r < 0:
            raise ValueError("căn số âm")
        k, m = _khong_chinh_phuong(r)
        c = c * k
        if m == 1 or c == 0:
            return c
        o = object.__new__(cls)
        o.c, o.r = c, m
        return o

    def __float__(self):
        return float(self.c) * math.sqrt(self.r)

    def __neg__(self):
        return Can(-self.c, self.r)

    def __mul__(self, o):
        if isinstance(o, Can):
            return Can(self.c * o.c, self.r * o.r)
        if isinstance(o, (int, Fraction)):
            return Can(self.c * o, self.r)
        return float(self) * o

    __rmul__ = __mul__

    def __truediv__(self, o):
        if isinstance(o, Can):
            # c1√r1 / (c2√r2) = c1/(c2 r2) · √(r1 r2)
            return Can(self.c / (o.c * o.r), self.r * o.r)
        if isinstance(o, (int, Fraction)):
            return Can(self.c / o, self.r)
        return float(self) / o

    def __rtruediv__(self, o):
        # o / (c√r) = o/(c r) · √r
        if isinstance(o, (int, Fraction)):
            return Can(Fraction(o) / (self.c * self.r), self.r)
        return o / float(self)

    def __pow__(self, n):
        n = int(n)
        if n == 2:
            return self.c * self.c * self.r
        kq = Fraction(1)
        for _ in range(n):
            kq = kq * self
        return kq

    def __eq__(self, o):
        return isinstance(o, Can) and self.c == o.c and self.r == o.r

    def __hash__(self):
        return hash((self.c, self.r))

    def __repr__(self):
        return "Can(%s,%s)" % (self.c, self.r)


def can(x):
    """√x chính xác: số chính phương → hữu tỉ, còn lại → Can."""
    x = Fraction(x)
    if x < 0:
        raise ValueError("căn số âm")
    # √(p/q) = √(p q) / q
    return Can(Fraction(1, x.denominator), x.numerator * x.denominator)


def F(p, q=1):
    return Fraction(p, q)


COS = {0: F(1), 30: Can(F(1, 2), 3), 45: Can(F(1, 2), 2), 60: F(1, 2), 90: F(0), 120: F(-1, 2),
       135: Can(F(-1, 2), 2), 150: Can(F(-1, 2), 3), 180: F(-1)}
SIN = {0: F(0), 30: F(1, 2), 45: Can(F(1, 2), 2), 60: Can(F(1, 2), 3), 90: F(1), 120: Can(F(1, 2), 3),
       135: Can(F(1, 2), 2), 150: F(1, 2), 180: F(0)}


def gia_tri(x):
    return float(x)


# ====================================================================== định dạng LaTeX

def _hut(x):
    """Chuẩn hoá: Fraction mẫu 1 → int; float nguyên → int."""
    if isinstance(x, bool):
        return int(x)
    if isinstance(x, Fraction) and x.denominator == 1:
        return int(x.numerator)
    if isinstance(x, float) and x.is_integer() and abs(x) < 1e15:
        return int(x)
    return x


def L(x):
    """Số → LaTeX: 5, -\\dfrac{3}{4}, 2\\sqrt{3}, \\dfrac{\\sqrt{2}}{2}, 6{,}25."""
    x = _hut(x)
    if isinstance(x, str):
        return x
    if isinstance(x, int):
        return str(x)
    if isinstance(x, Fraction):
        dau = "-" if x < 0 else ""
        return "%s\\dfrac{%d}{%d}" % (dau, abs(x.numerator), x.denominator)
    if isinstance(x, Can):
        c = x.c
        dau = "-" if c < 0 else ""
        c = abs(c)
        p, q = c.numerator, c.denominator
        tu = ("" if p == 1 else str(p)) + "\\sqrt{%d}" % x.r
        if q == 1:
            return dau + tu
        return "%s\\dfrac{%s}{%d}" % (dau, tu, q)
    if isinstance(x, float):
        return tp(x)
    return str(x)


def tp(x, n=None):
    """Số thập phân kiểu Việt Nam: 6{,}25 (n = số chữ số sau dấu phẩy, làm tròn nửa lên)."""
    x = float(x)
    if n is None:
        s = ("%.10f" % x).rstrip("0").rstrip(".")
    else:
        d = Decimal(repr(x)).quantize(Decimal(1) if n == 0 else Decimal("1." + "0" * n), rounding=ROUND_HALF_UP)
        s = format(d, "f")
    if s in ("-0", "-0.0", "-0.00"):
        s = s[1:]
    return s.replace(".", "{,}")


def lam_tron(x, n):
    """Làm tròn như tp nhưng trả về float."""
    d = Decimal(repr(float(x))).quantize(Decimal(1) if n == 0 else Decimal("1." + "0" * n), rounding=ROUND_HALF_UP)
    return float(d)


def ng(x):
    """Số đặt trong ngoặc khi âm (dùng khi thay số vào công thức): (-3)."""
    s = L(x)
    return "(" + s + ")" if s.startswith("-") else s


def td(*v):
    """Toạ độ (1;-2;\\dfrac{1}{2})."""
    if len(v) == 1 and isinstance(v[0], (list, tuple)):
        v = v[0]
    return "(" + ";".join(L(a) for a in v) + ")"


def vt(s):
    """Vectơ \\overrightarrow{AB}."""
    return "\\overrightarrow{%s}" % s


def to_hop(ds, dau_cong_dau=False):
    """Tổ hợp tuyến tính: [(2,'\\vec i'),(-1,'\\vec j'),(0,'x')] → 2\\vec i-\\vec j.
    Hệ số 1/-1 bỏ số; hệ số 0 bỏ hạng tử."""
    ra = ""
    for c, x in ds:
        c = _hut(c)
        if c == 0:
            continue
        if isinstance(c, int) and abs(c) == 1:
            s = x
        else:
            s = L(abs(c) if not isinstance(c, Can) else Can(abs(c.c), c.r)) + x
        am = (c < 0) if not isinstance(c, Can) else (c.c < 0)
        if am:
            ra += "-" + s
        elif ra or dau_cong_dau:
            ra += "+" + s
        else:
            ra += s
    return ra or "0"


_KY = re.compile(r"@\{([A-Za-z_][A-Za-z0-9_]*)\}|@([A-Za-z_][A-Za-z0-9_]*)")


def T(mau, **kw):
    """Điền mẫu: @A, @a … thay bằng giá trị (số tự đổi sang LaTeX). Viết @A@B cho hai tên liền nhau,
    @{k}x khi ngay sau tên là chữ cái."""
    def thay(m):
        k = m.group(1) or m.group(2)
        if k not in kw:
            raise KeyError("mẫu thiếu giá trị @" + k)
        return L(kw[k])
    return _BANG_LAP.sub(r"\1", _KY.sub(thay, mau))


# "=\dfrac{2}{3}=\dfrac{2}{3}" → "=\dfrac{2}{3}" (bước tính trùng kết quả)
_BANG_LAP = re.compile(r"(?<=[=$])(-?(?:\\dfrac\{[^{}]+\}\{[^{}]+\}|\\sqrt\{\d+\}|\d+(?:\{,\}\d+)?))=\1(?![\w{\\])")


# ====================================================================== ngẫu nhiên theo seed

TEN_DIEM = list("ABCDEFGHKLMNPQRSTUVXY")   # bỏ I, J, O, W, Z (tâm, gốc, trục)
TEN_VECTO = [("a", "b"), ("u", "v"), ("m", "n"), ("p", "q")]


class R:
    def __init__(self, seed):
        self.r = random.Random(seed)

    def so(self, a, b, khac0=False, tru=()):
        """Số nguyên ngẫu nhiên trong [a; b]."""
        for _ in range(200):
            x = self.r.randint(a, b)
            if (khac0 and x == 0) or x in tru:
                continue
            return x
        raise Lai()

    def chon(self, ds):
        return self.r.choice(list(ds))

    def chon_k(self, ds, k):
        return self.r.sample(list(ds), k)

    def tron(self, ds):
        ds = list(ds)
        self.r.shuffle(ds)
        return ds

    def dung(self, p=0.5):
        return self.r.random() < p

    def diem(self, k, tru=()):
        """k tên điểm khác nhau (đổi tên điểm mỗi câu)."""
        nguon = [c for c in TEN_DIEM if c not in tru]
        return self.r.sample(nguon, k)

    def vecto(self):
        return self.r.choice(TEN_VECTO)

    def toa_do(self, a=-6, b=6, khac0=False):
        return tuple(self.so(a, b, khac0=khac0) for _ in range(3))


# ====================================================================== các loại câu

def _bao(s):
    s = str(s).strip()
    return s if "$" in s or "\\text" in s or not s else "$" + s + "$"


class Cau:
    loai = "tl"

    def __init__(self, de, loigiai=""):
        self.de = de.strip()
        self.loigiai = loigiai.strip()

    def _lg(self):
        return ("\n\t\\loigiai{\n\t\t" + self.loigiai.replace("\n", "\n\t\t") + "\n\t}") if self.loigiai else ""


class TN(Cau):
    """Trắc nghiệm 4 phương án. dung/nhieu: số hoặc chuỗi LaTeX (tự bọc $…$)."""
    loai = "tn"

    def __init__(self, de, dung, nhieu, loigiai="", bao=True):
        super().__init__(de, loigiai)
        f = (lambda v: _bao(L(v))) if bao else (lambda v: L(v))
        self.dung = f(dung)
        ds, gap = [], {self._khoa(self.dung)}
        for x in nhieu:
            s = f(x)
            k = self._khoa(s)
            if k in gap:
                continue
            gap.add(k)
            ds.append(s)
            if len(ds) == 3:
                break
        if len(ds) < 3:
            raise Lai()
        self.nhieu = ds

    @staticmethod
    def _khoa(s):
        return re.sub(r"\s+|\\left|\\right", "", s)

    def code(self, r):
        pa = [(True, self.dung)] + [(False, x) for x in self.nhieu]
        pa = r.tron(pa)
        dong = "\n".join("\t{%s%s}" % ("\\True " if d else "", s) for d, s in pa)
        self.da = "ABCD"[[d for d, _ in pa].index(True)]
        return "\t" + self.de + "\n\t\\choice\n" + dong + self._lg()


class DS(Cau):
    """Đúng/Sai 4 ý: y = [(nội dung, đúng?, giải thích ý), …]."""
    loai = "ds"

    def __init__(self, de, y, loigiai=""):
        super().__init__(de, loigiai)
        if len(y) != 4:
            raise ValueError("câu Đúng/Sai cần đúng 4 ý")
        self.y = y

    def code(self, r):
        dong = "\n".join("\t{%s%s}" % ("\\True " if d else "", nd) for nd, d, _ in self.y)
        self.da = "".join("Đ" if d else "S" for _, d, _ in self.y)
        lg = "\\begin{itemchoice}\n" + "\n".join(
            "\t\\itemch \\textbf{%s}. %s" % ("Đúng" if d else "Sai", gt) for _, d, gt in self.y) + "\n\\end{itemchoice}"
        if self.loigiai:
            lg = self.loigiai + "\n" + lg
        self.loigiai = lg
        return "\t" + self.de + "\n\t\\choiceTF\n" + dong + self._lg()


def dap_so(x, n=None):
    """Đáp số trả lời ngắn (FORM 2025): tối đa 4 ký tự kể cả dấu - và dấu phẩy, không phân số."""
    x = _hut(x)
    if n is None:
        if isinstance(x, int):
            s = str(x)
        else:
            v = float(x)
            s = ("%.6f" % v).rstrip("0").rstrip(".")
            if abs(float(s) - v) > 1e-9:
                raise Lai()
    else:
        s = tp(x, n).replace("{,}", ".")
    s = s.replace(".", ",")
    if s in ("-0", "-0,0"):
        s = "0"
    if len(s) > 4:
        raise Lai()
    return s


class TLN(Cau):
    """Trả lời ngắn: dap là số (n = số chữ số thập phân khi làm tròn)."""
    loai = "tln"

    def __init__(self, de, dap, loigiai="", n=None):
        super().__init__(de, loigiai)
        self.s = dap_so(dap, n)

    def code(self, r):
        self.da = self.s
        return "\t" + self.de + "\n\t\\par\\shortans[oly]{$" + self.s.replace(",", "{,}") + "$}" + self._lg()


class TL(Cau):
    loai = "tl"

    def code(self, r):
        self.da = ""
        return "\t" + self.de + self._lg()


# ====================================================================== đăng ký dạng

DANG = {}      # khoa → {"ten": str, "ham": [ (fn, muc, loai, ten_cach) ]}
TEN_DANG = {}


def ten_dang(khoa, ten):
    TEN_DANG[khoa] = ten


def dang(khoa, muc="H", loai="tn", ten=""):
    """@dang("2H2-1-3", muc="H", loai="tn", ten="…") — gắn hàm sinh vào dạng toán."""
    def boc(fn):
        DANG.setdefault(khoa, [])
        DANG[khoa].append({"fn": fn, "muc": muc, "loai": loai, "ten": ten or (fn.__doc__ or fn.__name__).strip().split("\n")[0]})
        return fn
    return boc


def _ma_id(khoa, muc):
    # 2H2-1-3 + H → %[2H2H1-3]
    c, b, d = khoa.split("-")
    return "%s%s%s-%s" % (c, muc, b, d)


def _hat(seed, *k):
    h = 2166136261
    for ch in (str(seed) + "|" + "|".join(map(str, k))):
        h = ((h ^ ord(ch)) * 16777619) & 0xFFFFFFFF
    return h


def sinh_mot(cach, khoa, seed, thu=60):
    """Sinh 1 câu từ 1 cách hỏi; thử nhiều seed con tới khi được bộ số đẹp."""
    loi = ""
    for t in range(thu):
        r = R(_hat(seed, khoa, cach["ten"], t))
        try:
            c = cach["fn"](r)
            if c is None:
                continue
            than = c.code(r)
        except Lai:
            continue
        except Exception as e:  # lỗi lập trình trong hàm sinh — báo về
            loi = "%s: %s" % (type(e).__name__, e)
            break
        code = "\\begin{ex}%%[%s]\n%s\n\\end{ex}" % (_ma_id(khoa, cach["muc"]), than)
        return {"khoa": khoa, "loai": c.loai, "muc": cach["muc"], "cach": cach["ten"], "code": code, "da": getattr(c, "da", "")}
    return {"khoa": khoa, "loi": loi or "không bốc được bộ số đẹp", "cach": cach["ten"]}


LOAI = ("tn", "ds", "tln", "tl")


def sinh(yc):
    """yc = {dang:[khoa], so:{khoa:{tn:n, ds:n, tln:n, tl:n}}, seed:int, muc:[...]}
    Mỗi dạng lấy đúng số câu từng loại; trong một loại, rải đều các kiểu hỏi (hết kiểu mới lặp lại)."""
    seed = int(yc.get("seed", 1))
    muc = set(yc.get("muc") or ["N", "H", "V", "C"])
    so = yc.get("so") or {}
    ra, loi = [], []
    for khoa in yc.get("dang", []):
        cs = [c for c in DANG.get(khoa, []) if c["muc"] in muc]
        dem = so.get(khoa) or {}
        viec = []
        for lo in LOAI:
            n = max(0, min(50, int(dem.get(lo, 0) or 0)))
            ds = [c for c in cs if c["loai"] == lo]
            if not n or not ds:
                continue
            rr, kho = R(_hat(seed, "chon", khoa, lo)), []
            for i in range(n):
                if not kho:
                    kho = rr.tron(ds)
                viec.append((kho.pop(), lo + str(i)))
        gap = set()
        for c, i in viec:
            for lan in range(8):
                kq = sinh_mot(c, khoa, _hat(seed, i, lan))
                if "loi" in kq:
                    break
                if kq["code"] not in gap:
                    break
            if "loi" in kq:
                loi.append(kq)
                continue
            gap.add(kq["code"])
            ra.append(kq)
    return {"cau": ra, "loi": loi}


# ====================================================================== đổi số câu có sẵn (Thi Online)
# Nhận câu gốc → tìm đúng "cách hỏi" đã sinh ra nó (so khung chữ, bỏ số & tên điểm) → sinh lại cùng cách
# hỏi với bộ số khác. Câu không khớp cách hỏi nào thì giữ nguyên (không thay bằng câu khác).

_TOK = re.compile(r"\\[A-Za-z]+|[A-Za-z]+|\d+(?:[.,]\d+)?|\S")
_ID = re.compile(r"%\[(\d[DH]\d)[NHVCYBKG](\d+)-(\d+)\]")
NGUONG_KHOP = 0.75


def _khung(code):
    """Khung chữ của đề bài: bỏ chú thích, lời giải, phương án; số → #, tên điểm → P (giữ số mũ)."""
    s = re.sub(r"(?<!\\)%.*", "", code)
    s = s.split("\\loigiai")[0]
    s = re.split(r"\\choiceTF|\\choice|\\shortans", s)[0].replace("{,}", "")
    ts = _TOK.findall(s)
    ra = []
    for j, t in enumerate(ts):
        if t[0].isdigit():
            t = t if (j and ts[j - 1] == "^") else "#"
        elif len(t) == 1 and t.isupper():
            t = "P"
        elif len(t) == 1 and t.islower():
            t = "v"
        ra.append(t)
    return ra


def _giong(a, b):
    from collections import Counter
    A, B = Counter(zip(a, a[1:])), Counter(zip(b, b[1:]))
    n = sum(A.values()) + sum(B.values())
    return 2 * sum((A & B).values()) / n if n else 0.0


_MAU_KHUNG = {}


def _mau_khung(khoa, cach):
    k = (khoa, cach["ten"])
    if k not in _MAU_KHUNG:
        ds = []
        for sd in range(6):
            kq = sinh_mot(cach, khoa, 7000 + sd)
            if "code" in kq:
                ds.append(_khung(kq["code"]))
        _MAU_KHUNG[k] = ds
    return _MAU_KHUNG[k]


def _loi_van(code):
    """Lời văn của đề bài (phần ngoài công thức), bỏ khoảng trắng."""
    s = re.sub(r"(?<!\\)%.*", "", code).split("\\loigiai")[0]
    s = re.split(r"\\choiceTF|\\choice|\\shortans", s)[0]
    return re.sub(r"\s+", " ", " ".join(s.split("$")[0::2])).strip()


def _van_tay(code):
    """Dấu vân tay đề bài + phương án, không phụ thuộc thứ tự phương án."""
    s = re.sub(r"(?<!\\)%.*", "", code).split("\\loigiai")[0].replace("\\True", "")
    return " ".join(sorted(_TOK.findall(s)))


def _dap_tln(code):
    m = re.search(r"\\shortans(?:\[[^\]]*\])?\{\$?([^$}]*)", code)
    return re.sub(r"\s|\{,\}|,", "", m.group(1)) if m else ""


_TU_TOAN = re.compile(r"\\(?:mathbb|mathscr|mathcal|mathrm|text|textbf|operatorname)\s*\{[^{}]*\}|\\[A-Za-z]+|[A-Za-z]+")


def _diem_toan(code):
    """Tên điểm (chữ in hoa trong công thức) theo thứ tự xuất hiện ở đề bài."""
    s = re.sub(r"(?<!\\)%.*", "", code).split("\\loigiai")[0]
    s = re.split(r"\\choiceTF|\\choice|\\shortans", s)[0]
    ra = []
    for i, seg in enumerate(s.split("$")):
        if i % 2 == 0:
            continue
        for t in _TU_TOAN.findall(seg):
            if t[0] != "\\" and t.isupper():
                for ch in t:
                    if ch not in ra:
                        ra.append(ch)
    return ra


def _giu_ten(goc, bien):
    """Đổi tên điểm của câu sinh lại cho giống câu gốc (chỉ đổi số, không đổi tên)."""
    a, b = _diem_toan(goc), _diem_toan(bien)
    if not a or len(a) != len(b) or a == b:
        return bien
    m = dict(zip(b, a))
    con = set(c for c in re.findall(r"[A-Z]", bien)) - set(m)
    if con & set(a):
        return bien

    def thay(mm):
        t = mm.group(0)
        if t[0] == "\\" or not t.isupper() or any(ch not in m for ch in t):
            return t
        return "".join(m[ch] for ch in t)
    phan = bien.split("$")
    for i in range(1, len(phan), 2):
        phan[i] = _TU_TOAN.sub(thay, phan[i])
    ra = "$".join(phan)
    return ra if _diem_toan(ra) == a else bien


_VT = re.compile(r"\\(?:overrightarrow|vec)\s*\{\s*([a-z])\s*\}|\\(?:overrightarrow|vec)\s+([a-z])\b")


def _ten_vt(code):
    s = re.sub(r"(?<!\\)%.*", "", code).split("\\loigiai")[0]
    ra = []
    for m in _VT.finditer(s):
        x = m.group(1) or m.group(2)
        if x not in ra:
            ra.append(x)
    return ra


def _giu_vt(goc, bien):
    """Giữ tên vectơ chữ thường (\\vec a, \\overrightarrow{u}…) như câu gốc."""
    a, b = _ten_vt(goc), _ten_vt(bien)
    if not a or len(a) != len(b) or a == b:
        return bien
    m = dict(zip(b, a))
    def thay(mm):
        g = 1 if mm.group(1) else 2
        s, e = mm.start(g) - mm.start(0), mm.end(g) - mm.start(0)
        t = mm.group(0)
        return t[:s] + m.get(mm.group(g), mm.group(g)) + t[e:]
    ra = _VT.sub(thay, bien)
    return ra if _ten_vt(ra) == a else bien


def doi_so(yc):
    """yc = {cau:[{i, loai, code}], n, seed} → {kq:[{i, khoa, cach, diem, bien:[code…]}]}"""
    n = max(1, min(40, int(yc.get("n", 10))))
    seed = int(yc.get("seed", 1))
    ra = []
    for c in yc.get("cau", []):
        code, loai = c.get("code", ""), c.get("loai", "")
        m = _ID.search(code)
        o = {"i": c.get("i"), "bien": []}
        ra.append(o)
        if not m:
            o["ly"] = "không có mã ID"
            continue
        khoa = "%s-%s-%s" % m.groups()
        cs = [x for x in DANG.get(khoa, []) if x["loai"] == loai]
        if not cs:
            o["ly"] = "dạng chưa có hàm sinh"
            continue
        kg = _khung(code)
        diem, cach = 0.0, None
        for x in cs:
            s = max([_giong(kg, k) for k in _mau_khung(khoa, x)] or [0])
            if s > diem:
                diem, cach = s, x
        o.update(khoa=khoa, diem=round(diem, 3))
        if diem < NGUONG_KHOP:
            o["ly"] = "không khớp cách hỏi nào"
            continue
        o["cach"] = cach["ten"]
        # sinh dư rồi chọn n câu GẦN câu gốc nhất: ưu tiên câu giữ nguyên lời văn (vd "nghịch biến"
        # không thành "đồng biến"), sau đó tới độ giống khung công thức
        san = min(0.9, diem) - 0.08
        gap, dap_goc, chu_goc = {_van_tay(code)}, _dap_tln(code) if loai == "tln" else "", _loi_van(code)
        ung = []
        for t in range(n * 12):
            kq = sinh_mot(cach, khoa, _hat(seed, c.get("i"), t))
            if "code" not in kq:
                continue
            kq["code"] = _giu_vt(code, _giu_ten(code, kq["code"]))
            vt = _van_tay(kq["code"])
            if vt in gap:                       # trùng bộ số (chỉ khác thứ tự phương án) → bỏ
                continue
            s = _giong(kg, _khung(kq["code"]))
            if s < san:
                continue
            if dap_goc and re.sub(r",", "", kq.get("da", "")) == dap_goc:
                continue
            gap.add(vt)
            ung.append((_loi_van(kq["code"]) == chu_goc, s, t, kq["code"]))
        ung.sort(key=lambda x: (not x[0], -x[1], x[2]))
        # ưu tiên bậc 1: cùng lời văn + cùng khung công thức (chỉ khác số); bậc 2: cùng lời văn, khung rất gần
        for bac in ([x for x in ung if x[0] and x[1] >= 0.999], [x for x in ung if x[0] and x[1] >= 0.9], ung):
            if len(bac) >= 2 or bac is ung:
                o["bien"] = [x[3] for x in bac[:n]]
                break
        if not o["bien"]:
            o["ly"] = "không sinh được bộ số khác"
    return {"kq": ra}


def danh_muc():
    ds = []
    for khoa, cs in DANG.items():
        ds.append({"khoa": khoa, "ten": TEN_DANG.get(khoa, ""), "cach": [{"ten": c["ten"], "muc": c["muc"], "loai": c["loai"]} for c in cs]})
    return ds


def api(lenh, du_lieu="{}"):
    """Cổng gọi từ JavaScript: trả chuỗi JSON."""
    d = json.loads(du_lieu or "{}")
    if lenh == "danhmuc":
        return json.dumps(danh_muc(), ensure_ascii=False)
    if lenh == "sinh":
        return json.dumps(sinh(d), ensure_ascii=False)
    if lenh == "doiso":
        return json.dumps(doi_so(d), ensure_ascii=False)
    raise ValueError("lệnh lạ: " + lenh)
