/* ===== sinhde.js — "Sinh đề theo dạng": tick dạng toán → bấm SINH ĐỀ.
   Câu hỏi sinh bằng Python (Pyodide, chạy trong sinhde/worker.js) — đổi số, đổi tên điểm, lời giải đầy đủ.
   app.js gọi SinhDe.khoiDong({ QB, taiVe, themTacGia, toast, kiem }) khi mở tab Đề tương tự. ===== */
(function () {
	"use strict";
	const PHIEN_BAN = "20261208h";
	const LS = "kmath_sinhde";
	const TEN_LOAI = { tn: "Trắc nghiệm", ds: "Đúng/Sai", tln: "Trả lời ngắn", tl: "Tự luận" };
	const TEN_MUC = { N: "Nhận biết", H: "Thông hiểu", V: "Vận dụng", C: "Vận dụng cao" };
	const PHAN = [["tn", "PHẦN I. CÂU TRẮC NGHIỆM NHIỀU PHƯƠNG ÁN LỰA CHỌN"], ["ds", "PHẦN II. CÂU TRẮC NGHIỆM ĐÚNG SAI"], ["tln", "PHẦN III. CÂU TRẮC NGHIỆM TRẢ LỜI NGẮN"], ["tl", "PHẦN IV. TỰ LUẬN"]];
	const $ = id => document.getElementById(id);
	const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
	let A = null, W = null, hen = 0, choDoi = new Map(), DM = null, KQ = [], daMo = false;

	// ---------- worker Python ----------
	function worker() {
		if (W) return W;
		W = new Worker("sinhde/worker.js?v=" + PHIEN_BAN);
		W.onmessage = e => {
			const m = e.data || {};
			if (m.tienDo) { tt(m.tienDo); return; }
			const p = choDoi.get(m.id); if (!p) return; choDoi.delete(m.id);
			m.ok ? p.ok(m.kq) : p.loi(new Error(m.loi));
		};
		W.onerror = e => { choDoi.forEach(p => p.loi(new Error(e.message || "Worker lỗi"))); choDoi.clear(); W = null; };
		return W;
	}
	function goi(lenh, data) { return new Promise((ok, loi) => { const id = ++hen; choDoi.set(id, { ok, loi }); worker().postMessage({ id, lenh, data, phienBan: PHIEN_BAN }); }); }

	// ---------- lưu thiết lập ----------
	const doc = () => { try { return JSON.parse(localStorage.getItem(LS) || "{}"); } catch (e) { return {}; } };
	const ghi = o => { try { localStorage.setItem(LS, JSON.stringify(Object.assign(doc(), o))); } catch (e) { } };
	function tt(m, loi) { const e = $("sdTT"); if (!e) return; e.textContent = m || ""; e.classList.toggle("loi", !!loi); }

	// ---------- cây chương / bài / dạng ----------
	function cay() {
		const QB = A.QB, ds = QB.phanCay(QB.docCay()).ds, co = new Map(DM.map(d => [d.khoa, d]));
		const chuong = [];
		ds.forEach(x => {
			const p = x.ma.split("-");
			if (p.length === 1) chuong.push({ ma: x.ma, ten: x.ten, bai: [] });
			else if (p.length === 2) { const c = chuong.find(c => c.ma === p[0]); if (c) c.bai.push({ ma: x.ma, ten: x.ten, dang: [] }); }
			else { const c = chuong.find(c => c.ma === p[0]), b = c && c.bai.find(b => b.ma === p[0] + "-" + p[1]); if (b) b.dang.push({ ma: x.ma, ten: x.ten, g: co.get(x.ma) }); }
		});
		// dạng có hàm sinh nhưng cây ID không có tên → vẫn hiện
		DM.forEach(d => { const p = d.khoa.split("-"); let c = chuong.find(c => c.ma === p[0]); if (!c) { c = { ma: p[0], ten: "Chương " + p[0], bai: [] }; chuong.push(c); } let b = c.bai.find(b => b.ma === p[0] + "-" + p[1]); if (!b) { b = { ma: p[0] + "-" + p[1], ten: "Bài " + p[1], dang: [] }; c.bai.push(b); } if (!b.dang.some(x => x.ma === d.khoa)) b.dang.push({ ma: d.khoa, ten: d.ten || d.khoa, g: d }); });
		chuong.forEach(c => { c.so = c.bai.reduce((s, b) => s + b.dang.filter(d => d.g).length, 0); c.tong = c.bai.reduce((s, b) => s + b.dang.length, 0); });
		const vt = m => (m in KNTT ? KNTT[m] : 100 + (parseInt(m.slice(2), 10) || 0));
		chuong.sort((a, b) => (b.so > 0) - (a.so > 0) || vt(a.ma) - vt(b.ma) || a.ma.localeCompare(b.ma));
		return chuong;
	}
	// Mã chương cây ID → số chương trong SGK Kết nối tri thức (dùng để xếp và hiển thị)
	const KNTT = {
		"0D1": 1, "0D2": 2, "0H4": 3, "0H5": 4, "0D6": 5, "0D3": 6, "0D7": 6, "0H9": 7, "0D8": 8, "0D0": 9,
		"1D1": 1, "1D2": 2, "1D5": 3, "1H4": 4, "1D3": 5, "1D6": 6, "1H8": 7, "1D9": 8, "1D7": 9,
		"2D1": 1, "2H2": 2, "2D3": 3, "2D4": 4, "2H5": 5, "2D6": 6
	};
	const soChuong = m => (m in KNTT ? KNTT[m] : parseInt(m.slice(2), 10) || "");
	// Bố cục: tab Lớp 10 / 11 / 12 → nhóm Đại số – Giải tích – XS-TK / Hình học → thẻ chương (chọn cả chương, thanh tiến độ) → bài → dạng.
	// Chuyên đề (mã môn C) không đưa vào Sinh đề theo dạng.
	const TEN_LOP = { 2: "Lớp 12", 1: "Lớp 11", 0: "Lớp 10" };
	const NHOM = [["D", "Đại số · Giải tích · Xác suất – Thống kê", "∑"], ["H", "Hình học", "△"]];
	let CAY = null;
	const cayLoc = () => (CAY || (CAY = cay().filter(c => c.ma[1] !== "C")));
	const lopDangXem = () => { const l = String(doc().lop ?? ""); const co = new Set(cayLoc().filter(c => c.so).map(c => c.ma[0])); return co.has(l) ? l : (["0", "1", "2"].find(x => co.has(x)) || "0"); };
	const tenChuong = t => String(t).replace(/^Chương\s*\d+\s*[.:]\s*/i, "");
	function veTab(q) {
		const chon = new Set(doc().chon || []), l = lopDangXem(), cs = cayLoc();
		$("sdTabLop").innerHTML = ["0", "1", "2"].filter(x => cs.some(c => c.ma[0] === x)).map(x => {
			const ds = cs.filter(c => c.ma[0] === x), so = ds.reduce((s, c) => s + c.so, 0);
			const da = ds.reduce((s, c) => s + c.bai.reduce((t, b) => t + b.dang.filter(d => d.g && chon.has(d.ma)).length, 0), 0);
			return '<button type="button" role="tab" data-lop="' + x + '" aria-selected="' + (!q && x === l) + '"><b>' + TEN_LOP[x] + "</b><span>" + so + " dạng" + (da ? ' · <i title="' + da + ' dạng đã chọn">✓ ' + da + "</i>" : "") + "</span></button>";
		}).join("");
		$("sdTabLop").classList.toggle("tim", !!q);
	}
	function veCay() {
		const chon = new Set(doc().chon || []), q = ($("sdLoc").value || "").trim().toLowerCase(), mo = new Set(doc().mo || []);
		const khop = t => !q || String(t).toLowerCase().includes(q);
		const l = lopDangXem();
		veTab(q);
		const theChuong = c => {
			const bai = c.bai.map(b => {
				const dang = b.dang.filter(d => khop(d.ma + " " + d.ten + " " + b.ten + " " + c.ten));
				if (!dang.length) return "";
				const coB = dang.filter(d => d.g);
				return '<div class="sdBai"><label class="sdDong sdDongBai' + (coB.length ? "" : " tat") + '"><input type="checkbox" data-bai="' + b.ma + '"' + (coB.length && coB.every(d => chon.has(d.ma)) ? " checked" : "") + (coB.length ? "" : " disabled") + '><span>' + esc(b.ten) + "</span>" + (coB.length ? "" : '<em class="sdSoCach tat">đang soạn</em>') + "</label>" +
					dang.map(d => '<label class="sdDong sdDongDang' + (d.g ? "" : " tat") + '" title="' + (d.g ? esc(d.g.cach.map(x => "• " + x.ten + " (" + TEN_LOAI[x.loai] + ", " + TEN_MUC[x.muc] + ")").join("\n")) : "Dạng này đang soạn hàm sinh") + '"><input type="checkbox" data-dang="' + d.ma + '"' + (chon.has(d.ma) ? " checked" : "") + (d.g ? "" : " disabled") + '><span>' + esc(d.ten) + "</span>" +
						(d.g ? '<em class="sdSoCach">' + d.g.cach.length + " cách</em>" : '<em class="sdSoCach tat">đang soạn</em>') + "</label>").join("") + "</div>";
			}).join("");
			if (!bai) return "";
			const moC = q || mo.has(c.ma);
			const pt = c.tong ? Math.round(100 * c.so / c.tong) : 0;
			return '<div class="sdCh' + (moC ? " mo" : "") + (c.so ? "" : " rong") + '" data-ch="' + c.ma + '"><div class="sdChDau" title="Bấm để mở / thu gọn">' +
				'<input type="checkbox" data-chuong="' + c.ma + '" title="Chọn cả chương"' + (c.so ? "" : " disabled") + ">" +
				'<span class="sdChSo" title="Chương ' + soChuong(c.ma) + ' — SGK Kết nối tri thức">' + soChuong(c.ma) + "</span>" +
				'<span class="sdChTen"><b>' + esc(tenChuong(c.ten)) + '</b><span class="sdThanh" title="' + c.so + "/" + c.tong + ' dạng đã có hàm sinh"><i style="width:' + pt + '%"></i></span></span>' +
				'<span class="sdChPhai"><em class="sdChDem"></em><em class="sdSoCach' + (c.so ? "" : " tat") + '">' + c.so + "/" + c.tong + " dạng</em></span>" +
				'<span class="sdMui" aria-hidden="true"></span></div><div class="sdChThan">' + bai + "</div></div>";
		};
		const lops = q ? ["0", "1", "2"] : [l];
		const html = lops.map(x => {
			const nhom = NHOM.map(([m, ten, ki]) => {
				const the = cayLoc().filter(c => c.ma[0] === x && c.ma[1] === m).map(theChuong).join("");
				return the ? '<div class="sdNhomCh"><div class="sdNhomTen"><span>' + ki + "</span>" + ten + "</div>" + the + "</div>" : "";
			}).join("");
			return nhom ? (q ? '<div class="sdLopTen">' + TEN_LOP[x] + "</div>" : "") + nhom : "";
		}).join("");
		$("sdCay").innerHTML = html || '<p class="mdTrong">Không có dạng nào khớp.</p>';
		capNhatDau();
		demChon();
	}
	// trạng thái ô chọn bài / chương và số đã chọn, không vẽ lại cả cây
	function capNhatDau() {
		document.querySelectorAll("#sdCay .sdCh").forEach(ch => {
			const con = Array.from(ch.querySelectorAll("[data-dang]:not(:disabled)")), da = con.filter(i => i.checked).length;
			const hop = ch.querySelector("[data-chuong]");
			if (hop) { hop.checked = con.length > 0 && da === con.length; hop.indeterminate = da > 0 && da < con.length; }
			const dem = ch.querySelector(".sdChDem"); if (dem) dem.textContent = da ? "✓ " + da : "";
			ch.classList.toggle("coChon", da > 0);
			ch.querySelectorAll(".sdBai").forEach(b => {
				const cb = Array.from(b.querySelectorAll("[data-dang]:not(:disabled)")), h = b.querySelector("[data-bai]"), n = cb.filter(i => i.checked).length;
				if (h) { h.checked = cb.length > 0 && n === cb.length; h.indeterminate = n > 0 && n < cb.length; }
			});
		});
	}
	// danh sách dạng đã chọn (mọi lớp, kể cả lớp đang không hiển thị)
	function layChon() { const co = new Set((DM || []).map(d => d.khoa)); return (doc().chon || []).filter(k => co.has(k) && k[1] !== "C"); }
	function demChon() {
		const ds = layChon(), soCau = Math.max(1, +$("sdSoCau").value || 1), cachHet = $("sdCach").value === "tatca";
		const g = new Map((DM || []).map(d => [d.khoa, d]));
		const loai = locLoai(), muc = locMuc();
		const n = ds.reduce((s, k) => { const d = g.get(k); if (!d) return s; const c = d.cach.filter(x => loai.includes(x.loai) && muc.includes(x.muc)).length; return s + (c ? (cachHet ? c * soCau : soCau) : 0); }, 0);
		$("sdDem").textContent = ds.length ? "Đã chọn " + ds.length + " dạng · khoảng " + n + " câu" : "Chưa chọn dạng nào";
		$("sdSinh").disabled = !ds.length;
	}
	const locLoai = () => Array.from(document.querySelectorAll("#sdLoai input:checked")).map(i => i.value);
	const locMuc = () => Array.from(document.querySelectorAll("#sdMuc input:checked")).map(i => i.value);

	// ---------- sinh ----------
	async function sinh() {
		const dang = layChon(); if (!dang.length) { tt("Tick ít nhất một dạng toán bên trái.", true); return; }
		const nut = $("sdSinh"); nut.disabled = true; nut.classList.add("dang");
		const seed = Math.abs(parseInt($("sdSeed").value, 10) || 1);
		ghi({ soCau: $("sdSoCau").value, cach: $("sdCach").value, seed, loai: locLoai(), muc: locMuc(), lg: $("sdLG").checked });
		tt("Đang sinh đề…");
		try {
			const kq = await goi("sinh", { dang, soCau: +$("sdSoCau").value || 1, seed, cach: $("sdCach").value, loai: locLoai(), muc: locMuc() });
			const hong = [];
			KQ = (kq.cau || []).filter(c => { const l = A.kiem ? A.kiem(c.code, c.loai) : ""; if (l) hong.push(c.khoa + ": " + l); return !l; });
			KQ.sort((a, b) => PHAN.findIndex(p => p[0] === a.loai) - PHAN.findIndex(p => p[0] === b.loai));
			(kq.loi || []).forEach(l => hong.push(l.khoa + " · " + l.cach + ": " + l.loi));
			["sdChep", "sdTai", "sdWord", "sdNH", "sdDoi"].forEach(id => { $(id).disabled = !KQ.length; });
			const dem = {}; KQ.forEach(c => { dem[c.loai] = (dem[c.loai] || 0) + 1; });
			$("sdKQDem").textContent = KQ.length + " câu · " + PHAN.filter(p => dem[p[0]]).map(p => dem[p[0]] + " " + TEN_LOAI[p[0]].toLowerCase()).join(" · ");
			tt(KQ.length ? "✓ Đã sinh " + KQ.length + " câu (seed " + seed + ")." + (hong.length ? " Bỏ " + hong.length + " câu lỗi: " + hong.slice(0, 3).join("; ") : "") : "Không sinh được câu nào. " + hong.join("; "), !KQ.length);
			await xem();
		} catch (e) { tt("Lỗi sinh đề: " + e.message, true); }
		finally { nut.disabled = false; nut.classList.remove("dang"); demChon(); }
	}
	function maDe() {
		const ra = [];
		PHAN.forEach(([l, ten]) => { const ds = KQ.filter(c => c.loai === l); if (ds.length) ra.push("% ===== " + ten + " =====\n" + ds.map(c => c.code).join("\n\n")); });
		return ra.join("\n\n");
	}
	async function xem() {
		const el = $("sdGiay");
		if (!KQ.length) { el.innerHTML = '<p class="mdTrong">Chưa có câu nào.</p>'; return; }
		await A.QB.xemTruoc(el, KQ.map(c => c.code).join("\n\n"), { lg: $("sdLG").checked, gach: true });
		el.querySelectorAll(".cau").forEach((c, i) => { const k = KQ[i]; if (k && k.da) c.insertAdjacentHTML("beforeend", '<p class="ttDAChip">Đáp án: <b>' + esc(k.da) + "</b> · " + esc(k.khoa) + " · " + esc(TEN_MUC[k.muc] || k.muc) + "</p>"); });
	}

	// ---------- khởi động ----------
	async function khoiDong(api) {
		A = Object.assign(A || {}, api || {});
		if (daMo) return; daMo = true;
		const o = doc();
		if (o.soCau) $("sdSoCau").value = o.soCau;
		if (o.cach) $("sdCach").value = o.cach;
		$("sdSeed").value = o.seed || (1 + Math.floor(Math.random() * 9999));
		if (o.loai) document.querySelectorAll("#sdLoai input").forEach(i => { i.checked = o.loai.includes(i.value); });
		if (o.muc) document.querySelectorAll("#sdMuc input").forEach(i => { i.checked = o.muc.includes(i.value); });
		if (o.lg === false) $("sdLG").checked = false;
		$("sdCay").addEventListener("change", e => {
			const t = e.target;
			if (t.dataset.chuong) document.querySelectorAll('#sdCay [data-dang^="' + t.dataset.chuong + '-"]:not(:disabled)').forEach(i => { i.checked = t.checked; });
			if (t.dataset.bai) document.querySelectorAll('#sdCay [data-dang^="' + t.dataset.bai + '-"]:not(:disabled)').forEach(i => { i.checked = t.checked; });
			const chon = new Set(doc().chon || []);
			document.querySelectorAll("#sdCay [data-dang]").forEach(i => { if (i.checked) chon.add(i.dataset.dang); else chon.delete(i.dataset.dang); });
			ghi({ chon: Array.from(chon) }); capNhatDau(); veTab(($("sdLoc").value || "").trim()); demChon();
		});
		// mở / thu gọn chương (bấm vào đầu thẻ, trừ ô chọn)
		$("sdCay").addEventListener("click", e => {
			const dau = e.target.closest(".sdChDau"); if (!dau || e.target.matches("input")) return;
			const ch = dau.parentElement, mo = new Set(doc().mo || []);
			ch.classList.toggle("mo") ? mo.add(ch.dataset.ch) : mo.delete(ch.dataset.ch); ghi({ mo: Array.from(mo) });
		});
		$("sdTabLop").addEventListener("click", e => { const b = e.target.closest("[data-lop]"); if (!b) return; $("sdLoc").value = ""; ghi({ lop: b.dataset.lop }); veCay(); $("sdCay").scrollTop = 0; });
		$("sdMoHet").addEventListener("click", () => { const mo = new Set(doc().mo || []); document.querySelectorAll("#sdCay .sdCh").forEach(c => { c.classList.add("mo"); mo.add(c.dataset.ch); }); ghi({ mo: Array.from(mo) }); });
		$("sdThuGon").addEventListener("click", () => { const mo = new Set(doc().mo || []); document.querySelectorAll("#sdCay .sdCh").forEach(c => { c.classList.remove("mo"); mo.delete(c.dataset.ch); }); ghi({ mo: Array.from(mo) }); });
		$("sdLoc").addEventListener("input", () => DM && veCay());
		["sdSoCau", "sdCach"].forEach(id => $(id).addEventListener("input", demChon));
		document.querySelectorAll("#sdLoai input, #sdMuc input").forEach(i => i.addEventListener("change", demChon));
		$("sdChonHet").addEventListener("click", () => { document.querySelectorAll("#sdCay input:not(:disabled)").forEach(i => { i.checked = true; }); $("sdCay").dispatchEvent(new Event("change")); });
		$("sdBoChon").addEventListener("click", () => { document.querySelectorAll("#sdCay input").forEach(i => { i.checked = false; i.indeterminate = false; }); ghi({ chon: [] }); capNhatDau(); veTab(($("sdLoc").value || "").trim()); demChon(); });
		$("sdSinh").addEventListener("click", sinh);
		$("sdDoi").addEventListener("click", () => { $("sdSeed").value = (Math.abs(parseInt($("sdSeed").value, 10) || 0) % 99999) + 1; sinh(); });
		$("sdXuc").addEventListener("click", () => { $("sdSeed").value = 1 + Math.floor(Math.random() * 99999); });
		$("sdLG").addEventListener("change", () => { ghi({ lg: $("sdLG").checked }); xem(); });
		const tatCa = () => (A.themTacGia ? A.themTacGia(maDe()) : maDe());
		$("sdChep").addEventListener("click", async () => { try { await navigator.clipboard.writeText(tatCa()); A.toast && A.toast("Đã copy " + KQ.length + " câu"); } catch (e) { A.toast && A.toast("Trình duyệt không cho copy — dùng Tải .tex"); } });
		$("sdTai").addEventListener("click", () => A.taiVe(new Blob([tatCa()], { type: "text/plain" }), "de-sinh-theo-dang.tex"));
		$("sdWord").addEventListener("click", async () => {
			if (!KQ.length) return;
			if (!A.taiWord) { tt("Bản KMath này chưa có bộ xuất Word — tải lại trang.", true); return; }
			const nut = $("sdWord"); nut.disabled = true; nut.classList.add("dang");
			try {
				const r = await A.taiWord(maDe(), { cheDo: $("sdLG").checked ? "de_da_lg" : "de_da", bao: m => tt(m) });
				const daLuu = await A.taiVe(r.file, "de-sinh-theo-dang.docx");
				tt("✓ Đã tạo file Word: " + r.soCau + " câu" + (r.soHinh ? ", " + r.soHinh + " hình" : "") + (r.soMathType ? ", " + r.soMathType + " công thức MathType" : "") + (r.soCTLoi ? " (" + r.soCTLoi + " công thức để dạng Equation)" : "") + "." + (daLuu === false ? " (Chưa lưu file)" : ""));
			} catch (e) { tt("Không tạo được file Word: " + (e && e.message || e), true); }
			finally { nut.disabled = !KQ.length; nut.classList.remove("dang"); }
		});
		$("sdNH").addEventListener("click", async () => { const QB = A.QB, cu = new Set((await QB.dbTatCa()).map(c => c.k)), moi = KQ.map(c => { const x = QB.tachEx(c.code)[0]; return QB.taoBanGhi(x.raw, x.than, x.ids, "Sinh theo dạng"); }).filter(r => !cu.has(r.k)); await QB.dbGhi(moi); A.toast && A.toast("Đã đưa " + moi.length + " câu vào Ngân hàng"); });
		tt("Đang chuẩn bị bộ sinh đề…");
		try {
			DM = await goi("danhmuc");
			veCay();
			const dmc = DM.filter(d => d.khoa[1] !== "C");
			tt("Sẵn sàng · " + dmc.length + " dạng toán, " + dmc.reduce((s, d) => s + d.cach.length, 0) + " cách hỏi. Tick dạng rồi bấm SINH ĐỀ.");
		} catch (e) {
			$("sdCay").innerHTML = '<p class="mdTrong">Không tải được bộ sinh đề (cần Internet lần đầu để tải Python).</p>';
			tt("Lỗi: " + e.message, true); daMo = false;
		}
	}
	window.SinhDe = { khoiDong };
})();
