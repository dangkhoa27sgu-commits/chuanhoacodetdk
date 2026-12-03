// K-Exam — nền "Toán học viễn tưởng": công thức THPT trôi chéo, hình không gian lớp 11 xoay 3D, mạng hạt, đồ thị y = sin x
(() => {
	const giam = matchMedia("(prefers-reduced-motion: reduce)").matches;
	const lop = document.createElement("div");
	lop.className = "nenKE"; lop.setAttribute("aria-hidden", "true");
	lop.innerHTML = '<div class="nKhong"></div><div class="nLuc"></div><div class="nRadar"></div><canvas class="nCv"></canvas><div class="nCt"></div><div class="nQuet"></div>';
	document.body.prepend(lop);

	// ---- công thức: phân số dọc, căn kéo dài hết biểu thức ----
	const ps = (t, m) => `<span class="ps"><span>${t}</span><span>${m}</span></span>`;
	const can = x => `<span class="can"><svg viewBox="0 0 10 20" preserveAspectRatio="none"><path d="M0 12.5 2.2 11.2 4.6 19 9.2 .6H10" vector-effect="non-scaling-stroke"/></svg><span>${x}</span></span>`;
	const v = x => `<i>${x}</i>`;
	const CT = [
		`${v("x")} = ${ps(`−${v("b")} ± ${can("Δ")}`, `2${v("a")}`)}`,
		`${ps(v("a"), `sin ${v("A")}`)} = ${ps(v("b"), `sin ${v("B")}`)} = ${ps(v("c"), `sin ${v("C")}`)} = 2${v("R")}`,
		`tan ${v("x")} = ${ps(`sin ${v("x")}`, `cos ${v("x")}`)}`,
		`${v("S")} = ${can(`${v("p")}(${v("p")} − ${v("a")})(${v("p")} − ${v("b")})(${v("p")} − ${v("c")})`)}`,
		`sin<sup>2</sup>${v("x")} + cos<sup>2</sup>${v("x")} = 1`,
		`|${v("u")}&#8407;| = ${can(`${v("x")}<sup>2</sup> + ${v("y")}<sup>2</sup>`)}`,
		`${v("V")} = ${ps("1", "3")}${v("B")}·${v("h")}`,
		`(${can(v("x"))})′ = ${ps("1", `2${can(v("x"))}`)}`
	];
	const GOC = [-16, 11, -7, 18, -12, 8, -20, 14], TOP = [14, 64, 32, 80, 22, 50, 72, 40], khuCt = lop.querySelector(".nCt");
	CT.forEach((h, i) => {
		const e = document.createElement("div");
		e.className = "ct m" + (i % 3) + (i % 2 ? " xuong" : " len"); e.innerHTML = h;
		e.style.left = (4 + i * 11.5) + "%"; e.style.fontSize = (16 + (i * 5) % 6) + "px";
		e.style.setProperty("--goc", GOC[i] + "deg");
		e.style.setProperty("--dx", (GOC[i] > 0 ? -1 : 1) * (8 + i % 3 * 4) + "vw");
		const T = 80 + (i * 17) % 40;
		e.style.animationDuration = T + "s"; e.style.animationDelay = (-T * ((i * .37 + .1) % 1)) + "s";
		if (giam) e.style.top = TOP[i] + "%";
		khuCt.appendChild(e);
	});

	// ---- canvas ----
	const cv = lop.querySelector(".nCv"), g = cv.getContext("2d");
	let W, H, sao = [], hat = [];
	const R = Math.min(devicePixelRatio || 1, 2);
	function kichThuoc() {
		W = innerWidth; H = innerHeight; cv.width = W * R; cv.height = H * R; g.setTransform(R, 0, 0, R, 0, 0);
		sao = Array.from({ length: Math.round(W * H / 5000) }, () => ({ x: Math.random() * W, y: Math.random() * H, r: Math.random() * 1.2 + .2, p: Math.random() * 6 }));
		hat = Array.from({ length: Math.min(26, Math.round(W / 50)) }, () => ({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - .5) * .22, vy: (Math.random() - .5) * .22 }));
	}
	addEventListener("resize", () => { kichThuoc(); if (giam) requestAnimationFrame(ve); });
	kichThuoc();

	// khối đa diện lồi; cạnh khuất vẽ nét đứt như sách giáo khoa
	function khoi(dinh, mat, them) {
		const canh = new Map();
		mat.forEach((f, fi) => f.forEach((a, i) => { const k = [a, f[(i + 1) % f.length]].sort().join("|"); (canh.get(k) || canh.set(k, []).get(k)).push(fi); }));
		return { dinh, mat, canh, them };
	}
	const chop = khoi({ S: [0, 1.25, 0], A: [-1, -.75, -1], B: [1, -.75, -1], C: [1, -.75, 1], D: [-1, -.75, 1], O: [0, -.75, 0] },
		[["A", "B", "C", "D"], ["S", "A", "B"], ["S", "B", "C"], ["S", "C", "D"], ["S", "D", "A"]], [["S", "O"], ["A", "C"], ["B", "D"]]);
	const lt = khoi({ A: [-1, -.9, -.65], B: [1, -.9, -.65], C: [0, -.9, 1.05], "A′": [-1, .9, -.65], "B′": [1, .9, -.65], "C′": [0, .9, 1.05] },
		[["A", "B", "C"], ["A′", "B′", "C′"], ["A", "B", "B′", "A′"], ["B", "C", "C′", "B′"], ["C", "A", "A′", "C′"]], []);
	const tru = (p, q) => p.map((x, i) => x - q[i]), tich = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
	function veKhoi(K, ox, oy, k, goc, mau, an) {
		const P = {}, cn = Math.cos(.38), sn = Math.sin(.38), c = Math.cos(goc), s = Math.sin(goc);
		for (const t in K.dinh) { let [x, y, z] = K.dinh[t]; [x, z] = [x * c + z * s, -x * s + z * c]; [y, z] = [y * cn - z * sn, y * sn + z * cn]; P[t] = [x, y, z]; }
		const ds = Object.values(P), tam = ds.reduce((a, p) => a.map((q, i) => q + p[i] / ds.length), [0, 0, 0]);
		const thay = K.mat.map(f => {
			const n = tich(tru(P[f[1]], P[f[0]]), tru(P[f[2]], P[f[0]])), m = f.reduce((a, t) => a.map((q, i) => q + P[t][i] / f.length), [0, 0, 0]);
			const huong = n[0] * (m[0] - tam[0]) + n[1] * (m[1] - tam[1]) + n[2] * (m[2] - tam[2]);
			return (huong > 0 ? n[2] : -n[2]) > 0;
		});
		const X = t => ox + P[t][0] * k, Y = t => oy - P[t][1] * k;
		g.save(); g.globalAlpha = an; g.lineWidth = 1.4; g.shadowColor = `rgb(${mau})`;
		const doan = (a, b, dut) => { g.setLineDash(dut ? [6, 5] : []); g.strokeStyle = `rgba(${mau},${dut ? .5 : .95})`; g.shadowBlur = dut ? 0 : 8; g.beginPath(); g.moveTo(X(a), Y(a)); g.lineTo(X(b), Y(b)); g.stroke(); };
		for (const [key, fs] of K.canh) { const [a, b] = key.split("|"); doan(a, b, !fs.some(i => thay[i])); }
		for (const [a, b] of K.them) doan(a, b, true);
		g.setLineDash([]); g.shadowBlur = 6; g.fillStyle = "#e6fdff"; g.font = `italic 600 ${Math.round(k * .2)}px "Times New Roman",serif`;
		for (const t in P) {
			g.beginPath(); g.arc(X(t), Y(t), 2, 0, 7); g.fill();
			const dx = P[t][0] - tam[0], dy = P[t][1] - tam[1], l = Math.hypot(dx, dy) || 1;
			g.fillText(t, X(t) + dx / l * k * .17 - k * .05, Y(t) - dy / l * k * .17 + k * .07);
		}
		g.restore();
	}
	function ve(t) {
		const s = t / 1000, hep = W < 1000;
		g.clearRect(0, 0, W, H);
		for (const o of sao) { g.fillStyle = `rgba(200,235,255,${.2 + .35 * Math.sin(s * 1.5 + o.p) ** 2})`; g.fillRect(o.x, o.y, o.r, o.r); }
		for (const a of hat) { a.x += a.vx; a.y += a.vy; if (a.x < 0 || a.x > W) a.vx *= -1; if (a.y < 0 || a.y > H) a.vy *= -1; }
		g.lineWidth = 1;
		for (let i = 0; i < hat.length; i++) {
			const a = hat[i]; g.fillStyle = "rgba(94,239,255,.3)"; g.fillRect(a.x - 1, a.y - 1, 2, 2);
			for (let j = i + 1; j < hat.length; j++) {
				const b = hat[j], d = Math.hypot(a.x - b.x, a.y - b.y);
				if (d < 120) { g.strokeStyle = `rgba(0,229,255,${.07 * (1 - d / 120)})`; g.beginPath(); g.moveTo(a.x, a.y); g.lineTo(b.x, b.y); g.stroke(); }
			}
		}
		// đồ thị y = sin x dọc đáy
		const oy = H * .93, bien = H * .035, buoc = W / (4 * Math.PI);
		g.strokeStyle = "rgba(148,190,255,.12)"; g.beginPath(); g.moveTo(0, oy); g.lineTo(W, oy); g.stroke();
		g.strokeStyle = "rgba(167,139,250,.22)"; g.lineWidth = 1.4; g.shadowColor = "#a78bfa"; g.shadowBlur = 6; g.beginPath();
		for (let x = 0; x <= W; x += 4) { const y = oy - Math.sin(x / buoc - s * .6) * bien; x ? g.lineTo(x, y) : g.moveTo(x, y); }
		g.stroke(); g.shadowBlur = 0;
		// hình chóp S.ABCD và lăng trụ ABC.A′B′C′
		const k = Math.min(W, H) * (hep ? .07 : .085);
		veKhoi(chop, W * (hep ? .84 : .71), hep ? Math.max(180, H * .24) : Math.max(150, H * .2), k, s * .18, "0,229,255", hep ? .2 : .42);
		veKhoi(lt, W * (hep ? .14 : .1), H * (hep ? .82 : .84), k * .8, -s * .15 + 1, "255,77,106", hep ? .16 : .34);
		if (!giam) requestAnimationFrame(ve);
	}
	requestAnimationFrame(ve);
})();
