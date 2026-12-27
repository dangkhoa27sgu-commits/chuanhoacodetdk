// KMath — hình TikZ chuyển động trong video: hinhdong(8 giây | M = B..C | vết I): mã tikzpicture
// Cách làm: thay điểm chạy vào mã, vẽ hình ở một số vị trí, rồi nội suy từng nét giữa các vị trí đó (tự vẽ thêm chỗ nào nội suy lệch).
(() => {
	"use strict";
	const K = window.KHoatHinh; if (!K) return;
	const { kep, em, emSin, doan, MAU, chuan, soVN } = K.cc, { nhanMT, docTS, napPhong, sang, but, mauHoa, veBong, lopTam, cb } = K.trong;
	const SO = "-?(?:\\d+(?:\\.\\d+)?|\\.\\d+)", TEN = "[^()=,;:$!]+?", so5 = v => String(+(+v).toFixed(5));

	// ================= đọc mã: những gì có thể cho chạy =================
	const che = s => s.replace(/(^|[^\\])%[^\n]*/g, (z, a) => a + " ".repeat(z.length - a.length)); // bỏ chú thích, giữ nguyên vị trí ký tự
	const ngoacDen = (s, i) => { let d = 0; for (; i < s.length; i++) { if (s[i] === "(") d++; else if (s[i] === ")" && !--d) return i; } return -1; };
	const ngoacLui = (s, i) => { let d = 0; for (; i >= 0; i--) { if (s[i] === ")") d++; else if (s[i] === "(" && !--d) return i; } return -1; };
	function docToaDo(t, goc) { // t: chữ trong ngoặc; goc: vị trí của t trong mã
		let m; const vtSo = (z, truoc) => { const i = goc + truoc; return [i, i + z.length]; };
		if ((m = t.match(new RegExp("^(\\s*\\$\\s*\\(\\s*(" + TEN + ")\\s*\\)\\s*!\\s*)(" + SO + ")(\\s*!\\s*\\(\\s*(" + TEN + ")\\s*\\)\\s*\\$\\s*)$")))) return { kieu: "tile", a: m[2].trim(), b: m[5].trim(), gia: +m[3], vt: vtSo(m[3], m[1].length) };
		if ((m = t.match(new RegExp("^(\\s*)(" + SO + ")\\s*:\\s*[^:]+$")))) return { kieu: "goc", a: "", gia: +m[2], vt: vtSo(m[2], m[1].length) };
		if ((m = t.match(new RegExp("^(\\s*\\$\\s*\\(\\s*(" + TEN + ")\\s*\\)\\s*\\+\\s*\\(\\s*)(" + SO + ")\\s*:[^()]+\\)\\s*\\$\\s*$")))) return { kieu: "goc", a: m[2].trim(), gia: +m[3], vt: vtSo(m[3], m[1].length) };
		if ((m = t.match(new RegExp("^(\\s*\\$\\s*\\(\\s*(" + TEN + ")\\s*\\)\\s*!\\s*" + SO + "\\s*!\\s*)(" + SO + ")\\s*:")))) return { kieu: "goc", a: m[2].trim(), gia: +m[3], vt: vtSo(m[3], m[1].length) };
		if ((m = t.match(new RegExp("^(\\s*([A-Za-z]\\w*)\\.)(" + SO + ")\\s*$")))) return { kieu: "goc", a: m[2], gia: +m[3], vt: vtSo(m[3], m[1].length) };
		if ((m = t.match(new RegExp("^\\s*(" + SO + ")\\s*,\\s*(" + SO + ")\\s*$")))) return { kieu: "tudo", x: +m[1], y: +m[2] };
		return { kieu: "khac" };
	}
	function timChay(ma) {
		const s = che(String(ma || "")), so = [], diem = []; let m, re;
		const themD = (ten, o) => { ten = ten.trim(); if (ten && !diem.some(d => d.ten === ten)) diem.push(Object.assign({ ten }, o)); }, hetCau = i => { const j = s.indexOf(";", i); return j < 0 ? i : j + 1; };
		re = new RegExp("\\\\(?:def\\s*\\\\([a-zA-Z]+)|(?:pgfmathsetmacro|pgfmathtruncatemacro|newcommand|renewcommand|providecommand)\\s*\\{?\\s*\\\\([a-zA-Z]+)\\s*\\}?)\\s*\\{\\s*(" + SO + ")\\s*\\}", "g");
		while ((m = re.exec(s))) { const ten = m[1] || m[2], i = m.index + m[0].lastIndexOf(m[3]); if (!so.some(z => z.ten === ten)) so.push({ ten, gia: +m[3], vt: [i, i + m[3].length] }); }
		re = /\\(coordinate|node)\s*((?:\[[^\]]*\]\s*)?)\(\s*([^()]+?)\s*\)\s*(?:\[[^\]]*\]\s*)?at\s*(?=\()/g;
		while ((m = re.exec(s))) { const a = m.index + m[0].length, b = ngoacDen(s, a); if (b < 0) continue; themD(m[3], Object.assign(docToaDo(s.slice(a + 1, b), a + 1), { tai: [a, b + 1], nut: m[1] === "node", het: hetCau(b), dau: m.index })); }
		re = /(^|[^\\a-zA-Z])coordinate\s*(\[[^\]]*\])?\s*\(\s*([^()]+?)\s*\)/g;
		while ((m = re.exec(s))) { const het = hetCau(m.index + m[0].length), tuy = m[2] || "", p = tuy.match(new RegExp("pos\\s*=\\s*(" + SO + ")")), gt = tuy.match(/\bmidway\b/), i2 = m.index + m[0].indexOf(tuy); let o = null;
			if (p) { const i = i2 + p.index + p[0].length - p[1].length; o = { kieu: "tile", a: "", b: "", gia: +p[1], vt: [i, i + p[1].length] }; } else if (gt) o = { kieu: "tile", a: "", b: "", gia: .5, vt: [i2 + gt.index, i2 + gt.index + 6], truoc: "pos=" };
			else { let j = m.index + m[1].length - 1; while (j >= 0 && /\s/.test(s[j])) j--; if (s[j] === ")") { const a = ngoacLui(s, j); if (a >= 0) o = docToaDo(s.slice(a + 1, j), a + 1); } }
			themD(m[3], Object.assign(o || { kieu: "khac" }, { het, dau: m.index })); }
		re = /\\tkzDefPoint\s*(?:\[[^\]]*\]\s*)?(?=\()/g;
		while ((m = re.exec(s))) { const a = m.index + m[0].length, b = ngoacDen(s, a), z = b > 0 && s.slice(b + 1).match(/^\s*\{([^{}]+)\}/); if (z) themD(z[1], Object.assign(docToaDo(s.slice(a + 1, b), a + 1), { het: b + 1 + z[0].length, dau: m.index })); }
		re = /\\tkzDefPoints\s*(?:\[[^\]]*\]\s*)?\{([^{}]*)\}/g;
		while ((m = re.exec(s))) m[1].split(",").forEach(z => { const q = z.trim().split("/"); if (q.length >= 3) themD(q[2], { kieu: isFinite(+q[0]) && isFinite(+q[1]) ? "tudo" : "khac", x: +q[0], y: +q[1], het: re.lastIndex, dau: m.index }); });
		re = /\\tkzGetPoints?\s*((?:\{[^{}]+\}\s*)+)/g;
		while ((m = re.exec(s))) { const ds = m[1].match(/[^{}]+/g).map(z => z.trim()).filter(Boolean), i0 = s.lastIndexOf("\\tkz", m.index - 1), doanT = i0 >= 0 ? s.slice(i0, m.index) : "", q = ds.length === 1 && doanT.match(new RegExp("(\\bK\\s*=\\s*|\\bratio\\s+|\\bpos\\s*=\\s*|\\bangle\\s+)(" + SO + ")")); let o = { kieu: "khac" };
			if (q) { const i = i0 + q.index + q[1].length; o = { kieu: /angle/.test(q[1]) ? "goc" : "tile", a: (doanT.match(/center\s+(\w+)/) || [])[1] || "", b: "", gia: +q[2], vt: [i, i + q[2].length] }; }
			ds.forEach((t, j) => themD(t, Object.assign({}, j ? { kieu: "khac" } : o, { het: m.index + m[0].trimEnd().length, dau: m.index }))); }
		return { so, diem: diem.sort((a, b) => a.dau - b.dau) };
	}

	function phuThuoc(ma, T, ten) { // các điểm dựng theo điểm đang chạy (kể cả qua điểm trung gian)
		const s = che(String(ma || "")), co = new Set([ten]), nd = T.diem.map(d => [d.ten, s.slice(s.startsWith("\\tkzGetPoint", d.dau) ? Math.max(0, s.lastIndexOf("\\tkz", d.dau - 1)) : d.dau, d.het)]); let them = true;
		while (them) { them = false; nd.forEach(([t, c]) => { if (co.has(t)) return; const sau = c.replace(/^\\(?:coordinate|node)\s*(?:\[[^\]]*\]\s*)?\([^()]*\)/, ""); if ((sau.match(/[A-Za-z][\w']*/g) || []).some(z => co.has(z))) { co.add(t); them = true; } }); } co.delete(ten); return co;
	}

	// ================= đọc phần trong ngoặc =================
	const docSo = s => /^-?\s*(?:\d+(?:[.,]\d+)?|[.,]\d+)$/.test(s.trim()) ? soVN(s.trim().replace(/\s+/g, "").replace(/^(-?)[.,]/, "$10.")) : NaN;
	function docChay(trai, phai, T, ma) { // "M = B..C" → { ten, vong, sua(u) → [[đầu, cuối, chữ thay]] }
		const ten = trai.trim().replace(/^\\/, ""), P = t => T.diem.find(d => d.ten === t.trim()), d = trai.trim()[0] === "\\" ? null : P(ten), z = d ? null : T.so.find(q => q.ten === ten), coD = T.diem.map(q => q.ten).join(", ") || "chưa có điểm nào", mau = "“" + trai.trim() + " = " + phai.trim() + "”";
		if (!d && !z) throw new Error("trong hình không có điểm hay số nào tên “" + ten + "” — đang có: " + coD + (T.so.length ? "; số " + T.so.map(q => q.ten).join(", ") : ""));
		const cat = phai.trim().split(/\s*(?:\.{2,}|…|→|->)\s*/), chen = (sau, chu) => [[Math.max(d.het, ...sau.map(q => q.het)), 0, " \\coordinate (" + ten + ") at " + chu + ";"]].map(q => [q[0], q[0], q[2]]);
		const dat = chu => d.nut ? [[d.tai[0], d.tai[1], chu]] : null;
		const m = phai.trim().match(/^(?:tr[oòóỏõọ]n|quanh|v[oòóỏõọ]ng(?:\s+quanh)?)\s+(\S+)(?:\s+(\S.*))?$/i);
		if (m) { if (!d) throw new Error(mau + ": chỉ điểm mới chạy tròn được"); const O = P(m[1]); if (!O) throw new Error(mau + ": trong hình không có điểm “" + m[1] + "” — đang có: " + coD); if (O === d) throw new Error(mau + ": tâm phải khác điểm chạy"); if (d.nut) throw new Error(mau + ": điểm " + ten + " đang viết bằng \\node, hãy đổi thành \\coordinate"); let a = 0, b = 360; if (m[2]) { const q = m[2].split(/\s*(?:\.{2,}|…)\s*/).map(docSo); if (q.length !== 2 || q.some(isNaN)) throw new Error(mau + ": góc viết dạng 0..180"); [a, b] = q; }
			return { ten, diem: true, vong: Math.abs(Math.abs(b - a) - 360) < 1e-6, sua: u => chen([O], "($(" + O.ten + ")!1!" + so5(a + (b - a) * u) + ":(" + ten + ")$)") }; }
		if (cat.length !== 2 || !cat[0] || !cat[1]) throw new Error(mau + " chưa đúng — viết M = B..C (chạy trên đoạn BC), M = tròn O, M = 0;0..3;1 hoặc t = 0.1..0.9");
		const n = cat.map(docSo);
		if (n.every(q => !isNaN(q))) { const g = z || d; if (!g.vt) throw new Error(mau + ": điểm " + ten + " không khai báo theo tỉ số hay góc — hãy viết " + ten + " = B..C, " + ten + " = tròn O hoặc " + ten + " = 0;0..3;1"); if (n[0] === n[1]) throw new Error(mau + ": hai đầu phải khác nhau"); return { ten, diem: !!d, vong: !!d && d.kieu === "goc" && Math.abs(Math.abs(n[1] - n[0]) - 360) < 1e-6, sua: u => [[g.vt[0], g.vt[1], (g.truoc || "") + so5(n[0] + (n[1] - n[0]) * u)]] }; }
		if (!d) throw new Error(mau + ": số cần dạng 0.1..0.9");
		const td = cat.map(q => q.replace(/[()]/g, "").split(";").map(docSo));
		if (td.every(q => q.length === 2 && !q.some(isNaN))) return { ten, diem: true, sua: u => { const chu = "(" + so5(td[0][0] + (td[1][0] - td[0][0]) * u) + "," + so5(td[0][1] + (td[1][1] - td[0][1]) * u) + ")"; return dat(chu) || chen([], chu); } };
		const Q = cat.map(P); Q.forEach((q, i) => { if (!q) throw new Error(mau + ": trong hình không có điểm “" + cat[i] + "” — đang có: " + coD); if (q === d) throw new Error(mau + ": hai đầu phải khác điểm chạy"); });
		return { ten, diem: true, sua: u => { const chu = "($(" + Q[0].ten + ")!" + so5(u) + "!(" + Q[1].ten + ")$)"; return dat(chu) || chen(Q, chu); } };
	}
	function docNgoac(ts, ma, bao) {
		const T = timChay(ma), chay = [], vet = [], con = []; let kieu = "", lan = 1;
		String(ts || "").split("|").map(z => z.trim()).filter(Boolean).forEach(z => { let m; const b = chuan(z);
			if ((m = z.match(/^v[eếÉẾ]t\s+(.+)$/i))) m[1].split(/[,\s]+/).filter(Boolean).forEach(t => { if (T.diem.some(d => d.ten === t)) vet.push(t); else bao("vết: trong hình không có điểm “" + t + "”"); });
			else if ((m = z.match(/^([^=]+)=(.+)$/))) chay.push(docChay(m[1], m[2], T, ma));
			else if (/^(mot chieu|di mot chieu|khong quay ve)$/.test(b)) kieu = "di"; else if (/^(di roi ve|khu hoi|qua lai)$/.test(b)) kieu = "ve"; else if ((m = b.match(/^(\d+) (?:lan|vong)$/))) lan = kep(+m[1], 1, 20); else if (b !== "chi") con.push(z); });
		if (!chay.length) throw new Error("hinhdong chưa biết cho cái gì chạy — thêm vào ngoặc, ví dụ: hinhdong(8 giây | M = B..C)." + (T.diem.length ? " Hình đang có điểm: " + T.diem.map(d => d.ten).join(", ") : " Trong hình chưa có điểm nào đặt tên bằng \\coordinate"));
		return { T, chay, vet, con: con.join("|"), kieu: kieu || (chay.every(c => c.vong) ? "vong" : "ve"), lan };
	}

	// ================= một vị trí → danh sách nét dạng số =================
	const KHUNG = "\n\\csname pgf@relevantforpicturesizetrue\\endcsname\\pgfresetboundingbox\\path[reset cm,use as bounding box] (-15cm,-15cm) rectangle (15cm,15cm);\n"; // khung cố định để các vị trí không xê dịch
	// dấu vô hình tại điểm (bỏ qua nếu hình không có điểm đó; không ảnh hưởng khung hình)
	const dauDiem = (t, i) => "\\expandafter\\ifx\\csname pgf@sh@ns@" + t + "\\endcsname\\relax\\else\\path[overlay,draw={rgb,255:red,1;green,2;blue," + (3 + i) + "},line width=.1pt,solid,-] (" + t + ".center)--+(0.01pt,0);\\fi ";
	const tenThu = (ma, it) => { const s = it ? [] : ["'", "1", "2"]; return [...new Set(timChay(ma).diem.map(d => d.ten).filter(t => /^[\w' ]+$/.test(t)).slice(0, 120).concat([..."ABCDEFGHIJKLMNOPQRSTUVWXYZ"].flatMap(c => [c].concat(s.map(z => c + z)))))].slice(0, 240); };
	const themCuoi = (ma, chu) => { const i = ma.lastIndexOf("\\end{tikzpicture}"); return i < 0 ? ma : ma.slice(0, i) + "\n" + chu + "\n" + ma.slice(i); };
	const maDoi = new Map(), maSo = k => { let v = maDoi.get(k); if (v == null) maDoi.set(k, v = maDoi.size + 1); return v; };
	function duong(d, m, vx, vy) { const lenh = [], pt = [], t = d.match(/[A-Za-z]|-?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?/g) || []; let i = 0, x = 0, y = 0, x0 = 0, y0 = 0; const day = (a, b) => pt.push(m[0] * a + m[2] * b + m[4] - vx, m[1] * a + m[3] * b + m[5] - vy);
		while (i < t.length) { let c = t[i]; if (/[A-Za-z]/.test(c)) i++; else c = lenh.length && lenh[lenh.length - 1] !== "M" ? lenh[lenh.length - 1] : "L"; const C = c.toUpperCase(), rel = c !== C, n = { M: 1, L: 1, C: 3, Q: 2 }[C];
			if (C === "Z") { lenh.push("Z"); x = x0; y = y0; continue; } if (C === "H" || C === "V") { const v = +t[i++]; if (C === "H") x = rel ? x + v : v; else y = rel ? y + v : v; lenh.push("L"); day(x, y); continue; } if (!n) return null;
			if (C === "M" && lenh[lenh.length - 1] === "M") { lenh.pop(); pt.length -= 2; } lenh.push(C); let a, b; for (let j = 0; j < n; j++) { a = +t[i++]; b = +t[i++]; if (rel) { a += x; b += y; } day(a, b); } x = a; y = b; if (C === "M") { x0 = x; y0 = y; } }
		if (lenh[lenh.length - 1] === "M") { lenh.pop(); pt.length -= 2; } return { lenh: lenh.join(""), pt }; }
	const noBien = (pt, b) => { for (let i = 0; i < pt.length; i += 2) { if (pt[i] < b[0]) b[0] = pt[i]; if (pt[i] > b[2]) b[2] = pt[i]; if (pt[i + 1] < b[1]) b[1] = pt[i + 1]; if (pt[i + 1] > b[3]) b[3] = pt[i + 1]; } return b; }, RONG = () => [Infinity, Infinity, -Infinity, -Infinity];
	function docKhung(svg, soDau) {
		const P = K.phanTich(svg), vx = P.vb[0], vy = P.vb[1], muc = [], dau = [], hop = RONG(); let la = 0;
		P.muc.forEach(z => {
			if (z.k === "net" && /^#0102/.test(z.net)) { const i = parseInt(z.net.slice(5), 16) - 3; if (i >= 0 && i < soDau) { const q = duong(z.d, z.m, vx, vy); if (q) dau[i] = [q.pt[0], q.pt[1]]; return; } }
			if (z.k === "khac" || z.phuc) { la++; return; }
			const v = [z.a == null ? 1 : z.a], o = { k: z.k, z, kep: [] }; let key = z.k, b = RONG();
			if (z.k === "net") { const q = duong(z.d, z.m, vx, vy); if (!q || !q.lenh) return; const tl = Math.sqrt(Math.abs(z.m[0] * z.m[3] - z.m[1] * z.m[2])); o.tl = tl; o.lenh = q.lenh; v.push(z.lw * tl, z.aN, z.aT); o.d0 = v.length; for (const c of q.pt) v.push(c); key += q.lenh + (z.net ? "n" : "") + (z.to ? "t" : "") + (z.hoa ? "h" : "") + (z.dash.length ? "d" + z.dash.length : ""); noBien(q.pt, b); if (z.net) { const l = z.lw * tl / 2; b = [b[0] - l, b[1] - l, b[2] + l, b[3] + l]; } if (!z.net && !z.hoa && sang(z.to) === "giay") b = RONG(); }
			else if (z.k === "chu") { const c = Math.hypot(z.m[0], z.m[1]); v.push(z.X, z.Y, z.m[0], z.m[1], z.m[2], z.m[3]); key += z.font + z.ch + z.fs.toFixed(1); const thang = Math.abs(z.m[1]) < 1e-3 * c; b = thang ? [z.X, z.Y - .75 * z.S, z.X + z.W, z.Y + .22 * z.S] : [z.X - z.W, z.Y - z.W, z.X + z.W, z.Y + z.W]; }
			else if (z.k === "gach") { v.push(z.X, z.Y, z.W, z.H); b = [z.X, z.Y, z.X + z.W, z.Y + z.H]; }
			else { v.push(...z.m, z.x, z.y, z.w, z.h); const q = []; [[0, 0], [1, 0], [0, 1], [1, 1]].forEach(([s, t]) => { const x = z.x + z.w * s, y = z.y + z.h * t; q.push(z.m[0] * x + z.m[2] * y + z.m[4] - vx, z.m[1] * x + z.m[3] * y + z.m[5] - vy); }); noBien(q, b); }
			z.kep.forEach(q => { const c = duong(q.d, q.m, vx, vy); if (!c) return; o.kep.push([v.length, c.lenh]); for (const t of c.pt) v.push(t); key += "|" + c.lenh; const e = noBien(c.pt, RONG()); b = [Math.max(b[0], e[0]), Math.max(b[1], e[1]), Math.min(b[2], e[2]), Math.min(b[3], e[3])]; });
			o.ma = maSo(key + "#" + v.length); o.v = Float64Array.from(v); muc.push(o); if (b[0] <= b[2] && b[1] <= b[3]) noBien(b, hop); });
		return { muc, dau, hop, la, vx, vy };
	}
	function ghep(A, B) { // nét nào của A là nét nào của B (theo thứ tự trong mã)
		const c = A.ghep && A.ghep.get(B); if (c) return c; const a = A.muc, b = B.muc, n = a.length, m = b.length, ab = new Int32Array(n).fill(-1), ba = new Int32Array(m).fill(-1); let lech = 0;
		if (n === m && a.every((z, i) => z.ma === b[i].ma)) for (let i = 0; i < n; i++) ab[i] = ba[i] = i;
		else { let i = 0, j = 0; while (i < n && i < m && a[i].ma === b[i].ma) { ab[i] = ba[i] = i; i++; } let e = n, f = m; while (e > i && f > i && a[e - 1].ma === b[f - 1].ma) { e--; f--; ab[e] = f; ba[f] = e; } j = i; const g = i, p = e - i, q = f - i;
			if (p && q && p * q < 4e6) { const T = Array.from({ length: p + 1 }, () => new Uint16Array(q + 1)); for (let x = p - 1; x >= 0; x--) for (let y = q - 1; y >= 0; y--) T[x][y] = a[g + x].ma === b[g + y].ma ? T[x + 1][y + 1] + 1 : Math.max(T[x + 1][y], T[x][y + 1]); let x = 0, y = 0; while (x < p && y < q) { if (a[g + x].ma === b[g + y].ma) { ab[g + x] = g + y; ba[g + y] = g + x; x++; y++; } else if (T[x + 1][y] >= T[x][y + 1]) x++; else y++; } }
			a.forEach((z, t) => { if (ab[t] < 0) lech = Math.max(lech, z.k === "chu" ? 1 : 2); }); b.forEach((z, t) => { if (ba[t] < 0) lech = Math.max(lech, z.k === "chu" ? 1 : 2); }); }
		const r = { ab, ba, lech }; (A.ghep = A.ghep || new Map()).set(B, r); return r;
	}
	// nội suy bậc ba qua các vị trí đã vẽ (khoảng cách giữa các vị trí không đều)
	function noiSuy(F, i, s, lay) { // lay(khung, chỉ số khung) → mảng số hoặc null
		const a = lay(F[i], i), b = lay(F[i + 1], i + 1), h = F[i + 1].u - F[i].u, p = i > 0 && !F[i].gay ? lay(F[i - 1], i - 1) : null, q = i + 2 < F.length && !F[i + 1].gay ? lay(F[i + 2], i + 2) : null, h0 = p ? F[i].u - F[i - 1].u : 0, h2 = q ? F[i + 2].u - F[i + 1].u : 0, n = a.length, r = new Float64Array(n), s2 = s * s, s3 = s2 * s, A = 2 * s3 - 3 * s2 + 1, B = s3 - 2 * s2 + s, C = 3 * s2 - 2 * s3, D = s3 - s2;
		for (let t = 0; t < n; t++) { const g = (b[t] - a[t]) / h; let ga = g, gb = g; if (p) ga = ((a[t] - p[t]) / h0 * h + g * h0) / (h + h0); if (q) gb = (g * h2 + (q[t] - b[t]) / h2 * h) / (h + h2); if (!p) ga = 2 * g - gb; if (!q) gb = 2 * g - ga; if (!p && !q) ga = gb = g; r[t] = A * a[t] + B * h * ga + C * b[t] + D * h * gb; } return r;
	}
	const layMuc = (F, i, x, phia) => { const N = [], g = ghep(F[i], F[i + 1]), a = phia ? g.ba[x] : x, b = phia ? x : g.ab[x]; if (a < 0 || b < 0) return null; N[i] = a; N[i + 1] = b; N[i - 1] = i > 0 ? ghep(F[i - 1], F[i]).ba[a] : -1; N[i + 2] = i + 2 < F.length ? ghep(F[i + 1], F[i + 2]).ab[b] : -1; return (f, j) => N[j] >= 0 ? f.muc[N[j]].v : null; };
	function lechGiua(F, i, G) { // sai số (pt) nếu nội suy vị trí G thay vì vẽ thật
		const s = (G.u - F[i].u) / (F[i + 1].u - F[i].u), g = ghep(F[i], G); let mx = 0; if (g.lech || ghep(F[i], F[i + 1]).lech) return -Math.max(g.lech, ghep(F[i], F[i + 1]).lech, ghep(G, F[i + 1]).lech);
		F[i].muc.forEach((z, x) => { const lay = layMuc(F, i, x, 0), v = noiSuy(F, i, s, lay), w = G.muc[g.ab[x]].v; for (let t = 0; t < v.length; t++) { const d = Math.abs(v[t] - w[t]); if (d > mx) mx = d; } }); return mx;
	}

	// ================= vẽ các vị trí =================
	const DUNG = "đã dừng", luu = new Map();
	function duLieu(ma, C, huy, tienDo) {
		const kh = ma + "\u0001" + C.khoa; let e = luu.get(kh); if (e) { e.huy.push(huy); e.td.push(tienDo); return e.p; }
		e = { huy: [huy], td: [tienDo] }; luu.set(kh, e); if (luu.size > 14) luu.delete(luu.keys().next().value);
		e.p = (C.lam || lamDuLieu)(ma, C, () => e.huy.every(f => f && f()), n => e.td.forEach(f => f && f(n))); e.p.catch(() => { if (luu.get(kh) === e) luu.delete(kh); }); return e.p;
	}
	// vẽ một khung với các chỗ thay thế đã cho; trả null nếu TeX báo lỗi (lời báo ghi vào nhat.loi)
	async function veKhung(ma, thay, dau, dung, bao, nhat) {
		const cuoi = ma.lastIndexOf("\\end{tikzpicture}"); if (cuoi < 0) throw new Error("hinhdong cần mã \\begin{tikzpicture} … \\end{tikzpicture}"); if (dung()) throw new Error(DUNG);
		const sua = [[cuoi, cuoi, KHUNG + dau.map(dauDiem).join("") + "\n"]].concat(thay); let s = ma; sua.map((z, i) => [z, i]).sort((a, b) => b[0][0] - a[0][0] || b[1] - a[1]).forEach(([z]) => { s = s.slice(0, z[0]) + z[2] + s.slice(z[1]); });
		const v = await cb().veTikz(s); nhat.dem = (nhat.dem || 0) + 1; bao(nhat.dem); if (v.loi || !v.svg) { nhat.loi = nhat.loi || String(v.loi || "không vẽ được"); return null; } await napPhong(v.svg); return docKhung(v.svg, dau.length);
	}
	async function lamDuLieu(ma, C, dung, bao) { // C.suaTai, C.moc, C.gay, C.toiDa, C.nhat: chỉ dùng cho hoạt cảnh nhiều vật (video-hoatcanh.js)
		const nhat = C.nhat || {}, ve1 = async u => { const f = await veKhung(ma, C.suaTai ? C.suaTai(u) : C.chay.flatMap(c => c.sua(u)), C.dau, dung, bao, nhat); if (f) { f.u = u; if (C.gay && C.gay.some(g => Math.abs(g - u) < 1e-9)) f.gay = true; } return f; };
		const n0 = C.moc ? C.moc.length - 1 : C.vong ? 8 : 6, F = []; for (let i = 0; i <= n0; i++) { const f = await ve1(C.moc ? C.moc[i] : i / n0) || (i === 0 ? await ve1(.02) : i === n0 ? await ve1(.98) : null); if (f) F.push(f); else if (i === 1 && !F.length) break; }
		if (F.length < 3) throw new Error("hình TikZ lỗi khi cho chạy: " + String(nhat.loi || "").replace(/\s+/g, " ").slice(0, 140));
		const uoc = new Map(F.slice(0, -1).map(f => [f, Infinity])); // sai số ước lượng của khoảng bắt đầu từ f
		while (F.length < (C.toiDa || 60)) { let i = -1, mx = .22; F.forEach((f, j) => { if (j + 1 < F.length && uoc.get(f) > mx) { mx = uoc.get(f); i = j; } }); if (i < 0) break; const a = F[i], b = F[i + 1], h = b.u - a.u, g = await ve1((a.u + b.u) / 2); if (!g) { uoc.set(a, 0); continue; }
			const l = lechGiua(F, i, g); let ea, eb; if (l >= 0) ea = eb = l / 8; else { const d = (p, q) => { const x = ghep(p, q).lech; return x === 2 ? (h / 2 > 1 / 90 ? 1e3 * h : 0) : x === 1 ? (h / 2 > 1 / 20 ? 1e3 * h : 0) : 1 + h; }; ea = d(a, g); eb = d(g, b); }
			F.splice(i + 1, 0, g); uoc.set(a, ea); uoc.set(g, eb); }
		const hop = RONG(); F.forEach(f => { if (f.hop[0] <= f.hop[2]) noBien(f.hop, hop); }); if (!(hop[0] <= hop[2])) throw new Error("hình không có nét nào để vẽ");
		return { F, hop: [hop[0] - 1.5, hop[1] - 1.5, hop[2] + 1.5, hop[3] + 1.5], la: Math.max(...F.map(f => f.la)), hong: nhat.loi || "", ten: C.dau };
	}
	const timKhoang = (F, u) => { let a = 0, b = F.length - 2; while (a < b) { const c = (a + b + 1) >> 1; if (F[c].u <= u) a = c; else b = c - 1; } return a; };
	function viTri(F, u, t) { if (F.D) return F.D.viTri(u, t); u = kep(u, F[0].u, F[F.length - 1].u); const i = timKhoang(F, u); if (!F[i].dau[t] || !F[i + 1].dau[t]) return null; return noiSuy(F, i, (u - F[i].u) / (F[i + 1].u - F[i].u), f => f.dau[t] || null); }

	// ================= vẽ một khung hình =================
	const noiDuong = (c, lenh, v, j) => { c.beginPath(); for (const L of lenh) { if (L === "M") { c.moveTo(v[j], v[j + 1]); j += 2; } else if (L === "L") { c.lineTo(v[j], v[j + 1]); j += 2; } else if (L === "C") { c.bezierCurveTo(v[j], v[j + 1], v[j + 2], v[j + 3], v[j + 4], v[j + 5]); j += 6; } else if (L === "Q") { c.quadraticCurveTo(v[j], v[j + 1], v[j + 2], v[j + 3]); j += 4; } else c.closePath(); } };
	function mucTai(D, u) { // các nét ở vị trí u, đã nội suy
		if (D.mucTai) return D.mucTai(u); const F = D.F; if (D.roi) { const f = F.reduce((a, b) => Math.abs(b.u - u) < Math.abs(a.u - u) ? b : a), r = f.muc.map(o => ({ o, v: o.v })); r.f = f; return r; } u = kep(u, F[0].u, F[F.length - 1].u); const i = timKhoang(F, u), s = (u - F[i].u) / (F[i + 1].u - F[i].u), phia = s >= .5 ? 1 : 0, f = F[i + phia];
		const r = f.muc.map((o, x) => { const lay = layMuc(F, i, x, phia); return { o, v: lay ? noiSuy(F, i, s, lay) : o.v }; }); r.f = f; return r;
	}
	function veHinh(c, D, u, k) { const m = mucTai(D, u); m.forEach(z => veMot(c, z.o, z.v, m.f, k, 1)); } // c: đã đặt gốc và tỉ lệ (đơn vị pt)
	function veMot(c, o, v, f, k, nen) { // nen: độ đậm chung
			const z = o.z; c.save(); o.kep.forEach(q => { noiDuong(c, q[1], v, q[0]); c.clip(); }); const a = kep(v[0], 0, 1) * nen;
			if (o.k === "net") { const aN = kep(v[2], 0, 1), aT = kep(v[3], 0, 1); noiDuong(c, o.lenh, v, o.d0); if (z.to) { c.globalAlpha = a * aT; but(c, z.to, () => c.fill()); } if (z.hoa) { const mh = mauHoa(c, z.hoa, k * o.tl, nhanMT([1, 0, 0, 1, -f.vx, -f.vy], z.m)); if (mh) { c.globalAlpha = a * aT; c.fillStyle = mh; c.fill(); } }
				if (z.net) { c.globalAlpha = a * aN; c.lineWidth = Math.max(0, v[1]); c.lineCap = z.cap; c.lineJoin = z.join; c.setLineDash(z.dash.map(q => q * o.tl)); but(c, z.net, () => c.stroke(), 1); } }
			else if (o.k === "chu") { c.globalAlpha = a; c.transform(v[3], v[4], v[5], v[6], v[1], v[2]); c.font = z.font.replace("§", z.fs + "px"); c.textAlign = "left"; c.textBaseline = "alphabetic"; but(c, z.mau, () => c.fillText(z.ch, 0, 0)); }
			else if (o.k === "gach") { c.globalAlpha = a; but(c, z.mau, () => c.fillRect(v[1], v[2], v[3], v[4])); }
			else { c.globalAlpha = a * z.aT; c.translate(-f.vx, -f.vy); c.transform(v[1], v[2], v[3], v[4], v[5], v[6]); veBong(c, Object.assign({}, z, { x: v[7], y: v[8], w: v[9], h: v[10] })); }
			c.restore();
	}
	async function taoHinhDong(v, o, bao) {
		if (K.hoatCanh && K.hoatCanh.coMoi(v.ts)) return K.hoatCanh.tao(v, o, bao); const ma = String(v.v || ""), N = docNgoac(v.ts, ma, bao), c = docTS(N.con, z => bao(z.replace(/ — trong ngoặc dùng[\s\S]*$/, " — trong ngoặc dùng: 8 giây, 1.2 (cỡ), giữ 3, @1, M = B..C, M = tròn O, t = 0.1..0.9, vết I, một chiều, 2 lần")));
		const ds = [...new Set(N.chay.filter(z => z.diem).map(z => z.ten).concat(N.vet, tenThu(ma, true)))], khoa = String(v.ts || "").split("|").map(z => z.trim()).filter(z => /=/.test(z)).join("|") + "\u0001" + ds.join(",");
		const D = await duLieu(ma, { chay: N.chay, dau: ds, vong: N.chay.some(z => z.vong), khoa }, o.huy, o.tienDo), F = D.F; if (D.la) bao("hình có " + D.la + " phần tô đặc biệt chưa cho chạy được — đã bỏ qua phần đó"); if (D.hong && F.length < 8) bao("một số vị trí không vẽ được, chuyển động có thể gượng — thử thu hẹp khoảng chạy");
		const W = D.hop[2] - D.hop[0], H = D.hop[3] - D.hop[1], tl = (v.tile || 1) * c.co, u0 = o.u * tl; let k = Math.min(o.cw * .86 / W, (o.doc ? 760 : 600) * o.u / H, 5.5) * tl; k = Math.min(k, o.cw * .98 / W, o.hMax ? o.hMax / H : Infinity);
		const w1 = Math.max(1, Math.round(W * k)), h1 = Math.max(1, Math.round(H * k)), d = c.giay || 8 * (v.toc || 1) * (N.lan > 1 ? 1 + (N.lan - 1) * .5 : 1), t0 = Math.min(.6, d * .1), t1 = Math.min(.4, d * .07);
		const tai = tau => { const q = doan(tau, t0, d - t1), e = emSin(q); if (N.kieu === "ve") return (1 - Math.cos(2 * Math.PI * N.lan * q)) / 2; const z = e * N.lan; return z >= N.lan ? 1 : z % 1; };
		const daQua = tau => { const q = doan(tau, t0, d - t1); return N.kieu === "ve" ? (q >= .5 / N.lan ? 1 : tai(tau)) : N.lan > 1 && emSin(q) * N.lan >= 1 ? 1 : tai(tau); };
		return { h: h1 + 10 * u0, d, giu: c.giu, D, trangThai: (x, y, w, tau) => ({ u: tai(tau), k, x0: x + (w - w1) / 2 - D.hop[0] * k, y0: y + 5 * u0 - D.hop[1] * k }), ve(ctx, x, y, w, h, tau) {
			const x0 = x + (w - w1) / 2, y0 = y + 5 * u0, u = tai(tau), X = q => x0 + (q[0] - D.hop[0]) * k, Y = q => y0 + (q[1] - D.hop[1]) * k; ctx.save(); ctx.globalAlpha *= em(tau / .35);
			const T = ctx.getTransform ? Math.hypot(ctx.getTransform().a, ctx.getTransform().b) || 1 : 1, R = kep(T, .25, 2), lw = Math.max(1, Math.round(w1 * R)), lh = Math.max(1, Math.round(h1 * R)), lop = lopTam(lw, lh), l = lop.getContext("2d"), kk = k * R; l.save(); l.setTransform(kk, 0, 0, kk, -D.hop[0] * kk, -D.hop[1] * kk); veHinh(l, D, u, kk); l.restore();
			N.vet.forEach((t, i) => { const j = ds.indexOf(t), uM = daQua(tau), n = Math.max(2, Math.ceil(uM * 120)); if (uM <= .002) return; ctx.save(); ctx.strokeStyle = [MAU.cam, MAU.luc, MAU.hong, MAU.xanh][i % 4]; ctx.lineWidth = 5 * u0; ctx.lineCap = "round"; ctx.lineJoin = "round"; ctx.beginPath(); for (let z = 0; z <= n; z++) { const q = viTri(F, uM * z / n, j); if (!q) continue; if (z) ctx.lineTo(X(q), Y(q)); else ctx.moveTo(X(q), Y(q)); } ctx.stroke(); ctx.restore(); });
			ctx.drawImage(lop, 0, 0, lw, lh, x0, y0, w1, h1);
			N.chay.filter(z => z.diem).forEach(z => { const q = viTri(F, u, ds.indexOf(z.ten)); if (!q) return; const s = .5 + .5 * Math.sin(tau * 5); ctx.save(); ctx.strokeStyle = MAU.vang; ctx.lineWidth = 3 * u0; ctx.globalAlpha *= .9 - .5 * s; ctx.beginPath(); ctx.arc(X(q), Y(q), (11 + 7 * s) * u0, 0, 7); ctx.stroke(); ctx.restore(); });
			ctx.restore(); } };
	}
	Object.assign(K, { taoHinhDong, timChay, phuThuoc, DUNG_HINH: DUNG, _hd: { duLieu, docNgoac, luu, viTri, lechGiua, docKhung, dauDiem, tenThu, themCuoi, mucTai, veMot, noiDuong, docChay, docSo, so5, veKhung, lamDuLieu, noiSuy, ghep, veHinh, noBien, RONG, docNgoac } });
})();
