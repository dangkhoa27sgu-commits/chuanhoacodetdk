// KMath — chỉ vào hình khi giảng: phần đang nói sáng lên, phần còn lại mờ đi.
// chi: SAB  ·  chi: góc SBA đỏ  ·  chi: SH, HB  ·  chi: đường tròn O  ·  chi: hết   |   hinh(chỉ): … → tự chỉ theo lời đọc
(() => {
	"use strict";
	const K = window.KHoatHinh; if (!K || !K._hd || !K._hd.docKhung) return;
	const { kep, em, MAU, chuan } = K.cc, H = K._hd, { cb, sang } = K.trong, MO = .24, VAO = .3;
	const chuanTen = t => String(t).replace(/[′’ʹ]/g, "'").replace(/[_{}$\\\s]/g, "").replace(/[₀-₉]/g, c => "₀₁₂₃₄₅₆₇₈₉".indexOf(c));

	// ================= nhãn trên hình: gom ký tự thành tên điểm (A, A', M1) =================
	const nhanLuu = new WeakMap();
	function nhanCua(f) { // f: một vị trí đã đọc → [{ten, idx, cx, cy}]
		let r = nhanLuu.get(f); if (r) return r; r = []; let cu = null;
		f.muc.forEach((o, i) => { if (o.k !== "chu") { cu = null; return; } const z = o.z, x = o.v[1], y = o.v[2], S = z.S, W = z.W; let c = /cmsy/.test(z.ho) && !/[A-Za-z]/.test(z.ch) && cu && S < cu.S * .85 && y < cu.y ? "'" : z.ch;
			if (cu && Math.abs(x - cu.x1) < cu.S * .32 && Math.abs(y - cu.y) < cu.S * .6) { cu.ten += c; cu.idx.push(i); cu.x1 = x + W; cu.r = Math.max(cu.r, x + W); } else { cu = { ten: c, idx: [i], x0: x, x1: x + W, r: x + W, y, S }; r.push(cu); } });
		r = r.filter(z => /^[A-Z][0-9']{0,3}$/.test(z.ten)).map(z => ({ ten: z.ten, idx: z.idx, cx: (z.x0 + z.r) / 2, cy: z.y - z.S * .34 })); nhanLuu.set(f, r); return r;
	}
	function noiTen(f, ten, dinh) { // tên người đọc nhìn thấy → cách lấy toạ độ: số thứ tự dấu, hoặc toạ độ cố định
		const kq = new Map(), nh = nhanCua(f), dau = ten.map((t, i) => [chuanTen(t), i, f.dau[i]]).filter(z => z[2]), xa = (p, n) => Math.hypot(p[0] - n.cx, p[1] - n.cy); let goc = null;
		nh.forEach(n => { const cung = dau.find(z => z[0] === n.ten && xa(z[2], n) < 60); let g = cung ? cung[1] : null, d = cung ? xa(cung[2], n) : 26; if (!cung) dau.forEach(z => { const e = xa(z[2], n); if (e < d) { d = e; g = z[1]; } });
			let p = null; if (g == null && dinh) { if (!goc) { goc = []; f.muc.forEach(o => { if (o.k !== "net" || /[CQ]/.test(o.lenh)) return; const cuoi = o.kep.length ? o.kep[0][0] : o.v.length; for (let j = o.d0; j < cuoi; j += 2) goc.push([o.v[j], o.v[j + 1]]); }); } let e = 24; goc.forEach(q => { const t = xa(q, n); if (t < e) { e = t; p = q; } }); d = e; }
			if (g == null && !p) return; const cu = kq.get(n.ten); if (!cu || cu.d > d) kq.set(n.ten, { i: g, p, d, idx: n.idx }); });
		dau.forEach(z => { if (z[0] && !kq.has(z[0])) kq.set(z[0], { i: z[1], p: null, d: 0, idx: [] }); }); return kq;
	}

	// ================= nguồn điểm của từng loại hình =================
	const tinhLuu = new Map();
	function hinhTinh(ma) { // vẽ hình một lần kèm dấu điểm
		if (!tinhLuu.has(ma)) { const p = (async () => { const ten = H.tenThu(ma), v = await cb().veTikz(H.themCuoi(ma, ten.map(H.dauDiem).join(""))); if (v.loi || !v.svg) throw new Error("không đọc được điểm trong hình"); await K.trong.napPhong(v.svg); const f = H.docKhung(v.svg, ten.length); return { f, ten, w: v.wPt, h: v.hPt, noi: noiTen(f, ten, true) }; })(); tinhLuu.set(ma, p); p.catch(() => tinhLuu.delete(ma)); if (tinhLuu.size > 40) tinhLuu.delete(tinhLuu.keys().next().value); }
		return tinhLuu.get(ma);
	}
	// nguồn: { biet: tên các điểm, san: giây sau khi hiện thì chỉ được, tai(x, y, w, h, tau) → { P(tên) → [x, y], muc, k, x0, y0 } }
	async function nguonCua(e, v) {
		if (e.loai === "khoi3d") { const k3 = e.k3, ds = (k3.S0 || k3.S).nhan || []; return { ba: true, biet: ds.map(z => chuanTen(z[0])), san: k3.vao + k3.tc.quet, muc: [], tai() { const n = k3.nay; if (!n || n.moT > .02) return null; const c = n.cam, z = c.zoom * n.kk, r0 = n.MT.r0, r1 = n.MT.r1, G = p => [n.x + n.w / 2 + (c.px * n.kk + (r0[0] * p[0] + r0[1] * p[1] + r0[2] * p[2]) * z) * n.sc, n.y + n.h / 2 + (c.py * n.kk - (r1[0] * p[0] + r1[1] * p[1] + r1[2] * p[2]) * z) * n.sc]; return { muc: [], k: 1, idx: () => [], chu: (ctx, t) => { const j = n.S.nhan.findIndex(d => chuanTen(d[0]) === t), d = n.F && (n.F.nhanViTri || []).find(z => z.loai === "dinh" && z.i === j); if (!d || d.x == null) return; ctx.save(); ctx.translate(n.x + n.w / 2, n.y + n.h / 2); ctx.scale(n.sc, n.sc); ctx.translate(-n.w / 2, -n.h / 2); ctx.font = d.fnt; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.lineJoin = "round"; ctx.lineWidth = 2.6 * n.kk; ctx.strokeStyle = "#10151f"; ctx.strokeText(d.t, d.x, d.y); ctx.fillStyle = "#fff"; ctx.fillText(d.t, d.x, d.y); ctx.restore(); }, P: t => { const q = n.S.nhan.find(d => chuanTen(d[0]) === t); return q ? G(q[1]) : null; }, khuat: n.F && n.F.che ? (a, b) => { const A = n.S.nhan.find(d => chuanTen(d[0]) === a), B = n.S.nhan.find(d => chuanTen(d[0]) === b); if (!A || !B) return false; let s = 0; for (const t of [.2, .4, .6, .8]) { const p = A[1].map((q, i) => q + (B[1][i] - q) * t), g = n.F.prj(p); if (n.F.che(g[0], g[1], g[2])) s++; } return s > 2; } : null }; } }; }
		if (e.ht && e.ht.trangThai) { const D = e.ht.D, f = D.F[D.F.length >> 1], noi = noiTen(f, D.ten, false); return { biet: [...noi.keys()], san: .5, tai(x, y, w, h, tau) { const s = e.ht.trangThai(x, y, w, tau), m = H.mucTai(D, s.u); return { muc: m, k: s.k, x0: s.x0, y0: s.y0, idx: t => { const n = nhanCua(m.f).find(z => z.ten === t); return n ? n.idx : []; }, P: t => { const n = noi.get(t); if (!n) return null; const q = H.viTri(D.F, s.u, n.i); return q && [s.x0 + q[0] * s.k, s.y0 + q[1] * s.k]; } }; } }; }
		const T = await hinhTinh(v.v), W = e.loai === "hinh" ? e.a.w : e.ht.rong, k = W / T.w, muc = T.f.muc.map(o => ({ o, v: o.v })); muc.f = T.f;
		return { biet: [...T.noi.keys()], san: e.loai === "hinh" ? Math.max(.6, e.d) : e.d, tai(x, y, w) { const x0 = x + (w - W) / 2; return { muc, k, x0, y0: y, idx: t => (T.noi.get(t) || { idx: [] }).idx, P: t => { const n = T.noi.get(t); if (!n) return null; const q = n.i != null ? T.f.dau[n.i] : n.p; return q && [x0 + q[0] * k, y + q[1] * k]; } }; } };
	}

	// ================= đọc chữ: phần nào của hình =================
	const TEN1 = "[A-Z](?:['′’]{1,2})?[0-9₀-₉]?", CUM = new RegExp("(?<![\\p{L}\\d])(" + TEN1 + "(?:[ .]?" + TEN1 + ")*)(?![\\p{L}\\d'′’])", "gu"), tach = s => (s.match(new RegExp(TEN1, "g")) || []).map(chuanTen);
	const MAUTEN = [[/^(?:mau )?(?:do)$/, "do"], [/^(?:mau )?(?:luc|xanh la|xanh luc)$/, "luc"], [/^(?:mau )?(?:xanh|xanh duong|lam)$/, "xanh"], [/^(?:mau )?vang$/, "vang"], [/^(?:mau )?cam$/, "cam"], [/^(?:mau )?tim$/, "tim"], [/^(?:mau )?hong$/, "hong"]], timMau = s => { const b = chuan(s), z = MAUTEN.find(q => q[0].test(b)); return z ? z[1] : ""; };
	const catTen = (s, biet) => { // "SA'B" hoặc tên điểm lạ do người dùng tự đặt → danh sách tên; null nếu có chỗ không nhận ra
		const ds = biet.slice().sort((a, b) => b.length - a.length), ra = []; let t = chuanTen(s).replace(/[.()]/g, ""); while (t) { const z = ds.find(q => t.startsWith(q)); if (!z) return { sai: t.match(/^[A-Z][0-9']*/) ? t.match(/^[A-Z][0-9']*/)[0] : t }; ra.push(z); t = t.slice(z.length); } return { ra }; };
	const gop = (ten, loai, mau) => ({ kieu: loai || (ten.length === 1 ? "diem" : ten.length === 2 ? "doan" : "hinh"), ten, mau: mau || "" });
	function docChi(s, biet) { // "góc SBA đỏ, SH" → danh sách phần cần chỉ
		s = String(s || "").trim(); if (!s) throw new Error("chi: chưa ghi phần nào — ví dụ chi: SAB, chi: góc SBA, chi: hết"); if (/^(het|thoi|tat ca|ca hinh|bo)$/.test(chuan(s))) return null;
		return s.split(/\s*[,;+]\s*|\s+và\s+/).filter(Boolean).map(z => { let mau = "", t = z.replace(/\$|\\(?:widehat|overrightarrow|vec|angle)/g, " ").trim(), m;
			if ((m = t.match(/^(?:các\s+)?(?:nét|phần|đường|hình)?\s*màu\s+(.+)$/iu) || t.match(/^(?:các\s+)?(?:nét|phần)\s+(.+)$/iu)) && timMau(m[1])) return { kieu: "mau", ten: [], loc: timMau(m[1]), mau: "" };
			for (let n = 3; n >= 1 && !mau; n--) { const w = t.split(/\s+/); if (w.length > n && timMau(w.slice(-n).join(" "))) { mau = timMau(w.slice(-n).join(" ")); t = w.slice(0, -n).join(" "); } }
			const b = chuan(t), loai = /^goc\b/.test(b) ? "goc" : /^(duong tron|mat cau)\b/.test(b) ? "tron" : ""; t = t.replace(/^[\p{Ll}\s]*?(?=[\s(]*[A-Z]|$)/u, "").replace(/^[^A-Za-z]*\p{Lu}?\p{Ll}{2,}[\p{Ll}\s]*(?=[A-Z(])/u, ""); const c = catTen(t, biet); if (!t || c.sai != null) throw new Error("chi: trong hình không có điểm “" + (c.sai || z) + "” — đang có: " + (biet.join(", ") || "chưa có điểm nào có tên")); if (loai === "goc" && c.ra.length !== 3) throw new Error("chi: góc cần ba điểm, ví dụ góc SBA"); return gop(c.ra, loai === "tron" && c.ra.length > 1 ? "" : loai, mau); });
	}
	function timTrongLoi(loi, biet) { // các chỗ trong lời đọc có nhắc tên → [{ vt: 0..1, muc }]
		const ra = [], co = new Set(biet), n = Math.max(1, loi.length); let m; CUM.lastIndex = 0;
		while ((m = CUM.exec(loi))) { const s = m[1], ten = tach(s), truoc = chuan(loi.slice(Math.max(0, m.index - 42), m.index).replace(/[($]/g, " ")), vt = m.index / n; if (!ten.length || !ten.every(t => co.has(t)) || new Set(ten).size !== ten.length) continue; if (/\w\.\w/.test(s)) { ra.push({ vt, muc: null }); continue; } // S.ABCD: cả hình
			if (ten.length === 1) { if (/(duong tron|mat cau)(?: tam)?$/.test(truoc)) ra.push({ vt, muc: gop(ten, "tron") }); else if (/(diem|dinh|tam|goc|chan|tai|qua|tu|den|goi|lay|dung)$/.test(truoc)) ra.push({ vt, muc: gop(ten) }); continue; }
			ra.push({ vt, muc: gop(ten, ten.length === 3 && (/\bgoc$/.test(truoc) || /\\(?:widehat|angle|hat)\s*\{?\s*$/.test(loi.slice(0, m.index))) ? "goc" : "") }); }
		return ra;
	}
	const khoaMuc = ds => ds ? ds.map(z => (z.kieu === "goc" ? "g" : z.kieu === "tron" ? "t" : "") + z.ten.slice().sort().join("")).join("+") : "";

	// ================= xếp thời điểm (app.js gọi sau khi dựng xong các hiệu ứng của một câu) =================
	const chiDuoc = e => !!(e && (e.loai === "hinh" || e.loai === "khoi3d" || (e.loai === "ht" && e.vChi && (e.vChi.k === "hinh" || e.vChi.k === "hinhdong"))));
	const layNguon = e => e.nguonChi || (e.nguonChi = nguonCua(e, e.vChi));
	const day = (e, z) => { const c = e.chi || (e.chi = []), cu = c[c.length - 1]; if (cu && cu.t1 > z.t0) cu.t1 = z.t0; if (z.muc) c.push(z); };
	async function xep(o) { // o: { S0, V, loi, viec: [{ v, e, luc }], trang, bao } → { den: cần kéo câu tới giây nào, mo: các đoạn chờ biết lúc hết câu }
		let den = 0; const mo = []; const dem = o.viec.filter(z => z.v.luc == null).length; let j = 0, tr = -1, e0 = null, nhac = null;
		for (const z of o.viec) { const e = z.e; if (!e) { o.bao(z.v, "chi: trên trang này chưa có hình nào phía trên để chỉ"); continue; } let N, ds; try { N = await layNguon(e); ds = docChi(z.v.v, N.biet); } catch (err) { o.bao(z.v, String(err.message || err)); continue; }
			if (e !== e0) { e0 = e; nhac = o.loi && o.V ? timTrongLoi(o.loi, N.biet) : []; } let t; if (z.v.luc != null) t = o.S0 + z.v.luc; else { const kh = khoaMuc(ds), i = nhac.findIndex(q => q.muc && khoaMuc([q.muc]) === kh); if (i >= 0) { t = o.S0 + o.V * nhac[i].vt; nhac.splice(0, i + 1); } else t = o.S0 + .1 + o.V * j / Math.max(1, dem); j++; }
			t = Math.max(t + (z.v.cho || 0), e.t0 + N.san, tr >= 0 ? tr + .8 : 0); tr = t; const q = { t0: t, t1: Infinity, muc: ds }; day(e, q); if (!ds) continue; den = Math.max(den, t + 1.1); const ts = chuan(z.v.ts || ""), g = ts.match(/(\d+(?:[.,]\d+)?)\s*(?:s|giay)/); if (g) { q.t1 = t + parseFloat(g[1].replace(",", ".")); den = Math.max(den, q.t1); } else if (!/\bgiu\b/.test(ts)) mo.push(q); }
		if (!o.viec.length && o.loi && o.V) { const e = [...(o.trang.pt || [])].reverse().find(z => z.chiTD && chiDuoc(z)); if (e) try { const N = await layNguon(e), h = o.S0 + o.V + .3; timTrongLoi(o.loi, N.biet).forEach(q => { const t = Math.max(o.S0 + o.V * q.vt - .1, e.t0 + N.san); if (t > h - .5) return; day(e, { t0: t, t1: h, muc: q.muc ? [q.muc] : null }); }); } catch (err) { if (!e.daBaoChi) { e.daBaoChi = 1; o.bao(e.vChi, String(err.message || err)); } } }
		return { den, mo };
	}

	// ================= vẽ =================
	const sangCua = (c, i, t) => { const z = c[i], s = c[i + 1], t1 = s && s.t0 - z.t1 < .6 ? s.t0 : z.t1; return kep((t - z.t0) / VAO, 0, 1) * (1 - kep((t - t1) / VAO, 0, 1)); };
	const dam = (e, t) => { const c = e.chi; if (!c || !c.length) return 0; let q = 0; for (let i = 0; i < c.length; i++) if (t > c[i].t0) q += sangCua(c, i, t); return Math.min(1, q); };
	function doanPhu(st, a, b) { // đoạn ab (px) có nét nào của hình đi qua không: "lien", "dut" hoặc "" (không có)
		let co = 0, dut = 0; const tol = Math.max(2.2, st.k * .7); for (const t of [.12, .31, .5, .69, .88]) { const x = a[0] + (b[0] - a[0]) * t, y = a[1] + (b[1] - a[1]) * t; let g = 0;
			for (const { o, v } of st.muc) { if (o.k !== "net" || !o.z.net || g === 1) continue; let j = o.d0, px = 0, py = 0, mx = 0, my = 0; for (const L of o.lenh) { let X, Y; if (L === "Z") { X = mx; Y = my; } else { const n = L === "C" ? 4 : L === "Q" ? 2 : 0; X = st.x0 + v[j + n] * st.k; Y = st.y0 + v[j + n + 1] * st.k; j += n + 2; } if (L === "M") { mx = X; my = Y; } else if (L !== "C" && L !== "Q") { const dx = X - px, dy = Y - py, l2 = dx * dx + dy * dy, s = l2 ? kep(((x - px) * dx + (y - py) * dy) / l2, 0, 1) : 0; if (Math.hypot(px + dx * s - x, py + dy * s - y) < tol) g = o.z.dash.length ? 2 : 1; } px = X; py = Y; if (g === 1) break; } }
			if (g) co++; if (g === 2) dut++; }
		return co < 4 ? "" : dut * 2 > co ? "dut" : "lien";
	}
	function tronTam(st, p) { const ra = []; st.muc.forEach(z => { const { o, v } = z; if (o.k !== "net" || !/^MC{3,}Z?$/.test(o.lenh)) return; const cuoi = o.kep.length ? o.kep[0][0] : v.length; let a = Infinity, b = Infinity, c = -Infinity, d = -Infinity; for (let j = o.d0; j < cuoi; j += 2) { a = Math.min(a, v[j]); c = Math.max(c, v[j]); b = Math.min(b, v[j + 1]); d = Math.max(d, v[j + 1]); } const w = c - a, h = d - b; if (w < 14 || Math.abs(w - h) > .06 * w) return; if (Math.hypot(st.x0 + (a + c) / 2 * st.k - p[0], st.y0 + (b + d) / 2 * st.k - p[1]) < 3 * st.k) ra.push(z); }); return ra; }
	const lopMau = c => { const m = /^#([0-9a-f]{6})$/i.exec(c || ""); if (!m) return ""; const [r, g, b] = [0, 2, 4].map(i => parseInt(m[1].slice(i, i + 2), 16)), mx = Math.max(r, g, b), d = mx - Math.min(r, g, b); if (d < 42) return ""; let h = mx === r ? ((g - b) / d + 6) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; h *= 60; return h < 16 || h >= 345 ? "do" : h < 45 ? "cam" : h < 70 ? "vang" : h < 170 ? "luc" : h < 255 ? "xanh" : h < 300 ? "tim" : "hong"; };
	function veMuc(ctx, st, ds, q, u, tau) {
		const P = t => st.P(t), nhan = new Set(), cham = new Map();
		ds.forEach(m => { const mau = MAU[m.mau] || MAU.vang, p = m.ten.map(P); if (p.some(z => !z)) return; m.ten.forEach(t => { nhan.add(t); cham.set(t, mau); }); ctx.save(); ctx.lineCap = "round"; ctx.lineJoin = "round"; ctx.strokeStyle = ctx.fillStyle = mau; ctx.lineWidth = 5.5 * u; const goc = ctx.globalAlpha;
			const doan = (i, j, manh) => { const a = p[i], b = p[j], g = st.khuat ? (st.khuat(m.ten[i], m.ten[j]) ? "dut" : "lien") : doanPhu(st, a, b), e = em(q); ctx.save(); if (!g && manh) { ctx.lineWidth = 3 * u; ctx.globalAlpha *= .75; } ctx.setLineDash(g === "lien" || (!g && !manh) ? [] : [13 * u, 11 * u]); ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e); ctx.stroke(); ctx.restore(); };
			if (m.kieu === "mau") { st.muc.forEach(z => { const c = z.o.z.net || z.o.z.to || z.o.z.mau; if (lopMau(c) !== m.loc || sang(c) === "giay") return; ctx.save(); ctx.translate(st.x0, st.y0); ctx.scale(st.k, st.k); H.veMot(ctx, z.o, z.v, st.muc.f, st.k, goc); if (z.o.k === "net" && z.o.z.net) { ctx.strokeStyle = MAU[m.loc]; ctx.lineWidth = 5 * u / st.k; ctx.setLineDash(z.o.z.dash || []); H.noiDuong(ctx, z.o.lenh, z.v, z.o.d0); ctx.stroke(); } ctx.restore(); }); }
			else if (m.kieu === "hinh") { ctx.globalAlpha = goc * .24; ctx.beginPath(); p.forEach((z, i) => i ? ctx.lineTo(z[0], z[1]) : ctx.moveTo(z[0], z[1])); ctx.closePath(); ctx.fill(); ctx.globalAlpha = goc; p.forEach((_, i) => doan(i, (i + 1) % p.length, true)); }
			else if (m.kieu === "doan") doan(0, 1, false);
			else if (m.kieu === "goc") { const [a, o, b] = p, A = Math.atan2(a[1] - o[1], a[0] - o[0]); let d = Math.atan2(b[1] - o[1], b[0] - o[0]) - A; while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI; const l1 = Math.hypot(a[0] - o[0], a[1] - o[1]), l2 = Math.hypot(b[0] - o[0], b[1] - o[1]), r = Math.min(78 * u, .42 * l1, .42 * l2); ctx.globalAlpha = goc * .38; ctx.beginPath(); ctx.moveTo(o[0], o[1]); ctx.arc(o[0], o[1], r, A, A + d * em(q), d < 0); ctx.closePath(); ctx.fill(); ctx.globalAlpha = goc; ctx.beginPath(); ctx.arc(o[0], o[1], r, A, A + d * em(q), d < 0); ctx.stroke(); doan(1, 0, true); doan(1, 2, true); }
			else if (m.kieu === "tron") { const ds2 = tronTam(st, p[0]); ds2.forEach(z => { ctx.save(); ctx.translate(st.x0, st.y0); ctx.scale(st.k, st.k); ctx.lineWidth = 5.5 * u / st.k; H.noiDuong(ctx, z.o.lenh, z.v, z.o.d0); ctx.stroke(); ctx.restore(); }); if (!ds2.length) m.ten.forEach(() => vong(ctx, p[0], u, tau)); }
			else vong(ctx, p[0], u, tau);
			ctx.restore(); });
		cham.forEach((mau, t) => { const p = P(t); ctx.save(); ctx.fillStyle = "#fff"; ctx.beginPath(); ctx.arc(p[0], p[1], 5.5 * u, 0, 7); ctx.fill(); ctx.restore(); });
		nhan.forEach(t => { if (st.chu) return st.chu(ctx, t); const id = st.idx(t); if (!id.length) return; ctx.save(); const a = ctx.globalAlpha; ctx.translate(st.x0, st.y0); ctx.scale(st.k, st.k); id.forEach(i => { const z = st.muc[i]; if (z && sang(z.o.z.mau) !== "giay") H.veMot(ctx, z.o, z.v, st.muc.f, st.k, a); }); ctx.restore(); });
	}
	function vong(ctx, p, u, tau) { const s = .5 + .5 * Math.sin(tau * 6); ctx.save(); ctx.lineWidth = 4 * u; ctx.beginPath(); ctx.arc(p[0], p[1], (15 + 6 * s) * u, 0, 7); ctx.stroke(); ctx.globalAlpha *= .3; ctx.beginPath(); ctx.arc(p[0], p[1], (12 + 4 * s) * u, 0, 7); ctx.fill(); ctx.restore(); }
	function ve(ctx, e, t, u) { // gọi ngay sau khi hình (đã làm mờ) được vẽ
		const N = e.nguonXong; if (!N) return; const st = N.tai(e.x, e.y, e.w, e.h, t - e.t0); if (!st) return; const c = e.chi; for (let i = 0; i < c.length; i++) { if (t <= c[i].t0) continue; const q = sangCua(c, i, t); if (q <= 0) continue; ctx.save(); ctx.globalAlpha *= em(q); veMuc(ctx, st, c[i].muc, kep((t - c[i].t0) / .5, 0, 1), u, t); ctx.restore(); }
	}
	let _mo = null; function veMo(ctx, a, ham) { // vẽ mờ cả khối như một tấm ảnh, để các nét chồng nhau không lộ viền
		const { width: W, height: H2 } = ctx.canvas; if (!_mo) _mo = document.createElement("canvas"); if (_mo.width !== W || _mo.height !== H2) { _mo.width = W; _mo.height = H2; } const c = _mo.getContext("2d"); c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.clearRect(0, 0, W, H2); c.setTransform(ctx.getTransform()); ham(c); ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha *= a; ctx.drawImage(_mo, 0, 0); ctx.restore(); }
	const xongNguon = async ds => { for (const e of ds) if (e.chi && e.chi.length && !e.nguonXong) e.nguonXong = await layNguon(e); };

	// ================= xem thử trong bảng ✨ =================
	async function taoXem(v, o, bao) { // v.hinh: dòng hình đang chỉ { k, ts, v, vaos }
		const h = v.hinh; if (!h) throw new Error("Chưa có hình để chỉ: đặt con trỏ trong kịch bản, ngay dưới dòng hinh:, hinhdong: hoặc khoi3d:"); let e;
		if (h.k === "khoi3d") { e = window.KHinh3D.taoPhanTuVideo(String(h.ts || "").split("|").filter(z => !/^(trai|gap|quet|giu)/.test(chuan(z))).join("|"), h.v, { u: o.u, doc: o.doc, bao() { } }); }
		else if (h.k === "hinhdong") { const q = await K.taoPhanTu(h, o, () => { }); e = { loai: "ht", ht: q.ht, h: q.h, d: q.d }; }
		else { const a = await cb().napHinh(h.v, o.cw * .86, o.doc ? 760 * o.u : 600 * o.u); e = { loai: "hinh", a, h: a.h + 10 * o.u, d: .01 }; }
		const N = await nguonCua(e, h); let ds = null, xong = false; if (String(v.v || "").trim()) try { ds = docChi(v.v, N.biet); xong = true; } catch (err) { bao(String(err.message || err).replace(/^chi: /, "")); } else bao(N.biet.length ? "Bấm vào các điểm trên hình để chọn phần cần chỉ (hiện có " + N.biet.join(", ") + ")" : "Hình này chưa có điểm nào có tên nên chưa chỉ được"); const d = h.k === "hinhdong" ? Math.max(4, e.d) : 4;
		return { h: e.h, d, chuaDu: !xong, biet: N.biet, diem(x, y, w, tau) { const st = N.tai(x, y, w, e.h, tau); return st ? N.biet.map(t => [t, st.P(t)]).filter(z => z[1]) : []; }, ve(ctx, x, y, w, hh, tau) {
			const tv = h.k === "khoi3d" ? e.d : tau, q = ds ? kep((tau - .35) / VAO, 0, 1) * (1 - kep((tau - d + .4) / VAO, 0, 1)) : 0; ctx.save(); if (e.loai === "khoi3d") veMo(ctx, 1 - (1 - MO) * q, c => window.KHinh3D.veVideo(c, e.k3, x, y, w, e.h, tv, o.u)); else ctx.globalAlpha *= 1 - (1 - MO) * q; if (e.loai === "khoi3d") { /* đã vẽ */ } else if (e.ht) e.ht.ve(ctx, x, y, w, e.h, tau); else ctx.drawImage(e.a.c, x + (w - e.a.w) / 2, y); ctx.restore();
			const st = N.tai(x, y, w, e.h, tau); if (!st) return; ctx.save(); ctx.strokeStyle = MAU.vang; ctx.lineWidth = 2 * o.u; ctx.globalAlpha *= .45; N.biet.forEach(t => { const p = st.P(t); if (p) { ctx.beginPath(); ctx.arc(p[0], p[1], 15 * o.u, 0, 7); ctx.stroke(); } }); ctx.restore(); if (q > 0) { ctx.save(); ctx.globalAlpha *= em(q); veMuc(ctx, st, ds, kep((tau - .35) / .5, 0, 1), o.u, tau); ctx.restore(); } } };
	}
	K.chi = { MO, veMo, chiDuoc, xep, dam, ve, xongNguon, taoXem, docChi, timTrongLoi, hinhTinh, nhanCua, nguonCua };
})();
