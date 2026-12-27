// KMath — đồ thị sống động: các đường cong tự vẽ lần lượt, tô miền quét dần, điểm M chạy trên đồ thị kèm toạ độ.
// Dùng qua bảng ✨ (hoathinh: đồ thị sống động; …) hoặc viết thẳng trong dothi: … ; chạy = -2 -> 1 ; tô = 0..2 ; y2 = x+1
(() => {
	"use strict";
	const K = window.KHoatHinh; if (!K || !K.hinhVe) return;
	const { TAU, kep, em, emIO, emSin, doan, lerp, MAU, MO, chuan, so, soCo, nghiem, chu, hangChu } = K.cc;
	const { heTruc, doThi, khoangY, anhMo, duong, cham, cungCo } = K.hinhVe, HAMSO = ["y", "y2", "y3"], MAUDT = [MAU.xanh, MAU.cam, MAU.luc], KHONG = "không";
	const MAUTEN = { do: "do", luc: "luc", "xanh luc": "luc", "xanh la": "luc", xanh: "xanh", "xanh duong": "xanh", vang: "vang", cam: "cam", tim: "tim", hong: "hong" };
	const boY = s => String(s || "").trim().replace(/^(?:y|f\s*\(\s*x\s*\))\s*=\s*/i, "").trim(), MUI = /\s*(?:->|→|\.\.+|…)\s*/, laKhoang = s => /^\s*\[?\s*[-−+]?[^=]*?(?:\.\.+|…)[^=]*$/.test(s);

	const tachChay = P => { let s = String(P["chạy"] || "").trim(); if (!s || chuan(s) === KHONG_CH) return null; let tren = chuan(P["trên"] || "y"); const m = s.match(/^(y[123]?)\s*:\s*/i); if (m) { tren = m[1].toLowerCase(); s = s.slice(m[0].length); } if (tren === "y1" || tren === "") tren = "y"; return { tren, moc: s.split(MUI).filter(z => z !== "") }; }, KHONG_CH = "khong";
	const dsSo = (s, c, ten) => String(s || "").split(/\s*[,|]\s*/).filter(z => z.trim()).map(z => c.so(z, ten));

	// ================= xếp thời gian: trục → từng đường cong → điểm đánh dấu → tô miền → điểm chạy =================
	function lich(P) {
		const n = HAMSO.filter(k => boY(P[k])).length, ch = tachChay(P), coTo = chuan(P["tô"]) !== KHONG_CH && P["tô"], coDau = P["điểm"] || P["lỗ"] || P["tiệm cận"], L = [["truc", .8]]; for (let i = 0; i < n; i++) L.push(["ham" + i, 1.3]); if (coDau) L.push(["dau", .7]); if (coTo) L.push(["to", 1.8]); if (ch) L.push(["chay", 1.2 + 1.6 * Math.max(1, ch.moc.length - 1)]); L.push(["cuoi", .7]);
		const tong = L.reduce((s, z) => s + z[1], 0), ra = { tong }; let t = 0; L.forEach(z => { ra[z[0]] = [t / tong, (t + z[1]) / tong]; t += z[1]; }); return ra;
	}
	function hanhTrinh(M) { // đi qua các mốc theo thứ tự, nghỉ một chút ở mốc giữa
		const L = M.slice(1).map((x, i) => Math.abs(x - M[i])), tong = L.reduce((a, b) => a + b, 0) || 1, n = L.length, nghi = n > 1 ? Math.min(.09, .36 / (n - 1)) : 0, con = 1 - nghi * (n - 1), w = L.map(z => .35 / n + .65 * z / tong), ds = []; let t = 0;
		for (let i = 0; i < n; i++) { ds.push([t, t + w[i] * con, M[i], M[i + 1]]); t += w[i] * con + nghi; }
		return q => { for (let i = 0; i < n; i++) { const z = ds[i]; if (q <= z[1] || i === n - 1) return { x: lerp(z[2], z[3], emSin(doan(q, z[0], z[1]))), dung: q >= z[1] }; if (q < ds[i + 1][0]) return { x: z[3], dung: true }; } };
	}
	function toMien(ctx, T, f, g, a, b, mau, mo) { // bỏ qua chỗ hàm số không xác định
		if (b - a < 1e-9) return; const n = 260, tren = [], duoi = [], kc = v => kep(v, T.c - (T.d - T.c), T.d + (T.d - T.c)); ctx.save(); T.cat(ctx, 2); ctx.globalAlpha *= mo; ctx.fillStyle = mau;
		const xa = () => { if (tren.length > 1) { ctx.beginPath(); tren.concat(duoi.reverse()).forEach((z, i) => i ? ctx.lineTo(z[0], z[1]) : ctx.moveTo(z[0], z[1])); ctx.closePath(); ctx.fill("evenodd"); } tren.length = duoi.length = 0; };
		for (let i = 0; i <= n; i++) { const x = a + (b - a) * i / n, u = f(x), v = g(x); if (!isFinite(u) || !isFinite(v)) { xa(); continue; } tren.push([T.X(x), T.Y(kc(u))]); duoi.push([T.X(x), T.Y(kc(v))]); } xa(); ctx.restore();
	}

	const coDuong2 = P => !!boY(P.y2) || !!boY(P.y3), AN = () => true;
	K.dangKy({ id: "dothi", ten: "đồ thị sống động", goi: ["đồ thị tự vẽ", "điểm chạy trên đồ thị", "tô miền đồ thị"], nhom: "Hàm số", mota: "Đồ thị tự vẽ, điểm M chạy kèm toạ độ, tô miền dưới hoặc giữa hai đồ thị",
		o: [{ k: "y", nhan: "Hàm số y =", mac: "x^3-3x+1", kieu: "ham" }, { k: "y2", nhan: "Đồ thị thứ hai y = (không có thì bỏ trống)", mac: "", kieu: "ham" }, { k: "y3", nhan: "Đồ thị thứ ba", mac: "", an: P => !boY(P.y2) && !boY(P.y3), phu: true },
			{ k: "x", nhan: "Hoành độ x từ … đến", mac: "-2.2..2.2", kieu: "khoang" }, { k: "tung độ", nhan: "Tung độ y từ … đến (bỏ trống: tự chọn)", mac: "", kieu: "khoang", phu: true },
			{ k: "chạy", nhan: "Điểm M chạy qua các hoành độ (bỏ trống: không chạy)", mac: "", vd: "-2 -> -1 -> 1 -> 2", kieu: "chu" }, { k: "trên", nhan: "Điểm M chạy trên", mac: "y", kieu: "chon", ds: [["y", "Đồ thị thứ nhất"], ["y2", "Đồ thị thứ hai"], ["y3", "Đồ thị thứ ba"]], phu: true, an: P => !coDuong2(P) || !String(P["chạy"] || "").trim() },
			{ k: "tô", nhan: "Tô miền", mac: KHONG, kieu: "chon", phu: true, ds: [[KHONG, "Không tô"], ["Ox", "Giữa đồ thị thứ nhất và trục Ox"], ["y2", "Giữa hai đồ thị"], ["trên", "Phần phía trên đồ thị thứ nhất"], ["dưới", "Phần phía dưới đồ thị thứ nhất"]] },
			{ k: "từ", nhan: "Tô từ a đến b (bỏ trống: tự chọn)", mac: "", kieu: "khoang", an: P => !P["tô"] || P["tô"] === KHONG }, { k: "điểm", nhan: "Đánh dấu các điểm có x = (ngăn bằng dấu phẩy)", mac: "", phu: true }, { k: "tiệm cận", nhan: "Tiệm cận đứng x =", mac: "", phu: true },
			{ k: "lỗ", nhan: "Điểm thủng x =", mac: "", phu: true, an: AN }, { k: "chú", nhan: "Chú thích", mac: "", phu: true, an: AN }, { k: "màu", nhan: "Màu", mac: "", phu: true, an: AN }],
		tuGiay: P => Math.round(kep(lich(P).tong, 4, 16) * 2) / 2,
		loi: P => { const t = P["tô"]; return (t && t !== KHONG ? { Ox: "Phần được tô màu là miền giới hạn bởi đồ thị và trục hoành.", y2: "Phần được tô màu là miền nằm giữa hai đồ thị.", "trên": "Phần được tô màu nằm phía trên đồ thị.", "dưới": "Phần được tô màu nằm phía dưới đồ thị." }[t] + " " : "") + (String(P["chạy"] || "").trim() ? "Các bạn quan sát điểm M chạy trên đồ thị nhé." : t && t !== KHONG ? "" : "Các bạn cùng xem đồ thị hàm số này nhé."); },
		async tao(P, c) {
			const co = HAMSO.filter(k => boY(P[k])), F = co.map(k => c.ham(boY(P[k]), null, k)), [a, b] = c.khoang(P.x, "x"), L = b - a, W = lich(P), tenF = {}; co.forEach((k, i) => { tenF[k] = F[i]; }); if (!tenF.y) throw new Error("chưa có hàm số thứ nhất");
			const mau = co.map((k, i) => MAUDT[HAMSO.indexOf(k)]), mr = MAUTEN[chuan(P["màu"])]; if (mr) mau[0] = MAU[mr];
			F.forEach((f, i) => { let n = 0; for (let j = 0; j <= 400; j++) if (isFinite(f.f(a + L * j / 400))) n++; if (!n) throw new Error(co[i] + " không xác định trên khoảng x đã chọn"); });
			// miền tô
			const kieu = P["tô"] === KHONG ? "" : P["tô"]; let mien = null; if (kieu) { if (kieu === "y2" && !tenF.y2) throw new Error("muốn tô giữa hai đồ thị thì nhập thêm y2"); let r; if (P["từ"]) r = c.khoang(P["từ"], "từ"); else { r = [a, b]; if (kieu === "Ox" || kieu === "y2") { const h = kieu === "Ox" ? tenF.y.f : x => tenF.y.f(x) - tenF.y2.f(x), ng = nghiem(h, a - L * 1e-4, b + L * 1e-4, 1500); if (ng.length > 1) r = [ng[0], ng[ng.length - 1]]; } } r = [Math.max(a, r[0]), Math.min(b, r[1])]; if (!(r[1] > r[0])) throw new Error("miền tô nằm ngoài khoảng x đã chọn"); mien = { a: r[0], b: r[1], kin: kieu === "Ox" || kieu === "y2" }; }
			// điểm chạy
			const ch = tachChay(P); let di = null, fM = null, mM = ""; if (ch) { fM = tenF[ch.tren]; if (!fM) throw new Error("không có đồ thị " + ch.tren + " để điểm M chạy"); mM = mau[co.indexOf(ch.tren)]; let M = ch.moc.map(z => c.so(z, "chạy")); if (M.length < 2) throw new Error("“chạy” cần ít nhất hai hoành độ, ví dụ -2 -> 1"); if (M.some(x => x < a - 1e-9 || x > b + 1e-9)) c.bao("điểm chạy vượt ra ngoài khoảng x = " + so(a) + ".." + so(b) + " — đã dừng ở mép"); M = M.map(x => kep(x, a, b)); if (M.every(x => x === M[0])) throw new Error("“chạy” cần ít nhất hai hoành độ khác nhau"); di = hanhTrinh(M); }
			const dau = dsSo(P["điểm"], c, "điểm"), lo = dsSo(P["lỗ"], c, "lỗ"), tc = dsSo(P["tiệm cận"], c, "tiệm cận"), ghi = String(P["chú"] || "").trim();
			const nh = []; for (let i = 0; i < F.length; i++) nh.push(await c.toan("y=" + F[i].tex, 32, mau[i])); const rong = nh.reduce((s, z) => s + z.w, 0) + 50 * (nh.length - 1), kN = Math.min(1, (c.W - 90) / rong); nh.forEach(z => { z.w *= kN; z.h *= kN; }); const cao = nh.reduce((m, z) => z.h > m.h ? z : m, nh[0]);
			const tren = 30 + (ghi ? 54 : 0) + (ch ? 58 : 0), yy = P["tung độ"] ? c.khoang(P["tung độ"], "tung độ") : khoangY(F.map(f => f.f), a, b, kieu === "Ox" ? [0] : []), o = cungCo(c, tren, cao), T = heTruc(Object.assign({ x: [a, b], y: yy }, o)), yN = c.H - 6 - cao.h / 2, yGhi = 38, yDoc = ghi ? 96 : 44;
			const G = kieu === "Ox" ? () => 0 : kieu === "y2" ? tenF.y2.f : kieu === "trên" ? () => T.d + 1 : () => T.c - 1, Q = (q, k) => W[k] ? doan(q, W[k][0], W[k][1]) : 0;
			const nhanTruc = (x, y, mo) => { ctx1.save(); ctx1.globalAlpha *= mo; duong(ctx1, T.X(x), T.Y(y), T.X(x), T.oy, "rgba(215,221,230,.65)", 2.4, [7, 7]); duong(ctx1, T.X(x), T.Y(y), T.ox, T.Y(y), "rgba(215,221,230,.65)", 2.4, [7, 7]); if (Math.abs(x) > 1e-9) chu(ctx1, "$" + so(x) + "$", T.X(x), T.oy + (y < 0 ? -26 : 26), { co: 25, can: "g", mau: MAU.vang, nen: true }); if (Math.abs(y) > 1e-9) chu(ctx1, "$" + so(y) + "$", T.ox + (x < 0 ? 14 : -14), T.Y(y), { co: 25, can: x < 0 ? "t" : "p", mau: MAU.vang, nen: true }); ctx1.restore(); }; let ctx1 = null;
			const trong = y => isFinite(y) && y >= T.c - 1e-9 && y <= T.d + 1e-9;
			return (ctx, q, t) => {
				ctx1 = ctx; T.ve(ctx, Q(q, "truc"));
				if (mien) { const p = emSin(Q(q, "to")), x = lerp(mien.a, mien.b, p); if (p > 0) { toMien(ctx, T, tenF.y.f, G, mien.a, x, MAU.vang, mien.kin ? .36 : .24); if (mien.kin) [mien.a, x].forEach(z => { const u = tenF.y.f(z), v = G(z); if (!isFinite(u) || !isFinite(v)) return; ctx.save(); T.cat(ctx, 2); duong(ctx, T.X(z), T.Y(u), T.X(z), T.Y(v), z === x && p < 1 ? "#fff" : "rgba(242,244,248,.7)", z === x && p < 1 ? 4 : 2.6); ctx.restore(); }); } }
				tc.forEach(z => { const p = Q(q, "dau"); if (p > 0 && z > a && z < b) duong(ctx, T.X(z), T.y0 + T.h, T.X(z), T.y0 + T.h * (1 - emIO(p)), MAU.do, 3, [12, 10]); });
				let xN = (c.W - nh.reduce((s, z) => s + z.w, 0) - 50 * (nh.length - 1)) / 2; F.forEach((f, i) => { const p = Q(q, "ham" + i); doThi(ctx, T, f.f, { mau: mau[i], p: emIO(p) }); if (p > 0 && p < 1) { const x = lerp(a, b, emIO(p)), y = f.f(x); if (trong(y)) { ctx.save(); ctx.shadowColor = mau[i]; ctx.shadowBlur = 22; cham(ctx, T.X(x), T.Y(y), 9, "#fff"); ctx.restore(); } } anhMo(ctx, nh[i], xN, yN, doan(p, .55, 1)); xN += nh[i].w + 50; });
				const pD = Q(q, "dau"); if (pD > 0) { dau.forEach(x => { const y = tenF.y.f(x); if (!trong(y) || x < a || x > b) return; nhanTruc(x, y, em(pD)); cham(ctx, T.X(x), T.Y(y), 10 * em(pD), MAU.vang, "#10151f"); }); lo.forEach(x => { const y = (tenF.y.f(x - 1e-6) + tenF.y.f(x + 1e-6)) / 2; if (!trong(y)) return; cham(ctx, T.X(x), T.Y(y), 11 * em(pD), "#10151f", MAU.do); chu(ctx, "$" + so(x) + "$", T.X(x), T.oy + 26, { co: 25, can: "g", mau: MAU.do, nen: true, mo: pD }); }); }
				if (ghi) chu(ctx, ghi, c.W / 2, yGhi, { co: Math.min(30, 30 * (c.W - 60) / Math.max(1, K.cc.doChu(ghi, 30))), can: "g", mau: "#cfd6df", mo: Q(q, "truc") });
				if (di) { const p = Q(q, "chay"), hien = doan(p, 0, .06); if (hien > 0) {
					const pc = doan(p, .06, 1), z = di(pc), x = z.x, y = fM.f(x); ctx.save(); ctx.globalAlpha *= hien;
					if (!z.dung || pc < 1) for (let i = 0; i < 7; i++) { const u = di(Math.max(0, pc - i * .012)).x, v = di(Math.max(0, pc - (i + 1) * .012)).x; if (Math.abs(u - v) > 1e-6) doThi(ctx, T, fM.f, { mau: MAU.vang, lw: 11, mo: .62 * (1 - i / 7), tu: Math.min(u, v), den: Math.max(u, v), sang: false }); }
					if (trong(y)) { const X = T.X(x), Y = T.Y(y); duong(ctx, X, Y, X, T.oy, "rgba(215,221,230,.6)", 2.6, [8, 8]); duong(ctx, X, Y, T.ox, Y, "rgba(215,221,230,.6)", 2.6, [8, 8]); cham(ctx, X, T.oy, 6, MAU.vang); cham(ctx, T.ox, Y, 6, mM); if (z.dung) { const s = .5 + .5 * Math.sin(t * 6); ctx.save(); ctx.globalAlpha *= .75; ctx.strokeStyle = MAU.vang; ctx.lineWidth = 3.5; ctx.beginPath(); ctx.arc(X, Y, 19 + 6 * s, 0, TAU); ctx.stroke(); ctx.restore(); } ctx.save(); ctx.shadowColor = MAU.vang; ctx.shadowBlur = 16; cham(ctx, X, Y, 12, "#fff", MAU.vang); ctx.restore(); const h = fM.dh(x), ph = !(h > 0); chu(ctx, "$M$", kep(X + (ph ? 18 : -18), 40, c.W - 40), Math.max(T.y0 - 6, Y - 32), { co: 34, can: ph ? "t" : "p", vien: true }); }
					hangChu(ctx, [["$M$   ", "#fff"], ["$x=" + (z.dung ? so(x) : soCo(x)) + "$", MAU.vang], ["      ", MO], [isFinite(y) && Math.abs(y) < 1e6 ? "$y=" + (z.dung ? so(y) : soCo(y)) + "$" : "không xác định", mM]], c.W / 2, yDoc, { co: 33, can: "g", nen: true }); ctx.restore();
				} }
			};
		} });
	K.KHO.unshift(K.KHO.pop()); // đứng đầu nhóm Hàm số

	// ================= dothi: … có ô mới → chuyển sang mẫu trên =================
	const KHOA = { y2: "y2", y3: "y3", chay: "chạy", tren: "trên", to: "tô", tu: "từ", diem: "điểm", lo: "lỗ", tc: "tiệm cận", "tiem can": "tiệm cận", "tiem can dung": "tiệm cận", chu: "chú", mau: "màu", x: "x", "tung do": "tung độ" };
	const phan = s => String(s || "").split(";").map(z => z.trim()).filter(Boolean).map((z, i) => { if (!i) return ["y", boY(z)]; const m = z.match(/^([^=]+?)\s*=\s*([\s\S]*)$/); return m ? [chuan(m[1]), m[2].trim()] : ["?", z]; });
	const song = (s, giay) => !!giay || phan(s).some(([k, g], i) => i > 0 && (/^(y2|y3|chay|tren|to|tu)$/.test(k) || (k === "y" && !laKhoang(g))));
	function dich(s, bao) { // dòng dothi → các ô của mẫu
		const P = { x: "-5..5" }; phan(s).forEach(([k, g], i) => { if (!i) P.y = g; else if (k === "y" || k === "y1") { if (laKhoang(g)) P["tung độ"] = g; else P[P.y2 ? "y3" : "y2"] = boY(g); } else if (KHOA[k]) P[KHOA[k]] = /^y[23]$/.test(k) ? boY(g) : g; else if (bao) bao("dothi: chưa hiểu “" + (k === "?" ? g : k) + "” — dùng x, y, y2, chạy, tô, từ, diem, lo, tc, chu"); });
		if (P["tô"] != null) { let t = P["tô"], m = t.match(/^(.*?):\s*(.+)$/); if (m) { P["từ"] = m[2]; t = m[1]; } else if (laKhoang(t)) { P["từ"] = t; t = "Ox"; } const q = chuan(t); P["tô"] = /^(khong|)$/.test(q) ? KHONG : /y2/.test(q) || /giua/.test(q) ? "y2" : /^(tren|phia tren|>)/.test(q) ? "trên" : /^(duoi|phia duoi|<)/.test(q) ? "dưới" : "Ox"; if (P["tô"] === "y2" && !P.y2 && bao) bao("dothi: muốn tô giữa hai đồ thị thì ghi thêm y2 = …"); }
		if (P["trên"]) P["trên"] = chuan(P["trên"]).replace(/^y1$/, "y"); return P;
	}
	const MAU_DT = K.KHO[0];
	K.doThi = { song, dich, mau: MAU_DT, tao: (v, o, bao) => K.taoPhanTu({ k: "hoathinh", ts: v.giay ? v.giay + " giây" : "", v: K.viet(MAU_DT, dich(v.v, bao), "").replace(/^hoathinh:\s*/, ""), tile: v.tile, toc: v.toc, dong: v.dong, vaos: [] }, o, bao) };
})();
