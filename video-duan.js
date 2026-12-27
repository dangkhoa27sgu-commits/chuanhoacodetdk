/* ===== video-duan.js — phần nền của tab Tạo video: lưu dự án trên máy, tệp .kmvideo, phụ đề .srt, tiện ích xuất =====
   app.js (VD_API) gọi qua window.KVideoDuAn. Không phụ thuộc thư viện ngoài. */
(function () {
	"use strict";
	const TEN_DB = "tdk_video_duan", KHO = "phan";
	let db = null;
	const mo = () => db || (db = new Promise(ok => {
		try {
			const r = indexedDB.open(TEN_DB, 1);
			r.onupgradeneeded = () => r.result.createObjectStore(KHO);
			r.onsuccess = () => ok(r.result); r.onerror = r.onblocked = () => ok(null);
		} catch (e) { ok(null); }
	}));
	// chạy một giao dịch; trả null nếu máy không cho lưu (chế độ ẩn danh, hết chỗ…)
	async function gd(kieu, viec) {
		const d = await mo(); if (!d) return null;
		return new Promise(ok => {
			try { const t = d.transaction(KHO, kieu), kq = viec(t.objectStore(KHO)); t.oncomplete = () => ok({ v: kq && kq.result }); t.onerror = t.onabort = () => ok(null); }
			catch (e) { ok(null); }
		});
	}
	const luu = async (k, v) => !!(await gd("readwrite", s => s.put(v, k)));
	const xoa = async k => !!(await gd("readwrite", s => s.delete(k)));
	const xoaHet = async () => !!(await gd("readwrite", s => s.clear()));
	async function layTat() {
		const k = await gd("readonly", s => s.getAllKeys()), v = await gd("readonly", s => s.getAll()), o = {};
		if (k && v && k.v && v.v) k.v.forEach((x, i) => { o[x] = v.v[i]; });
		return o;
	}

	// ---------- tệp .kmvideo: "KMVIDEO1" + độ dài JSON (u32 LE) + JSON + các tệp nối nhau ----------
	const DAU = "KMVIDEO1", ID_ANH = /^[a-z0-9_-]{1,40}$/, KIEU_ANH = /^image\/(png|jpeg|webp|gif)$/;
	function dong(d) {
		const tep = [], them = b => { tep.push(b); return { kieu: b.type || "", dai: b.size }; };
		const o = { ban: 1, kb: d.kb || "", cai: d.cai || {}, hinh: (d.hinh || []).map(h => Object.assign({ id: h.id }, them(h.blob))) };
		if (d.nhac) o.nhac = Object.assign({ ten: d.nhac.ten || "", bd: d.nhac.bd || 0 }, them(d.nhac.blob));
		if (d.loi) o.loi = Object.assign({ ten: d.loi.ten || "", lech: d.loi.lech || [], cauLuc: d.loi.cauLuc || [] }, them(d.loi.blob));
		const js = new TextEncoder().encode(JSON.stringify(o)), dau = new Uint8Array(12);
		for (let i = 0; i < 8; i++) dau[i] = DAU.charCodeAt(i);
		new DataView(dau.buffer).setUint32(8, js.length, true);
		return new Blob([dau, js, ...tep], { type: "application/octet-stream" });
	}
	async function moTep(blob) {
		const hong = t => new Error("tệp dự án không đọc được (" + t + ")");
		if (blob.size < 14) throw hong("quá ngắn");
		const dau = new Uint8Array(await blob.slice(0, 12).arrayBuffer());
		if (String.fromCharCode(...dau.subarray(0, 8)) !== DAU) throw hong("không phải tệp .kmvideo");
		const n = new DataView(dau.buffer).getUint32(8, true); if (n > 8e6 || 12 + n > blob.size) throw hong("thiếu dữ liệu");
		let o; try { o = JSON.parse(await blob.slice(12, 12 + n).text()); } catch (e) { throw hong("phần mô tả bị hỏng"); }
		if (!o || typeof o.kb !== "string") throw hong("thiếu kịch bản");
		if (o.ban > 1) throw new Error("tệp dự án của bản KMath mới hơn — tải lại trang rồi mở lại");
		let vt = 12 + n;
		const lay = (m, kieu) => { const d = +(m && m.dai); if (!(d >= 0) || vt + d > blob.size) throw hong("thiếu tệp đính kèm"); const b = blob.slice(vt, vt + d, kieu != null ? kieu : String(m.kieu || "")); vt += d; return b; };
		const kq = { kb: o.kb, cai: o.cai && typeof o.cai === "object" ? o.cai : {}, hinh: [], nhac: null, loi: null };
		(Array.isArray(o.hinh) ? o.hinh : []).forEach(h => { const ok = KIEU_ANH.test(h.kieu), b = lay(h, ok ? h.kieu : "image/png"); if (ok && ID_ANH.test(h.id)) kq.hinh.push({ id: h.id, blob: b }); });
		if (o.nhac) kq.nhac = { blob: lay(o.nhac), ten: String(o.nhac.ten || "nhạc nền"), bd: Math.max(0, +o.nhac.bd || 0) };
		if (o.loi) kq.loi = { blob: lay(o.loi), ten: String(o.loi.ten || "lời đọc"), lech: (Array.isArray(o.loi.lech) ? o.loi.lech : []).map(x => +x || 0), cauLuc: (Array.isArray(o.loi.cauLuc) ? o.loi.cauLuc : []).map(String) };
		return kq;
	}

	// ---------- phụ đề .srt: chia đúng như phụ đề trên hình (mỗi nhóm 11 từ) ----------
	const gioSrt = t => { const ms = Math.max(0, Math.round(t * 1000)), p = (n, k) => String(n).padStart(k || 2, "0"); return p(Math.floor(ms / 3600000)) + ":" + p(Math.floor(ms / 60000) % 60) + ":" + p(Math.floor(ms / 1000) % 60) + "," + p(ms % 1000, 3); };
	function srt(tl) {
		const ra = []; const ds = (tl && tl.phu) || [];
		ds.forEach((ph, i) => {
			const tu = String(ph.chu).split(/\s+/).filter(Boolean), nhom = []; for (let k = 0; k < tu.length; k += 11) nhom.push(tu.slice(k, k + 11).join(" "));
			const het = Math.min(ph.t1, ds[i + 1] ? ds[i + 1].t0 : Infinity), dai = (ph.t1 - ph.t0) / Math.max(1, nhom.length);
			nhom.forEach((c, k) => { const a = ph.t0 + k * dai, b = Math.min(het, a + dai); if (b > a) ra.push((ra.length + 1) + "\r\n" + gioSrt(a) + " --> " + gioSrt(b) + "\r\n" + c + "\r\n"); });
		});
		return ra.join("\r\n");
	}
	function tenTep(kb) {
		const m = String(kb || "").match(/^\s*tieude\s*(?:\([^)]*\))?\s*:\s*(.+)$/mi);
		return ((m || [])[1] || "kich-ban").split("|")[0].replace(/\[\/?[a-z]*\]|\$[^$]*\$|\([^()]*\)\s*$/gi, "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d").replace(/Đ/g, "D").replace(/[^A-Za-z0-9]+/g, "-").replace(/^-|-$/g, "").toLowerCase().slice(0, 50) || "kich-ban";
	}

	// ---------- nhường luồng: MessageChannel không bị trình duyệt làm chậm khi tab ẩn (setTimeout thì có) ----------
	const kenh = new MessageChannel(), cho = []; kenh.port1.onmessage = () => { const f = cho.shift(); if (f) f(); };
	const nhuong = () => new Promise(ok => { cho.push(ok); kenh.port2.postMessage(0); });
	// chờ bộ mã hoá tiêu bớt hàng đợi
	const choHang = (enc, toiDa) => enc.encodeQueueSize <= toiDa ? Promise.resolve() : new Promise(ok => { let xong = false; const f = () => { if (xong) return; xong = true; clearTimeout(h); ok(); }, h = setTimeout(f, 30); try { enc.addEventListener("dequeue", f, { once: true }); } catch (e) { } }).then(() => choHang(enc, toiDa));

	// ---------- ghi thẳng ra đĩa ----------
	const coGhiDia = () => typeof window.showSaveFilePicker === "function";
	async function moGhiDia(ten) { // trả null khi người dùng bấm Huỷ
		let h; try { h = await window.showSaveFilePicker({ suggestedName: ten, types: [{ description: "Video MP4", accept: { "video/mp4": [".mp4"] } }] }); } catch (e) { if (e && e.name === "AbortError") return null; throw e; }
		const w = await h.createWritable(); let hang = Promise.resolve(), dangCho = 0, loi = null;
		const viet = x => { const n = (x.data || x).length || 0; dangCho += n; hang = hang.then(() => loi ? null : w.write(x)).catch(e => { loi = e; }).then(() => { dangCho -= n; }); };
		return {
			ten: h.name, ghi: viet,
			async giam() { if (dangCho > 32e6) await hang; if (loi) throw loi; },
			async xong() { await hang; if (loi) throw loi; await w.close(); },
			async bo() { try { await hang; await w.abort(); } catch (e) { } }
		};
	}

	window.KVideoDuAn = { luu, xoa, xoaHet, layTat, dong, moTep, srt, tenTep, nhuong, choHang, coGhiDia, moGhiDia, KIEU_ANH };
})();
