// Tạo video: tiếng hiệu ứng khi chữ hiện, đáp số đúng, chuyển trang.
// Mọi tiếng đều tự tổng hợp trên máy (không tệp ngoài, không bản quyền) và luôn cho cùng một kết quả,
// nên xem thử và MP4 nghe giống hệt nhau. Chỉ chạy khi thầy cô bật nút "Tiếng hiệu ứng".
window.KTieng = (() => {
	"use strict";
	const SR = 48000, TAU = Math.PI * 2, kho = new Map();
	const nhieu = hat => { let s = hat >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 2147483648 - 1; }; };
	// đưa đỉnh về 1, hai đầu về 0 để không nghe tiếng lách tách
	function gon(x) { let m = 0; for (const v of x) m = Math.max(m, Math.abs(v)); const n = x.length, r = Math.min(n >> 1, 480); for (let i = 0; i < n; i++) x[i] = x[i] / (m || 1) * Math.min(1, i / 48, (n - 1 - i) / r); return x; }

	// chữ hiện: "bụp" nhỏ, mềm; bốn cao độ thay nhau cho đỡ nhàm
	function chu(b) {
		const k = [1, 1.122, 1.26, 1.122][b % 4], x = new Float32Array(Math.round(SR * 0.16)); let p = 0;
		for (let i = 0; i < x.length; i++) { const t = i / SR, f = k * (430 + 330 * (1 - Math.exp(-t / 0.018))); p += TAU * f / SR; x[i] = (Math.sin(p) + 0.18 * Math.sin(2 * p)) * (1 - Math.exp(-t / 0.002)) * Math.exp(-t / 0.032); }
		return gon(x);
	}
	// gõ phím (kiểu hiện "danhmay")
	function go(b) {
		const r = nhieu(71 + b), x = new Float32Array(Math.round(SR * 0.05)), k = 1 + 0.08 * (b % 3); let th = 0, tr = 0;
		for (let i = 0; i < x.length; i++) { const t = i / SR, z = r(); th += 0.45 * (z - th); tr += 0.08 * (z - tr); x[i] = (th - tr) * Math.exp(-t / 0.005) + 0.35 * Math.sin(TAU * 210 * k * t) * Math.exp(-t / 0.012); }
		return gon(x);
	}
	// đáp số đúng: hai nốt chuông đi lên
	function ting() {
		const x = new Float32Array(Math.round(SR * 1.25));
		[[1046.5, 0, 0.75, 0.3], [1568, 0.1, 1, 0.42]].forEach(([f, t0, a, tat]) => [[1, 1, 1], [2, 0.32, 0.6], [2.76, 0.2, 0.35], [5.4, 0.07, 0.16]].forEach(([h, g, s]) => {
			for (let i = Math.round(t0 * SR); i < x.length; i++) { const t = i / SR - t0; x[i] += a * g * Math.sin(TAU * f * h * t) * (1 - Math.exp(-t / 0.0015)) * Math.exp(-t / (tat * s)); }
		}));
		return gon(x);
	}
	// chuyển trang: tiếng vút (nhiễu qua bộ lọc quét từ thấp lên cao rồi hạ xuống)
	function vut(b) {
		const D = 0.72, r = nhieu(913 + b), x = new Float32Array(Math.round(SR * D)); let c1 = 0, c2 = 0;
		for (let i = 0; i < x.length; i++) {
			const q = i / x.length, nui = Math.sin(Math.PI * Math.pow(q, 0.8)), f = 320 + (b ? 1300 : 2300) * nui * nui, g = Math.tan(Math.PI * f / SR), k = 0.9, a1 = 1 / (1 + g * (g + k)), v3 = r() - c2, v1 = a1 * c1 + g * a1 * v3, v2 = c2 + g * v1; c1 = 2 * v1 - c1; c2 = 2 * v2 - c2;
			x[i] = v1 * nui * nui * (1 - 0.35 * q);
		}
		return gon(x);
	}
	const LAM = { chu, go, ting, vut }, MUC = { chu: 0.13, go: 0.07, ting: 0.2, vut: 0.17 };
	const lay = (loai, b) => { const k = loai + (b || 0); if (!kho.has(k)) kho.set(k, LAM[loai](b || 0)); return kho.get(k); };

	const CHU = new Set(["de", "dong", "ct", "hoi", "meo", "sai", "dung", "nhan", "chu"]);
	// đọc dòng thời gian đã dựng → danh sách tiếng {t, loai, b, k}
	function lich(tl, o) {
		const ra = [], het = e => { const tr = tl.trang.find(z => z.pt && z.pt.includes(e)); return tr ? tr.t1 : Infinity; }; // het: lúc trang chứa dòng này rời màn hình
		if (o.chuyen) tl.trang.forEach((tr, i) => { if (!i) return; const nhe = /^(mo|nhoe)$/.test(tr.vao || "mo"); ra.push({ t: tl.trang[i - 1].t1, loai: "vut", b: nhe ? 1 : 0, k: nhe ? 0.7 : 1 }); });
		if (o.dung) tl.pt.forEach(e => { const k = e.vChi && e.vChi.k; if (k !== "khung" && k !== "dung") return; const go = (e.vaos || []).includes("danhmay"); ra.push({ t: Math.min(e.t0 + e.d * (k === "dung" || go ? 0.74 : 0.25), Math.max(e.t0 + 0.2, het(e) - 0.1)), loai: "ting", b: 0, k: 1 }); });
		if (o.chu) {
			const nho = []; tl.td.forEach(z => { if (z.dd) nho.push([z.t + 0.05, 1]); });
			tl.pt.forEach(e => { const k = e.vChi && e.vChi.k; if (!CHU.has(k) && k !== "khung") return;
				if ((e.vaos || []).includes("danhmay")) { for (let i = 0; i < 10; i++) { const t = e.t0 + e.d * 0.72 * i / 10; if (t < het(e)) ra.push({ t, loai: "go", b: i * 7 % 5, k: 1 }); } return; }
				if (k === "khung") { if (!o.dung) nho.push([e.t0 + 0.05, 1]); return; }
				nho.push([e.t0 + 0.05, 1]); if (k === "meo") (e.ds || []).forEach((z, i) => { const t = 0.75 + i * 0.5; if (t < e.d && e.t0 + t < het(e)) nho.push([e.t0 + t, 0.7]); }); });
			// các chữ hiện sát nhau chỉ kêu một tiếng; không kêu chồng lên tiếng chuông
			const chan = ra.filter(z => z.loai === "ting"); let cu = -9, n = 0;
			nho.sort((a, b) => a[0] - b[0]).forEach(([t, k]) => { if (t - cu < 0.16 || chan.some(z => Math.abs(z.t - t) < 0.12)) return; cu = t; ra.push({ t, loai: "chu", b: n++ % 4, k }); });
		}
		return ra.filter(z => z.t >= 0 && z.t < tl.tong).sort((a, b) => a.t - b.t);
	}
	// cộng tiếng vào dải âm đã trộn; đang có lời đọc thì tự nhỏ lại, không đụng tới giọng và nhạc
	function tron(mix, tl, o) {
		const ds = lich(tl, o), vol = Math.max(0, Math.min(100, o.vol)) / 50; if (!vol) return [];
		ds.forEach(z => {
			const noi = tl.giong.some(g => z.t > g.t - 0.1 && z.t < g.t + g.am.dai + 0.05), x = lay(z.loai, z.b), a = MUC[z.loai] * z.k * vol * (noi ? 0.6 : 1), b0 = Math.round(z.t * SR), n = Math.min(x.length, mix.length - b0);
			for (let i = 0; i < n; i++) { const m = mix[b0 + i], v = m + x[i] * a; mix[b0 + i] = v > 0.98 ? Math.max(m, 0.98) : v < -0.98 ? Math.min(m, -0.98) : v; }
		});
		return ds;
	}
	// đoạn nghe thử cho từng loại
	function thu(loai, vol) {
		const ds = { chu: [["chu", 0, 0], ["chu", 1, 0.45], ["chu", 2, 0.9]], dung: [["ting", 0, 0]], chuyen: [["vut", 0, 0]] }[loai] || [], x = new Float32Array(Math.round(SR * 1.5));
		ds.forEach(([l, b, t]) => { const s = lay(l, b), a = MUC[l] * vol / 50, b0 = Math.round(t * SR); for (let i = 0; i < s.length && b0 + i < x.length; i++) x[b0 + i] += s[i] * a; });
		return x;
	}
	return { SR, lay, lich, tron, thu, MUC };
})();
