// KMath — hoạt hình toán trong video: biến đổi công thức, vẽ từng nét, kho hoạt hình điền ô.
// Lõi ở tệp này; các hoạt hình có sẵn ở video-hoathinh-mau.js; app.js chỉ gọi KHoatHinh.noi(…) và KHoatHinh.taoPhanTu(…).
window.KHoatHinh = (() => {
	"use strict";
	const TAU = Math.PI * 2, kep = (v, a, b) => Math.max(a, Math.min(b, v)), em = p => 1 - Math.pow(1 - kep(p, 0, 1), 3);
	const emIO = p => { p = kep(p, 0, 1); return p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2; }, emSin = p => (1 - Math.cos(Math.PI * kep(p, 0, 1))) / 2;
	const doan = (q, a, b) => kep((q - a) / ((b - a) || 1e-9), 0, 1), lerp = (a, b, s) => a + (b - a) * s;
	const MAU = { vang: "#FFC94D", do: "#FF5A5F", xanh: "#4FB3FF", luc: "#4ADE80", hong: "#FF7EB6", cam: "#FF9F43", tim: "#B794F6", trang: "#FFFFFF", xam: "#9AA4B2" }, CHU = "#F2F4F8", MO = "#9aa4b2", NEN = "#0e131b";
	const FONT = '"Be Vietnam Pro", "Segoe UI", Roboto, system-ui, sans-serif', SERIF = '"Times New Roman", Times, "Noto Serif", serif';
	const chuan = s => String(s == null ? "" : s).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d").replace(/\s+/g, " ").trim();
	const soVN = s => parseFloat(String(s).replace(/[−–]/g, "-").replace(",", "."));
	let CB = null; const noi = cb => { CB = cb; };

	// ================= biểu thức =================
	const HAM = { sin: Math.sin, cos: Math.cos, tan: Math.tan, cot: x => 1 / Math.tan(x), sqrt: Math.sqrt, abs: Math.abs, ln: Math.log, log: Math.log10, exp: Math.exp };
	function chuanBT(s) {
		let t = String(s || "").trim().replace(/^\$+|\$+$/g, "").replace(/^\s*(?:y|[fg]\s*\(\s*x\s*\))\s*=\s*/i, "");
		t = t.replace(/[−–]/g, "-").replace(/[·×]|\\cdot|\\times/g, "*").replace(/:/g, "/").replace(/²/g, "^2").replace(/³/g, "^3").replace(/⁴/g, "^4").replace(/π|\\pi(?![a-z])/gi, " pi ").replace(/√\s*(\d+|[a-z])/gi, "sqrt($1)").replace(/√/g, "sqrt").replace(/\\(?:left|right|displaystyle|quad)(?![a-z])|\\[,;!]/g, " ").replace(/\\mathrm\s*\{\s*e\s*\}/g, "e");
		for (let k = 0; k < 6; k++) t = t.replace(/\\[dt]?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}/g, "(($1)/($2))").replace(/\\sqrt\s*\{([^{}]*)\}/g, "sqrt($1)").replace(/\^\s*\{([^{}]*)\}/g, "^($1)");
		return t.replace(/\\(sin|cos|tan|cot|ln|log|exp)(?![a-z])/g, "$1").replace(/\{/g, "(").replace(/\}/g, ")").replace(/(\d),(\d)/g, "$1.$2");
	}
	const N = v => ({ t: "n", v }), laSo = (n, v) => n.t === "n" && (v == null || n.v === v);
	const cong = (a, b) => laSo(a, 0) ? b : laSo(b, 0) ? a : laSo(a) && laSo(b) ? N(a.v + b.v) : b.t === "neg" ? tru(a, b.a) : { t: "+", a, b };
	const tru = (a, b) => laSo(b, 0) ? a : laSo(a, 0) ? am(b) : laSo(a) && laSo(b) ? N(a.v - b.v) : { t: "-", a, b };
	const am = a => laSo(a) ? N(-a.v) : a.t === "neg" ? a.a : { t: "neg", a };
	const nhan = (a, b) => laSo(a, 0) || laSo(b, 0) ? N(0) : laSo(a, 1) ? b : laSo(b, 1) ? a : laSo(a) && laSo(b) ? N(a.v * b.v) : { t: "*", a, b };
	const chia = (a, b) => laSo(a, 0) ? N(0) : laSo(b, 1) ? a : { t: "/", a, b };
	const mu = (a, b) => laSo(b, 1) ? a : laSo(b, 0) ? N(1) : { t: "^", a, b };
	function docBT(s, bien) {
		bien = bien || ["x"]; const src = chuanBT(s), tk = []; let i = 0;
		if (!src.trim()) throw new Error("chưa nhập hàm số");
		while (i < src.length) { const c = src[i]; let m;
			if (/\s/.test(c)) { i++; continue; }
			if ((m = src.slice(i).match(/^\d+(?:\.\d+)?|^\.\d+/))) { tk.push({ k: "so", v: +m[0] }); i += m[0].length; continue; }
			if ((m = src.slice(i).match(/^(sqrt|sin|cos|tan|cot|abs|exp|log|ln)/i))) { tk.push({ k: "ham", v: m[0].toLowerCase() }); i += m[0].length; continue; }
			if ((m = src.slice(i).match(/^pi/i))) { tk.push({ k: "hang", v: "pi" }); i += 2; continue; }
			if (/[a-z]/i.test(c)) { const z = c.toLowerCase(); if (bien.includes(z)) tk.push({ k: "bien", v: z }); else if (z === "e") tk.push({ k: "hang", v: "e" }); else throw new Error("không hiểu “" + c + "” trong “" + String(s).trim() + "” — chỉ dùng biến " + bien.join(", ") + " và sin, cos, tan, ln, log, sqrt"); i++; continue; }
			if ("+-*/^()|".includes(c)) { tk.push({ k: c }); i++; continue; }
			throw new Error("không hiểu ký tự “" + c + "” trong “" + String(s).trim() + "”"); }
		let p = 0, sauTT = 0; const nh = () => tk[p] && tk[p].k, an = k => { if (nh() !== k) throw new Error("thiếu “" + k + "” trong “" + String(s).trim() + "”"); p++; };
		const moDau = () => { const k = nh(); return k === "so" || k === "ham" || k === "hang" || k === "bien" || k === "(" || (k === "|" && !sauTT); };
		const tong = () => { let a = tich(); while (nh() === "+" || nh() === "-") { const o = tk[p++].k, b = tich(); a = o === "+" ? cong(a, b) : tru(a, b); } return a; };
		const tich = () => { let a = thua(); for (;;) { const k = nh(); if (k === "*" || k === "/") { p++; const b = thua(); a = k === "*" ? nhan(a, b) : chia(a, b); } else if (moDau()) a = nhan(a, luy()); else return a; } };
		const thua = () => { if (nh() === "-") { p++; return am(thua()); } if (nh() === "+") { p++; return thua(); } return luy(); };
		const luy = () => { const a = nguyen(); if (nh() === "^") { p++; return mu(a, thua()); } return a; };
		const nguyen = () => { const z = tk[p]; if (!z) throw new Error("hàm số “" + String(s).trim() + "” bị thiếu ở cuối"); p++;
			if (z.k === "so") return N(z.v); if (z.k === "bien") return { t: "v", k: z.v }; if (z.k === "hang") return { t: "h", k: z.v, v: z.v === "pi" ? Math.PI : Math.E };
			if (z.k === "(") { const cu = sauTT; sauTT = 0; const a = tong(); sauTT = cu; an(")"); return a; }
			if (z.k === "|") { sauTT++; const a = tong(); sauTT--; an("|"); return { t: "f", k: "abs", a }; }
			if (z.k === "ham") { let m = null; if (nh() === "^") { p++; m = nguyen(); }
				let a; if (nh() === "(") a = nguyen(); else { if (!(nh() === "so" || nh() === "bien" || nh() === "hang")) throw new Error("sau “" + z.v + "” cần có biến hoặc ngoặc"); a = luy(); while (nh() === "so" || nh() === "bien" || nh() === "hang") a = nhan(a, luy()); }
				const f = { t: "f", k: z.v, a }; return m ? mu(f, m) : f; }
			throw new Error("biểu thức “" + String(s).trim() + "” chưa đúng gần “" + z.k + "”"); };
		const cay = tong(); if (p < tk.length) throw new Error("biểu thức “" + String(s).trim() + "” thừa ký tự “" + (tk[p].v || tk[p].k) + "”"); return cay;
	}
	function lam(n) {
		if (n.t === "n" || n.t === "h") return () => n.v; if (n.t === "v") return n.k === "x" ? x => x : (x, m) => m;
		const a = lam(n.a); if (n.t === "neg") return (x, m) => -a(x, m); if (n.t === "f") { const f = HAM[n.k]; return (x, m) => f(a(x, m)); }
		const b = lam(n.b);
		return n.t === "+" ? (x, m) => a(x, m) + b(x, m) : n.t === "-" ? (x, m) => a(x, m) - b(x, m) : n.t === "*" ? (x, m) => a(x, m) * b(x, m) : n.t === "/" ? (x, m) => a(x, m) / b(x, m) : (x, m) => Math.pow(a(x, m), b(x, m));
	}
	const coX = n => n.t === "v" ? n.k === "x" : (n.a ? coX(n.a) : false) || (n.b ? coX(n.b) : false);
	function dh(n) { // đạo hàm theo x
		if (!coX(n)) return N(0); if (n.t === "v") return N(1); if (n.t === "neg") return am(dh(n.a));
		if (n.t === "+") return cong(dh(n.a), dh(n.b)); if (n.t === "-") return tru(dh(n.a), dh(n.b));
		if (n.t === "*") return cong(nhan(dh(n.a), n.b), nhan(n.a, dh(n.b)));
		if (n.t === "/") return chia(tru(nhan(dh(n.a), n.b), nhan(n.a, dh(n.b))), mu(n.b, N(2)));
		if (n.t === "^") { if (!coX(n.b)) return nhan(nhan(n.b, mu(n.a, tru(n.b, N(1)))), dh(n.a)); if (!coX(n.a)) return nhan(nhan(n, { t: "f", k: "ln", a: n.a }), dh(n.b)); return nhan(n, dh(nhan(n.b, { t: "f", k: "ln", a: n.a }))); }
		const d = dh(n.a), F = (k, a) => ({ t: "f", k, a });
		return { sin: () => nhan(F("cos", n.a), d), cos: () => am(nhan(F("sin", n.a), d)), tan: () => chia(d, mu(F("cos", n.a), N(2))), cot: () => am(chia(d, mu(F("sin", n.a), N(2)))), sqrt: () => chia(d, nhan(N(2), n)), abs: () => nhan(chia(n.a, n), d), ln: () => chia(d, n.a), log: () => chia(d, nhan(n.a, N(Math.LN10))), exp: () => nhan(n, d) }[n.k]();
	}
	const soTex = v => String(+(+v).toFixed(6)).replace(".", "{,}");
	function raTex(n) {
		const cap = z => z.t === "+" || z.t === "-" ? 1 : z.t === "neg" || (z.t === "n" && z.v < 0) ? 1.5 : z.t === "*" ? 2 : z.t === "/" ? 3 : 4, ng = (z, c) => cap(z) < c ? "\\left(" + raTex(z) + "\\right)" : raTex(z);
		if (n.t === "n") return soTex(n.v); if (n.t === "h") return n.k === "pi" ? "\\pi " : "\\mathrm{e}"; if (n.t === "v") return n.k; if (n.t === "neg") return "-" + ng(n.a, 2);
		if (n.t === "+") return raTex(n.a) + (cap(n.b) === 1.5 ? raTex(n.b) : "+" + raTex(n.b)); if (n.t === "-") return raTex(n.a) + "-" + ng(n.b, 2);
		if (n.t === "*") { const a = ng(n.a, 2), b = ng(n.b, 2); return a + (/^[\d]/.test(b) ? "\\cdot " : "") + b; }
		if (n.t === "/") return "\\dfrac{" + raTex(n.a) + "}{" + raTex(n.b) + "}";
		if (n.t === "^") return n.a.t === "f" && n.a.k !== "sqrt" && n.a.k !== "abs" ? "\\" + n.a.k + "^{" + raTex(n.b) + "}" + doiSo(n.a.a) : ng(n.a, 4).replace(/^\\dfrac[\s\S]*$/, z => "\\left(" + z + "\\right)") + "^{" + raTex(n.b) + "}";
		if (n.k === "sqrt") return "\\sqrt{" + raTex(n.a) + "}"; if (n.k === "abs") return "\\left|" + raTex(n.a) + "\\right|"; if (n.k === "exp") return "\\mathrm{e}^{" + raTex(n.a) + "}"; return "\\" + n.k + doiSo(n.a);
	}
	const doiSo = a => a.t === "v" || a.t === "h" || (a.t === "*" && a.a.t === "n" && a.b.t === "v") ? " " + raTex(a) : "\\left(" + raTex(a) + "\\right)";
	function ham(s, bien) { const cay = docBT(s, bien), d = dh(cay), f = lam(cay); return { cay, f, dh: lam(d), tex: raTex(cay), dhTex: raTex(d) }; }

	// ================= số đẹp =================
	const so = (x, n) => { n = n == null ? 2 : n; const z = Math.abs(x) < .5 * Math.pow(10, -n) ? 0 : x; return String(+z.toFixed(n)).replace(".", ","); };
	const soCo = (x, n) => { n = n == null ? 2 : n; const z = Math.abs(x) < .5 * Math.pow(10, -n) ? 0 : x; return z.toFixed(n).replace(".", ","); };
	const phanSo = (x, qM) => { for (let q = 1; q <= qM; q++) { const p = Math.round(x * q); if (Math.abs(x * q - p) < 1e-7 * Math.max(1, Math.abs(x))) return [p, q]; } return null; };
	const psTex = (p, q, d) => (p < 0 ? "-" : "") + (q === 1 ? (d && Math.abs(p) === 1 ? "" : Math.abs(p)) + (d || "") : "\\dfrac{" + (d && Math.abs(p) === 1 ? "" : Math.abs(p)) + (d || "") + "}{" + q + "}");
	const KHONGCP = [2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 17, 19, 21, 22, 23, 26, 29, 30, 33, 37, 41];
	function dep(x) { // số thực → TeX gọn: nguyên, phân số, căn, bội của π và e; còn lại 2 chữ số thập phân
		dep.gan = false; if (x === Infinity) return "+\\infty"; if (x === -Infinity) return "-\\infty"; if (Math.abs(x) < 1e-8) return "0";
		let r = phanSo(x, 20); if (r) return psTex(r[0], r[1]);
		if ((r = phanSo(x / Math.PI, 12))) return psTex(r[0], r[1], "\\pi "); if ((r = phanSo(x / Math.E, 6))) return psTex(r[0], r[1], "\\mathrm{e}"); if ((r = phanSo(x * Math.E, 6))) return psTex(r[0], r[1]).replace(/^(-?)(\d+)$/, "$1\\dfrac{$2}{\\mathrm{e}}");
		for (const n of KHONGCP) if ((r = phanSo(x / Math.sqrt(n), 9))) return psTex(r[0], r[1], "\\sqrt{" + n + "}");
		for (const n of KHONGCP) for (let c = 1; c <= 6; c++) for (let b = 1; b <= 6; b++) for (const d of [1, -1]) { const a = x * c - d * b * Math.sqrt(n), k = Math.round(a); if (k && Math.abs(a - k) < 1e-8) { const t = k + (d > 0 ? "+" : "-") + (b > 1 ? b : "") + "\\sqrt{" + n + "}"; return c > 1 ? "\\dfrac{" + t + "}{" + c + "}" : t; } }
		for (const k of [2, 3, 4, -2, -3, -4]) if ((r = phanSo(x / Math.exp(k), 9))) { const e = "\\mathrm{e}^{" + Math.abs(k) + "}"; return k > 0 ? psTex(r[0], r[1], e) : r[1] === 1 ? (r[0] < 0 ? "-" : "") + "\\dfrac{" + Math.abs(r[0]) + "}{" + e + "}" : (r[0] < 0 ? "-" : "") + "\\dfrac{" + Math.abs(r[0]) + "}{" + r[1] + e + "}"; }
		if (Math.abs(x) < 5 && (r = phanSo(Math.exp(x), 10)) && r[0] <= 20) return r[1] === 1 ? "\\ln " + r[0] : r[0] === 1 ? "-\\ln " + r[1] : "\\ln\\dfrac{" + r[0] + "}{" + r[1] + "}";
		dep.gan = Math.abs(x * 100 - Math.round(x * 100)) > 1e-7; return so(x).replace(",", "{,}");
	}
	const bang = x => { const t = dep(x); return (dep.gan ? "\\approx " : "=") + t; }, depG = x => { const t = dep(x); return (dep.gan ? "\\approx " : "") + t; }; // có dấu ≈ khi chỉ là số gần đúng

	// ================= tìm nghiệm, tích phân =================
	const chiaDoi = (f, a, b) => { let fa = f(a); for (let i = 0; i < 90; i++) { const c = (a + b) / 2, fc = f(c); if (!isFinite(fc)) return c; if ((fa < 0) === (fc < 0)) { a = c; fa = fc; } else b = c; } return (a + b) / 2; };
	function nghiem(f, a, b, n) { // các nghiệm đổi dấu trong [a, b] (bỏ điểm gián đoạn)
		n = n || 600; const ra = []; let xT = a, yT = f(a); if (yT === 0) ra.push(a);
		for (let i = 1; i <= n; i++) { const x = a + (b - a) * i / n, y = f(x); if (isFinite(y) && isFinite(yT)) { if (y === 0) ra.push(x); else if (yT !== 0 && (yT < 0) !== (y < 0)) { const r = chiaDoi(f, xT, x); if (Math.abs(f(r)) < 1e-3 + 1e-6 * (Math.abs(y) + Math.abs(yT))) ra.push(Math.abs(r - Math.round(r)) < 1e-10 ? Math.round(r) : r); } } xT = x; yT = y; }
		return ra;
	}
	function tichPhan(f, a, b) { const n = 2000, h = (b - a) / n; let s = f(a) + f(b); for (let i = 1; i < n; i++) s += f(a + i * h) * (i % 2 ? 4 : 2); return s * h / 3; }

	// ================= chữ toán vẽ trực tiếp (phông Computer Modern của bộ vẽ TeX) =================
	const daNap = new Map(), ctxDo = document.createElement("canvas").getContext("2d"), KY = {}; let hoiPhong = null;
	async function napPhong(svg) {
		const re = /@font-face\s*\{\s*font-family:\s*([^;]+);\s*src:\s*url\(([^)]+)\)/g, cho = []; let m;
		while ((m = re.exec(svg))) { const fam = m[1].replace(/["']/g, "").trim(); if (!daNap.has(fam)) { const ff = new FontFace("ht-" + fam, "url(" + m[2].replace(/["']/g, "") + ")"); document.fonts.add(ff); daNap.set(fam, ff.load().then(() => true, () => false)); } cho.push(daNap.get(fam)); }
		await Promise.all(cho);
	}
	function sanSang() { // nạp phông + dò mã ký tự đặc biệt, chỉ một lần
		return hoiPhong || (hoiPhong = (async () => {
			const KH = [["π", "\\pi"], ["α", "\\alpha"], ["β", "\\beta"], ["φ", "\\varphi"], ["Δ", "\\Delta"], ["∞", "\\infty"], ["≈", "\\approx"], ["·", "\\cdot"], ["→", "\\to"], ["∈", "\\in"], ["≤", "\\le"], ["≥", "\\ge"], ["-", "-"], ["′", "\\prime"]];
			const v = await CB.bienDich("$(x=1/2" + KH.map(z => "\\;" + z[1]).join("") + "$", CHU); await napPhong(v.svg);
			const g = phanTich(v.svg).muc.filter(z => z.k === "chu"), sl = g.splice(0, 6)[4]; if (sl) KY["/"] = { ho: sl.ho, ch: sl.ch }; if (g.length === KH.length) KH.forEach((z, i) => { KY[z[0]] = { ho: g[i].ho, ch: g[i].ch }; });
			return true;
		})().catch(e => { hoiPhong = null; throw e; }));
	}
	const rongKT = new Map(), rong1 = (font, ch) => { const k = font + "|" + ch; let w = rongKT.get(k); if (w == null) { ctxDo.font = font.replace("§", "100px"); w = ctxDo.measureText(ch).width / 100; rongKT.set(k, w); } return w; };
	const catLuu = new Map();
	function catChu(s, nang) { // "chữ $toán$" → [{font, ch, x, y, tl}], đơn vị em
		const kh = nang + "|" + s; let kq = catLuu.get(kh); if (kq) return kq; const ra = []; let x = 0;
		const dat = (ho, ch, tl, dy) => { const font = ho.startsWith("cm") ? "§ \"ht-" + ho + "\", " + SERIF : ho; const w = rong1(font, ch) * tl; ra.push({ font, ch, x, y: dy, tl }); x += w; };
		const toan = (t, tl, dy) => { let truoc = "("; const TL = tl * 1.1;
			for (let i = 0; i < t.length; i++) { let c = t[i];
				if (c === " ") { x += .16 * tl; continue; }
				if (c === "_" || c === "^") { let nd; if (t[i + 1] === "{") { let d = 1, j = i + 2; while (j < t.length && d) { if (t[j] === "{") d++; else if (t[j] === "}") d--; j++; } nd = t.slice(i + 2, j - 1); i = j - 1; } else nd = t[++i] || ""; toan(nd, tl * .7, dy + (c === "_" ? .2 : -.42) * tl); truoc = "a"; continue; }
				if (c === "\\" && t.slice(i + 1, i + 5) === "vec ") { const x0 = x, z = t[i + 5]; dat("cmmi10", z, TL, dy); const x1 = x, k = KY["→"]; if (k) { x = (x0 + x1) / 2 - rong1("§ \"ht-" + k.ho + "\", " + SERIF, k.ch) * TL * .3; dat(k.ho, k.ch, TL * .6, dy - (/[bdfhklt]/.test(z) ? .74 : .5) * tl); x = x1; } i += 5; truoc = "a"; continue; }
				if (c === "\\") { const m = t.slice(i + 1).match(/^[a-z]+/i); if (m) { if (!/[(\s]/.test(truoc)) x += .16 * tl; for (const z of m[0]) dat("cmr10", z, TL, dy); i += m[0].length; if (t[i + 1] !== "(") x += .16 * tl; truoc = "("; } continue; }
				if (c === "'") { const k = KY["′"]; x += .07 * tl; if (k) dat(k.ho, k.ch, TL * .75, dy - .36 * tl); else dat("cmr10", "'", TL, dy); truoc = "a"; continue; }
				if (c === "−") c = "-"; const quanHe = "=≈→∈≤≥<>".includes(c), haiNgoi = ("+·".includes(c) || c === "-") && !/[(=≈→∈≤≥<>+·;,]/.test(truoc) && truoc !== "-", kc = quanHe ? .27 * tl : haiNgoi ? .2 * tl : 0;
				x += kc; const k = KY[c];
				if (k) dat(k.ho, k.ch, TL, dy); else if (/[a-zA-Z/<>]/.test(c)) dat("cmmi10", c, TL, dy); else if (c === "|") dat("cmsy10", "j", TL, dy); else if (/[0-9()[\]+=;:,.!%?]/.test(c)) dat("cmr10", c, TL, dy); else dat("italic § " + SERIF, c, TL, dy);
				x += kc + (c === ";" ? .14 * tl : 0); truoc = c; }
		};
		String(s).split(/(\$[^$]*\$)/).forEach((m, i) => { if (!m) return; if (i % 2) toan(m.slice(1, -1), 1, 0); else dat(nang + " § " + FONT, m, 1, 0); });
		kq = { ds: ra, w: x }; if (catLuu.size > 3000) catLuu.clear(); catLuu.set(kh, kq); return kq;
	}
	const doChu = (s, co, nang) => catChu(s, nang || "700").w * co;
	// chu(ctx, "Hệ số góc $k = 2,5$", x, y, {co, mau, can: t|g|p, nang, nen}) — y là giữa dòng
	function chu(ctx, s, x, y, o) {
		o = o || {}; const co = o.co || 30, g = catChu(s, o.nang || "700"), w = g.w * co, x0 = o.can === "g" ? x - w / 2 : o.can === "p" ? x - w : x;
		ctx.save(); ctx.textAlign = "left"; ctx.textBaseline = "alphabetic"; if (o.mo != null) ctx.globalAlpha *= o.mo;
		if (o.nen) { ctx.fillStyle = o.nen === true ? "rgba(9,12,18,.72)" : o.nen; hop(ctx, x0 - co * .35, y - co * .78, w + co * .7, co * 1.56, co * .35); ctx.fill(); }
		ctx.fillStyle = o.mau || CHU; ctx.strokeStyle = o.mau || CHU; ctx.lineWidth = co * .022; ctx.lineJoin = "round";
		g.ds.forEach(z => { ctx.font = z.font.replace("§", (co * z.tl).toFixed(2) + "px"); const yy = y + co * (.34 + z.y); if (o.vien) { ctx.save(); ctx.strokeStyle = o.vien === true ? "#10151f" : o.vien; ctx.lineWidth = co * .28; ctx.strokeText(z.ch, x0 + z.x * co, yy); ctx.restore(); } ctx.fillText(z.ch, x0 + z.x * co, yy); if (z.font.startsWith("§")) ctx.strokeText(z.ch, x0 + z.x * co, yy); });
		ctx.restore(); return w;
	}
	function hangChu(ctx, ds, x, y, o) { // nhiều mẩu khác màu trên một dòng: [[chuỗi, màu], …]
		o = o || {}; const co = o.co || 30, ws = ds.map(z => doChu(z[0], co, o.nang)), tong = ws.reduce((a, b) => a + b, 0); let xx = o.can === "g" ? x - tong / 2 : o.can === "p" ? x - tong : x;
		if (o.nen) { ctx.save(); ctx.fillStyle = "rgba(255,255,255,.05)"; ctx.strokeStyle = "rgba(255,255,255,.14)"; ctx.lineWidth = 2; hop(ctx, xx - co * .7, y - co, tong + co * 1.4, co * 2, co * .6); ctx.fill(); ctx.stroke(); ctx.restore(); }
		ds.forEach((z, i) => { chu(ctx, z[0], xx, y, { co, mau: z[1], nang: o.nang }); xx += ws[i]; }); return tong;
	}
	const hop = (ctx, x, y, w, h, r) => { r = Math.min(r, w / 2, h / 2); ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); };

	// ================= tách SVG của bộ vẽ TeX thành từng nét, từng ký tự =================
	const nhanMT = (A, B) => [A[0] * B[0] + A[2] * B[1], A[1] * B[0] + A[3] * B[1], A[0] * B[2] + A[2] * B[3], A[1] * B[2] + A[3] * B[3], A[0] * B[4] + A[2] * B[5] + A[4], A[1] * B[4] + A[3] * B[5] + A[5]];
	function docMT(s) { let M = [1, 0, 0, 1, 0, 0], m; const re = /(translate|scale|rotate|matrix)\s*\(([^)]*)\)/g;
		while ((m = re.exec(s || ""))) { const a = m[2].split(/[\s,]+/).filter(Boolean).map(Number); let T;
			if (m[1] === "translate") T = [1, 0, 0, 1, a[0], a[1] || 0]; else if (m[1] === "scale") T = [a[0], 0, 0, a.length > 1 ? a[1] : a[0], 0, 0]; else if (m[1] === "matrix") T = a; else { const g = a[0] * Math.PI / 180, c = Math.cos(g), s2 = Math.sin(g); T = [c, s2, -s2, c, 0, 0]; if (a.length > 2) T = nhanMT(nhanMT([1, 0, 0, 1, a[1], a[2]], T), [1, 0, 0, 1, -a[1], -a[2]]); }
			M = nhanMT(M, T); } return M; }
	const mauLuu = new Map(), mauChuan = c => { if (!c || c === "none") return ""; if (mauLuu.has(c)) return mauLuu.get(c); ctxDo.fillStyle = "#000"; ctxDo.fillStyle = c; const r = ctxDo.fillStyle; mauLuu.set(c, r); return r; };
	function phanTich(svg) {
		const D = new DOMParser().parseFromString(svg, "image/svg+xml"), goc = D.documentElement, vb = (goc.getAttribute("viewBox") || "0 0 1 1").split(/[\s,]+/).map(Number), KEP = {}; let muc = [];
		D.querySelectorAll("clipPath").forEach(c => { KEP[c.getAttribute("id")] = c; });
		const doc = (el, ten) => { const s = el.getAttribute("style"); if (s) { const m = s.match(new RegExp("(?:^|;)\\s*" + ten + "\\s*:\\s*([^;]+)")); if (m) return m[1].trim(); } return el.getAttribute(ten); };
		const theo = v => { const id = (String(v || "").match(/url\(["']?#([^)"']+)/) || [])[1]; return id ? D.getElementById(id) : null; };
		const docHoa = (v, m) => { // nét gạch chéo, chấm…: một ô mẫu lặp lại
			const p = theo(v); if (!p || p.tagName !== "pattern") return null; const goc2 = p.getAttribute("width") ? p : D.getElementById((p.getAttribute("xlink:href") || p.getAttribute("href") || "").slice(1)); if (!goc2) return null; const w = parseFloat(goc2.getAttribute("width")), h = parseFloat(goc2.getAttribute("height")); if (!(w > 0 && h > 0)) return null;
			const g = p.querySelector("g") || p, dung = p.querySelector("use"), sy = dung && D.getElementById((dung.getAttribute("xlink:href") || dung.getAttribute("href") || "").slice(1)), cu = muc; muc = []; di(sy || p, { m: [1, 0, 0, 1, 0, 0], net: g.getAttribute("stroke") || "#000", to: g.getAttribute("fill") || "#000", lw: .4, dash: [], cap: "butt", join: "miter", a: 1, aN: 1, aT: 1, kep: [] }); const con = muc; muc = cu;
			return { w, h, T: docMT(goc2.getAttribute("patternTransform")), con, m }; };
		const docBong = v => { // tô chuyển sắc
			const g = theo(v); if (!g || !/Gradient$/.test(g.tagName)) return null; const s = (t, md) => { const z = parseFloat(g.getAttribute(t)); return isFinite(z) ? z : md; }, moc = [...g.querySelectorAll("stop")].map(z => [kep(parseFloat(z.getAttribute("offset")) || 0, 0, 1), mauChuan((z.getAttribute("stop-color") || "#000").trim())]);
			return moc.length ? { tia: g.tagName[0] === "r", fx: s("fx", .5), fy: s("fy", .5), x1: s("x1", 0), y1: s("y1", 0), x2: s("x2", 1), y2: s("y2", 0), moc } : null; };
		const di = (el, st) => {
			for (const c of el.children) {
				const t = c.tagName; if (/^(style|defs|clipPath|symbol|pattern|radialGradient|linearGradient|title)$/.test(t)) continue;
				const s = Object.assign({}, st), tf = c.getAttribute("transform"); if (tf) s.m = nhanMT(st.m, docMT(tf)); let v;
				if ((v = doc(c, "stroke")) != null) s.net = v; if ((v = doc(c, "fill")) != null) s.to = v; if ((v = doc(c, "stroke-width")) != null) s.lw = parseFloat(v); if ((v = doc(c, "stroke-dasharray")) != null) s.dash = v === "none" ? [] : v.split(/[\s,]+/).map(Number); if ((v = doc(c, "stroke-linecap")) != null) s.cap = v; if ((v = doc(c, "stroke-linejoin")) != null) s.join = v;
				if ((v = doc(c, "opacity")) != null) s.a = st.a * +v; if ((v = doc(c, "stroke-opacity")) != null) s.aN = +v; if ((v = doc(c, "fill-opacity")) != null) s.aT = +v;
				if ((v = doc(c, "clip-path")) != null) { const id = (v.match(/#([^)"']+)/) || [])[1], ce = KEP[id]; if (ce) { const P = new Path2D(); ce.querySelectorAll("path").forEach(q => P.addPath(new Path2D(q.getAttribute("d")))); s.kep = st.kep.concat([{ P, m: s.m, d: [...ce.querySelectorAll("path")].map(q => q.getAttribute("d")).join(" ") }]); } }
				if (t === "g" || t === "svg" || t === "a") { di(c, s); continue; }
				if (t === "text") {
					const ho0 = (doc(c, "font-family") || "").replace(/^["']|["']$/g, ""), cm = daNap.has(ho0), fs = parseFloat(doc(c, "font-size")) || 10, dam = /bold|[6-9]00/.test(doc(c, "font-weight") || ""), ng = /italic/.test(doc(c, "font-style") || ""), txt = c.textContent, y = +c.getAttribute("y") || 0; let x = +c.getAttribute("x") || 0;
					const font = (cm ? "" : (ng ? "italic " : "") + (dam ? "bold " : "")) + "§ " + (cm ? "\"ht-" + ho0 + "\"" : SERIF), tl = Math.hypot(s.m[0], s.m[1]);
					(cm ? [...txt] : txt.split(/(\s+)/)).forEach(ch => { if (!ch) return; const w = rong1(font, ch) * fs; if (!/^\s+$/.test(ch)) { const X = s.m[0] * x + s.m[2] * y + s.m[4] - vb[0], Y = s.m[1] * x + s.m[3] * y + s.m[5] - vb[1]; muc.push({ k: "chu", ch, ho: ho0, font, fs, x, y, m: s.m, X, Y, S: fs * tl, W: w * tl, mau: mauChuan(s.to), a: s.a, kep: s.kep, khoa: (cm ? ho0.replace(/\d+$/, "") : "vn") + "|" + ch }); } x += w; });
					continue; }
				if (t === "circle" || t === "rect") { const b = docBong(doc(c, "fill")); if (b) { const z = n => +c.getAttribute(n) || 0, tron = t === "circle"; muc.push({ k: "bong", tron, x: tron ? z("cx") - z("r") : z("x"), y: tron ? z("cy") - z("r") : z("y"), w: tron ? 2 * z("r") : z("width"), h: tron ? 2 * z("r") : z("height"), b, m: s.m, a: s.a, aT: s.aT, kep: s.kep }); continue; } }
				if (t === "rect") { const x = +c.getAttribute("x") || 0, y = +c.getAttribute("y") || 0, w = +c.getAttribute("width") || 0, h = +c.getAttribute("height") || 0, sx = Math.hypot(s.m[0], s.m[1]), P = s.m, x1 = P[0] * x + P[2] * y + P[4], y1 = P[1] * x + P[3] * y + P[5], x2 = P[0] * (x + w) + P[2] * (y + h) + P[4], y2 = P[1] * (x + w) + P[3] * (y + h) + P[5]; muc.push({ k: "gach", X: Math.min(x1, x2) - vb[0], Y: Math.min(y1, y2) - vb[1], W: Math.abs(x2 - x1) || w * sx, H: Math.abs(y2 - y1) || h * sx, mau: mauChuan(s.to), a: s.a, kep: s.kep, khoa: "gach" }); continue; }
				if (t === "path") { const d = c.getAttribute("d") || "", to = s.to && s.to !== "none" ? s.to : "", net = s.net && s.net !== "none" ? s.net : ""; if (!to && !net) continue;
					const con = []; if (net) (d.match(/M[^M]*/g) || []).forEach(z => { const e = document.createElementNS("http://www.w3.org/2000/svg", "path"); e.setAttribute("d", z); let L = 0; try { L = e.getTotalLength(); } catch (err) { } if (L > .01) con.push({ P: new Path2D(z), L }); });
					const hoa = /^url/.test(to) ? docHoa(to, s.m) : null; muc.push({ k: "net", d, hoa, P: new Path2D(d), con, dai: Math.max(0, ...con.map(z => z.L)) * Math.hypot(s.m[0], s.m[1]), m: s.m, net: /^url/.test(net) ? "" : mauChuan(net), to: /^url/.test(to) ? "" : mauChuan(to), phuc: (/^url/.test(to) && !hoa) || /^url/.test(net), lw: s.lw, dash: s.dash, cap: s.cap, join: s.join, a: s.a, aN: s.aN, aT: s.aT, kep: s.kep }); continue; }
				muc.push({ k: "khac", phuc: true, m: s.m, kep: s.kep });
			}
		};
		di(goc, { m: [1, 0, 0, 1, 0, 0], net: "none", to: "#000", lw: 1, dash: [], cap: "butt", join: "miter", a: 1, aN: 1, aT: 1, kep: [] });
		return { vb, muc };
	}

	// ================= công thức: từng ký tự =================
	const ctLuu = new Map();
	function congThuc(tex) { // tex không có $ → {muc, w, h} (đơn vị pt)
		if (!ctLuu.has(tex)) { const p = (async () => { const v = await CB.bienDich("$\\displaystyle " + CB.mauTex(tex) + "$", CHU); await napPhong(v.svg); return { muc: phanTich(v.svg).muc.filter(z => z.k === "chu" || z.k === "gach"), w: v.wPt, h: v.hPt }; })(); ctLuu.set(tex, p); p.catch(() => ctLuu.delete(tex)); if (ctLuu.size > 200) ctLuu.delete(ctLuu.keys().next().value); }
		return ctLuu.get(tex);
	}
	const hex = c => { const m = /^#([0-9a-f]{6})$/i.exec(c); return m ? [0, 2, 4].map(i => parseInt(m[1].slice(i, i + 2), 16)) : [242, 244, 248]; };
	const tronMau = (a, b, s) => { if (a === b || s <= 0) return a; if (s >= 1) return b; const x = hex(a), y = hex(b); return "rgb(" + x.map((v, i) => Math.round(lerp(v, y[i], s))).join(",") + ")"; };
	// vẽ một ký tự/gạch tại (X, Y) đã đổi ra px; S: cỡ chữ px
	function ve1(ctx, it, X, Y, S, W, H, mau, dam) {
		ctx.fillStyle = mau; if (it.k === "gach") { const o = dam * .8; ctx.fillRect(X - o, Y - o, W + 2 * o, H + 2 * o); return; }
		ctx.font = it.font.replace("§", S.toFixed(3) + "px"); ctx.fillText(it.ch, X, Y); if (dam) { ctx.strokeStyle = mau; ctx.lineWidth = 2 * dam; ctx.lineJoin = "round"; ctx.strokeText(it.ch, X, Y); }
	}
	function veCT(ctx, F, x, y, k, dam) { F.muc.forEach(it => ve1(ctx, it, x + it.X * k, y + it.Y * k, it.S * k, it.W * k, (it.H || 0) * k, it.mau, dam)); }
	function veVietCT(ctx, F, x, y, k, p, dam) { // viết từng nét: đi viền rồi tô
		const n = F.muc.length, L = 1 / (1 + (n - 1) * .22);
		F.muc.forEach((it, i) => { const q = doan(p, i * .22 * L, i * .22 * L + L); if (q <= 0) return; const X = x + it.X * k, Y = y + it.Y * k, S = (it.S || 1) * k; if (q >= 1) { ve1(ctx, it, X, Y, S, it.W * k, (it.H || 0) * k, it.mau, dam); return; }
			if (it.k === "gach") { ve1(ctx, it, X, Y, S, it.W * k * emIO(q), it.H * k, it.mau, dam); return; }
			ctx.save(); ctx.font = it.font.replace("§", S.toFixed(3) + "px"); const D = S * 3.4 * Math.max(1, it.ch.length * .6), a = emIO(q / .75); ctx.strokeStyle = it.mau; ctx.lineWidth = Math.max(1.2, S * .035); ctx.setLineDash([D * a, D * 2]); ctx.strokeText(it.ch, X, Y); ctx.setLineDash([]);
			const b = doan(q, .55, 1); if (b > 0) { ctx.globalAlpha *= b; ve1(ctx, it, X, Y, S, 0, 0, it.mau, dam); } ctx.restore(); });
	}
	const hopLuu = new Map(), hopChu = it => { if (it.k === "gach") return null; const k = it.font + "|" + it.ch; let h = hopLuu.get(k); if (!h) { ctxDo.font = it.font.replace("§", "100px"); ctxDo.textAlign = "left"; ctxDo.textBaseline = "alphabetic"; const m = ctxDo.measureText(it.ch); h = [-m.actualBoundingBoxLeft / 100, -m.actualBoundingBoxAscent / 100, m.actualBoundingBoxRight / 100, m.actualBoundingBoxDescent / 100]; hopLuu.set(k, h); } return h; };
	const pBay = s => emIO(doan(s, .14, .8)); // ký tự cũ mờ hẳn rồi mới trượt, trượt xong ký tự mới mới hiện
	function locCap(A, B, G, dy) { // bỏ (cho mờ đi – hiện lại) những cặp trượt sẽ đè lên nhau; dy: độ lệch hàng của B so với A (pt)
		const cungCo = (a, b) => !a.S || Math.max(a.S, b.S) / Math.min(a.S, b.S) < 1.16, vt = (c, e) => { const a = A.muc[c[0]], b = B.muc[c[1]], X = lerp(a.X - A.w / 2, b.X - B.w / 2, e), D = Math.abs(b.X - B.w / 2 - a.X + A.w / 2), Y = lerp(a.Y, b.Y + dy, e) - (c[2] ? Math.sin(Math.PI * e) * Math.min(D * .28, 9) : 0), S = lerp(a.S, b.S, e), h = hopChu(a); return [X + h[0] * S, Y + h[1] * S, X + h[2] * S, Y + h[3] * S]; };
		const de = (p, q) => { const w = Math.min(p[2], q[2]) - Math.max(p[0], q[0]), h = Math.min(p[3], q[3]) - Math.max(p[1], q[1]); if (w <= .15 || h <= .15) return 0; return w * h / Math.max(.01, Math.min((p[2] - p[0]) * (p[3] - p[1]), (q[2] - q[0]) * (q[3] - q[1]))); };
		let cap = G.cap.filter(c => cungCo(A.muc[c[0]], B.muc[c[1]]));
		const day = () => { const co = new Set(cap.map(c => c[0] + "," + c[1])); cap.forEach(c => { let n = 1; for (let t = 1; co.has((c[0] + t) + "," + (c[1] + t)); t++) n++; for (let t = 1; co.has((c[0] - t) + "," + (c[1] - t)); t++) n++; c.n = n; const a = A.muc[c[0]], b = B.muc[c[1]]; c.xa = Math.hypot(b.X - B.w / 2 - a.X + A.w / 2, b.Y + dy - a.Y); }); }; day();
		cap = cap.filter(c => { const a = A.muc[c[0]]; return a.k === "gach" || c.n > 1 || /[a-zA-Z0-9]/.test(a.ch) && !/cmsy|cmex/.test(a.ho) || Math.abs(B.muc[c[1]].X - B.w / 2 - a.X + A.w / 2) < 7; }); day();
		for (let v = 0; v < 200; v++) { let xau = null; const ch = cap.filter(c => A.muc[c[0]].k !== "gach"), K = [.12, .25, .38, .5, .62, .75, .88].map(e => ch.map(c => vt(c, e))), a0 = ch.map(c => vt(c, 0)), a1 = ch.map(c => vt(c, 1));
			for (let i = 0; i < ch.length && !xau; i++) for (let j = i + 1; j < ch.length && !xau; j++) if (de(a0[i], a0[j]) < .08 && de(a1[i], a1[j]) < .08 && K.some(z => de(z[i], z[j]) > .1)) { const p = ch[i], q = ch[j]; xau = p[2] !== q[2] ? (p[2] ? p : q) : p.n !== q.n ? (p.n < q.n ? p : q) : p.xa > q.xa ? p : q; }
			if (!xau) break; cap = cap.filter(c => c !== xau); day(); }
		const da = new Set(cap.map(c => c[0])), db = new Set(cap.map(c => c[1])); return { cap, bo: A.muc.map((x, z) => z).filter(z => !da.has(z)), them: B.muc.map((x, z) => z).filter(z => !db.has(z)) };
	}
	function ghepKT(A, B) { // ghép ký tự chung của hai công thức: dãy con chung dài nhất, rồi phần còn lại cùng ký hiệu gần nhau
		const a = A.muc, b = B.muc, n = a.length, m = b.length, T = Array.from({ length: n + 1 }, () => new Uint16Array(m + 1));
		for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) T[i][j] = a[i].khoa === b[j].khoa ? T[i + 1][j + 1] + 1 : Math.max(T[i + 1][j], T[i][j + 1]);
		const cap = [], da = new Set(), db = new Set(); let i = 0, j = 0;
		while (i < n && j < m) { if (a[i].khoa === b[j].khoa && T[i][j] === T[i + 1][j + 1] + 1) { cap.push([i, j, 0]); da.add(i); db.add(j); i++; j++; } else if (T[i + 1][j] >= T[i][j + 1]) i++; else j++; }
		a.forEach((x, i2) => { if (da.has(i2)) return; let tot = -1, d = Infinity; b.forEach((y, j2) => { if (db.has(j2) || y.khoa !== x.khoa) return; const z = Math.hypot(x.X - y.X, x.Y - y.Y); if (z < d) { d = z; tot = j2; } }); if (tot >= 0) { cap.push([i2, tot, 1]); da.add(i2); db.add(tot); } });
		return { cap, bo: a.map((x, z) => z).filter(z => !da.has(z)), them: b.map((x, z) => z).filter(z => !db.has(z)) };
	}
	function veBienDoi(ctx, A, B, G, xA, yA, xB, yB, k, s, dam, giuA) { // s: 0 → A, 1 → B
		const e = pBay(s), aBo = 1 - doan(s, 0, .28), aThem = doan(s, .68, 1);
		if (giuA) veCT(ctx, A, xA, yA, k, dam);
		else if (aBo > 0) { ctx.save(); ctx.globalAlpha *= aBo; G.bo.forEach(i => { const z = A.muc[i], c = 1 - .35 * (1 - aBo); ve1(ctx, z, xA + z.X * k + z.W * k * (1 - c) / 2, yA + z.Y * k - 6 * (1 - aBo) * k * .4, z.S ? z.S * k * c : 0, z.W * k * c, (z.H || 0) * k, z.mau, dam); }); ctx.restore(); }
		if (giuA) { ctx.save(); ctx.globalAlpha *= .2 + .8 * doan(e, .3, .7); } // bản sao rời dòng cũ: mờ lúc còn đè lên dòng cũ
		G.cap.forEach(([i, j, xa]) => { const a = A.muc[i], b = B.muc[j], X = lerp(xA + a.X * k, xB + b.X * k, e), D = Math.abs((xB + b.X * k) - (xA + a.X * k)), Y = lerp(yA + a.Y * k, yB + b.Y * k, e) - (xa ? Math.sin(Math.PI * e) * Math.min(D * .28, 9 * k) : 0); ve1(ctx, a, X, Y, a.S ? lerp(a.S, b.S, e) * k : 0, lerp(a.W, b.W, e) * k, lerp(a.H || 0, b.H || 0, e) * k, tronMau(a.mau, b.mau, e), dam); });
		if (giuA) ctx.restore();
		if (aThem > 0) { ctx.save(); ctx.globalAlpha *= aThem; G.them.forEach(j => { const z = B.muc[j]; ve1(ctx, z, xB + z.X * k, yB + z.Y * k + (1 - em(aThem)) * 5 * k, z.S ? z.S * k : 0, z.W * k, (z.H || 0) * k, z.mau, dam); }); ctx.restore(); }
	}
	const datChu = ctx => { ctx.textAlign = "left"; ctx.textBaseline = "alphabetic"; };

	// ================= dòng lệnh =================
	const catNgoai = (s, re) => { const ra = []; let d = 0, cur = ""; for (let i = 0; i < s.length;) { const c = s[i]; if ("({[".includes(c)) d++; else if (")}]".includes(c)) d = Math.max(0, d - 1); const m = !d && s.slice(i).match(re); if (m) { ra.push(cur); cur = ""; i += m[0].length; } else { cur += c; i++; } } ra.push(cur); return ra.map(z => z.trim()); };
	function docTS(ts, bao, them) { // trong ngoặc: cỡ | 8 giây | giữ 3 | …
		const c = { co: 1, giay: 0, giu: 0 };
		String(ts || "").split("|").map(z => z.trim()).filter(Boolean).forEach(z => { const b = chuan(z); let m;
			if ((m = b.match(/^(?:trong |dai )?(\d+(?:[.,]\d+)?)\s*(?:s|giay)$/))) c.giay = kep(soVN(m[1]), .8, 120);
			else if ((m = b.match(/^(?:co )?(\d+(?:[.,]\d+)?)$/))) c.co = kep(soVN(m[1]), .4, 2);
			else if ((m = b.match(/^giu(?: trong)?\s*(\d+(?:[.,]\d+)?)\s*(?:s|giay)?$/))) c.giu = soVN(m[1]);
			else if (!(them && them(b, c))) bao("chưa hiểu “" + z + "” — trong ngoặc dùng: 8 giây (độ dài), 1.2 (cỡ), giữ 3, @1 (hẹn giờ), nhanh, chậm"); });
		return c;
	}
	async function taoBienDoi(v, o, bao) {
		const c = docTS(v.ts, bao, (b, c2) => { if (/^(xep|xep dong|xuong dong|giu dong cu|tung dong)$/.test(b)) return c2.xep = true; if (/^(tai cho|thay|mot dong)$/.test(b)) { c2.xep = false; return true; } return false; }), ds = catNgoai(v.v.replace(/\$/g, ""), /^(?:->|→)/).filter(Boolean);
		if (ds.length < 2 && /->|→/.test(v.v)) throw new Error("biendoi: thiếu một dấu } hoặc { trong công thức (mỗi dấu { phải có dấu } đi kèm)"); if (ds.length < 2) throw new Error("biendoi cần ít nhất hai công thức, ngăn bằng dấu -> (vd: x^2-4=0 -> x^2=4 -> x=\\pm 2)");
		const F = []; for (let i = 0; i < ds.length; i++) try { F.push(await congThuc(ds[i])); } catch (e) { throw new Error("biendoi: công thức thứ " + (i + 1) + " (" + ds[i].slice(0, 40) + ") bị lỗi — " + (e.message || e)); }
		const n = F.length - 1, u = o.u * (v.tile || 1) * c.co, W = Math.max(...F.map(f => f.w)); let k = Math.min(8.2 * u, (o.cw - 40 * u) / W);
		const kc = 26 * u, cao = () => c.xep ? F.reduce((s, f) => s + f.h * k, 0) + kc * n : Math.max(...F.map(f => f.h)) * k; if (o.hMax && cao() > o.hMax) k *= Math.max(.3, (o.hMax - kc * n) / (cao() - (c.xep ? kc * n : 0)));
		const G = F.slice(1).map((f, i) => locCap(F[i], f, ghepKT(F[i], f), c.xep ? F[i].h + kc / k : (F[i].h - f.h) / 2));
		const toc = v.toc || 1, tV = Math.min(1.6, .5 + F[0].muc.length * .06) * toc, tB = 1.15 * toc; let tG = 1.0 * toc, tl = 1; if (c.giay) { tG = (c.giay - tV - n * tB) / n; if (tG < .25) { tG = .25; tl = c.giay / (tV + n * (tB + tG)); } }
		const d = (tV + n * (tB + tG)) * tl, H = cao(), dam = CB.dam() ? Math.max(.4, k * .075) : 0, yHang = []; let yy = 0; F.forEach(f => { yHang.push(c.xep ? yy : (H - f.h * k) / 2); yy += f.h * k + kc; });
		return { h: H + 16 * u, d, giu: c.giu, ve(ctx, x, y, w, h, tau) {
			ctx.save(); datChu(ctx); const X = i => x + (w - F[i].w * k) / 2, Y = i => y + 8 * u + yHang[i], t = tau / tl;
			if (t < tV) { veVietCT(ctx, F[0], X(0), Y(0), k, t / tV, dam); ctx.restore(); return; }
			const r = (t - tV) / (tB + tG), i = Math.min(n - 1, Math.floor(r)), s = kep(((r - i) * (tB + tG) - tG) / tB, 0, 1);
			if (c.xep) for (let j = 0; j < i; j++) veCT(ctx, F[j], X(j), Y(j), k, dam);
			if (r >= n || s >= 1) { if (c.xep) veCT(ctx, F[i], X(i), Y(i), k, dam); veCT(ctx, F[i + 1], X(i + 1), Y(i + 1), k, dam); } else if (s <= 0) veCT(ctx, F[i], X(i), Y(i), k, dam); else veBienDoi(ctx, F[i], F[i + 1], G[i], X(i), Y(i), X(i + 1), Y(i + 1), k, s, dam, c.xep);
			ctx.restore(); } };
	}
	async function taoCTNet(v, o) { // ct(net): viết công thức từng nét
		const F = await congThuc(v.v.replace(/^\$|\$$/g, "")), u = o.u * (v.tile || 1), k = Math.min(8.2 * u, (o.cw - 40 * u) / F.w, o.hMax ? o.hMax / F.h : Infinity), dam = CB.dam() ? Math.max(.4, k * .075) : 0, d = kep(.7 + F.muc.length * .09, 1, 4) * (v.toc || 1);
		return { h: F.h * k, d, ve(ctx, x, y, w, h, tau) { ctx.save(); datChu(ctx); veVietCT(ctx, F, x + (w - F.w * k) / 2, y, k, tau / d, dam); ctx.restore(); } };
	}
	async function taoHinhNet(v, o) { // hinh(net): dựng hình TikZ từng nét, từng điểm, từng nhãn theo thứ tự trong mã
		const u = o.u * (v.tile || 1), a0 = await CB.napHinh(v.v, o.cw * .86, Math.min(o.doc ? 760 * u : 600 * u, o.hMax || Infinity)), sv = await CB.veTikz(v.v); if (sv.loi || !sv.svg) throw new Error("hình TikZ lỗi: " + String(sv.loi || "").slice(0, 100)); await napPhong(sv.svg);
		const P = phanTich(sv.svg), k = a0.w / sv.wPt, vx = P.vb[0], vy = P.vb[1];
		const cv = document.createElement("canvas"); cv.width = a0.w; cv.height = a0.h; const cx = cv.getContext("2d"); cx.drawImage(a0.c, 0, 0); try { const id = cx.getImageData(0, 0, a0.w, a0.h), D = id.data; for (let i = 0; i < D.length; i += 4) if (D[i + 3] && Math.max(D[i], D[i + 1], D[i + 2]) - Math.min(D[i], D[i + 1], D[i + 2]) >= 42) { const m = sangMau(D[i], D[i + 1], D[i + 2], 1); D[i] = m[0]; D[i + 1] = m[1]; D[i + 2] = m[2]; } cx.putImageData(id, 0, 0); } catch (e) { } const a = { c: cv, w: a0.w, h: a0.h };
		const muc = P.muc; let T = 0; muc.forEach(z => { z.w = z.k === "net" ? (z.con.length && z.net ? .35 + Math.sqrt(z.dai) * .055 : .3) : z.k === "khac" ? .1 : .16; z.t0 = T; z.t1 = T + z.w * 1.35; T += z.w * .8; }); const cuoi = Math.max(.1, ...muc.map(z => z.t1)), d = kep(cuoi * .75, 1.6, 7) * (v.toc || 1), tF = .3;
		return { h: a.h + 10 * u, d: d + tF, rong: a.w, ve(ctx, x, y, w, h, tau) {
			const x0 = x + (w - a.w) / 2, qF = doan(tau, d, d + tF); if (qF >= 1) { ctx.drawImage(a.c, x0, y); return; }
			const T1 = tau / d * cuoi, lop = lopTam(a.w, a.h), c = lop.getContext("2d");
			muc.forEach(z => { const q = doan(T1, z.t0, z.t1); if (q <= 0 || z.phuc || z.k === "khac") return; c.save(); c.setTransform(k, 0, 0, k, -vx * k, -vy * k);
				z.kep.forEach(q2 => { c.save(); const M = q2.m, P2 = new Path2D(); P2.addPath(q2.P, new DOMMatrix(M)); c.restore(); c.clip(P2); }); c.globalAlpha = z.a;
				if (z.k === "gach") but(c, z.mau, () => c.fillRect(z.X + vx, z.Y + vy, z.W * emIO(q), z.H));
				else if (z.k === "chu") { c.globalAlpha *= em(q); const m = z.m, s = .6 + .4 * em(q); c.transform(m[0], m[1], m[2], m[3], m[4], m[5]); c.translate(z.x + z.fs * .25, z.y - z.fs * .25); c.scale(s, s); c.translate(-z.fs * .25, z.fs * .25); c.font = z.font.replace("§", z.fs + "px"); c.textBaseline = "alphabetic"; but(c, z.mau, () => c.fillText(z.ch, 0, 0)); }
				else if (z.k === "bong") { c.globalAlpha *= em(q) * z.aT; c.transform(...z.m); veBong(c, z); }
				else { c.transform(...z.m); const coNet = z.net && z.con.length; if (z.to) { c.save(); c.globalAlpha *= z.aT * (coNet ? doan(q, .5, 1) : em(q)); but(c, z.to, () => c.fill(z.P)); c.restore(); }
					if (z.hoa) { c.save(); c.globalAlpha *= z.aT * em(q); const mh = mauHoa(c, z.hoa, k); if (mh) { c.fillStyle = mh; c.fill(z.P); } c.restore(); }
					if (coNet) { c.globalAlpha *= z.aN; c.lineWidth = z.lw; c.lineCap = z.cap; c.lineJoin = z.join; const e = emIO(q); but(c, z.net, () => z.con.forEach(t => { if (q >= 1) c.setLineDash(z.dash); else c.setLineDash(gachDo(z.dash, t.L * e, t.L)); c.stroke(t.P); }), 1); } }
				c.restore(); });
			ctx.save(); ctx.globalAlpha *= 1 - qF * .999; ctx.drawImage(lop, 0, 0, a.w, a.h, x0, y, a.w, a.h); ctx.restore(); if (qF > 0) { ctx.save(); ctx.globalAlpha *= qF; ctx.drawImage(a.c, x0, y); ctx.restore(); }
		} };
	}
	// màu có sắc: sáng nhẹ; màu quá tối trên nền đen (xanh dương, tím…) thì pha thêm trắng cho đọc được
	const sangMau = (r, g, b, f) => { const z = [r, g, b].map(v => Math.min(255, v * (f || 1.12))), L = .2126 * z[0] + .7152 * z[1] + .0722 * z[2], t = L < 105 ? (105 - L) / (255 - L) : 0; return z.map(v => Math.round(v + (255 - v) * t)); };
	const sang = c => { if (!c) return c; const [r, g, b] = hex(c); if (Math.max(r, g, b) - Math.min(r, g, b) < 42) { const z = Math.round(255 - (r + g + b) / 3); return z < 20 ? "giay" : "rgb(" + z + "," + z + "," + z + ")"; } return "rgb(" + sangMau(r, g, b).join(",") + ")"; };
	const but = (c, mau, ve, net) => { const s = sang(mau); if (s !== "giay") { c[net ? "strokeStyle" : "fillStyle"] = s; ve(); return; } const cu = c.globalCompositeOperation; c.globalCompositeOperation = "destination-out"; c[net ? "strokeStyle" : "fillStyle"] = "#000"; ve(); c.globalCompositeOperation = cu; };
	function mauHoa(c, h, k, M) { // ô mẫu → CanvasPattern; M: phép biến hình cần nhân thêm (khi đã đổi toạ độ sang trang)
		const R = Math.max(2, Math.min(12, k * 1.5)), W = Math.max(1, Math.round(h.w * R)), H = Math.max(1, Math.round(h.h * R)), kh = W + "x" + H; if (h.kh !== kh) { const o = document.createElement("canvas"); o.width = W; o.height = H; const x = o.getContext("2d"); x.scale(W / h.w, H / h.h); h.con.forEach(z => { if (z.k !== "net") return; x.save(); x.transform(...z.m); if (z.to) { x.fillStyle = sang(z.to) === "giay" ? "#fff" : sang(z.to); x.fill(z.P); } if (z.net) { x.strokeStyle = sang(z.net) === "giay" ? "#fff" : sang(z.net); x.lineWidth = z.lw; x.lineCap = "square"; x.stroke(z.P); } x.restore(); }); h.o = o; h.kh = kh; }
		const p = c.createPattern(h.o, "repeat"); if (p) p.setTransform(new DOMMatrix(nhanMT(M || [1, 0, 0, 1, 0, 0], nhanMT(h.T, [h.w / W, 0, 0, h.h / H, 0, 0])))); return p; }
	function veBong(c, z) { const b = z.b, X = t => z.x + z.w * t, Y = t => z.y + z.h * t, g = b.tia ? c.createRadialGradient(X(b.fx), Y(b.fy), 0, X(.5), Y(.5), z.w / 2) : c.createLinearGradient(X(b.x1), Y(b.y1), X(b.x2), Y(b.y2)); b.moc.forEach(m => g.addColorStop(m[0], m[1])); c.fillStyle = g; c.beginPath(); if (z.tron) c.arc(X(.5), Y(.5), z.w / 2, 0, TAU); else c.rect(z.x, z.y, z.w, z.h); c.fill(); }
	let _lop = null; function lopTam(w, h) { if (!_lop) _lop = document.createElement("canvas"); if (_lop.width !== w || _lop.height !== h) { _lop.width = w; _lop.height = h; } else { const c = _lop.getContext("2d"); c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, w, h); } return _lop; }
	const gachDo = (dash, den, L) => { if (!dash.length) return [den, L * 2 + 10]; const ra = []; let s = 0, i = 0; while (s < den && ra.length < 4000) { const z = Math.min(dash[i % dash.length] || .01, den - s); ra.push(z); s += z; i++; } if (!ra.length) return [0, L * 2 + 10]; if (ra.length % 2) ra.push(L * 2 + 10); else ra[ra.length - 1] += L * 2 + 10; return ra; };

	// ================= kho hoạt hình điền ô =================
	const KHO = [], TEN = new Map();
	function dangKy(m) { m.o = m.o || []; KHO.push(m); [m.ten, m.id].concat(m.goi || []).forEach(t => TEN.set(chuan(t), m)); }
	const timMau = t => { const b = chuan(t); if (TEN.has(b)) return TEN.get(b); let tot = null, d = 0; const tu = b.split(" ").filter(z => z.length > 1); TEN.forEach((m, k) => { const kt = k.split(" "), s = tu.filter(z => kt.includes(z)).length / Math.max(tu.length, 1); if (s > d) { d = s; tot = m; } }); return d >= .99 ? tot : null; };
	const docKhoang = (s, ten) => { const m = String(s).trim().match(/^\[?\s*(-?[^;.]*?(?:\.\d+)?)\s*(?:\.\.+|…|→|->|;)\s*([^;\]]+?)\s*\]?$/); if (!m) throw new Error("“" + ten + "” cần dạng -2..3"); const a = soHoacBT(m[1], ten), b = soHoacBT(m[2], ten); if (!(b > a)) throw new Error("“" + ten + "”: số đầu phải nhỏ hơn số sau"); return [a, b]; };
	const soHoacBT = (s, ten) => { let v; try { v = lam(docBT(s, []))(0); } catch (e) { throw new Error("“" + ten + " = " + s + "” chưa phải là số"); } if (!isFinite(v)) throw new Error("“" + ten + "” chưa phải là số"); return v; };
	const docDiem = (s, ten) => { const m = String(s).trim().match(/^\(?\s*([^;,()]+(?:,\d+)?)\s*[;]\s*([^;()]+)\s*\)?$/) || String(s).trim().match(/^\(?\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*\)?$/); if (!m) throw new Error("“" + ten + "” cần dạng (3; 1)"); return [soHoacBT(m[1], ten), soHoacBT(m[2], ten)]; };
	function docLenh(v) { const ph = catNgoai(String(v || ""), /^[;\n]/).filter(Boolean), m = timMau(ph[0] || ""), P = {}, la = []; if (m) ph.slice(1).forEach(z => { const q = z.match(/^([^=]+?)\s*=\s*([\s\S]*)$/); const k = q && m.o.find(t => chuan(t.k) === chuan(q[1])); if (k) P[k.k] = q[2].trim(); else la.push(z); }); return { m, P, la, ten: ph[0] || "" }; }
	const viet = (m, P, ts) => "hoathinh" + (ts ? "(" + ts + ")" : "") + ": " + m.ten + m.o.map(t => { const g = P[t.k]; return g == null || String(g).trim() === "" ? "" : "; " + t.k + " = " + String(g).trim(); }).join("");
	async function taoHoatHinh(v, o, bao) {
		const c = docTS(v.ts, bao), L = docLenh(v.v); if (!L.m) throw new Error("chưa có hoạt hình “" + L.ten + "” — bấm nút ✨ Hoạt hình toán để chọn từ danh sách");
		L.la.forEach(z => bao("“" + L.m.ten + "” không có ô “" + z.split("=")[0].trim() + "” — có: " + (L.m.o.map(t => t.k).join(", ") || "không ô nào")));
		const m = L.m, P = {}; m.o.forEach(t => { P[t.k] = L.P[t.k] != null && L.P[t.k] !== "" ? L.P[t.k] : t.mac; if (t.kieu === "chon") { const b = chuan(P[t.k]), z = t.ds.find(q => chuan(q[0]) === b || chuan(q[1]) === b); if (!z) { bao("“" + t.k + " = " + P[t.k] + "” chưa đúng — dùng: " + t.ds.map(q => q[0]).join(", ")); P[t.k] = t.mac; } else P[t.k] = z[0]; } });
		await sanSang(); const doc = o.doc, tiLe = (doc ? m.tiLe : m.tiLeNgang) || (doc ? .92 : .5), W = doc ? 900 : 1240; let H = W * tiLe, u = o.u * (v.tile || 1) * c.co, s = Math.min((doc ? o.cw / W : Math.min(o.cw / W, 660 * o.u / H)) * (v.tile || 1) * c.co, o.cw / W); if (o.hMax) s = Math.min(s, o.hMax / H);
		const giay = (c.giay || m.giay || (m.tuGiay ? m.tuGiay(P) : 8)) * (c.giay ? 1 : v.toc || 1), cc = { W, H, doc, bao, s, giay, ham: (t, bien, ten) => { try { return ham(t, bien); } catch (e) { throw new Error((ten || "y") + ": " + e.message); } }, khoang: docKhoang, so: soHoacBT, diem: docDiem, toan: async (tex, co, mau) => { const a = await CB.napToan("$\\displaystyle " + tex + "$", (co || 30) / 10 * s, mau || CHU); return { c: a.c, w: a.w / s, h: a.h / s }; } };
		let ve; try { ve = await m.tao(P, cc); } catch (e) { throw new Error("hoạt hình “" + m.ten + "”: " + (e.message || e)); }
		return { h: H * s, d: giay, giu: c.giu, ve(ctx, x, y, w, h, tau) { ctx.save(); const a = em(tau / .35); ctx.globalAlpha *= a; ctx.translate(x + (w - W * s) / 2, y); ctx.scale(s, s); ctx.textAlign = "left"; ctx.lineJoin = "round"; ctx.lineCap = "round"; ve(ctx, kep(tau / giay, 0, 1), tau); ctx.restore(); } };
	}
	// phần tử video: gọi từ app.js. v = {k, ts, v, tile, toc, vaos}, o = {cw, u, doc, hMax}
	async function taoPhanTu(v, o, bao) {
		if (!CB) throw new Error("bộ hoạt hình chưa sẵn sàng — tải lại trang"); bao = bao || (() => { });
		const e = await (v.k === "biendoi" ? taoBienDoi(v, o, bao) : v.k === "hoathinh" ? taoHoatHinh(v, o, bao) : v.k === "hinhdong" ? window.KHoatHinh.taoHinhDong(v, o, bao) : v.k === "chi" ? window.KHoatHinh.chi.taoXem(v, o, bao) : v.k === "ct" ? taoCTNet(v, o) : taoHinhNet(v, o));
		return { loai: "ht", ht: e, h: e.h, d: e.d, coDinh: true, giu: e.giu || 0 };
	}

	return { noi, taoPhanTu, dangKy, KHO, timMau, docLenh, viet, sanSang, phanTich, congThuc, ghepKT, trong: { nhanMT, docTS, napPhong, sang, but, mauHoa, veBong, lopTam, cb: () => CB },
		cc: { TAU, kep, em, emIO, emSin, doan, lerp, MAU, CHU, MO, NEN, FONT, chuan, soVN, ham, docBT, so, soCo, dep, bang, depG, nghiem, tichPhan, chu, hangChu, doChu, hop, tronMau, phanSo } };
})();
