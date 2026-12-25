/* doi-chieu.js (20.8) — ĐỐI CHIẾU FILE GỐC ↔ BẢN CHUYỂN
   Đọc lớp chữ PDF gốc (pdf.js) theo trang, so với code LaTeX đã chuyển, báo:
   - câu thiếu theo (đề, phần, câu n, trang) — khớp theo NỘI DUNG chữ đầu câu, không theo thứ tự;
   - câu nằm sai phần / sai dạng (câu Phần II mà bản chuyển là \choice…);
   - đề bị chép lặp (một đề gốc khớp ≥ 2 đề trong bản chuyển), khối rác trước đề đầu;
   - đoạn văn thiếu (dòng chữ gốc không thấy trong bản chuyển) và trang thiếu (tỉ lệ khớp chữ thấp);
   - trang không có lớp chữ (scan) → không đối chiếu từng câu được.
   Kết quả kèm các khoảng trang nên "Chuyển lại".  window.KM_DOICHIEU = { docGoc, soSanh, gonTrang }  (chạy được cả trong Node để test). */
(function (G) {
	"use strict";
	const NFC = s => String(s || "").normalize("NFC");
	const NFKC = s => String(s || "").normalize("NFKC");   // chữ toán nghiêng 𝑥 𝑂𝑥𝑦𝑧 (lớp chữ MathType / Word) → x Oxyz
	const bo = s => NFKC(s).toLowerCase().normalize("NFD").replace(/\p{M}+/gu, "").replace(/đ/g, "d").replace(/(^|[^a-z])(lim|max|min)(?=[a-z])/g, "$1$2 ");   // "lim𝑥" (Word) = "lim 𝑥" (pdf.js) = \lim\limits_{x}   // bỏ dấu: "thỏa" = "thoả"
	const tu = s => bo(s).split(/[^\p{L}]+/u).filter(w => w.length >= 2);
	const chu = s => bo(s).replace(/[^\p{L}]+/gu, "");
	const gonTrang = ds => { ds = [...new Set(ds)].sort((a, b) => a - b); const o = []; for (let i = 0; i < ds.length; i++) { let j = i; while (j + 1 < ds.length && ds[j + 1] === ds[j] + 1) j++; o.push([ds[i], ds[j]]); i = j; } return o; };
	const khTr = ([a, b]) => a === b ? String(a) : a + "–" + b;

	/* pdf.js → [{p, dong:[chuỗi], coChu}] — gom item theo toạ độ y (cùng dòng), sắp x tăng dần */
	async function docGoc(pdf, bao) {
		const ra = [];
		for (let p = 1; p <= pdf.numPages; p++) {
			if (bao) bao(p, pdf.numPages);
			const pg = await pdf.getPage(p), tc = await pg.getTextContent();
			const it = tc.items.filter(x => x && typeof x.str === "string" && x.str.trim()).map(x => ({ s: x.str, x: x.transform[4], y: x.transform[5], h: Math.abs(x.transform[3]) || 8 }));
			it.sort((a, b) => b.y - a.y || a.x - b.x);
			const dong = []; let cur = null;
			for (const x of it) {
				if (cur && Math.abs(cur.y - x.y) <= Math.max(2, .45 * Math.min(cur.h, x.h))) { cur.ds.push(x); continue; }
				cur = { y: x.y, h: x.h, ds: [x] }; dong.push(cur);
			}
			const L = dong.map(d => d.ds.sort((a, b) => a.x - b.x).map(x => x.s).join(" ").replace(/\s+/g, " ").trim()).filter(Boolean);
			ra.push({ p, dong: L, coChu: chu(L.join("")).length >= 40 });
			try { pg.cleanup(); } catch (e) { }
		}
		return ra;
	}

	const RE_DE = /^(?:ĐỀ\s+(?:ÔN\s+TẬP|KIỂM\s+TRA|THI|KHẢO\s+SÁT|THAM\s+KHẢO|MINH\s+HOẠ|MINH\s+HỌA|SỐ)|Đề\s+số\s*\d|ĐỀ\s+\d+\b|MÃ\s+ĐỀ\s*:?\s*\d)/;
	const RE_PHAN = /^PH[ẦA]N\s+(IV|III|II|I|[1-4])\b/i;
	const RE_CAU = /^C[âa]u\s+(\d{1,3})\s*[.:)]\s*(.*)$/i;
	const RE_LG = /^(?:LỜI\s+GIẢI|HƯỚNG\s+DẪN\s+(?:GIẢI|CHẤM)|BẢNG\s+ĐÁP\s+ÁN|ĐÁP\s+ÁN(?:\s+VÀ|\s+THAM|\s*$|\s*:))/;
	// đề cương: sang mục mới thì các câu không còn thuộc PHẦN của mục trước
	const RE_MUC = /^(?:BÀI\s+TẬP\s+(?:TỰ\s+LUẬN|TRẮC\s+NGHIỆM|RÈN\s+LUYỆN|VẬN\s+DỤNG|TỔNG\s+HỢP)|DẠNG(?:\s+TOÁN)?\s+\d+|CHƯƠNG\s+\d+)/;
	const LA = { "1": "I", "2": "II", "3": "III", "4": "IV" };

	/* 21.2: bảng đáp án cuối đề và các dòng dặn dò (làm bài vào phiếu, không dùng tài liệu…) không phải nội dung câu hỏi → bỏ trước khi so */
	const RE_KHOA = /^[^\p{L}]*(?:BẢNG\s+ĐÁP\s+ÁN|ĐÁP\s+ÁN\s+PHẦN)(?!\p{L})/u, RE_DAN = /^[^\p{L}]*(?:(?:Thí|Học)\s+sinh\s+(?:làm\s+bài\s+vào|(?:không\s+)?(?:được\s+)?(?:sử\s+dụng|dùng)\s+tài\s+liệu)|(?:Giám\s+thị|Cán\s+bộ\s+coi\s+thi)(?:\s+coi\s+(?:thi|kiểm\s+tra))?\s+không\s+giải\s+thích)/iu;
	function boPhu(trang) {
		let khoa = false; return trang.map(t => Object.assign({}, t, { dong: t.dong.filter(l0 => {
			const l = NFKC(l0).trim(); if (RE_KHOA.test(l)) { khoa = true; return false; }
			if (khoa) { const m = l.match(RE_CAU); if (RE_DE.test(l) || RE_LG.test(l) || (RE_PHAN.test(l) && l.length > 14) || (m && !/C[âa]u\s+\d/i.test(m[2]) && tu(m[2]).length >= 6)) khoa = false; }
			return !khoa && !RE_DAN.test(l); }) }));
	}

	/* gốc → câu: [{de, phan, so, p, nd}] (nd: chữ của câu tới câu kế); dòng đầu/chân trang lặp ≥ 3 trang bị bỏ */
	function phanTichGoc(trang) {
		const dem = new Map();
		trang.forEach(t => new Set(t.dong.map(l => chu(l)).filter(x => x.length >= 6)).forEach(k => dem.set(k, (dem.get(k) || 0) + 1)));
		const lap = (k, l) => trang.length >= 4 && (dem.get(k) || 0) >= 3 && !RE_CAU.test(l) && !RE_DE.test(l) && !RE_PHAN.test(l) && !RE_LG.test(l) && !RE_MUC.test(l);
		const cau = []; let de = 0, phan = null, cho = false, lg = false, cuoi = null, coCauDe = false;
		const moiDe = () => { de++; phan = null; lg = false; coCauDe = false; cho = false; };
		for (const t of trang) for (const l0 of t.dong) {
			const l = NFKC(l0).trim(), k = chu(l); if (!k || lap(k, l)) continue;
			if (RE_DE.test(l)) { if (!de) moiDe(); else if (coCauDe) cho = true; lg = false; cuoi = null; continue; }
			let m;
			if ((m = l.match(RE_PHAN))) {
				const ph = LA[m[1]] || m[1].toUpperCase();
				if (ph === "I" && coCauDe && (phan && phan !== "I" || cho)) moiDe();
				if (!de) moiDe();
				phan = ph; lg = false; cuoi = null; continue;
			}
			if (RE_MUC.test(l)) { phan = null; lg = false; cuoi = null; continue; }
			if (RE_LG.test(l)) { lg = true; cuoi = null; continue; }
			if (lg) continue;
			if ((m = l.match(RE_CAU))) {
				const so = +m[1];
				if (!de) moiDe();
				if (so === 1 && cho) moiDe();
				cho = false;
				cuoi = { de, phan, so, p: t.p, nd: m[2] || "" }; cau.push(cuoi); coCauDe = true; continue;
			}
			if (cuoi && cuoi.nd.length < 600) cuoi.nd += " " + l;
		}
		return { cau, soDe: de };
	}

	/* bản chuyển → đề / phần / khối ex */
	function phanTichTex(tex) {
		const t = NFC(tex), khoi = []; let de = 0, phan = null, coDe = false;
		const re = /^[ \t]*%[ \t]*=+[ \t]*ĐỀ[ \t]+(\d+)[^\n]*|^[ \t]*\\(caulc|cauds|caukq|cautl)(?![A-Za-z])|\\begin\{ex\}([\s\S]*?)\\end\{ex\}/gm;
		const LB = { caulc: "I", cauds: "II", caukq: "III", cautl: "IV" };
		let m;
		while ((m = re.exec(t))) {
			if (m[1]) { de = +m[1]; phan = null; coDe = true; continue; }
			if (m[2]) { phan = LB[m[2]]; continue; }
			const b = m[3];
			const dang = /\\choiceTF(?![A-Za-z])/.test(b) ? "TF" : /\\choice(?![A-Za-z])/.test(b) ? "TN" : /\\shortans/.test(b) ? "TLN" : "TL";
			const than = b.replace(/\\loigiai\s*\{[\s\S]*$/, "");
			khoi.push({ de: coDe ? de : 0, phan, dang, anh: /\\includegraphics|\[\[HINH/.test(than), w: tu(sachTex(than)), i: m.index });
		}
		return { khoi, coDe };
	}
	// chữ của code LaTeX: bỏ lệnh / tên môi trường, giữ chữ trong công thức; \lim\limits_{x…} → "limx" như lớp chữ PDF
	const sachTex = s => NFC(s).replace(/\\(lim|max|min)(?:\\limits)?\s*_\s*\{?\s*/g, " $1 ").replace(/\\(?:begin|end)\{[^}]*\}|\\[A-Za-z]+/g, " ");
	const trich = s => { const t = NFKC(s).replace(/\s+/g, " ").trim(); return t.length > 70 ? t.slice(0, 70).replace(/\s+\S*$/, "") : t; };
	const DANG_PHAN = { I: "TN", II: "TF", III: "TLN" };

	/* so khớp: khoá = dãy từ đầu câu gốc (≥ 3 từ); khối khớp khi ≥ 70% bigram của khoá có trong khối */
	function bigram(w) { const o = []; for (let i = 0; i + 1 < w.length; i++) o.push(w[i] + " " + w[i + 1]); return o; }
	function soSanh(trang, tex, tuyChon) {
		const op = Object.assign({ toiDaDoan: 40 }, tuyChon || {});
		trang = boPhu(trang); const goc = phanTichGoc(trang), T = phanTichTex(tex);
		const bgKhoi = T.khoi.map(k => new Set(bigram(k.w))), tuKhoi = T.khoi.map(k => new Set(k.w));
		// bigram / từ của toàn văn bản chuyển (kể cả lời giải, chú thích, ngoài ex) — dùng cho đối chiếu đoạn / trang
		const tuToan = tu(sachTex(tex)), bgToan = new Set(bigram(tuToan)), tuSet = new Set(tuToan);
		const ketQua = { thieu: [], lech: [], saiPhan: [], lap: [], rac: [], doan: [], trangThap: [], trangScan: [], deGoc: goc.soDe, cauGoc: goc.cau.length, cauTex: T.khoi.length, khop: 0, deTex: new Set(T.khoi.map(k => k.de)).size };
		// 1. câu — điểm = tỉ lệ bigram của khoá (≤ 14 từ đầu câu) có trong khối; từ dính ("lim𝑥" ↔ \lim\limits_{x…}) → ≥ 85% từ đơn cũng tính 0,7.
		//    Ghép MỘT–MỘT: cặp (câu, khối) điểm cao xếp trước; khối đã thuộc câu khác thì câu này lấy khối kế tiếp (≥ 0,7) hoặc là THIẾU.
		const deMap = new Map(), daDung = new Set(), cap = [];
		goc.cau.forEach((c, ci) => {
			const w = tu(c.nd).slice(0, 14), bg = bigram(w);
			if (bg.length < 2) { c.khongKhoa = true; return; }
			for (let i = 0; i < bgKhoi.length; i++) {
				let d = 0; for (const x of bg) if (bgKhoi[i].has(x)) d++;
				let s = d / bg.length;
				if (s < .7) { let u = 0; for (const x of w) if (tuKhoi[i].has(x)) u++; if (u / w.length >= .85) s = .7; }
				// bảng số liệu được cắt thành ảnh: chữ trong bảng không có ở bản chuyển, chỉ cần khớp trọn phần trước bảng
				if (s < .7 && T.khoi[i].anh) { let n = 0; while (n < bg.length && bgKhoi[i].has(bg[n])) n++; if (n >= 5) s = .7; }
				if (s >= .45) cap.push({ ci, i, s: s - Math.abs(i / Math.max(1, bgKhoi.length) - ci / Math.max(1, goc.cau.length)) * .05 });   // hoà điểm: ưu tiên khối ở vị trí tương ứng
			}
		});
		cap.sort((a, b) => b.s - a.s);
		const ganCau = new Map();
		for (const x of cap) { if (x.s < .65 || ganCau.has(x.ci) || daDung.has(x.i)) continue; ganCau.set(x.ci, x.i); daDung.add(x.i); }
		// câu chưa ghép mà còn khối trống khớp 45–70% → có trong bản chuyển nhưng LỆCH nội dung (AI chép sai số liệu / vectơ…)
		//   chỉ nhận khối thuộc ĐÚNG đề tương ứng (đề tex chứa nhiều câu đã ghép nhất của đề gốc đó) và đúng dạng của phần
		const deChinh = new Map(); { const dm = new Map(); ganCau.forEach((i, ci) => { const dg = goc.cau[ci].de, dt = T.khoi[i].de; if (!dm.has(dg)) dm.set(dg, new Map()); dm.get(dg).set(dt, (dm.get(dg).get(dt) || 0) + 1); }); dm.forEach((mm, dg) => deChinh.set(dg, [...mm].sort((a, b) => b[1] - a[1])[0][0])); }
		const lechCau = new Map();
		for (const x of cap) {
			if (ganCau.has(x.ci) || lechCau.has(x.ci) || daDung.has(x.i) || x.s < .5) continue;
			const c = goc.cau[x.ci], k = T.khoi[x.i], can = DANG_PHAN[c.phan];
			if (k.de !== deChinh.get(c.de) || (can && k.dang !== can && !(can === "TLN" && k.dang === "TL"))) continue;
			lechCau.set(x.ci, x); daDung.add(x.i);
		}
		goc.cau.forEach((c, ci) => {
			if (c.khongKhoa) return;
			if (lechCau.has(ci)) { const x = lechCau.get(ci); c.khoi = x.i; ketQua.lech.push({ de: c.de, phan: c.phan, so: c.so, p: c.p, tiLe: Math.round(Math.min(.69, x.s) * 100), dau: trich(c.nd) }); return; }
			if (!ganCau.has(ci)) { ketQua.thieu.push({ de: c.de, phan: c.phan, so: c.so, p: c.p, dau: trich(c.nd) }); return; }
			const tot = ganCau.get(ci), k = T.khoi[tot]; c.khoi = tot; ketQua.khop++;
			if (!deMap.has(c.de)) deMap.set(c.de, new Map()); const mm = deMap.get(c.de); mm.set(k.de, (mm.get(k.de) || 0) + 1);
			const can = DANG_PHAN[c.phan];
			if (can && k.dang !== can && !(can === "TLN" && k.dang === "TL")) ketQua.saiPhan.push({ de: c.de, phan: c.phan, so: c.so, p: c.p, dang: k.dang, can });
		});
		// khối thừa giống hệt một khối đã ghép (AI chép lại) → đếm vào "lặp"
		T.khoi.forEach((k, i) => { if (daDung.has(i) || k.w.length < 6) return; for (const j of daDung) { const B = bgKhoi[j]; let d = 0; bgKhoi[i].forEach(x => { if (B.has(x)) d++; }); if (d >= .7 * Math.max(1, bgKhoi[i].size)) { const c = goc.cau.find(y => y.khoi === j); if (c) { if (!deMap.has(c.de)) deMap.set(c.de, new Map()); const mm = deMap.get(c.de); mm.set(k.de, (mm.get(k.de) || 0) + 1); } k.lap = true; break; } } });
		// câu không có chữ để khớp (toàn công thức): đếm theo (đề, phần) — số khối thiếu so với gốc thì báo chung
		// 2. đề chép lặp: một đề tex khớp phần lớn câu của một đề gốc đã có đề tex khác khớp
		const deTexCua = new Map();   // de tex → [de gốc]
		deMap.forEach((mm, dg) => mm.forEach((n, dt) => { if (n >= 2) { if (!deTexCua.has(dt)) deTexCua.set(dt, []); deTexCua.get(dt).push(dg); } }));
		deMap.forEach((mm, dg) => {
			const ds = [...mm].filter(([, n]) => n >= 2).sort((a, b) => b[1] - a[1]); if (ds.length < 2) return;
			const tr = goc.cau.filter(c => c.de === dg).map(c => c.p);
			ds.slice(1).forEach(([dt]) => {
				const kh = T.khoi.map((k, i) => [k, i]).filter(([k]) => k.de === dt);
				const tiep = kh.filter(([, i]) => [...ganCau.values()].includes(i)).length, lap = kh.filter(([k]) => k.lap).length;
				const ph = [...new Set(goc.cau.filter(c => c.de === dg && kh.some(([, i]) => i === ganCau.get(goc.cau.indexOf(c)))).map(c => c.phan).filter(Boolean))];
				ketQua.lap.push({ deGoc: dg, deTex: dt, chinh: ds[0][0], tiep, lap, phan: ph, trang: [Math.min(...tr), Math.max(...tr)] });
			});
		});
		// khối không khớp câu gốc nào: rác (không có chữ, không có phương án) hoặc khối trước đề đầu
		T.khoi.forEach((k, i) => { if (daDung.has(i)) return; if (k.lap) return; if (k.w.length < 3 && k.dang === "TL") ketQua.rac.push({ de: k.de, phan: k.phan, i }); else if (T.coDe && k.de === 0) ketQua.rac.push({ de: 0, phan: k.phan, i }); });
		// 3. đoạn / trang: dòng gốc (≥ 4 từ) không thấy trong bản chuyển
		const dem = new Map();
		trang.forEach(t => new Set(t.dong.map(l => chu(l)).filter(x => x.length >= 6)).forEach(k => dem.set(k, (dem.get(k) || 0) + 1)));
		for (const t of trang) {
			if (!t.coChu) { ketQua.trangScan.push(t.p); continue; }
			let tong = 0, co = 0, run = [], hd = false;   // hd: dòng hướng dẫn sau "PHẦN I. …" (linter bỏ) — tới "Câu n."
			const xa = () => { if (run.length >= 2 || run.some(r => r.n >= 8)) ketQua.doan.push({ p: t.p, dau: run[0].s.slice(0, 90), soDong: run.length }); run = []; };
			for (const l of t.dong) {
				const l1 = NFKC(l).trim(); if (RE_PHAN.test(l1)) { hd = true; continue; } if (RE_CAU.test(l1) || RE_DE.test(l1)) hd = false; if (hd) continue;
				const w = tu(l1.replace(/^C[âa]u\s+\d{1,3}\s*[.:)]/i, "")); if (w.length < 4 || w.filter(x => x.length >= 3).length < 3) continue;   // dòng toàn kí hiệu (SA + SB = SC…) không đối chiếu chữ
				const k = chu(l); if (trang.length >= 4 && (dem.get(k) || 0) >= 3) continue;
				if (RE_LG.test(l.trim())) continue;
				const bg = bigram(w); let d = 0; bg.forEach(x => { if (bgToan.has(x)) d++; });
				tong++;
				let u = 0; w.forEach(x => { if (tuSet.has(x)) u++; });
				if (d / bg.length >= .6 || u / w.length >= .85) { co++; xa(); } else run.push({ s: l.trim(), n: w.length });
			}
			xa();
			if (tong >= 4 && co / tong < .6) ketQua.trangThap.push({ p: t.p, tiLe: Math.round(co / tong * 100) });
		}
		if (ketQua.doan.length > op.toiDaDoan) ketQua.doan.length = op.toiDaDoan;
		// 4. khoảng trang nên chuyển lại
		const tr = ketQua.thieu.map(x => x.p).concat(ketQua.lap.flatMap(x => x.trang ? Array.from({ length: x.trang[1] - x.trang[0] + 1 }, (_, i) => x.trang[0] + i) : []), ketQua.saiPhan.map(x => x.p), ketQua.trangThap.map(x => x.p), ketQua.doan.map(x => x.p));
		ketQua.chuyenLai = gonTrang(tr);
		ketQua.coVanDe = !!(ketQua.thieu.length || ketQua.lech.length || ketQua.saiPhan.length || ketQua.lap.length || ketQua.rac.length || ketQua.doan.length || ketQua.trangThap.length);
		return ketQua;
	}

	/* mô tả để hiện / ghi console: [{muc, chu, trang:[a,b]|null}] */
	function moTa(r) {
		const o = [], ph = x => x ? " Phần " + x : "";
		const nhom = new Map();
		r.thieu.forEach(x => { const k = x.de + "|" + x.phan; if (!nhom.has(k)) nhom.set(k, []); nhom.get(k).push(x); });
		nhom.forEach(ds => {
			const x = ds[0], tr = gonTrang(ds.map(y => y.p));
			o.push({ muc: "thieu", chu: "Đề " + x.de + ph(x.phan) + ": thiếu Câu " + ds.map(y => y.so).join(", ") + " — trang " + tr.map(khTr).join(", ") + (ds.length === 1 ? " (“" + x.dau + "…”)" : ""), trang: [tr[0][0], tr[tr.length - 1][1]] });
		});
		r.saiPhan.forEach(x => o.push({ muc: "sai", chu: "Đề " + x.de + ph(x.phan) + " Câu " + x.so + " (trang " + x.p + "): bản chuyển là dạng " + x.dang + " nhưng phần này cần " + x.can + " — phương án có thể bị chép nhầm từ câu khác.", trang: [x.p, x.p] }));
		r.lap.forEach(x => o.push({ muc: "lap", chu: "Đề thứ " + x.deTex + " của bản chuyển KHÔNG có trong file gốc — nó thuộc đề gốc " + x.deGoc + " (trang " + khTr(x.trang) + "): " + [x.tiep ? x.tiep + " câu là phần còn lại của đề " + x.deGoc + (x.phan.length ? " (Phần " + x.phan.join(", ") + ")" : "") + " bị tách thành đề riêng" : "", x.lap ? x.lap + " câu chép LẶP câu đã có" : ""].filter(Boolean).join(", ") + ". Nên chuyển lại trang " + khTr(x.trang) + ".", trang: x.trang }));
		r.lech.forEach(x => o.push({ muc: "lech", chu: "Đề " + x.de + (x.phan ? " Phần " + x.phan : "") + " Câu " + x.so + " (trang " + x.p + "): có trong bản chuyển nhưng chỉ khớp " + x.tiLe + "% chữ với bản gốc (“" + x.dau + "…”) — soát lại số liệu / kí hiệu.", trang: [x.p, x.p] }));
		if (r.rac.length) o.push({ muc: "rac", chu: r.rac.length + " khối \\begin{ex} rác / không thuộc câu nào của file gốc" + (r.rac.some(x => x.de === 0) ? " (có khối nằm trước đề đầu tiên)" : "") + " — nên xoá.", trang: null });
		r.trangThap.forEach(x => o.push({ muc: "trang", chu: "Trang " + x.p + ": chỉ khớp " + x.tiLe + "% chữ của file gốc — có thể mất cả trang.", trang: [x.p, x.p] }));
		r.doan.forEach(x => o.push({ muc: "doan", chu: "Trang " + x.p + ": thiếu đoạn " + (x.soDong > 1 ? "(" + x.soDong + " dòng) " : "") + "“" + x.dau + "…”", trang: [x.p, x.p] }));
		if (r.trangScan.length) o.push({ muc: "scan", chu: "Trang " + gonTrang(r.trangScan).map(khTr).join(", ") + " không có lớp chữ (scan) — không đối chiếu từng câu được, hãy soát bằng mắt.", trang: null });
		return o;
	}
	G.KM_DOICHIEU = { docGoc, phanTichGoc, phanTichTex, soSanh, moTa, gonTrang, khTr };
})(typeof window !== "undefined" ? window : globalThis);
