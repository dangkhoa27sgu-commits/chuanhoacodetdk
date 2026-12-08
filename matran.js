/* ===== matran.js — "Tạo đề theo ma trận" (trong tab Tạo đề thi).
   Giáo viên nạp file Word ma trận (+ bản đặc tả) → web đọc bảng, đối chiếu hai file, gắn từng đơn vị kiến thức với mã dạng,
   tổng kết đúng số câu theo loại × mức cần chuẩn bị (không thêm, không bớt) → lấy câu từ Ngân hàng / Sinh đề theo dạng
   → chuyển sang Tạo đề thi để tạo mã đề và xuất file.
   app.js gọi MaTran.khoiDong({ QB, napZip, taiVe, toast, kiem, TD, SinhDe }) khi mở tab Tạo đề thi. ===== */
(function () {
	"use strict";
	const LS = "kmath_matran", LS_GAN = "kmath_mt_gan";
	const MUC = ["N", "H", "V", "C"], TEN_MUC = { N: "Nhận biết", H: "Thông hiểu", V: "Vận dụng", C: "Vận dụng cao" }, NG_MUC = { N: "NB", H: "TH", V: "VD", C: "VDC" };
	const LOAI = ["tn", "ds", "tln", "tl"], TEN_LOAI = { tn: "Trắc nghiệm nhiều lựa chọn", ds: "Đúng/Sai", tln: "Trả lời ngắn", tl: "Tự luận" }, NG_LOAI = { tn: "TN", ds: "Đ/S", tln: "TLN", tl: "TL" }, PH = { tn: "I", ds: "II", tln: "III", tl: "IV" };
	const MUC_CHUAN = { Y: "N", B: "H", K: "V", G: "C" };
	const bd = s => String(s == null ? "" : s).normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/đ/g, "d").replace(/Đ/g, "D").toLowerCase();
	const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
	const chuan = s => bd(s).replace(/^[\s\dIVXivx.:)\-–]+(?=\s|[a-z])/, "").replace(/^(chuong|chu de|bai)\s+[\divx]+\s*[.:]?\s*/, "").replace(/[^a-z0-9]+/g, " ").trim();
	const soDau = s => (String(s || "").match(/^\s*(\d+(?:\.\d+)*)/) || [])[1] || "";
	const nganTen = s => soDau(s) || String(s || "").replace(/\s+/g, " ").slice(0, 28);
	const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
	const tron = (a, r) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
	const nhom = (m, k) => m.get(k) || m.set(k, []).get(k);

	// ================= 1. ĐỌC FILE WORD =================
	const con = n => Array.from((n && n.childNodes) || []).filter(x => x.nodeType === 1);
	const VO = /^w:(sdt|sdtContent|customXml|smartTag|ins|hyperlink)$/;
	function chuP(p) { let s = ""; (function di(n) { con(n).forEach(x => { const t = x.nodeName; if (t === "w:t" || t === "m:t") s += x.textContent; else if (t === "w:tab") s += " "; else if (t === "w:br" || t === "w:cr") s += "\n"; else if (!/^w:(tbl|rPr|pPr|instrText|delText|del|fldData)$/.test(t)) di(x); }); })(p); return s; }
	function chuO(tc) { const ra = []; (function di(n) { con(n).forEach(x => { if (x.nodeName === "w:p") ra.push(chuP(x)); else if (x.nodeName !== "w:tbl" && x.nodeName !== "w:tcPr") di(x); }); })(tc); return ra.join("\n").replace(/[ \t ]+/g, " ").replace(/ *\n */g, "\n").replace(/\n{2,}/g, "\n").trim(); }
	function luoi(tbl) {
		const G = [], hang = []; let id = 0;
		(function lay(n) { con(n).forEach(x => { if (x.nodeName === "w:tr") hang.push(x); else if (VO.test(x.nodeName)) lay(x); }); })(tbl);
		hang.forEach((tr, r) => {
			const row = []; let c = 0;
			const pr = con(tr).find(x => x.nodeName === "w:trPr"), gb = pr && con(pr).find(x => x.nodeName === "w:gridBefore"); if (gb) c = +gb.getAttribute("w:val") || 0;
			const oList = []; (function lay(n) { con(n).forEach(x => { if (x.nodeName === "w:tc") oList.push(x); else if (VO.test(x.nodeName)) lay(x); }); })(tr);
			oList.forEach(tc => {
				const p = con(tc).find(x => x.nodeName === "w:tcPr"); let span = 1, vm = null;
				if (p) { const gs = con(p).find(x => x.nodeName === "w:gridSpan"); if (gs) span = +gs.getAttribute("w:val") || 1; const v = con(p).find(x => x.nodeName === "w:vMerge"); if (v) vm = v.getAttribute("w:val") === "restart" ? "dau" : "tiep"; }
				let o; if (vm === "tiep" && G[r - 1] && G[r - 1][c]) { o = G[r - 1][c]; o.r2 = r; } else o = { id: ++id, chu: chuO(tc), r1: r, r2: r, c1: c, c2: c + span - 1 };
				for (let k = 0; k < span; k++) row[c + k] = o; c += span;
			});
			G.push(row);
		});
		return G;
	}
	function docXml(xml) {
		const doc = new DOMParser().parseFromString(xml, "application/xml"), body = doc.getElementsByTagName("w:body")[0], khoi = [];
		(function di(n) { con(n).forEach(x => { if (x.nodeName === "w:tbl") khoi.push({ bang: luoi(x) }); else if (x.nodeName === "w:p") { const t = chuP(x).replace(/[ \t ]+/g, " ").trim(); if (t) khoi.push({ doan: t }); } else if (VO.test(x.nodeName)) di(x); }); })(body);
		return khoi;
	}
	async function docDocx(file) {
		await A.napZip();
		const buf = file.arrayBuffer ? await file.arrayBuffer() : file, z = await window.JSZip.loadAsync(buf), f = z.file("word/document.xml");
		if (!f) throw new Error("File không phải Word .docx hợp lệ");
		return docXml(await f.async("string"));
	}

	// ================= 2. HIỂU BẢNG MA TRẬN / ĐẶC TẢ =================
	function mucTu(s) { const p = bd(s); return /van dung cao|\bvdc\b/.test(p) ? "C" : /van dung|\bvd\b/.test(p) ? "V" : /thong hieu|\bhieu\b|\bth\b/.test(p) ? "H" : /nhan biet|\bbiet\b|\bnb\b/.test(p) ? "N" : null; }
	function loaiTu(s) { const p = bd(s); return /dung.{0,3}sai|\bd\s*\/\s*s\b/.test(p) ? "ds" : /tra loi ngan|\btln\b/.test(p) ? "tln" : /tu luan/.test(p) ? "tl" : /nhieu lua chon|nhieu phuong an|lua chon|trac nghiem|tnkq/.test(p) ? "tn" : null; }
	function phanLoaiCot(s) {
		const p = bd(s).replace(/\s+/g, " ");
		if (/thoi gian|phut|ti le|ty le|%|\bdiem\b/.test(p)) return { kieu: "bo" };
		const muc = mucTu(p), loai = loaiTu(p);
		if (/\btong\b/.test(p)) return { kieu: "tong", muc, loai };
		if (muc) return { kieu: "so", muc, loai, y: /\by\b|lenh hoi/.test(p) };
		if (/^s?tt$|^so tt|^thu tu/.test(p)) return { kieu: "tt" };
		if (/yeu cau can dat|can kiem tra|chi bao|muc do kien thuc|ki nang|ky nang|muc do danh gia/.test(p)) return { kieu: "chibao" };
		if (/don vi|bai hoc|\bbai\b/.test(p)) return { kieu: "donvi" };
		if (/chuong|chu de|noi dung|mach kien thuc/.test(p)) return { kieu: "chuong", nd: /noi dung/.test(p) && !/chuong|chu de/.test(p) };
		return { kieu: "khac" };
	}
	function docSo(t) {
		t = String(t || "").trim(); if (!t) return { n: 0 };
		const m = t.match(/^(\d+)\s*(?:$|\()/); if (m) return { n: +m[1] };
		const tk = t.split(/[,;\s]+/).filter(x => /\d/.test(x) && !/^\(/.test(x)); return tk.length ? { n: tk.length, nhan: tk } : { n: 0 };
	}
	function phanTichBang(G) {
		const ncot = Math.max(0, ...G.map(r => r.length)), laSo = t => /^\(?\d+\)?$/.test(t), moi = r => [...new Set((G[r] || []).filter(o => o && o.r1 === r))];
		let d0 = -1; const hangSo = new Set();
		for (let r = 0; r < G.length; r++) {
			const os = moi(r).map(o => o.chu).filter(Boolean); if (!os.length) continue;
			if (os.every(laSo)) { hangSo.add(r); continue; }
			if (os.some(t => /^\d+$/.test(t)) && os.some(t => /[a-zA-ZÀ-ỹ]{3,}/.test(t) && !mucTu(t) && !/^(tt|stt|tổng)/i.test(t))) { d0 = r; break; }
		}
		if (d0 < 0) return { cot: [], dong: [], o: [] };
		const cot = [];
		for (let c = 0; c < ncot; c++) { const ts = []; for (let r = 0; r < d0; r++) { if (hangSo.has(r)) continue; const o = G[r] && G[r][c]; if (o && o.chu && !ts.includes(o.chu)) ts.push(o.chu); } const duong = ts.join(" › "); cot.push(Object.assign({ c, duong }, phanLoaiCot(duong))); }
		if (!cot.some(x => x.kieu === "donvi")) { const ch = cot.filter(x => x.kieu === "chuong"); if (ch.some(x => x.nd) && ch.some(x => !x.nd)) ch.filter(x => x.nd).forEach(x => { x.kieu = "donvi"; }); }
		const ttc = (cot.find(x => x.kieu === "tt") || {}).c;
		const lay = (r, k) => { const ttO = ttc != null ? G[r][ttc] : null, seen = new Set(), out = []; cot.forEach(cc => { if (cc.kieu !== k) return; const o = G[r][cc.c]; if (!o || seen.has(o) || o === ttO) return; seen.add(o); if (o.chu) out.push(o.chu); }); return out.join("\n").trim(); };
		const dong = [], rDong = new Map(); let cur = "", tongR = -1;
		for (let r = d0; r < G.length; r++) {
			if (hangSo.has(r) || !G[r]) continue;
			const tt = ttc != null && G[r][ttc] ? G[r][ttc].chu : "", ch = lay(r, "chuong"), dv = lay(r, "donvi"), cb = lay(r, "chibao"), dau = bd((tt + " " + ch + " " + dv).trim());
			if (/^(tong|ti le|ty le|cong)\b/.test(dau)) { if (/^tong/.test(dau)) tongR = r; break; }
			const coSo = cot.some(cc => cc.kieu === "so" && G[r][cc.c] && G[r][cc.c].r1 === r && /\d/.test(G[r][cc.c].chu));
			if (!dv && !ch) continue;
			if (!dv && ch && !coSo && !cb && cot.some(x => x.kieu === "donvi")) { cur = ch; continue; }
			const chuong = (ch || cur).replace(/\n/g, " "); cur = chuong;
			rDong.set(r, dong.length); dong.push({ chuong, ten: (dv || ch).replace(/\n/g, " "), tt, chibao: cb });
		}
		const o = [], seen = new Set();
		cot.forEach(cc => { if (cc.kieu !== "so") return; for (const [r] of rDong) { const ow = G[r][cc.c]; if (!ow || seen.has(ow)) continue; seen.add(ow); const ds = []; for (let rr = ow.r1; rr <= ow.r2; rr++) if (rDong.has(rr)) ds.push(rDong.get(rr)); const v = docSo(ow.chu); if (!ds.length || !v.n) continue; o.push({ dong: ds, loai: cc.loai, muc: cc.muc, n: v.n, nhan: v.nhan, y: !!cc.y }); } });
		const kiem = [];
		if (tongR >= 0) { const s2 = new Set(); cot.forEach(cc => { if (cc.kieu !== "so") return; const ow = G[tongR][cc.c]; if (!ow || s2.has(ow) || ow.r1 !== tongR || !ow.chu) return; s2.add(ow); kiem.push({ muc: cc.muc, loai: cc.loai, doc: docSo(ow.chu).n, tinh: o.filter(x => x.muc === cc.muc && x.loai === cc.loai).reduce((s, x) => s + x.n, 0) }); }); }
		return { cot, dong, o, kiem, coLoai: cot.some(x => x.kieu === "so" && x.loai), coChiBao: cot.some(x => x.kieu === "chibao") };
	}
	function docLuat(doan) {
		const luat = {}, nguon = []; let diemTN = 0;
		doan.forEach(t => {
			const p = bd(t), loai = /dung.{0,3}sai/.test(p) ? "ds" : /tra loi ngan/.test(p) ? "tln" : /tu luan/.test(p) ? "tl" : /trac nghiem|lua chon/.test(p) ? "tn" : null;
			const d = p.match(/(\d+[,.]\d+|\d+)\s*diem\s*\/\s*cau/); if (d && /trac nghiem/.test(p) && !diemTN) diemTN = +d[1].replace(",", ".");
			if (!loai) return; let q = p; const ms = [];
			if (/van dung cao/.test(q)) { ms.push("C"); q = q.replace(/van dung cao/g, ""); }
			if (/van dung/.test(q)) ms.push("V"); if (/thong hieu/.test(q)) ms.push("H"); if (/nhan biet/.test(q)) ms.push("N");
			if (!ms.length) return; let dung = false; ms.forEach(m => { if (!luat[m]) { luat[m] = loai; dung = true; } }); if (dung) nguon.push(t);
		});
		return { luat, nguon, diemTN };
	}
	function tachChiBao(t) {
		const out = {}; if (!t) return out; const re = /(nhận biết|thông hiểu|vận dụng cao|vận dụng|biết|hiểu)\s*:/gi, parts = []; let m, last = null;
		while ((m = re.exec(t))) { if (last) parts.push([last.muc, t.slice(last.end, m.index)]); last = { muc: mucTu(m[1]), end: re.lastIndex }; }
		if (last) parts.push([last.muc, t.slice(last.end)]);
		parts.forEach(([mu, s]) => { const ds = s.split(/\n|(?:^|\s)[-–•+]\s+|(?<=[.;])\s*[-–•]\s*/).map(x => x.replace(/^[\s*\-–•+]+|[\s*]+$/g, "").trim()).filter(x => x.length > 3); if (ds.length) (out[mu] = out[mu] || []).push(...ds); });
		return out;
	}
	// từ các khối (đoạn + bảng) của 1 file → bảng chính + tiêu đề + lưu ý
	function hieuTep(khoi) {
		let tot = null, viTri = -1, best = -1;
		khoi.forEach((k, i) => { if (!k.bang) return; const p = phanTichBang(k.bang), d = p.cot.filter(c => c.kieu === "so").length * 10 + p.dong.length; if (p.dong.length && p.o.length && d > best) { best = d; tot = p; viTri = i; } });
		if (!tot) return null;
		tot.tieuDe = khoi.slice(0, viTri).filter(k => k.doan).map(k => k.doan).slice(-4);
		tot.sau = khoi.slice(viTri + 1).filter(k => k.doan).map(k => k.doan);
		return tot;
	}
	function lopTu(s) { const p = bd(s), m = p.match(/(?:toan|lop|khoi)\s*(1[0-2])/); return m ? String(+m[1] - 10) : ""; }

	// ---- đối chiếu ma trận ↔ đặc tả: theo chương × (loại) × mức ----
	function khoaO(doc, x, coLoai) { return chuan(doc.dong[x.dong[0]].chuong) + "|" + (coLoai ? x.loai || "" : "") + "|" + x.muc; }
	function moTa(doc, x) { const ds = x.dong.map(i => nganTen(doc.dong[i].ten)); return x.n + (x.loai === "ds" && x.y ? " ý" : " câu") + (ds.length > 1 ? " chung cho " + ds[0] + " – " + ds[ds.length - 1] : " ở " + ds[0]); }
	function soSanh(M) {
		const mt = M, dt = M.dt; if (!dt) return [];
		const coLoai = mt.coLoai && dt.coLoai, gom = doc => { const m = new Map(); doc.o.forEach(x => nhom(m, khoaO(doc, x, coLoai)).push(x)); return m; };
		const ky = (doc, xs) => xs.map(x => x.dong.map(i => chuan(doc.dong[i].ten)).join("+") + "=" + x.n).sort().join(";");
		const A1 = gom(mt), B1 = gom(dt), lech = [];
		new Set([...A1.keys(), ...B1.keys()]).forEach(k => {
			const a = A1.get(k) || [], b = B1.get(k) || []; if (ky(mt, a) === ky(dt, b)) return;
			const [ch, lo, mu] = k.split("|"), x0 = a[0] || b[0], doc0 = a[0] ? mt : dt;
			lech.push({ khoa: k, chuong: doc0.dong[x0.dong[0]].chuong, loai: lo, muc: mu, mt: a.map(x => moTa(mt, x)).join("; ") || "không có", dt: b.map(x => moTa(dt, x)).join("; ") || "không có", chon: "mt" });
		});
		return lech;
	}
	function dongMT(M, d) { const k = chuan(d.ten); let i = M.dong.findIndex(x => chuan(x.ten) === k); if (i < 0) { M.dong.push({ chuong: d.chuong, ten: d.ten, tt: d.tt, chibao: d.chibao, tuDacTa: true }); i = M.dong.length - 1; } return i; }
	function oHieuLuc(M) {
		if (!M.dt || !M.lech || !M.lech.length) return M.o;
		const coLoai = M.coLoai && M.dt.coLoai; let o = M.o.slice();
		M.lech.forEach(L => { if (L.chon !== "dt") return; o = o.filter(x => khoaO(M, x, coLoai) !== L.khoa); M.dt.o.filter(x => khoaO(M.dt, x, coLoai) === L.khoa).forEach(x => o.push(Object.assign({}, x, { dong: x.dong.map(i => dongMT(M, M.dt.dong[i])) }))); });
		return o;
	}
	// chỉ báo (đặc tả) cho từng đơn vị
	function chiBaoCua(M, i) { const d = M.dong[i]; let t = d.chibao; if (!t && M.dt) { const k = chuan(d.ten), x = M.dt.dong.find(z => chuan(z.ten) === k); t = x && x.chibao; } return tachChiBao(t || ""); }

	// ---- ô câu cần chuẩn bị (slot) ----
	function taoSlot(M) {
		const o = oHieuLuc(M), out = [], pool = new Map(), canhBao = [];
		o.forEach(x => {
			const loai = x.loai || (M.luat || {})[x.muc] || null;
			if (loai === "ds" && M.donViDS === "y") { nhom(pool, x.dong.join(",")).push(...Array(x.n).fill(x.muc)); return; }
			const k = (loai || "?") + "|" + x.muc + "|" + x.dong.join(","), cu = out.find(s => s.khoa === k);
			if (cu) cu.n += x.n; else out.push({ khoa: k, loai, muc: x.muc, n: x.n, dong: x.dong.slice() });
		});
		const thua = new Map(), xep = a => a.sort((p, q) => MUC.indexOf(p.m) - MUC.indexOf(q.m));
		const dsSlot = (ys, dong) => { const y = {}; ys.forEach(m => { y[m] = (y[m] || 0) + 1; }); const cao = MUC.filter(m => y[m]).pop(), k = "ds|" + dong.join(",") + "|" + MUC.map(m => (y[m] || 0)).join(""), da = out.filter(s => s.khoa.startsWith(k)).length; return { khoa: k + "#" + da, loai: "ds", muc: (M.dsMuc || {})[k + "#" + da] || cao, mucGoc: cao, n: 1, y, dong }; };
		pool.forEach((ys, k) => { const dong = k.split(",").map(Number), a = xep(ys.map(m => ({ m, dong }))); while (a.length >= 4) { const c = a.splice(0, 4); out.push(dsSlot(c.map(z => z.m), dong)); } if (a.length) nhom(thua, chuan(M.dong[dong[0]].chuong)).push(...a); });
		thua.forEach(a => { xep(a); while (a.length >= 4) { const c = a.splice(0, 4); out.push(dsSlot(c.map(z => z.m), [...new Set(c.flatMap(z => z.dong))].sort((p, q) => p - q))); } if (a.length) canhBao.push("Còn " + a.length + " ý Đúng/Sai lẻ (không đủ 4 ý thành 1 câu) ở " + M.dong[a[0].dong[0]].chuong); });
		out.sort((a, b) => LOAI.indexOf(a.loai) - LOAI.indexOf(b.loai) || Math.min(...a.dong) - Math.min(...b.dong) || MUC.indexOf(a.muc) - MUC.indexOf(b.muc));
		out.forEach(s => { s.ma = [...new Set(s.dong.flatMap(i => (M.gan || {})[i] || []))]; });
		out.canhBao = canhBao; return out;
	}

	// ================= 3. GẮN ĐƠN VỊ KIẾN THỨC → MÃ DẠNG =================
	// luật chắc chắn (tên bài SGK cũ & mới → mã ID6). dung: dừng không xét luật sau.
	const LUAT_MA = [
		[/dong bien|nghich bien|tinh don dieu|\bdon dieu\b/, ["2D1-1"]], [/cuc tri/, ["2D1-2"]], [/gia tri lon nhat|gia tri nho nhat|\bgtln\b|\bgtnn\b/, ["2D1-3"]], [/tiem can/, ["2D1-4"], 1],
		[/khao sat|bang bien thien|ve do thi|do thi (cua )?(cac )?ham so/, ["2D1-5"]],
		[/nguyen ham/, ["2D4-1"], 1], [/ung dung.{0,30}tich phan|tich phan.{0,30}ung dung/, ["2D4-3"], 1], [/tich phan/, ["2D4-2"], 1],
		[/toa do (cua )?(mot )?vec ?to|he truc toa do|bieu thuc toa do|toa do (cua )?diem/, ["2H2-2"], 1], [/vec ?to.{0,40}khong gian|khong gian.{0,20}vec ?to|phep toan vec ?to/, ["2H2-1"], 1],
		[/phuong trinh mat phang/, ["2H5-1"]], [/phuong trinh duong thang.{0,30}(khong gian|oxyz)|duong thang trong khong gian/, ["2H5-2"]], [/phuong trinh mat cau/, ["2H5-3"]],
		[/khoang bien thien|khoang tu phan vi/, ["2D3-1"], 1], [/phuong sai|do lech chuan/, ["2D3-2"], 1],
		[/xac suat co dieu kien/, ["2D6-1"]], [/xac suat toan phan|bayes/, ["2D6-2"]],
		[/luy thua/, ["1D6-1"], 1], [/(bat )?phuong trinh (mu|logarit)|phuong trinh.{0,20}bat phuong trinh mu/, ["1D6-4"], 1], [/ham so mu|ham so logarit/, ["1D6-3"]], [/logarit/, ["1D6-2"], 1],
		[/the tich.{0,25}(khoi|hinh) (da dien|chop|lang tru)|the tich khoi (chop|lang tru|da dien)|the tich cua khoi da dien/, ["1H8-7"], 1], [/lang tru dung|chop deu/, ["1H8-7"]],
		[/hai duong thang vuong goc/, ["1H8-1"], 1], [/duong thang vuong goc (voi )?mat phang/, ["1H8-2"], 1], [/phep chieu vuong goc/, ["1H8-3"]], [/hai mat phang vuong goc/, ["1H8-4"], 1], [/khoang cach/, ["1H8-5"]], [/goc giua duong thang va mat phang|goc nhi dien/, ["1H8-6"]],
		[/cap so cong/, ["1D2-2"]], [/cap so nhan/, ["1D2-3"]], [/\bday so\b/, ["1D2-1"]],
		[/gioi han (cua )?day so/, ["1D3-1"]], [/gioi han (cua )?ham so/, ["1D3-2"]], [/ham so lien tuc/, ["1D3-3"]],
		[/dao ham cap hai/, ["1D7-3"], 1], [/quy tac (tinh )?dao ham|cac quy tac dao ham/, ["1D7-2"], 1],
		[/goc luong giac/, ["1D1-1"]], [/gia tri luong giac/, ["1D1-2"]], [/cong thuc luong giac/, ["1D1-3"]], [/ham so luong giac/, ["1D1-4"]], [/phuong trinh luong giac/, ["1D1-5"]],
		[/bien co giao|quy tac nhan xac suat/, ["1D9-1"]], [/bien co hop|quy tac cong xac suat/, ["1D9-2"]],
		[/trung binh.{0,20}ghep nhom|mot cua mau so lieu ghep nhom/, ["1D5-1"]], [/trung vi|tu phan vi/, ["1D5-2"]],
		[/hai duong thang song song/, ["1H4-2"]], [/duong thang va mat phang song song/, ["1H4-3"]], [/hai mat phang song song/, ["1H4-4"]], [/phep chieu song song/, ["1H4-6"]],
	];
	function goiYMa(ten) {
		const p = bd(ten).replace(/[^a-z0-9 ]+/g, " ").replace(/\s+/g, " "), ra = [];
		for (const [re, ma, dung] of LUAT_MA) { if (re.test(p)) { ma.forEach(m => { if (!ra.includes(m)) ra.push(m); }); if (dung) break; } }
		return ra;
	}
	const TU_BO = new Set("va cua cac mot so cho trong tren duoi bai chuong voi la de khi".split(" "));
	function goiYMo(ten, C, lop) {
		const tu = s => chuan(s).split(" ").filter(w => w && !TU_BO.has(w)), cap = a => new Set(a.slice(1).map((w, i) => a[i] + " " + w).concat(a));
		const u = cap(tu(ten)); if (!u.size) return [];
		return C.ds.filter(x => x.ma.split("-").length === 2 && x.ma[1] !== "C").map(x => { const b = cap(tu(x.ten)); let n = 0, bi = 0; u.forEach(w => { if (b.has(w)) { if (w.includes(" ")) { n += 2; bi++; } else n += 1; } }); return { ma: x.ma, bi, d: n / (u.size + 1) + (lop && x.ma[0] === lop ? 0.05 : 0) }; })
			.filter(x => x.bi > 0 && x.d >= 0.35).sort((a, b) => b.d - a.d).slice(0, 3).map(x => x.ma);
	}

	// ================= 4. NGUỒN CÂU =================
	let A = {}, M = null, BANK = null, DM = null, DMtai = null, KQ = null;
	const mucCua = c => MUC_CHUAN[c.muc] || c.muc || "";
	const maCua = c => { if (!c.lop || !c.mon || !c.chuong) return []; const a = c.lop + c.mon + c.chuong, b = c.bai ? a + "-" + c.bai : "", d = b && c.dang ? b + "-" + c.dang : ""; return [a, b, d].filter(Boolean); };
	const khopMa = (ds, ma) => ds.some(m => ma.includes(m));
	const khopKhoa = (khoa, ma) => ma.some(m => khoa === m || khoa.startsWith(m + "-"));
	async function napBank() { if (!BANK) { BANK = (await A.QB.dbTatCa()) || []; BANK.forEach(c => { c._ma = maCua(c); c._muc = mucCua(c); }); } return BANK; }
	function napDM() { if (DM) return Promise.resolve(DM); if (!DMtai) DMtai = (A.SinhDe && A.SinhDe.danhMuc ? A.SinhDe.danhMuc() : Promise.reject(new Error("chưa có bộ sinh đề"))).then(d => { DM = d.filter(x => x.khoa[1] !== "C"); veTatCa(); return DM; }).catch(e => { DMtai = null; DM = null; throw e; }); return DMtai; }
	const demNH = s => BANK ? BANK.filter(c => c.loai === s.loai && c._muc === s.muc && khopMa(c._ma, s.ma)).length : null;
	const dangSinh = s => DM ? DM.filter(d => khopKhoa(d.khoa, s.ma) && d.cach.some(c => c.loai === s.loai && c.muc === s.muc)) : null;
	const tenMa = m => { const C = A.QB.phanCay(A.QB.docCay()); return C.ten(m) || m; };

	// ================= 5. GIAO DIỆN =================
	// Trái (#mtThan, bước ② của tab Tạo đề): nạp file · tóm tắt · các lựa chọn. Phải (#mtPhai, thẻ "Ma trận"): Tổng kết · Gắn mã dạng.
	const $ = id => document.getElementById(id);
	const luu = () => { try { if (M) localStorage.setItem(LS, JSON.stringify(M)); else localStorage.removeItem(LS); } catch (e) { } };
	const ganDaLuu = () => { try { return JSON.parse(localStorage.getItem(LS_GAN) || "{}"); } catch (e) { return {}; } };
	const ghiGan = () => { const g = ganDaLuu(); M.dong.forEach((d, i) => { if (M.gan[i] && M.ganTay && M.ganTay[i]) g[chuan(d.ten)] = M.gan[i]; }); try { localStorage.setItem(LS_GAN, JSON.stringify(g)); } catch (e) { } };
	function tt(m, loi) { const e = $("tdTT"); if (e) { e.textContent = m || ""; e.classList.toggle("loi", !!loi); } }
	const cay = () => A.QB.phanCay(A.QB.docCay());
	const boSo = s => String(s || "").replace(/^(Bài|Dạng|Chương)\s+\d+\.\s*/, "");
	function ganTuDong() {
		const g = ganDaLuu(); M.gan = M.gan || {}; M.ganTay = M.ganTay || {}; M.ganNguon = M.ganNguon || {};
		M.dong.forEach((d, i) => { if (M.gan[i]) return; const k = chuan(d.ten); if (g[k]) { M.gan[i] = g[k]; M.ganNguon[i] = "nho"; return; } const r = goiYMa(d.ten); if (r.length) { M.gan[i] = r; M.ganNguon[i] = "luat"; } });
	}
	function moModel(mt, dt, tenMT, tenDT) {
		const tatCa = mt.tieuDe.concat(mt.sau).join(" "), L = docLuat(mt.sau.concat(dt ? dt.sau : []));
		M = { ten: (mt.tieuDe.join(" · ") || tenMT || "Ma trận").replace(/\s+/g, " ").slice(0, 160), tep: [tenMT, tenDT].filter(Boolean), lop: lopTu(tatCa + " " + tenMT),
			dong: mt.dong, o: mt.o, kiem: mt.kiem, coLoai: mt.coLoai, luat: mt.coLoai ? {} : L.luat, luatNguon: mt.coLoai ? [] : L.nguon, diemTN: L.diemTN,
			dt: dt ? { dong: dt.dong, o: dt.o, coLoai: dt.coLoai, kiem: dt.kiem } : null, gan: {}, ganTay: {}, ganNguon: {}, dsMuc: {} };
		const ds = M.o.filter(x => (x.loai || M.luat[x.muc]) === "ds"), tongDS = ds.reduce((s, x) => s + x.n, 0);
		M.donViDS = ds.some(x => x.y) || (tongDS >= 8 && tongDS % 4 === 0) ? "y" : "cau";
		if (!M.dong.some(d => d.chibao) && dt) M.dong.forEach(d => { const x = dt.dong.find(z => chuan(z.ten) === chuan(d.ten)); if (x) d.chibao = x.chibao; });
		M.lech = soSanh(M); ganTuDong(); KQ = null; luu(); veTatCa(); if (A.TD && A.TD.xem) A.TD.xem("mt");
		napBank().then(veTatCa).catch(() => { }); napDM().catch(() => { });
	}
	async function napTep() {
		const fM = $("mtTepMT").files[0], fD = $("mtTepDT").files[0];
		if (!fM) { veTep(); if (fD) tt("Chọn thêm file ma trận.", true); return; }
		tt("Đang đọc file…");
		try {
			const mt = hieuTep(await docDocx(fM)); if (!mt) throw new Error("không thấy bảng ma trận trong " + fM.name);
			let dt = null; if (fD) dt = hieuTep(await docDocx(fD));
			moModel(mt, dt, fM.name, fD && fD.name);
			tt(fD && !dt ? "⚠ Không đọc được bảng trong file đặc tả." : "", fD && !dt);
		} catch (e) { tt("Lỗi đọc file: " + (e.message || e), true); }
	}
	// mẫu có sẵn: Ma trận KTĐK cuối HK I Toán 12 — Sở GDĐT TP.HCM (2026–2027): 12 TN · 4 Đ/S · 6 TLN
	function mauHCM() {
		const C1 = "Chương I. Ứng dụng đạo hàm để khảo sát và vẽ đồ thị của hàm số", C2 = "Chương II. Vectơ và hệ trục tọa độ trong không gian", C3 = "Chương III. Các số đặc trưng đo mức độ phân tán của mẫu số liệu ghép nhóm";
		const dong = [[C1, "1.1. Tính đơn điệu và cực trị của hàm số"], [C1, "1.2. Giá trị lớn nhất và giá trị nhỏ nhất của hàm số"], [C1, "1.3. Đường tiệm cận của đồ thị hàm số"], [C1, "1.4. Khảo sát sự biến thiên và vẽ đồ thị hàm số. Ứng dụng thực tiễn"],
			[C2, "2.1. Vectơ và các phép toán vectơ trong không gian"], [C2, "2.2. Hệ trục tọa độ trong không gian"], [C2, "2.3. Biểu thức tọa độ của các phép toán vectơ"],
			[C3, "3.1. Khoảng biến thiên và khoảng tứ phân vị"], [C3, "3.2. Phương sai và độ lệch chuẩn"]].map(([chuong, ten]) => ({ chuong, ten, tt: "", chibao: "" }));
		const o = [], c = (d, loai, muc, n, nhan) => o.push({ dong: [d], loai, muc, n, nhan, y: loai === "ds" });
		c(0, "tn", "N", 2, ["C1", "C2"]); c(0, "tn", "H", 1, ["C11"]); c(1, "tn", "N", 1, ["C3"]); c(2, "tn", "N", 1, ["C4"]); c(3, "tn", "N", 1, ["C5"]); c(4, "tn", "N", 1, ["C6"]); c(5, "tn", "N", 1, ["C7"]); c(6, "tn", "H", 1, ["C12"]); c(7, "tn", "N", 2, ["C8", "C9"]); c(8, "tn", "N", 1, ["C10"]);
		c(0, "ds", "N", 2, ["1a", "1b"]); c(0, "ds", "H", 2, ["1c", "1d"]); c(1, "ds", "N", 2, ["2a", "2b"]); c(1, "ds", "H", 1, ["2c"]); c(1, "ds", "V", 1, ["2d"]); c(4, "ds", "N", 2, ["3a", "3b"]); c(4, "ds", "H", 1, ["3c"]); c(4, "ds", "V", 1, ["3d"]); c(7, "ds", "N", 2, ["4a", "4b"]); c(7, "ds", "H", 2, ["4c", "4d"]);
		c(0, "tln", "H", 1, ["C1"]); c(1, "tln", "V", 1, ["C2"]); c(1, "tln", "C", 1, ["C3"]); c(4, "tln", "H", 1, ["C4"]); c(4, "tln", "C", 1, ["C5"]); c(7, "tln", "H", 1, ["C6"]);
		const mt = { dong, o, kiem: [], coLoai: true, tieuDe: ["Ma trận KTĐK cuối HK I – Toán 12 – Sở GDĐT TP.HCM (2026–2027)"], sau: [] };
		moModel(mt, null, "Mẫu có sẵn", null); M.diem = { I: 3, II: 4, III: 3 }; luu(); tt("");
	}

	const chip = (t, cls, tit) => '<span class="mtChip ' + (cls || "") + '"' + (tit ? ' title="' + esc(tit) + '"' : "") + ">" + t + "</span>";
	function veTep() {
		const fM = $("mtTepMT").files[0], fD = $("mtTepDT").files[0], tenMT = fM ? fM.name : M && M.tep[0], tenDT = fD ? fD.name : M && M.tep[1];
		$("mtTenMT").textContent = tenMT || "Chọn .docx"; $("mtTenDT").textContent = tenDT || (M && M.tep.length ? "Không có" : "Không bắt buộc");
		$("mtOMT").classList.toggle("co", !!tenMT); $("mtODT").classList.toggle("co", !!tenDT);
	}
	// trái: tóm tắt + các lựa chọn cần thầy cô quyết
	function veDoc() {
		const el = $("mtDoc"); if (!M) { el.innerHTML = ""; return; }
		const S = taoSlot(M), dem = {}; S.forEach(s => { const k = s.loai || "?"; dem[k] = (dem[k] || 0) + s.n; });
		const tong = Object.values(dem).reduce((a, b) => a + b, 0), chua = S.filter(s => !s.loai), coDS = M.o.some(x => (x.loai || M.luat[x.muc]) === "ds");
		const sai = (M.kiem || []).filter(k => k.doc && k.doc !== k.tinh);
		let h = '<div class="mtTom"><b title="' + esc(M.ten) + '">' + esc(M.ten) + '</b><div class="mtSoLieu">' + LOAI.filter(l => dem[l]).map(l => chip(dem[l] + " " + NG_LOAI[l], "l-" + l)).join("") + (dem["?"] ? chip(dem["?"] + " ?", "do", "chưa rõ loại câu") : "") + chip(tong + " câu", "tong") +
			((M.kiem || []).some(k => k.doc) ? (sai.length ? chip("⚠ lệch dòng Tổng", "do", sai.map(k => NG_MUC[k.muc] + ": file " + k.doc + ", đếm " + k.tinh).join("; ")) : chip("✓ khớp dòng Tổng", "xanh")) : "") + "</div></div>";
		if (!M.coLoai) h += '<div class="mtChon"><span class="mtNhan" title="' + esc(M.luatNguon.join("\n")) + '">Loại câu</span><div class="mtLuatO">' + MUC.filter(m => M.o.some(x => x.muc === m)).map(m => '<label><i class="mtChip m-' + m + '">' + NG_MUC[m] + '</i><select class="mdO' + (M.luat[m] ? "" : " thieu") + '" data-luat="' + m + '"><option value="">—</option>' + LOAI.map(l => '<option value="' + l + '"' + (M.luat[m] === l ? " selected" : "") + ">" + NG_LOAI[l] + "</option>").join("") + "</select></label>").join("") + "</div></div>";
		if (coDS) h += '<div class="mtChon"><span class="mtNhan">Đ/S tính theo</span><div class="mtHai"><button type="button" data-dsdv="y" aria-pressed="' + (M.donViDS === "y") + '">ý</button><button type="button" data-dsdv="cau" aria-pressed="' + (M.donViDS === "cau") + '">câu</button></div></div>';
		if (chua.length) h += '<p class="mtBao do">Chọn loại câu cho mức còn trống.</p>';
		(S.canhBao || []).forEach(c => { h += '<p class="mtBao do">⚠ ' + esc(c) + "</p>"; });
		if (M.lech && M.lech.length) h += '<div class="mtLech"><span class="mtNhan do">Ma trận ≠ đặc tả</span>' + M.lech.map((L, i) => '<div class="mtLechO"><small>' + esc(L.chuong.length > 44 ? L.chuong.slice(0, 43) + "…" : L.chuong) + " · " + (L.loai ? NG_LOAI[L.loai] + " " : "") + NG_MUC[L.muc] + '</small><div class="mtHai rong"><button type="button" data-lech="' + i + '" data-v="mt" aria-pressed="' + (L.chon !== "dt") + '"><b>Ma trận</b> ' + esc(L.mt) + '</button><button type="button" data-lech="' + i + '" data-v="dt" aria-pressed="' + (L.chon === "dt") + '"><b>Đặc tả</b> ' + esc(L.dt) + "</button></div></div>").join("") + "</div>";
		else if (M.dt) h += '<p class="mtBao xanh">✓ Ma trận khớp đặc tả</p>';
		el.innerHTML = h;
		$("mtTong").textContent = tong + " câu";
	}
	function trangThai(s) {
		const nh = demNH(s), sd = dangSinh(s), nguon = $("mtNguon") ? $("mtNguon").value : "nh-sinh";
		const coNH = /nh/.test(nguon), coS = /sinh/.test(nguon), du = (coNH && nh != null && nh >= s.n) || (coS && sd && sd.length > 0), cho = (coNH && nh == null) || (coS && sd == null);
		return { nh, sd, du, thieu: !du && !cho };
	}
	// phải: bảng Tổng kết cần chuẩn bị
	function veTK() {
		const el = $("mtTK"); if (!M) { el.innerHTML = ""; return; }
		const S = taoSlot(M), C = cay(), kq = KQ || [];
		let ch = null, lo = null, h = '<div class="mtTKDau"><span>Đơn vị kiến thức</span><span>Mức</span><span>Câu</span><span>Dạng toán · chỉ báo</span><span title="Ngân hàng · Sinh đề">Nguồn</span><span>Lấy</span></div>';
		S.forEach((s, si) => {
			if (s.loai !== lo) { lo = s.loai; ch = null; const nP = S.filter(z => z.loai === lo).reduce((a, z) => a + z.n, 0); h += '<div class="mtTKPhan l-' + (lo || "x") + '"><b>' + (lo ? "Phần " + PH[lo] : "?") + "</b> " + (lo ? TEN_LOAI[lo] : "Chưa rõ loại câu") + "<i>" + nP + " câu</i></div>"; }
			const c0 = M.dong[s.dong[0]].chuong; if (c0 !== ch) { ch = c0; h += '<div class="mtTKCh">' + esc(ch) + "</div>"; }
			const T = trangThai(s), cb = s.dong.flatMap(i => (chiBaoCua(M, i)[s.muc] || [])), lay = kq[si] ? kq[si].length : null;
			const dangs = s.ma.map(m => '<span class="mtMa nho" title="' + esc(C.ten(m)) + '"><code>' + esc(m) + "</code>" + esc(boSo(C.ten(m))) + "</span>").join("");
			const cls = !s.loai || !s.ma.length ? "do" : T.du ? "" : T.thieu ? "do" : "";
			h += '<div class="mtTKDong ' + cls + '"><span class="mtTKDV">' + s.dong.map(i => esc(M.dong[i].ten)).join("<br>") + (s.dong.length > 1 ? "<small>gộp " + s.dong.length + " đơn vị</small>" : "") + "</span><span>" +
				(s.loai === "ds" && s.y ? '<select class="mdO mtMucDS" data-dsmuc="' + esc(s.khoa) + '" title="' + MUC.filter(m => s.y[m]).map(m => s.y[m] + " ý " + TEN_MUC[m]).join(", ") + '">' + MUC.filter(m => s.y[m] || m === s.muc).map(m => '<option value="' + m + '"' + (m === s.muc ? " selected" : "") + ">" + NG_MUC[m] + "</option>").join("") + "</select><small>" + MUC.filter(m => s.y[m]).map(m => s.y[m] + NG_MUC[m]).join("·") + "</small>" : chip(NG_MUC[s.muc], "m-" + s.muc)) + "</span>" +
				"<b>" + s.n + '</b><span class="mtTKDang">' + (dangs || '<button type="button" class="mtLienKet do" data-xemgan="' + s.dong[0] + '">＋ gắn mã dạng</button>') + (cb.length ? "<details><summary>" + cb.length + " chỉ báo</summary><ul>" + cb.map(x => "<li>" + esc(x) + "</li>").join("") + "</ul></details>" : "") + "</span>" +
				'<span class="mtNguon"><i title="Ngân hàng">🗂 ' + (T.nh == null ? "…" : T.nh) + '</i><i title="Sinh đề theo dạng">⚙ ' + (T.sd == null ? "…" : T.sd.length) + "</i></span><span>" + (lay == null ? "" : '<em class="' + (lay >= s.n ? "xanh" : "do") + '">' + lay + "/" + s.n + "</em>") + "</span></div>";
		});
		el.innerHTML = h;
	}
	// phải: bảng Gắn mã dạng
	function veGan() {
		const el = $("mtGan"); if (!M) { el.innerHTML = ""; return; }
		const C = cay(); let ch = null, h = "", chua = 0;
		M.dong.forEach((d, i) => {
			if (d.chuong !== ch) { ch = d.chuong; h += '<div class="mtTKCh">' + esc(ch) + "</div>"; }
			const ma = M.gan[i] || [], n = BANK ? BANK.filter(c => khopMa(c._ma, ma)).length : null, ng = M.ganNguon[i], goi = ma.length ? [] : goiYMo(d.ten, C, M.lop);
			if (!ma.length) chua++;
			h += '<div class="mtGanDong' + (ma.length ? "" : " trong") + '" id="mtGan' + i + '"><span class="mtGanTen">' + esc(d.ten) + "</span><span class=\"mtGanMa\">" +
				ma.map(m => '<span class="mtMa" title="' + esc(C.ten(m)) + '"><code>' + esc(m) + "</code>" + esc(boSo(C.ten(m)) || "?") + '<button type="button" data-boma="' + i + "|" + esc(m) + '" aria-label="Bỏ mã ' + esc(m) + '">×</button></span>').join("") +
				goi.map(m => '<button type="button" class="mtGoiNut" data-themma="' + i + "|" + m + '" title="' + esc(C.ten(m)) + '">＋ ' + m + " " + esc(boSo(C.ten(m)).slice(0, 30)) + "</button>").join("") +
				'<input class="mdO mtNhapMa" data-nhapma="' + i + '" placeholder="＋ mã" list="mtDsMa" aria-label="Thêm mã dạng">' + (ng === "luat" ? '<i class="mtTu" title="Tự gắn theo tên bài">tự gắn</i>' : "") +
				'</span><span class="mtGanSo" title="Số câu Ngân hàng">' + (n == null ? "…" : n.toLocaleString("vi-VN")) + "</span></div>";
		});
		el.innerHTML = '<div class="mtGanDau"><span>Đơn vị kiến thức</span><span>Mã bài / dạng lấy câu</span><span>Câu</span></div>' + h + '<datalist id="mtDsMa">' + C.ds.filter(x => x.ma[1] !== "C" && x.ma.includes("-")).map(x => '<option value="' + esc(x.ma) + '">' + esc(x.ten) + "</option>").join("") + "</datalist>";
		const b = $("mtSoChua"); b.textContent = chua || ""; b.hidden = !chua;
	}
	function chonThe(k) { document.querySelectorAll(".mtThe [data-mtxem]").forEach(b => b.setAttribute("aria-selected", String(b.dataset.mtxem === k))); $("mtTK").hidden = k !== "tk"; $("mtGan").hidden = k !== "gan"; }
	function veTatCa() {
		if (!$("mtThan")) return; const co = !!M;
		$("mtXoa").hidden = !co; $("mtTuyChon").hidden = !co; $("mtPhaiCo").hidden = !co; $("mtPhaiTrong").hidden = co; veTep();
		if (!co) { $("mtDoc").innerHTML = ""; $("mtTong").textContent = ""; return; }
		veDoc(); veTK(); veGan();
	}

	// ---- lấy câu → tạo đề (nút chính của tab) ----
	async function layCau() {
		const S = taoSlot(M), nguon = $("mtNguon").value, seed = Math.abs(parseInt($("mtSeed").value, 10) || 1), r = rng(seed);
		await napBank(); if (/sinh/.test(nguon)) { tt("Đang chuẩn bị bộ sinh đề…"); try { await napDM(); } catch (e) { tt("⚠ Chưa tải được bộ sinh đề — chỉ lấy từ Ngân hàng.", true); } }
		const dung = new Set(); KQ = S.map(() => []);
		const layNH = (si, can) => {
			const s = S[si], ung = BANK.filter(c => !dung.has(c.k) && c.loai === s.loai && c._muc === s.muc && khopMa(c._ma, s.ma) && !c.loiRender), g = new Map();
			tron(ung, r).forEach(c => nhom(g, c._ma[2] || c._ma[1] || c._ma[0]).push(c));
			const ds = tron([...g.values()], r); let i = 0, n = 0; while (n < can && ds.some(x => x.length)) { const x = ds[i++ % ds.length]; if (!x.length) continue; const c = x.pop(); dung.add(c.k); KQ[si].push({ nguon: "nh", rec: c }); n++; }
		};
		const laySinh = async (si, can) => {
			const s = S[si], dsD = DM ? tron(dangSinh(s).map(d => d.khoa), r) : []; if (!dsD.length || can <= 0) return;
			const so = {}; for (let i = 0; i < can; i++) { const k = dsD[i % dsD.length]; so[k] = so[k] || {}; so[k][s.loai] = (so[k][s.loai] || 0) + 1; }
			const kq = await A.SinhDe.sinhCau({ dang: Object.keys(so), so, seed: seed * 101 + si, muc: [s.muc] });
			(kq.cau || []).forEach(c => { if (KQ[si].length >= s.n) return; if (A.kiem && A.kiem(c.code, c.loai)) return; const x = A.QB.tachEx(c.code)[0]; if (!x) return; const rec = A.QB.taoBanGhi(x.raw, x.than, x.ids, "Sinh theo ma trận"); rec.loai = rec.loai || c.loai; if (!rec.muc) rec.muc = c.muc; if (dung.has(rec.k)) return; dung.add(rec.k); KQ[si].push({ nguon: "sinh", rec }); });
		};
		for (let si = 0; si < S.length; si++) {
			const s = S[si];
			if (nguon === "nh") layNH(si, s.n);
			else if (nguon === "sinh") await laySinh(si, s.n);
			else if (nguon === "nh-sinh") { layNH(si, s.n); await laySinh(si, s.n - KQ[si].length); }
			else { await laySinh(si, s.n); layNH(si, s.n - KQ[si].length); }
			tt("Đang lấy câu… " + (si + 1) + "/" + S.length);
		}
		return S;
	}
	async function taoDe() {
		if (!M) { tt("Nạp file ma trận hoặc chọn mẫu ở bước 2.", true); return; }
		const S0 = taoSlot(M);
		if (S0.some(s => !s.loai)) { tt("Còn mức chưa chọn loại câu (bước 2).", true); return; }
		if (S0.some(s => !s.ma.length)) { A.TD && A.TD.xem("mt"); chonThe("gan"); }
		const nut = $("tdTao"); nut.disabled = true;
		try {
			const S = await layCau(); veTK();
			const can = S.reduce((a, s) => a + s.n, 0), thieu = S.reduce((a, s, i) => a + Math.max(0, s.n - KQ[i].length), 0);
			if (thieu === can) { tt("Không lấy được câu nào — gắn mã dạng cho các đơn vị kiến thức.", true); A.TD.xem("mt"); chonThe("gan"); return; }
			if (thieu && !confirm("Thiếu " + thieu + "/" + can + " câu (không có nguồn đúng đơn vị + mức). Vẫn tạo đề với " + (can - thieu) + " câu?")) { tt("⚠ Thiếu " + thieu + " câu — xem thẻ Ma trận.", true); A.TD.xem("mt"); chonThe("tk"); return; }
			const chon = {}, them = [];
			S.forEach((s, i) => KQ[i].forEach(x => { (chon[PH[s.loai]] = chon[PH[s.loai]] || []).push(x.rec); if (x.nguon === "sinh") them.push(x.rec); }));
			let diem = M.diem || null; if (!diem && M.diemTN) { const nTN = S.filter(s => s.loai === "tn").reduce((a, s) => a + s.n, 0), I = +(M.diemTN * nTN).toFixed(2); diem = { I, II: 0, III: 0, IV: S.some(s => s.loai === "tl") ? +(Math.max(0, 10 - I)).toFixed(2) : 0 }; }
			await A.TD.dungMaTran({ chon, them, diem, ten: M.ten, thieu });
		} catch (e) { tt("Lỗi: " + (e.message || e), true); }
		finally { nut.disabled = false; }
	}
	function taiCSV() {
		if (!M) return; const S = taoSlot(M), C = cay(), q = v => '"' + String(v == null ? "" : v).replace(/"/g, '""') + '"';
		const dong = [["Phần", "Chương", "Đơn vị kiến thức", "Mức", "Số câu", "Ý Đ/S", "Mã dạng", "Tên bài/dạng", "Chỉ báo", "Ngân hàng", "Sinh đề (dạng)", "Đã lấy", "Câu đã lấy"]];
		S.forEach((s, i) => { const T = trangThai(s); dong.push([s.loai ? "Phần " + PH[s.loai] + " – " + TEN_LOAI[s.loai] : "?", M.dong[s.dong[0]].chuong, s.dong.map(j => M.dong[j].ten).join(" | "), TEN_MUC[s.muc], s.n, s.y ? MUC.filter(m => s.y[m]).map(m => s.y[m] + " " + NG_MUC[m]).join(", ") : "", s.ma.join(", "), s.ma.map(m => C.ten(m)).join(" | "), s.dong.flatMap(j => chiBaoCua(M, j)[s.muc] || []).join(" | "), T.nh == null ? "" : T.nh, T.sd ? T.sd.length : "", KQ ? (KQ[i] || []).length : "", KQ ? (KQ[i] || []).map(x => (x.rec.id || "?") + (x.nguon === "nh" ? "" : " (sinh)")).join(" | ") : ""]); });
		A.taiVe(new Blob(["﻿" + dong.map(r => r.map(q).join(",")).join("\r\n")], { type: "text/csv" }), "chuan-bi-theo-ma-tran.csv");
	}

	function khoiDong(api) {
		A = Object.assign(A, api || {});
		if (!$("mtThan") || $("mtThan").dataset.mo) { if (M) { BANK = null; napBank().then(veTatCa).catch(() => { }); } return; }
		$("mtThan").dataset.mo = "1";
		$("mtThan").innerHTML =
			'<div class="mtNap">' +
			'<label class="mtTep" id="mtOMT"><input type="file" accept=".docx" id="mtTepMT"><span class="mtTepIco" aria-hidden="true">▦</span><b>Ma trận</b><small id="mtTenMT"></small></label>' +
			'<label class="mtTep" id="mtODT"><input type="file" accept=".docx" id="mtTepDT"><span class="mtTepIco" aria-hidden="true">☰</span><b>Đặc tả</b><small id="mtTenDT"></small></label></div>' +
			'<div class="mtHang"><button type="button" class="mtLienKet" id="mtMauHCM">⭐ Mẫu cuối HK I Toán 12 – TP.HCM</button><button type="button" class="mtLienKet mo" id="mtXoa" hidden>× Bỏ ma trận</button></div>' +
			'<div id="mtDoc"></div>' +
			'<div class="mtTuyChon" id="mtTuyChon" hidden><label><span class="mtNhan">Nguồn câu</span><select class="mdO" id="mtNguon"><option value="nh-sinh">Ngân hàng → Sinh đề</option><option value="sinh-nh">Sinh đề → Ngân hàng</option><option value="nh">Chỉ Ngân hàng</option><option value="sinh">Chỉ Sinh đề</option></select></label>' +
			'<label><span class="mtNhan">Mã bộ số</span><span class="mtSeed"><input class="mdO" type="number" id="mtSeed" min="1"><button type="button" id="mtXuc" title="Đổi mã bộ số" aria-label="Đổi mã bộ số">🎲</button></span></label></div>';
		$("mtPhai").innerHTML =
			'<div id="mtPhaiTrong" class="tdRong"><span aria-hidden="true">▦</span><b>Chưa có ma trận</b><button type="button" class="mtLienKet" id="mtMauHCM2">⭐ Dùng mẫu TP.HCM</button></div>' +
			'<div id="mtPhaiCo" hidden><div class="mtPhaiDau"><div class="vt3Che mtThe" role="tablist"><button type="button" role="tab" data-mtxem="tk" aria-selected="true">Tổng kết cần chuẩn bị</button><button type="button" role="tab" data-mtxem="gan" aria-selected="false">Gắn mã dạng <i class="mtSoChua" id="mtSoChua" hidden></i></button></div><button type="button" class="vdNutNho" id="mtCSV" title="Tải bảng chuẩn bị (.csv, mở bằng Excel)">⬇ CSV</button></div>' +
			'<div id="mtTK" class="mtTK"></div><div id="mtGan" class="mtGan" hidden></div></div>';
		const o0 = (() => { try { return JSON.parse(localStorage.getItem(LS + "_tc") || "{}"); } catch (e) { return {}; } })();
		$("mtNguon").value = o0.nguon || "nh-sinh"; $("mtSeed").value = o0.seed || (1 + Math.floor(Math.random() * 9999));
		const luuTC = () => { try { localStorage.setItem(LS + "_tc", JSON.stringify({ nguon: $("mtNguon").value, seed: $("mtSeed").value })); } catch (e) { } };
		$("mtTepMT").addEventListener("change", napTep); $("mtTepDT").addEventListener("change", napTep);
		$("mtMauHCM").addEventListener("click", mauHCM); $("mtMauHCM2").addEventListener("click", mauHCM);
		$("mtXoa").addEventListener("click", () => { if (!confirm("Bỏ ma trận đang dùng?")) return; M = null; KQ = null; $("mtTepMT").value = ""; $("mtTepDT").value = ""; luu(); tt(""); veTatCa(); });
		$("mtNguon").addEventListener("change", () => { luuTC(); veTK(); }); $("mtSeed").addEventListener("change", luuTC);
		$("mtXuc").addEventListener("click", () => { $("mtSeed").value = 1 + Math.floor(Math.random() * 99999); luuTC(); });
		const doi = () => { KQ = null; luu(); veTatCa(); };
		$("mtDoc").addEventListener("change", e => { const t = e.target; if (!t.dataset.luat) return; M.luat[t.dataset.luat] = t.value; doi(); });
		$("mtDoc").addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.dsdv) { M.donViDS = b.dataset.dsdv; doi(); } else if (b.dataset.lech != null) { M.lech[+b.dataset.lech].chon = b.dataset.v; doi(); } });
		document.querySelector(".mtThe").addEventListener("click", e => { const b = e.target.closest("[data-mtxem]"); if (b) chonThe(b.dataset.mtxem); });
		$("mtTK").addEventListener("change", e => { const t = e.target; if (!t.dataset.dsmuc) return; M.dsMuc[t.dataset.dsmuc] = t.value; KQ = null; luu(); veTK(); });
		$("mtTK").addEventListener("click", e => { const b = e.target.closest("[data-xemgan]"); if (!b) return; chonThe("gan"); const r = $("mtGan" + b.dataset.xemgan); if (r) { r.scrollIntoView({ block: "center" }); const i = r.querySelector("input"); if (i) i.focus(); } });
		const doiMa = (i, fn) => { M.gan[i] = fn(M.gan[i] || []); M.ganTay[i] = 1; M.ganNguon[i] = "tay"; ghiGan(); KQ = null; luu(); veGan(); veTK(); };
		$("mtGan").addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.boma) { const [i, m] = b.dataset.boma.split("|"); doiMa(+i, a => a.filter(x => x !== m)); } if (b.dataset.themma) { const [i, m] = b.dataset.themma.split("|"); doiMa(+i, a => a.concat(m)); } });
		$("mtGan").addEventListener("change", e => { const t = e.target; if (t.dataset.nhapma == null) return; const ms = t.value.toUpperCase().split(/[\s,;]+/).filter(m => /^\d[A-Z]\d+(-\d+){0,2}$/.test(m)); if (!ms.length) { if (t.value.trim()) A.toast && A.toast("Mã chưa đúng — ví dụ 2D1-3 hoặc 2D1-3-2"); return; } doiMa(+t.dataset.nhapma, a => [...new Set(a.concat(ms))]); });
		$("mtCSV").addEventListener("click", taiCSV);
		try { const o = JSON.parse(localStorage.getItem(LS) || "null"); if (o && o.dong && o.o) { M = o; M.lech = M.lech || []; M.dsMuc = M.dsMuc || {}; ganTuDong(); napBank().then(veTatCa).catch(() => { }); napDM().catch(() => { }); } } catch (e) { }
		veTatCa();
	}
	window.MaTran = { khoiDong, taoDe, lamMoi: () => { BANK = null; if (M) napBank().then(veTatCa).catch(() => { }); }, _docXml: docXml, _hieuTep: hieuTep, _soSanh: soSanh, _taoSlot: taoSlot, _goiYMa: goiYMa, _docLuat: docLuat, _tachChiBao: tachChiBao, _M: () => M, _datM: m => { M = m; } };
})();
