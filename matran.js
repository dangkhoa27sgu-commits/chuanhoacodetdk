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
	const $ = id => document.getElementById(id);
	const luu = () => { try { if (M) localStorage.setItem(LS, JSON.stringify(Object.assign({}, M, { _kq: undefined }))); else localStorage.removeItem(LS); } catch (e) { } };
	const ganDaLuu = () => { try { return JSON.parse(localStorage.getItem(LS_GAN) || "{}"); } catch (e) { return {}; } };
	const ghiGan = () => { const g = ganDaLuu(); M.dong.forEach((d, i) => { if (M.gan[i] && M.ganTay && M.ganTay[i]) g[chuan(d.ten)] = M.gan[i]; }); try { localStorage.setItem(LS_GAN, JSON.stringify(g)); } catch (e) { } };
	function tt(m, loi) { const e = $("mtTT"); if (e) { e.textContent = m || ""; e.classList.toggle("loi", !!loi); } }
	function ganTuDong() {
		const g = ganDaLuu(); M.gan = M.gan || {}; M.ganTay = M.ganTay || {}; M.ganNguon = M.ganNguon || {};
		M.dong.forEach((d, i) => { if (M.gan[i]) return; const k = chuan(d.ten); if (g[k]) { M.gan[i] = g[k]; M.ganNguon[i] = "nho"; return; } const r = goiYMa(d.ten); if (r.length) { M.gan[i] = r; M.ganNguon[i] = "luat"; } });
	}
	function moModel(mt, dt, tenMT, tenDT) {
		const tatCa = mt.tieuDe.concat(mt.sau).join(" "), L = docLuat(mt.sau.concat(dt ? dt.sau : []));
		M = { ten: (mt.tieuDe.join(" · ") || tenMT || "Ma trận").replace(/\s+/g, " ").slice(0, 160), tep: [tenMT, tenDT].filter(Boolean), lop: lopTu(tatCa + " " + tenMT),
			dong: mt.dong, o: mt.o, kiem: mt.kiem, coLoai: mt.coLoai, luat: mt.coLoai ? {} : L.luat, luatNguon: mt.coLoai ? [] : L.nguon, ghiChu: mt.sau.slice(0, 8), diemTN: L.diemTN,
			dt: dt ? { dong: dt.dong, o: dt.o, coLoai: dt.coLoai, kiem: dt.kiem } : null, gan: {}, ganTay: {}, ganNguon: {}, dsMuc: {} };
		const ds = M.o.filter(x => (x.loai || M.luat[x.muc]) === "ds"), tongDS = ds.reduce((s, x) => s + x.n, 0);
		M.donViDS = ds.some(x => x.y) || (tongDS >= 8 && tongDS % 4 === 0) ? "y" : "cau";
		if (!M.dong.some(d => d.chibao) && dt) M.dong.forEach(d => { const x = dt.dong.find(z => chuan(z.ten) === chuan(d.ten)); if (x) d.chibao = x.chibao; });
		M.lech = soSanh(M); ganTuDong(); KQ = null; luu(); veTatCa(); napBank().then(veTatCa).catch(() => { }); napDM().catch(() => { });
	}
	async function napTep() {
		const fM = $("mtTepMT").files[0], fD = $("mtTepDT").files[0];
		$("mtTenMT").textContent = fM ? fM.name : "chưa chọn"; $("mtTenDT").textContent = fD ? fD.name : "chưa chọn (không bắt buộc)";
		if (!fM) return;
		tt("Đang đọc file Word…");
		try {
			const mt = hieuTep(await docDocx(fM)); if (!mt) throw new Error("Không tìm thấy bảng ma trận trong " + fM.name + " (cần các cột Nhận biết / Thông hiểu / Vận dụng …)");
			let dt = null; if (fD) { dt = hieuTep(await docDocx(fD)); if (!dt) tt("⚠ Không đọc được bảng trong file đặc tả — chỉ dùng ma trận.", true); }
			moModel(mt, dt, fM.name, fD && fD.name);
			tt("✓ Đã đọc " + fM.name + (dt ? " + " + fD.name : "") + ". Kiểm tra mục ②, ③ rồi lấy câu ở mục ⑤.");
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
		const mt = { dong, o, kiem: [], coLoai: true, tieuDe: ["MA TRẬN ĐỀ KIỂM TRA ĐỊNH KỲ CUỐI HỌC KỲ I – MÔN TOÁN 12 – SỞ GDĐT TP.HCM (2026–2027)"], sau: ["Phần I: 12 câu × 0,25 điểm; Phần II: 4 câu × 1 điểm; Phần III: 6 câu × 0,5 điểm."] };
		moModel(mt, null, "Mẫu có sẵn: Ma tran Ho Chi Minh.pdf", null); M.diem = { I: 3, II: 4, III: 3 }; luu();
		tt("✓ Đã mở mẫu ma trận TP.HCM: 12 TN · 4 Đ/S (16 ý) · 6 TLN, 3 chương, 9 đơn vị kiến thức.");
	}

	const chip = (t, cls, tit) => '<span class="mtChip ' + (cls || "") + '"' + (tit ? ' title="' + esc(tit) + '"' : "") + ">" + t + "</span>";
	function veDoc() {
		const el = $("mtDoc"); if (!M) { el.innerHTML = ""; return; }
		const S = taoSlot(M), dem = {}; S.forEach(s => { const k = s.loai || "?"; dem[k] = (dem[k] || 0) + s.n; });
		const demM = {}; oHieuLuc(M).forEach(x => { demM[x.muc] = (demM[x.muc] || 0) + x.n; });
		const tong = Object.values(dem).reduce((a, b) => a + b, 0), chua = S.filter(s => !s.loai);
		let h = '<div class="mtTom"><b>' + esc(M.ten) + "</b><span>" + esc(M.tep.join(" + ")) + "</span></div>";
		h += '<div class="mtSoLieu">' + LOAI.filter(l => dem[l]).map(l => chip(dem[l] + " " + NG_LOAI[l], "l-" + l)).join("") + (dem["?"] ? chip(dem["?"] + " câu chưa rõ loại", "do") : "") + chip("= " + tong + " câu", "tong") + '<span class="mtGach"></span>' + MUC.filter(m => demM[m]).map(m => chip(NG_MUC[m] + " " + demM[m], "m-" + m)).join("") + (M.donViDS === "y" && S.some(s => s.loai === "ds") ? "<small class=\"mtGhiNho\">số theo mức tính cả ý Đ/S</small>" : "") + "</div>";
		// kiểm dòng Tổng
		const kiem = (M.kiem || []).filter(k => k.doc);
		if (kiem.length) { const sai = kiem.filter(k => k.doc !== k.tinh); h += '<p class="mtKiem ' + (sai.length ? "do" : "xanh") + '">' + (sai.length ? "⚠ Dòng Tổng trong file lệch với số câu đếm được: " + sai.map(k => (k.loai ? NG_LOAI[k.loai] + " " : "") + NG_MUC[k.muc] + ": file ghi " + k.doc + ", đếm được " + k.tinh).join("; ") + ". Kiểm tra lại file." : "✓ Khớp dòng Tổng của file: " + kiem.map(k => (k.loai ? NG_LOAI[k.loai] + " " : "") + NG_MUC[k.muc] + " " + k.doc).join(" · ")) + "</p>"; }
		// quy tắc loại câu (ma trận kiểu cũ không có cột loại)
		if (!M.coLoai) {
			h += '<div class="mtLuat"><b>Loại câu theo mức</b> <small>(file không có cột loại câu — lấy theo phần “Lưu ý”, thầy cô xác nhận)</small><div class="mtLuatO">' + MUC.filter(m => demM[m]).map(m => '<label>' + TEN_MUC[m] + ' <select class="mdO" data-luat="' + m + '"><option value="">— chọn —</option>' + LOAI.map(l => '<option value="' + l + '"' + (M.luat[m] === l ? " selected" : "") + ">" + TEN_LOAI[l] + "</option>").join("") + "</select></label>").join("") + "</div>" +
				(M.luatNguon.length ? '<p class="mtTrich">Theo file: “' + M.luatNguon.map(esc).join("” · “") + "”</p>" : '<p class="mtKiem do">File không ghi loại câu cho từng mức — hãy chọn ở trên.</p>') + "</div>";
		}
		if (S.some(s => s.loai === "ds") || M.o.some(x => (x.loai || M.luat[x.muc]) === "ds")) h += '<div class="mtLuat"><b>Cột Đúng/Sai đếm theo</b> <select class="mdO" id="mtDonViDS"><option value="y"' + (M.donViDS === "y" ? " selected" : "") + '>ý (4 ý = 1 câu)</option><option value="cau"' + (M.donViDS === "cau" ? " selected" : "") + ">câu</option></select></div>";
		if (chua.length) h += '<p class="mtKiem do">⚠ ' + chua.reduce((s, x) => s + x.n, 0) + " câu chưa xác định loại — chọn loại câu cho mức tương ứng.</p>";
		(S.canhBao || []).forEach(c => { h += '<p class="mtKiem do">⚠ ' + esc(c) + "</p>"; });
		// lệch ma trận ↔ đặc tả
		if (M.dt) {
			if (!M.lech.length) h += '<p class="mtKiem xanh">✓ Ma trận và bản đặc tả khớp nhau (cùng đơn vị kiến thức, cùng số câu từng mức).</p>';
			else h += '<div class="mtLech"><b>⚠ Ma trận và bản đặc tả lệch nhau ở ' + M.lech.length + " chỗ — chọn theo file nào:</b>" + M.lech.map((L, i) => '<div class="mtLechO"><div><i>' + esc(nganTen(L.chuong) === L.chuong.slice(0, 28) ? L.chuong : L.chuong) + "</i> · " + (L.loai ? NG_LOAI[L.loai] + " · " : "") + TEN_MUC[L.muc] + '</div><label><input type="radio" name="mtL' + i + '" data-lech="' + i + '" value="mt"' + (L.chon !== "dt" ? " checked" : "") + "> Ma trận: " + esc(L.mt) + '</label><label><input type="radio" name="mtL' + i + '" data-lech="' + i + '" value="dt"' + (L.chon === "dt" ? " checked" : "") + "> Đặc tả: " + esc(L.dt) + "</label></div>").join("") + "</div>";
		}
		el.innerHTML = h;
	}
	function veGan() {
		const el = $("mtGan"); if (!M) { el.innerHTML = ""; return; }
		const C = A.QB.phanCay(A.QB.docCay()); let ch = null, h = '<div class="mtGanDau"><span>Đơn vị kiến thức (theo file)</span><span>Mã dạng / bài lấy câu</span><span>Ngân hàng</span></div>';
		M.dong.forEach((d, i) => {
			if (d.chuong !== ch) { ch = d.chuong; h += '<div class="mtGanCh">' + esc(ch) + "</div>"; }
			const ma = M.gan[i] || [], n = BANK ? BANK.filter(c => khopMa(c._ma, ma)).length : null, ng = M.ganNguon[i], goi = ma.length ? [] : goiYMo(d.ten, C, M.lop);
			h += '<div class="mtGanDong' + (ma.length ? "" : " trong") + '"><span class="mtGanTen">' + esc(d.ten) + (d.tuDacTa ? ' <small>(từ đặc tả)</small>' : "") + "</span><span class=\"mtGanMa\">" +
				ma.map(m => '<span class="mtMa" title="' + esc(C.ten(m) || "") + '"><code>' + esc(m) + "</code> " + esc((C.ten(m) || "chưa có tên").replace(/^(Bài|Dạng|Chương)\s+\d+\.\s*/, "")) + '<button type="button" data-boma="' + i + "|" + esc(m) + '" aria-label="Bỏ">×</button></span>').join("") +
				'<input class="mdO mtNhapMa" data-nhapma="' + i + '" placeholder="' + (ma.length ? "＋ mã" : "Gõ mã, vd 2D1-3 hoặc 2D1-3-2") + '" list="mtDsMa">' +
				(goi.length ? '<span class="mtGoiY">gợi ý: ' + goi.map(m => '<button type="button" class="mtGoiNut" data-themma="' + i + "|" + m + '" title="' + esc(C.ten(m)) + '">' + m + " " + esc((C.ten(m) || "").replace(/^Bài\s+\d+\.\s*/, "").slice(0, 34)) + "</button>").join("") + "</span>" : "") +
				(ng === "luat" ? '<small class="mtNguonGan">tự gắn theo tên bài — kiểm tra lại</small>' : ng === "nho" ? '<small class="mtNguonGan">theo lần gắn trước</small>' : "") +
				(!ma.length ? '<small class="mtNguonGan do">chưa gắn — không lấy được câu cho đơn vị này</small>' : "") + '</span><span class="mtGanSo">' + (n == null ? "…" : n.toLocaleString("vi-VN")) + "</span></div>";
		});
		el.innerHTML = h + '<datalist id="mtDsMa">' + C.ds.filter(x => x.ma[1] !== "C" && x.ma.includes("-")).map(x => '<option value="' + esc(x.ma) + '">' + esc(x.ten) + "</option>").join("") + "</datalist>";
	}
	function trangThai(s) {
		const nh = demNH(s), sd = dangSinh(s), nguon = $("mtNguon") ? $("mtNguon").value : "nh-sinh";
		const coNH = /nh/.test(nguon), coS = /sinh/.test(nguon), du = (coNH && nh != null && nh >= s.n) || (coS && sd && sd.length > 0), thieu = !du && !((coNH && nh == null) || (coS && sd == null));
		return { nh, sd, du, thieu };
	}
	function veTK() {
		const el = $("mtTK"); if (!M) { el.innerHTML = ""; return; }
		const S = taoSlot(M), C = A.QB.phanCay(A.QB.docCay()), kq = KQ || [];
		let ch = null, lo = null, h = '<div class="mtTKDau"><span>Đơn vị kiến thức</span><span>Loại</span><span>Mức</span><span>Số câu</span><span>Dạng toán cần chuẩn bị · chỉ báo (đặc tả)</span><span>Ngân hàng</span><span>Sinh đề</span><span>Đã lấy</span></div>';
		S.forEach((s, si) => {
			if (s.loai !== lo) { lo = s.loai; ch = null; const nP = S.filter(z => z.loai === lo).reduce((a, z) => a + z.n, 0); h += '<div class="mtTKPhan">' + (lo ? "PHẦN " + PH[lo] + " · " + TEN_LOAI[lo] : "Chưa rõ loại câu") + " — " + nP + " câu</div>"; }
			const c0 = M.dong[s.dong[0]].chuong; if (c0 !== ch) { ch = c0; h += '<div class="mtGanCh">' + esc(ch) + "</div>"; }
			const T = trangThai(s), cb = s.dong.flatMap(i => (chiBaoCua(M, i)[s.muc] || [])), lay = kq[si] ? kq[si].length : null;
			const dangs = s.ma.map(m => { const nn = BANK ? BANK.filter(c => c.loai === s.loai && c._muc === s.muc && khopMa(c._ma, [m])).length : null; return '<span class="mtMa nho"><code>' + esc(m) + "</code> " + esc((C.ten(m) || "").replace(/^(Bài|Dạng)\s+\d+\.\s*/, "")) + (nn != null ? " <i>" + nn + "</i>" : "") + "</span>"; }).join("");
			const sdT = T.sd == null ? "…" : T.sd.length ? T.sd.length + " dạng" : "—", trCls = !s.loai || !s.ma.length ? "do" : T.du ? "xanh" : T.thieu ? "do" : "";
			h += '<div class="mtTKDong ' + trCls + '"><span class="mtTKDV">' + s.dong.map(i => esc(nganTen(M.dong[i].ten) === M.dong[i].ten.slice(0, 28) ? M.dong[i].ten : M.dong[i].ten)).join("<br>") + (s.dong.length > 1 ? "<small>(1 ô gộp chung cho " + s.dong.length + " đơn vị)</small>" : "") + "</span>" +
				"<span>" + (s.loai ? chip(NG_LOAI[s.loai], "l-" + s.loai) : chip("?", "do")) + "</span><span>" +
				(s.loai === "ds" && s.y ? '<select class="mdO mtMucDS" data-dsmuc="' + esc(s.khoa) + '" title="Ngân hàng xếp mức cho cả câu Đ/S — chọn mức để lấy câu">' + MUC.filter(m => s.y[m] || m === s.muc).map(m => '<option value="' + m + '"' + (m === s.muc ? " selected" : "") + ">" + NG_MUC[m] + "</option>").join("") + "</select><small>" + MUC.filter(m => s.y[m]).map(m => s.y[m] + " ý " + NG_MUC[m]).join(", ") + "</small>" : chip(NG_MUC[s.muc], "m-" + s.muc)) + "</span>" +
				"<b>" + s.n + "</b><span class=\"mtTKDang\">" + (dangs || '<i class="do">chưa gắn mã dạng (mục ③)</i>') + (cb.length ? '<details><summary>' + cb.length + " chỉ báo " + NG_MUC[s.muc] + "</summary><ul>" + cb.map(x => "<li>" + esc(x) + "</li>").join("") + "</ul></details>" : "") + "</span>" +
				"<span>" + (T.nh == null ? "…" : T.nh) + "</span><span>" + sdT + "</span><span>" + (lay == null ? "" : (lay >= s.n ? "✓ " : "⚠ ") + lay + "/" + s.n) + "</span></div>";
		});
		const tong = {}; S.forEach(s => { tong[s.loai || "?"] = (tong[s.loai || "?"] || 0) + s.n; });
		h += '<p class="mtKiem">Tổng cần chuẩn bị: ' + Object.entries(tong).map(([l, n]) => n + " " + (NG_LOAI[l] || "chưa rõ loại")).join(" · ") + " — đúng như ma trận, không thêm, không bớt.</p>";
		el.innerHTML = h;
	}
	function veLay() {
		const el = $("mtKQ"); if (!el) return; if (!M || !KQ) { el.innerHTML = ""; $("mtSang").disabled = true; $("mtCSV").disabled = !M; return; }
		const S = taoSlot(M), thieu = S.reduce((s, x, i) => s + Math.max(0, x.n - (KQ[i] || []).length), 0), tong = KQ.reduce((s, x) => s + x.length, 0), sinh = KQ.flat().filter(x => x.nguon === "sinh").length;
		el.innerHTML = '<p class="mtKiem ' + (thieu ? "do" : "xanh") + '">' + (thieu ? "⚠ Lấy được " + tong + " câu, còn thiếu " + thieu + " câu (không đủ nguồn đúng đơn vị kiến thức + loại + mức — web không lấy câu khác bù vào). Bổ sung câu vào Ngân hàng hoặc gắn thêm mã dạng ở mục ③." : "✓ Đã lấy đủ " + tong + " câu đúng ma trận") + " · " + (tong - sinh) + " câu từ Ngân hàng, " + sinh + " câu sinh theo dạng.</p>";
		$("mtSang").disabled = !tong; $("mtCSV").disabled = false;
	}
	function veTatCa() { if (!$("mtThan")) return; const co = !!M; ["mtBuoc2", "mtBuoc3", "mtBuoc4", "mtBuoc5"].forEach(id => { $(id).hidden = !co; }); $("mtXoa").hidden = !co; if (!co) return; veDoc(); veGan(); veTK(); veLay(); }

	// ---- lấy câu ----
	async function layCau() {
		if (!M) return; const S = taoSlot(M), nguon = $("mtNguon").value, seed = Math.abs(parseInt($("mtSeed").value, 10) || 1), r = rng(seed);
		if (S.some(s => !s.loai)) { tt("Còn câu chưa xác định loại — chọn ở mục ②.", true); return; }
		const nut = $("mtLay"); nut.disabled = true; tt("Đang lấy câu…");
		try {
			await napBank(); if (/sinh/.test(nguon)) { tt("Đang chuẩn bị bộ sinh đề (Python)…"); try { await napDM(); } catch (e) { tt("⚠ Không tải được bộ sinh đề: " + e.message + " — chỉ lấy từ Ngân hàng.", true); } }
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
			const tong = KQ.reduce((s, x) => s + x.length, 0), can = S.reduce((s, x) => s + x.n, 0);
			tt(tong === can ? "✓ Đã lấy đủ " + tong + " câu. Bấm “Tạo mã đề & xuất” để chuyển sang Tạo đề thi." : "⚠ Lấy được " + tong + "/" + can + " câu.", tong !== can);
		} catch (e) { tt("Lỗi lấy câu: " + (e.message || e), true); }
		finally { nut.disabled = false; veTK(); veLay(); }
	}
	async function sangTaoDe() {
		if (!KQ || !A.TD || !A.TD.dungMaTran) return;
		const S = taoSlot(M), thieu = S.reduce((s, x, i) => s + Math.max(0, x.n - (KQ[i] || []).length), 0);
		if (thieu && !confirm("Đề còn thiếu " + thieu + " câu so với ma trận. Vẫn tạo mã đề với các câu đã lấy?")) return;
		const chon = {}, them = [];
		S.forEach((s, i) => (KQ[i] || []).forEach(x => { (chon[PH[s.loai]] = chon[PH[s.loai]] || []).push(x.rec); if (x.nguon === "sinh") them.push(x.rec); }));
		let diem = M.diem || null; if (!diem && M.diemTN) { const nTN = S.filter(s => s.loai === "tn").reduce((a, s) => a + s.n, 0), I = +(M.diemTN * nTN).toFixed(2); diem = { I, II: 0, III: 0, IV: S.some(s => s.loai === "tl") ? +(Math.max(0, 10 - I)).toFixed(2) : 0 }; }
		await A.TD.dungMaTran({ chon, them, diem, ten: M.ten });
		const nut = document.getElementById("tdTao"); if (nut) nut.scrollIntoView({ behavior: "smooth", block: "center" });
		A.toast && A.toast("Đã chuyển " + Object.values(chon).flat().length + " câu sang Tạo đề thi — xem đề, đổi câu, xuất file ở khung bên phải.");
	}
	function taiCSV() {
		if (!M) return; const S = taoSlot(M), C = A.QB.phanCay(A.QB.docCay()), q = v => '"' + String(v == null ? "" : v).replace(/"/g, '""') + '"';
		const dong = [["Chương", "Đơn vị kiến thức", "Loại câu", "Mức", "Số câu", "Ý Đ/S theo mức", "Mã dạng", "Tên bài/dạng", "Chỉ báo (đặc tả)", "Ngân hàng có", "Sinh đề (số dạng)", "Đã lấy", "Câu đã lấy (ID · nguồn)"]];
		S.forEach((s, i) => { const T = trangThai(s); dong.push([M.dong[s.dong[0]].chuong, s.dong.map(j => M.dong[j].ten).join(" | "), TEN_LOAI[s.loai] || "?", TEN_MUC[s.muc], s.n, s.y ? MUC.filter(m => s.y[m]).map(m => s.y[m] + " " + NG_MUC[m]).join(", ") : "", s.ma.join(", "), s.ma.map(m => C.ten(m)).join(" | "), s.dong.flatMap(j => chiBaoCua(M, j)[s.muc] || []).join(" | "), T.nh == null ? "" : T.nh, T.sd ? T.sd.length : "", KQ ? (KQ[i] || []).length : "", KQ ? (KQ[i] || []).map(x => (x.rec.id || "?") + " · " + (x.nguon === "nh" ? "NH" : "sinh")).join(" | ") : ""]); });
		A.taiVe(new Blob(["﻿" + dong.map(r => r.map(q).join(",")).join("\r\n")], { type: "text/csv" }), "bang-chuan-bi-theo-ma-tran.csv");
	}

	function khoiDong(api) {
		A = Object.assign(A, api || {});
		if (!$("mtThan") || $("mtThan").dataset.mo) { if (M) { BANK = null; napBank().then(veTatCa).catch(() => { }); } return; }
		$("mtThan").dataset.mo = "1";
		$("mtThan").innerHTML =
			'<div class="mtBuoc"><h4>① Nạp file ma trận</h4><div class="mtNap">' +
			'<label class="mtTep"><input type="file" accept=".docx" id="mtTepMT"><b>📄 Ma trận (.docx)</b><span id="mtTenMT">chưa chọn</span></label>' +
			'<label class="mtTep"><input type="file" accept=".docx" id="mtTepDT"><b>📑 Bản đặc tả (.docx)</b><span id="mtTenDT">chưa chọn (không bắt buộc)</span></label>' +
			'<button type="button" class="vdNutNho" id="mtMauHCM" title="Ma trận KTĐK cuối HK I Toán 12, Sở GDĐT TP.HCM 2026–2027: 12 TN · 4 Đ/S · 6 TLN">⭐ Dùng mẫu: Ma trận cuối HK I Toán 12 – TP.HCM</button>' +
			'<button type="button" class="gtXoa mtXoa" id="mtXoa" hidden title="Bỏ ma trận đang dùng">× Bỏ ma trận</button></div>' +
			'<p class="vdGhi">Web đọc bảng trong file Word (cột Nhận biết / Thông hiểu / Vận dụng / Vận dụng cao, có hoặc không có cột loại câu TN · Đ/S · TLN · TL), đối chiếu ma trận với đặc tả và chỉ lấy đúng số câu ghi trong ma trận.</p><p class="vdGhi" id="mtTT"></p></div>' +
			'<div class="mtBuoc" id="mtBuoc2" hidden><h4>② Kết quả đọc file</h4><div id="mtDoc"></div></div>' +
			'<div class="mtBuoc" id="mtBuoc3" hidden><h4>③ Gắn đơn vị kiến thức với mã dạng <small>(lưu lại cho các lần sau)</small></h4><div id="mtGan" class="mtGan"></div></div>' +
			'<div class="mtBuoc" id="mtBuoc4" hidden><h4>④ Tổng kết: dạng toán · loại câu · mức độ cần chuẩn bị</h4><div id="mtTK" class="mtTK"></div></div>' +
			'<div class="mtBuoc" id="mtBuoc5" hidden><h4>⑤ Lấy câu đúng ma trận</h4><div class="mtLayHang"><label>Nguồn câu <select class="mdO" id="mtNguon"><option value="nh-sinh">Ngân hàng trước, thiếu thì sinh theo dạng</option><option value="sinh-nh">Sinh theo dạng trước, thiếu thì lấy Ngân hàng</option><option value="nh">Chỉ Ngân hàng</option><option value="sinh">Chỉ sinh theo dạng</option></select></label>' +
			'<label>Mã bộ số <input class="mdO" type="number" id="mtSeed" min="1" value="' + (1 + Math.floor(Math.random() * 9999)) + '"></label>' +
			'<button type="button" class="gtBatDau" id="mtLay">🎯 Lấy câu theo ma trận</button><button type="button" class="vdNutNho" id="mtSang" disabled>➜ Tạo mã đề & xuất (Word · tex · đáp án · phiếu)</button><button type="button" class="vdNutNho" id="mtCSV" disabled>⬇ Bảng chuẩn bị (.csv)</button></div><div id="mtKQ"></div></div>';
		$("mtTepMT").addEventListener("change", napTep); $("mtTepDT").addEventListener("change", napTep);
		$("mtMauHCM").addEventListener("click", mauHCM);
		$("mtXoa").addEventListener("click", () => { if (!confirm("Bỏ ma trận đang dùng?")) return; M = null; KQ = null; $("mtTepMT").value = ""; $("mtTepDT").value = ""; $("mtTenMT").textContent = "chưa chọn"; $("mtTenDT").textContent = "chưa chọn (không bắt buộc)"; luu(); tt(""); veTatCa(); });
		$("mtDoc").addEventListener("change", e => { const t = e.target; if (t.dataset.luat) { M.luat[t.dataset.luat] = t.value; } else if (t.id === "mtDonViDS") M.donViDS = t.value; else if (t.dataset.lech != null) M.lech[+t.dataset.lech].chon = t.value; else return; KQ = null; luu(); veTatCa(); });
		$("mtTK").addEventListener("change", e => { const t = e.target; if (!t.dataset.dsmuc) return; M.dsMuc[t.dataset.dsmuc.replace(/#\d+$/, "") + "#" + t.dataset.dsmuc.split("#")[1]] = t.value; KQ = null; luu(); veTK(); veLay(); });
		const doiMa = (i, fn) => { M.gan[i] = fn(M.gan[i] || []); M.ganTay[i] = 1; M.ganNguon[i] = "tay"; ghiGan(); KQ = null; luu(); veGan(); veTK(); veLay(); };
		$("mtGan").addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.boma) { const [i, m] = b.dataset.boma.split("|"); doiMa(+i, a => a.filter(x => x !== m)); } if (b.dataset.themma) { const [i, m] = b.dataset.themma.split("|"); doiMa(+i, a => a.concat(m)); } });
		$("mtGan").addEventListener("change", e => { const t = e.target; if (t.dataset.nhapma == null) return; const ms = t.value.toUpperCase().split(/[\s,;]+/).filter(m => /^\d[A-Z]\d+(-\d+){0,2}$/.test(m)); if (!ms.length) { if (t.value.trim()) A.toast && A.toast("Mã chưa đúng dạng — ví dụ 2D1, 2D1-3, 2D1-3-2"); return; } doiMa(+t.dataset.nhapma, a => [...new Set(a.concat(ms))]); });
		$("mtNguon").addEventListener("change", () => { veTK(); });
		$("mtLay").addEventListener("click", layCau); $("mtSang").addEventListener("click", sangTaoDe); $("mtCSV").addEventListener("click", taiCSV);
		try { const o = JSON.parse(localStorage.getItem(LS) || "null"); if (o && o.dong && o.o) { M = o; M.lech = M.lech || []; M.dsMuc = M.dsMuc || {}; napBank().then(veTatCa).catch(() => { }); napDM().catch(() => { }); tt("Đang dùng ma trận đã nạp lần trước: " + M.ten); } } catch (e) { }
		veTatCa();
	}
	window.MaTran = { khoiDong, lamMoi: () => { BANK = null; if (M) napBank().then(veTatCa).catch(() => { }); }, _docXml: docXml, _hieuTep: hieuTep, _soSanh: soSanh, _taoSlot: taoSlot, _goiYMa: goiYMa, _docLuat: docLuat, _tachChiBao: tachChiBao, _M: () => M, _datM: m => { M = m; } };
})();
