/* ===== sinhde.js — "Sinh đề theo dạng": tick dạng toán → bấm SINH ĐỀ.
   Câu hỏi sinh bằng Python (Pyodide, chạy trong sinhde/worker.js) — đổi số, đổi tên điểm, lời giải đầy đủ.
   app.js gọi SinhDe.khoiDong({ QB, taiVe, themTacGia, toast, kiem }) khi mở tab Đề tương tự. ===== */
(function () {
	"use strict";
	const PHIEN_BAN = "20261208e";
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
		// lớp 12 trước rồi lớp 11, 10…; trong một lớp xếp theo số chương (Đại số và Hình học xen nhau: 1, 2, …, 9)
		const lop = m => parseInt(m[0], 10) || 0, so = m => parseInt(m.slice(2), 10) || 0;
		chuong.sort((a, b) => (b.so > 0) - (a.so > 0) || lop(b.ma) - lop(a.ma) || so(a.ma) - so(b.ma) || a.ma.localeCompare(b.ma));
		return chuong;
	}
	function veCay() {
		const chon = new Set(doc().chon || []), q = ($("sdLoc").value || "").trim().toLowerCase(), mo = new Set(doc().mo || []);
		const khop = t => !q || String(t).toLowerCase().includes(q);
		const lop = { 0: "Lớp 10", 1: "Lớp 11", 2: "Lớp 12" };
		const html = cay().map(c => {
			const bai = c.bai.map(b => {
				const dang = b.dang.filter(d => khop(d.ma + " " + d.ten + " " + b.ten + " " + c.ten));
				if (!dang.length) return "";
				const coB = dang.filter(d => d.g);
				return '<div class="sdBai"><label class="sdDong sdDongBai"><input type="checkbox" data-bai="' + b.ma + '"' + (coB.length && coB.every(d => chon.has(d.ma)) ? " checked" : "") + (coB.length ? "" : " disabled") + '><span>' + esc(b.ten) + "</span></label>" +
					dang.map(d => '<label class="sdDong sdDongDang' + (d.g ? "" : " tat") + '" title="' + (d.g ? esc(d.g.cach.map(x => "• " + x.ten + " (" + TEN_LOAI[x.loai] + ", " + TEN_MUC[x.muc] + ")").join("\n")) : "Dạng này đang soạn hàm sinh") + '"><input type="checkbox" data-dang="' + d.ma + '"' + (chon.has(d.ma) ? " checked" : "") + (d.g ? "" : " disabled") + '><span>' + esc(d.ten) + "</span>" +
						(d.g ? '<em class="sdSoCach">' + d.g.cach.length + " cách</em>" : '<em class="sdSoCach tat">đang soạn</em>') + "</label>").join("") + "</div>";
			}).join("");
			if (!bai) return "";
			const moC = q || mo.has(c.ma) || (!doc().mo && c.so > 0);
			return '<details class="sdChuong"' + (moC ? " open" : "") + ' data-ch="' + c.ma + '"><summary><span class="sdLop">' + (lop[c.ma[0]] || "") + "</span><b>" + esc(c.ten) + '</b><em class="sdSoCach' + (c.so ? "" : " tat") + '">' + c.so + "/" + c.tong + " dạng</em></summary>" + bai + "</details>";
		}).join("");
		$("sdCay").innerHTML = html || '<p class="mdTrong">Không có dạng nào khớp.</p>';
		demChon();
	}
	function layChon() { return Array.from(document.querySelectorAll("#sdCay [data-dang]:checked")).map(i => i.dataset.dang); }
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
			["sdChep", "sdTai", "sdNH", "sdDoi"].forEach(id => { $(id).disabled = !KQ.length; });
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
			if (t.dataset.bai) document.querySelectorAll('#sdCay [data-dang^="' + t.dataset.bai + '-"]:not(:disabled)').forEach(i => { i.checked = t.checked; });
			if (t.dataset.dang) { const b = t.dataset.dang.split("-").slice(0, 2).join("-"), hop = document.querySelector('#sdCay [data-bai="' + b + '"]'), con = Array.from(document.querySelectorAll('#sdCay [data-dang^="' + b + '-"]:not(:disabled)')); if (hop) hop.checked = con.length && con.every(i => i.checked); }
			const chon = new Set(doc().chon || []);
			document.querySelectorAll("#sdCay [data-dang]").forEach(i => { if (i.checked) chon.add(i.dataset.dang); else chon.delete(i.dataset.dang); });
			ghi({ chon: Array.from(chon) }); demChon();
		});
		$("sdCay").addEventListener("toggle", e => { const d = e.target.closest && e.target.closest("details[data-ch]"); if (!d) return; const mo = new Set(doc().mo || Array.from(document.querySelectorAll("#sdCay details[open]")).map(x => x.dataset.ch)); d.open ? mo.add(d.dataset.ch) : mo.delete(d.dataset.ch); ghi({ mo: Array.from(mo) }); }, true);
		$("sdLoc").addEventListener("input", () => DM && veCay());
		["sdSoCau", "sdCach"].forEach(id => $(id).addEventListener("input", demChon));
		document.querySelectorAll("#sdLoai input, #sdMuc input").forEach(i => i.addEventListener("change", demChon));
		$("sdChonHet").addEventListener("click", () => { document.querySelectorAll("#sdCay input:not(:disabled)").forEach(i => { i.checked = true; }); $("sdCay").dispatchEvent(new Event("change")); });
		$("sdBoChon").addEventListener("click", () => { document.querySelectorAll("#sdCay input").forEach(i => { i.checked = false; }); ghi({ chon: [] }); demChon(); });
		$("sdSinh").addEventListener("click", sinh);
		$("sdDoi").addEventListener("click", () => { $("sdSeed").value = (Math.abs(parseInt($("sdSeed").value, 10) || 0) % 99999) + 1; sinh(); });
		$("sdXuc").addEventListener("click", () => { $("sdSeed").value = 1 + Math.floor(Math.random() * 99999); });
		$("sdLG").addEventListener("change", () => { ghi({ lg: $("sdLG").checked }); xem(); });
		const tatCa = () => (A.themTacGia ? A.themTacGia(maDe()) : maDe());
		$("sdChep").addEventListener("click", async () => { try { await navigator.clipboard.writeText(tatCa()); A.toast && A.toast("Đã copy " + KQ.length + " câu"); } catch (e) { A.toast && A.toast("Trình duyệt không cho copy — dùng Tải .tex"); } });
		$("sdTai").addEventListener("click", () => A.taiVe(new Blob([tatCa()], { type: "text/plain" }), "de-sinh-theo-dang.tex"));
		$("sdNH").addEventListener("click", async () => { const QB = A.QB, cu = new Set((await QB.dbTatCa()).map(c => c.k)), moi = KQ.map(c => { const x = QB.tachEx(c.code)[0]; return QB.taoBanGhi(x.raw, x.than, x.ids, "Sinh theo dạng"); }).filter(r => !cu.has(r.k)); await QB.dbGhi(moi); A.toast && A.toast("Đã đưa " + moi.length + " câu vào Ngân hàng"); });
		tt("Đang chuẩn bị bộ sinh đề…");
		try {
			DM = await goi("danhmuc");
			veCay();
			tt("Sẵn sàng · " + DM.length + " dạng toán, " + DM.reduce((s, d) => s + d.cach.length, 0) + " cách hỏi. Tick dạng rồi bấm SINH ĐỀ.");
		} catch (e) {
			$("sdCay").innerHTML = '<p class="mdTrong">Không tải được bộ sinh đề (cần Internet lần đầu để tải Python).</p>';
			tt("Lỗi: " + e.message, true); daMo = false;
		}
	}
	window.SinhDe = { khoiDong };
})();
