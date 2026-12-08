/* ===== sinhde.js — "Sinh đề theo dạng": tick dạng toán → nhập số câu từng loại → bấm SINH ĐỀ.
   Câu hỏi sinh bằng Python (Pyodide, chạy trong sinhde/worker.js) — đổi số, đổi tên điểm, lời giải đầy đủ.
   app.js gọi SinhDe.khoiDong({ QB, taiVe, themTacGia, taiWord, toast, kiem }) khi mở tab Sinh đề theo dạng. ===== */
(function () {
	"use strict";
	const PHIEN_BAN = "20261208m";
	const LS = "kmath_sinhde";
	const LOAI = ["tn", "ds", "tln", "tl"];
	const TEN_LOAI = { tn: "Trắc nghiệm", ds: "Đúng/Sai", tln: "Trả lời ngắn", tl: "Tự luận" };
	const NGAN = { tn: "TN", ds: "Đ/S", tln: "TLN", tl: "TL" };
	const TEN_MUC = { N: "Nhận biết", H: "Thông hiểu", V: "Vận dụng", C: "Vận dụng cao" };
	const MUC_HET = ["N", "H", "V", "C"];
	const PHAN = [["tn", "PHẦN I.", "Câu trắc nghiệm nhiều phương án lựa chọn"], ["ds", "PHẦN II.", "Câu trắc nghiệm đúng sai"], ["tln", "PHẦN III.", "Câu trắc nghiệm trả lời ngắn"], ["tl", "PHẦN IV.", "Tự luận"]];
	const DE_2025 = { tn: 12, ds: 4, tln: 6 };
	const $ = id => document.getElementById(id);
	const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
	let A = null, W = null, hen = 0, choDoi = new Map(), DM = null, DMM = new Map(), KQ = [], SEED = 0, daMo = false;

	// ---------- worker Python ----------
	function worker() {
		if (W) return W;
		W = new Worker("sinhde/worker.js?v=" + PHIEN_BAN);
		W.onmessage = e => {
			const m = e.data || {};
			if (m.tienDo) { tt(m.tienDo); if (NGHE) NGHE(m.tienDo); return; }
			const p = choDoi.get(m.id); if (!p) return; choDoi.delete(m.id);
			m.ok ? p.ok(m.kq) : p.loi(new Error(m.loi));
		};
		W.onerror = e => { choDoi.forEach(p => p.loi(new Error(e.message || "Worker lỗi"))); choDoi.clear(); W = null; };
		return W;
	}
	let NGHE = null;   // nghe tiến độ nạp Python từ nơi khác (Thi Online)
	function goi(lenh, data) { return new Promise((ok, loi) => { const id = ++hen; choDoi.set(id, { ok, loi }); worker().postMessage({ id, lenh, data, phienBan: PHIEN_BAN }); }); }

	// ---------- lưu thiết lập ----------
	const doc = () => { try { return JSON.parse(localStorage.getItem(LS) || "{}"); } catch (e) { return {}; } };
	const ghi = o => { try { localStorage.setItem(LS, JSON.stringify(Object.assign(doc(), o))); } catch (e) { } };
	function tt(m, loi) { const e = $("sdTT"); if (!e) return; e.textContent = m || ""; e.classList.toggle("loi", !!loi); }

	// ---------- cây chương / bài / dạng ----------
	function cay() {
		const QB = A.QB, ds = QB.phanCay(QB.docCay()).ds;
		const chuong = [];
		ds.forEach(x => {
			const p = x.ma.split("-");
			if (p.length === 1) chuong.push({ ma: x.ma, ten: x.ten, bai: [] });
			else if (p.length === 2) { const c = chuong.find(c => c.ma === p[0]); if (c) c.bai.push({ ma: x.ma, ten: x.ten, dang: [] }); }
			else { const c = chuong.find(c => c.ma === p[0]), b = c && c.bai.find(b => b.ma === p[0] + "-" + p[1]); if (b) b.dang.push({ ma: x.ma, ten: x.ten, g: DMM.get(x.ma) }); }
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
	// Bố cục: tab Lớp 10 / 11 / 12 → nhóm Đại số – Giải tích – XS-TK / Hình học → thẻ chương → bài → dạng.
	// Chuyên đề (mã môn C) không đưa vào Sinh đề theo dạng.
	const TEN_LOP = { 2: "Lớp 12", 1: "Lớp 11", 0: "Lớp 10" };
	const NHOM = [["D", "Đại số · Giải tích · Xác suất – Thống kê", "∑"], ["H", "Hình học", "△"]];
	let CAY = null, THU = null, TEN = null;
	const cayLoc = () => (CAY || (CAY = cay().filter(c => c.ma[1] !== "C")));
	const chuongTheoThuTu = l => NHOM.flatMap(([m]) => cayLoc().filter(c => c.ma[0] === l && c.ma[1] === m));
	// thứ tự hiển thị của mọi dạng (lớp 10 → 12, Đại số rồi Hình học, chương SGK, bài, dạng) — đề sinh ra cũng xếp theo thứ tự này
	const thuTu = () => THU || (THU = new Map(["0", "1", "2"].flatMap(chuongTheoThuTu).flatMap(c => c.bai.flatMap(b => b.dang.filter(d => d.g).map(d => d.ma))).map((m, i) => [m, i])));
	const viTri = k => { const v = thuTu().get(k); return v === undefined ? 1e9 : v; };
	const tenDang = k => { if (!TEN) { TEN = new Map(); cayLoc().forEach(c => c.bai.forEach(b => b.dang.forEach(d => TEN.set(d.ma, String(d.ten).replace(/^\s*Dạng\s*\d+\s*[.:]\s*/i, ""))))); } return TEN.get(k) || (DMM.get(k) || {}).ten || k; };
	const lopDangXem = () => { const l = String(doc().lop ?? ""); const co = new Set(cayLoc().filter(c => c.so).map(c => c.ma[0])); return co.has(l) ? l : (["0", "1", "2"].find(x => co.has(x)) || "0"); };
	const tenChuong = t => String(t).replace(/^Chương\s*\d+\s*[.:]\s*/i, "");
	// số kiểu hỏi của từng loại câu trong một dạng (chỉ tính các mức độ đang bật)
	function kieuHoi(k, muc) { const r = { tn: 0, ds: 0, tln: 0, tl: 0 }, d = DMM.get(k); if (d) d.cach.forEach(c => { if (!muc || muc.includes(c.muc)) r[c.loai] = (r[c.loai] || 0) + 1; }); return r; }
	const coTL = ks => ks.some(k => kieuHoi(k).tl);
	function macDinh(k) { const c = kieuHoi(k, locMuc()), l = LOAI.find(x => c[x]) || LOAI.find(x => kieuHoi(k)[x]); return l ? { [l]: 1 } : {}; }

	function veTab(q) {
		const chon = new Set(doc().chon || []), l = lopDangXem(), cs = cayLoc();
		$("sdTabLop").innerHTML = ["0", "1", "2"].filter(x => cs.some(c => c.ma[0] === x)).map(x => {
			const ds = cs.filter(c => c.ma[0] === x), so = ds.reduce((s, c) => s + c.so, 0);
			const da = ds.reduce((s, c) => s + c.bai.reduce((t, b) => t + b.dang.filter(d => d.g && chon.has(d.ma)).length, 0), 0);
			return '<button type="button" role="tab" data-lop="' + x + '" aria-selected="' + (!q && x === l) + '"><b>' + TEN_LOP[x] + "</b><span>" + so + " dạng" + (da ? ' · <i title="' + da + ' dạng đã chọn">✓ ' + da + "</i>" : "") + "</span></button>";
		}).join("");
		$("sdTabLop").classList.toggle("tim", !!q);
	}
	// nhãn loại câu của một dạng: sáng = dạng có loại câu đó, tối = không có
	function nhanLoai(k) {
		const c = kieuHoi(k), cot = LOAI.filter(l => l !== "tl" || coTL(DM.map(d => d.khoa)));
		return '<span class="sdLoaiNhan">' + cot.map(l => '<i class="' + (c[l] ? "co" : "") + '" title="' + (c[l] ? TEN_LOAI[l] + ": " + c[l] + " kiểu hỏi" : "Dạng này không có câu " + TEN_LOAI[l].toLowerCase()) + '">' + NGAN[l] + "</i>").join("") + "</span>";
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
					dang.map(d => '<label class="sdDong sdDongDang' + (d.g ? "" : " tat") + '" title="' + (d.g ? esc("Các kiểu hỏi:\n" + d.g.cach.map(x => "• " + x.ten + " (" + TEN_LOAI[x.loai] + ", " + TEN_MUC[x.muc] + ")").join("\n")) : "Dạng này đang soạn hàm sinh") + '"><input type="checkbox" data-dang="' + d.ma + '"' + (chon.has(d.ma) ? " checked" : "") + (d.g ? "" : " disabled") + '><span>' + esc(d.ten) + "</span>" +
						(d.g ? nhanLoai(d.ma) : '<em class="sdSoCach tat">đang soạn</em>') + "</label>").join("") + "</div>";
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
		veCauTruc();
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
	// danh sách dạng đã chọn (mọi lớp), xếp theo thứ tự cây
	function layChon() { return (doc().chon || []).filter(k => DMM.has(k) && k[1] !== "C").sort((a, b) => viTri(a) - viTri(b)); }
	const locMuc = () => Array.from(document.querySelectorAll("#sdMuc input:checked")).map(i => i.value);

	// ---------- cấu trúc đề: số câu từng loại của mỗi dạng ----------
	function veCauTruc() {
		const ds = layChon(), muc = locMuc(), so = doc().so || {}, cot = LOAI.filter(l => l !== "tl" || coTL(ds));
		const khung = $("sdCauTruc");
		khung.style.setProperty("--cot", cot.length);
		if (!ds.length) { khung.innerHTML = '<p class="mdTrong">Tick dạng toán ở cột trái — mỗi dạng hiện thành một hàng để nhập số câu muốn lấy.</p>'; demChon(); return; }
		let h = '<div class="sdCTHang sdCTTieu"><span>Dạng toán (' + ds.length + ")</span>" + cot.map(l => '<span title="' + TEN_LOAI[l] + '">' + NGAN[l] + "</span>").join("") + "</div>", ch = "";
		ds.forEach(k => {
			const c = k.split("-")[0];
			if (c !== ch) { ch = c; const cc = cayLoc().find(x => x.ma === c); h += '<div class="sdCTCh">' + TEN_LOP[c[0]] + " · Chương " + soChuong(c) + ". " + esc(tenChuong(cc ? cc.ten : c)) + "</div>"; }
			const kh = kieuHoi(k, muc), s = so[k] || {};
			h += '<div class="sdCTHang"><span class="sdCTTen" title="' + esc(k) + '">' + esc(tenDang(k)) + "</span>" + cot.map(l => kh[l]
				? '<label class="sdCTO" title="' + TEN_LOAI[l] + ": dạng này có " + kh[l] + ' kiểu hỏi. Lấy nhiều câu thì máy rải đều các kiểu, hết kiểu mới lặp lại (số liệu vẫn khác)."><input type="number" min="0" max="20" inputmode="numeric" data-so="' + k + '" data-loai="' + l + '" value="' + (Math.max(0, +s[l] || 0)) + '"><small>' + kh[l] + " kiểu</small></label>"
				: '<span class="sdCTO tat" title="Dạng này không có câu ' + TEN_LOAI[l].toLowerCase() + (muc.length < 4 && kieuHoi(k)[l] ? " ở mức độ đang bật" : "") + '">—</span>').join("") + "</div>";
		});
		khung.innerHTML = h;
		demChon();
	}
	function demCau() {
		const muc = locMuc(), so = doc().so || {}, t = { tn: 0, ds: 0, tln: 0, tl: 0, tong: 0 };
		layChon().forEach(k => { const kh = kieuHoi(k, muc), s = so[k] || {}; LOAI.forEach(l => { if (kh[l]) { const n = Math.max(0, Math.min(20, +s[l] || 0)); t[l] += n; t.tong += n; } }); });
		return t;
	}
	function demChon() {
		const ds = layChon(), t = demCau();
		$("sdDem").textContent = ds.length ? "Đã chọn " + ds.length + " dạng · " + t.tong + " câu" : "Chưa chọn dạng nào";
		const dung2025 = t.tn === DE_2025.tn && t.ds === DE_2025.ds && t.tln === DE_2025.tln && !t.tl;
		$("sdCTTong").innerHTML = ds.length ? "<b>Tổng " + t.tong + " câu</b>" + LOAI.filter(l => t[l]).map(l => '<span class="sdCTDem">' + t[l] + " " + TEN_LOAI[l].toLowerCase() + "</span>").join("") + (dung2025 ? '<span class="sdCTDung">✓ đúng cấu trúc đề thi 2025</span>' : "") : "";
		$("sdSinh").disabled = !t.tong;
	}
	// chia số câu đều cho các dạng đã chọn: ưu tiên dạng đang ít câu nhất
	function chiaDeu(muc) {
		const ds = layChon(), m = locMuc(), so = doc().so || {}, gan = new Map(ds.map(k => [k, { tn: 0, ds: 0, tln: 0, tl: 0 }])), thieu = [];
		const tong = k => LOAI.reduce((s, l) => s + gan.get(k)[l], 0);
		["ds", "tln", "tn"].forEach(l => {
			const n = muc[l] || 0, ung = ds.filter(k => kieuHoi(k, m)[l]);
			if (!n) return; if (!ung.length) { thieu.push(TEN_LOAI[l].toLowerCase()); return; }
			for (let i = 0; i < n; i++) { let tot = ung[0]; ung.forEach(k => { if (tong(k) < tong(tot) || (tong(k) === tong(tot) && gan.get(k)[l] < gan.get(tot)[l])) tot = k; }); gan.get(tot)[l]++; }
		});
		gan.forEach((v, k) => { so[k] = v; });
		ghi({ so }); veCauTruc();
		tt(thieu.length ? "Các dạng đã chọn không có câu " + thieu.join(", ") + " — chọn thêm dạng có loại câu này nếu cần đủ cấu trúc." : "Đã chia số câu cho " + ds.length + " dạng. Có thể sửa từng ô.", !!thieu.length);
	}

	// ---------- sinh ----------
	async function sinh() {
		const dang = layChon(), t = demCau();
		if (!dang.length || !t.tong) { tt("Tick dạng toán và nhập số câu ở bảng Cấu trúc đề.", true); return; }
		const nut = $("sdSinh"); nut.disabled = true; nut.classList.add("dang");
		const seed = Math.abs(parseInt($("sdSeed").value, 10) || 1), so = doc().so || {};
		ghi({ seed, muc: locMuc(), lg: $("sdLG").checked, td: $("sdTD").checked });
		tt("Đang sinh đề…");
		try {
			const kq = await goi("sinh", { dang, so: Object.fromEntries(dang.map(k => [k, so[k] || {}])), seed, muc: locMuc() });
			const hong = [];
			KQ = (kq.cau || []).filter(c => { const l = A.kiem ? A.kiem(c.code, c.loai) : ""; if (l) hong.push(c.khoa + ": " + l); return !l; });
			const phan = c => PHAN.findIndex(p => p[0] === c.loai);
			KQ.sort((a, b) => phan(a) - phan(b) || viTri(a.khoa) - viTri(b.khoa));
			SEED = seed;
			(kq.loi || []).forEach(l => hong.push(l.khoa + " · " + l.cach + ": " + l.loi));
			["sdChep", "sdTai", "sdWord", "sdNH", "sdDoi"].forEach(id => { $(id).disabled = !KQ.length; });
			const dem = {}; KQ.forEach(c => { dem[c.loai] = (dem[c.loai] || 0) + 1; });
			$("sdKQDem").textContent = KQ.length + " câu · " + PHAN.filter(p => dem[p[0]]).map(p => dem[p[0]] + " " + TEN_LOAI[p[0]].toLowerCase()).join(" · ");
			tt(KQ.length ? "✓ Đã sinh " + KQ.length + "/" + t.tong + " câu (mã bộ số " + seed + ")." + (hong.length ? " Bỏ " + hong.length + " câu lỗi: " + hong.slice(0, 3).join("; ") : "") : "Không sinh được câu nào. " + hong.join("; "), !KQ.length);
			await xem();
		} catch (e) { tt("Lỗi sinh đề: " + e.message, true); }
		finally { nut.classList.remove("dang"); demChon(); }
	}
	const dauNhom = i => i === 0 || KQ[i - 1].khoa !== KQ[i].khoa || KQ[i - 1].loai !== KQ[i].loai;
	const chuTho = s => String(s).replace(/\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}/g, "$1/$2").replace(/\\(left|right|displaystyle)\b/g, "").replace(/\\([a-zA-Z]+)/g, (m, c) => ({ le: "≤", leq: "≤", ge: "≥", geq: "≥", ne: "≠", pi: "π", infty: "∞", in: "∈", cdot: "·" }[c] || "")).replace(/[$^_{}]/g, "").replace(/\s+/g, " ").trim();
	const texAnToan = s => String(s).replace(/(^|[^\\])([%&#])/g, "$1\\$2");
	// mã đề: kieu "tex" (tải .tex / copy, có tiêu đề dạng nếu bật) | "word" (dựng Word, xem trước — tiêu đề dạng chèn riêng)
	function maDe(kieu) {
		const td = kieu === "tex" && $("sdTD").checked, ra = [];
		PHAN.forEach(([l, so, ten]) => {
			const ds = KQ.map((c, i) => [c, i]).filter(([c]) => c.loai === l);
			if (!ds.length) return;
			const k = ["% ===== " + so + " " + ten.toUpperCase() + " =====\n\\noindent\\textbf{" + so + "} \\textbf{" + ten + "}"];
			ds.forEach(([c, i]) => { if (td && dauNhom(i)) k.push("\\noindent\\textbf{\\textit{Dạng: " + texAnToan(tenDang(c.khoa)) + "}}"); k.push(c.code); });
			ra.push(k.join("\n\n"));
		});
		return ra.join("\n\n");
	}
	async function xem() {
		const el = $("sdGiay");
		if (!KQ.length) { el.innerHTML = '<p class="mdTrong">Chưa có câu nào.</p>'; return; }
		await A.QB.xemTruoc(el, maDe("word"), { lg: $("sdLG").checked, gach: true });
		const td = $("sdTD").checked;
		el.querySelectorAll(".cau").forEach((c, i) => {
			const k = KQ[i]; if (!k) return;
			if (td && dauNhom(i)) c.insertAdjacentHTML("beforebegin", '<div class="sdTDDang">Dạng: ' + esc(tenDang(k.khoa)) + "</div>");
			if (k.da) c.insertAdjacentHTML("beforeend", '<p class="ttDAChip">Đáp án: <b>' + esc(k.da) + "</b> · " + esc(k.khoa) + " · " + esc(TEN_MUC[k.muc] || k.muc) + "</p>");
		});
	}

	// ---------- khởi động ----------
	async function khoiDong(api) {
		A = Object.assign(A || {}, api || {});
		if (daMo) return; daMo = true;
		const o = doc();
		$("sdSeed").value = o.seed || (1 + Math.floor(Math.random() * 9999));
		if (o.muc) document.querySelectorAll("#sdMuc input").forEach(i => { i.checked = o.muc.includes(i.value); });
		if (o.lg === false) $("sdLG").checked = false;
		if (o.td === false) $("sdTD").checked = false;
		$("sdCay").addEventListener("change", e => {
			const t = e.target;
			if (t.dataset.chuong) document.querySelectorAll('#sdCay [data-dang^="' + t.dataset.chuong + '-"]:not(:disabled)').forEach(i => { i.checked = t.checked; });
			if (t.dataset.bai) document.querySelectorAll('#sdCay [data-dang^="' + t.dataset.bai + '-"]:not(:disabled)').forEach(i => { i.checked = t.checked; });
			const chon = new Set(doc().chon || []), so = doc().so || {};
			document.querySelectorAll("#sdCay [data-dang]").forEach(i => { if (i.checked) chon.add(i.dataset.dang); else chon.delete(i.dataset.dang); });
			chon.forEach(k => { if (!so[k] && DMM.has(k)) so[k] = macDinh(k); });
			ghi({ chon: Array.from(chon), so }); capNhatDau(); veTab(($("sdLoc").value || "").trim()); veCauTruc();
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
		document.querySelectorAll("#sdMuc input").forEach(i => i.addEventListener("change", () => { ghi({ muc: locMuc() }); DM && veCauTruc(); }));
		$("sdChonHet").addEventListener("click", () => { document.querySelectorAll("#sdCay input:not(:disabled)").forEach(i => { i.checked = true; }); $("sdCay").dispatchEvent(new Event("change")); });
		$("sdBoChon").addEventListener("click", () => { document.querySelectorAll("#sdCay input").forEach(i => { i.checked = false; i.indeterminate = false; }); ghi({ chon: [] }); capNhatDau(); veTab(($("sdLoc").value || "").trim()); veCauTruc(); });
		// bảng cấu trúc đề
		$("sdCauTruc").addEventListener("input", e => {
			const i = e.target; if (!i.dataset || !i.dataset.so) return;
			const so = doc().so || {}, k = i.dataset.so, n = Math.max(0, Math.min(20, parseInt(i.value, 10) || 0));
			so[k] = Object.assign({}, so[k], { [i.dataset.loai]: n }); ghi({ so }); demChon();
		});
		$("sdCauTruc").addEventListener("focusin", e => { if (e.target.matches("input[type=number]")) e.target.select(); });
		$("sdCauTruc").addEventListener("change", e => { const i = e.target; if (i.dataset && i.dataset.so) i.value = Math.max(0, Math.min(20, parseInt(i.value, 10) || 0)); });
		$("sdCT2025").addEventListener("click", () => chiaDeu(DE_2025));
		$("sdCTMoi1").addEventListener("click", () => { const so = doc().so || {}, m = locMuc(); layChon().forEach(k => { const kh = kieuHoi(k, m); so[k] = {}; LOAI.forEach(l => { if (kh[l]) so[k][l] = 1; }); }); ghi({ so }); veCauTruc(); });
		$("sdCTXoa").addEventListener("click", () => { const so = doc().so || {}; layChon().forEach(k => { so[k] = {}; }); ghi({ so }); veCauTruc(); });
		$("sdSinh").addEventListener("click", sinh);
		$("sdDoi").addEventListener("click", () => { $("sdSeed").value = (Math.abs(parseInt($("sdSeed").value, 10) || 0) % 99999) + 1; sinh(); });
		$("sdXuc").addEventListener("click", () => { $("sdSeed").value = 1 + Math.floor(Math.random() * 99999); });
		$("sdLG").addEventListener("change", () => { ghi({ lg: $("sdLG").checked }); xem(); });
		$("sdTD").addEventListener("change", () => { ghi({ td: $("sdTD").checked }); xem(); });
		const tatCa = () => (A.themTacGia ? A.themTacGia(maDe("tex")) : maDe("tex"));
		$("sdChep").addEventListener("click", async () => { try { await navigator.clipboard.writeText(tatCa()); A.toast && A.toast("Đã copy " + KQ.length + " câu"); } catch (e) { A.toast && A.toast("Trình duyệt không cho copy — dùng Tải .tex"); } });
		$("sdTai").addEventListener("click", () => A.taiVe(new Blob([tatCa()], { type: "text/plain" }), "de-on-tap-" + SEED + ".tex"));
		// Word: gói .zip gồm file đề (học sinh) và file lời giải (đề + lời giải sau mỗi câu + bảng đáp án), công thức MathType
		$("sdWord").addEventListener("click", async () => {
			if (!KQ.length) return;
			if (!A.taiWord) { tt("Bản KMath này chưa có bộ xuất Word — tải lại trang.", true); return; }
			const nut = $("sdWord"); nut.disabled = true; nut.classList.add("dang");
			try {
				const tieuDe = $("sdTD").checked ? KQ.map((c, i) => dauNhom(i) ? { truoc: i, ten: "Dạng: " + chuTho(tenDang(c.khoa)) } : null).filter(Boolean) : [];
				const r = await A.taiWord(maDe("word"), { tep: [["de", "De_on_tap_" + SEED + ".docx"], ["de_lg", "Loi_giai_" + SEED + ".docx"]], tieuDe, bao: m => tt(m) });
				const daLuu = await A.taiVe(r.file, "de-on-tap-" + SEED + ".zip");
				tt("✓ Đã tạo gói Word (đề + lời giải): " + r.soCau + " câu" + (r.soHinh ? ", " + r.soHinh + " hình" : "") + (r.soMathType ? ", " + r.soMathType + " công thức MathType" : "") + (r.soCTLoi ? " (" + r.soCTLoi + " công thức để dạng Equation)" : "") + "." + (daLuu === false ? " (Chưa lưu file)" : ""));
			} catch (e) { tt("Không tạo được file Word: " + (e && e.message || e), true); }
			finally { nut.disabled = !KQ.length; nut.classList.remove("dang"); }
		});
		$("sdNH").addEventListener("click", async () => { const QB = A.QB, cu = new Set((await QB.dbTatCa()).map(c => c.k)), moi = KQ.map(c => { const x = QB.tachEx(c.code)[0]; return QB.taoBanGhi(x.raw, x.than, x.ids, "Sinh theo dạng"); }).filter(r => !cu.has(r.k)); await QB.dbGhi(moi); A.toast && A.toast("Đã đưa " + moi.length + " câu vào Ngân hàng"); });
		tt("Đang chuẩn bị bộ sinh đề…");
		try {
			DM = (await goi("danhmuc")).filter(d => d.khoa[1] !== "C");
			DMM = new Map(DM.map(d => [d.khoa, d]));
			veCay();
			tt("Sẵn sàng · " + DM.length + " dạng toán, " + DM.reduce((s, d) => s + d.cach.length, 0) + " kiểu hỏi. Tick dạng, nhập số câu từng loại rồi bấm SINH ĐỀ.");
		} catch (e) {
			$("sdCay").innerHTML = '<p class="mdTrong">Không tải được bộ sinh đề (cần Internet lần đầu để tải Python).</p>';
			tt("Lỗi: " + e.message, true); daMo = false;
		}
	}
	// dùng không cần mở tab (Tạo đề theo ma trận): danh mục dạng + sinh câu theo yêu cầu { dang, so:{khoa:{loai:n}}, seed, muc }
	async function danhMuc() { if (!DM) { DM = (await goi("danhmuc")).filter(d => d.khoa[1] !== "C"); DMM = new Map(DM.map(d => [d.khoa, d])); } return DM; }
	const sinhCau = yc => goi("sinh", yc);
	// đổi số câu có sẵn: cùng cách hỏi, bộ số khác (Thi Online)
	async function doiSo(yc, nghe) { NGHE = nghe || null; try { return await goi("doiso", yc); } finally { NGHE = null; } }
	window.SinhDe = { khoiDong, danhMuc, sinhCau, doiSo };
})();
