/* KMath · Bản đồ thiên hà 3D cho Game Chinh phục (Three.js, chỉ tải khi mở bản đồ).
   Hành tinh = khối lớp 10/11/12 quay quanh "Lõi Toán học"; trạm quay quanh hành tinh = chương.
   choi.html gọi: const TH = await taoThienHa({ khung, nhan, giam, khiTapTrung, chonChuong, bao, am, loi }) */
const URL_THREE = "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.min.js";

export function hoTroWebGL() {
	try { const c = document.createElement("canvas"); return !!(window.WebGLRenderingContext && (c.getContext("webgl2") || c.getContext("webgl"))); }
	catch (e) { return false; }
}

export async function taoThienHa(o) {
	const THREE = await import(URL_THREE);
	const khung = o.khung, lopNhan = o.nhan, giam = !!o.giam;
	const yeu = (navigator.hardwareConcurrency || 4) <= 2 || (navigator.deviceMemory || 4) <= 2;

	/* ---------- trình vẽ, cảnh, camera ---------- */
	let renderer;
	try { renderer = new THREE.WebGLRenderer({ antialias: !yeu, powerPreference: "high-performance" }); }
	catch (e) { throw new Error("WebGL không khởi tạo được"); }
	renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, yeu ? 1 : 1.75));
	renderer.outputColorSpace = THREE.SRGBColorSpace;
	renderer.toneMapping = THREE.ACESFilmicToneMapping;
	renderer.toneMappingExposure = 1.15;
	renderer.setClearColor(0x04060f, 1);
	const canvas = renderer.domElement;
	canvas.className = "th3dCanvas";
	canvas.setAttribute("aria-label", "Bản đồ thiên hà 3D: kéo để xoay, chạm hành tinh để hạ cánh");
	khung.appendChild(canvas);
	canvas.addEventListener("webglcontextlost", e => { e.preventDefault(); dung(); o.loi && o.loi(new Error("Mất ngữ cảnh WebGL")); });

	const scene = new THREE.Scene();
	scene.fog = new THREE.FogExp2(0x04060f, 0.0032);
	const cam = new THREE.PerspectiveCamera(50, 1, 0.1, 2000);
	scene.add(new THREE.AmbientLight(0x6878b0, 0.55));
	const den = new THREE.PointLight(0xffe2a8, 3.2, 0, 0); scene.add(den);
	const denPhu = new THREE.DirectionalLight(0x7fb8ff, 0.5); denPhu.position.set(-40, 30, 20); scene.add(denPhu);

	/* ---------- kết cấu vẽ bằng canvas (không tải ảnh) ---------- */
	const boNho = {};
	function texSang(mau) { // đốm sáng tròn mờ dần
		if (boNho[mau]) return boNho[mau];
		const c = document.createElement("canvas"); c.width = c.height = 128; const x = c.getContext("2d");
		const g = x.createRadialGradient(64, 64, 0, 64, 64, 64);
		g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(0.18, mau); g.addColorStop(1, "rgba(0,0,0,0)");
		x.fillStyle = g; x.fillRect(0, 0, 128, 128);
		const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return (boNho[mau] = t);
	}
	function texHanhTinh(c1, c2, hat) {
		const c = document.createElement("canvas"); c.width = 512; c.height = 256; const x = c.getContext("2d");
		const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, c2); g.addColorStop(0.5, c1); g.addColorStop(1, c2);
		x.fillStyle = g; x.fillRect(0, 0, 512, 256);
		let r = hat; const rnd = () => (r = (r * 16807) % 2147483647) / 2147483647;
		for (let i = 0; i < 70; i++) { x.globalAlpha = 0.06 + rnd() * 0.16; x.fillStyle = rnd() > 0.5 ? "#ffffff" : "#020414"; x.fillRect(0, rnd() * 256, 512, 2 + rnd() * 14); }
		for (let i = 0; i < 24; i++) { x.globalAlpha = 0.1 + rnd() * 0.18; x.fillStyle = rnd() > 0.5 ? "#ffffff" : c2; x.beginPath(); x.ellipse(rnd() * 512, rnd() * 256, 6 + rnd() * 30, 2 + rnd() * 8, 0, 0, 6.283); x.fill(); }
		const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
	}
	function texChu(kt, mau) {
		const c = document.createElement("canvas"); c.width = c.height = 128; const x = c.getContext("2d");
		x.font = "700 92px 'Exo 2', serif"; x.textAlign = "center"; x.textBaseline = "middle";
		x.shadowColor = mau; x.shadowBlur = 18; x.fillStyle = mau; x.fillText(kt, 64, 70);
		const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
	}
	const anhSang = (mau, co, mo) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: texSang(mau), color: 0xffffff, transparent: true, opacity: mo, blending: THREE.AdditiveBlending, depthWrite: false })); s.scale.setScalar(co); return s; };

	/* ---------- nền: sao, tinh vân, ký hiệu toán ---------- */
	(function veNen() {
		const n = yeu ? 1400 : 3200, p = new Float32Array(n * 3), cl = new Float32Array(n * 3), m = new THREE.Color();
		for (let i = 0; i < n; i++) {
			const u = Math.random() * 2 - 1, th = Math.random() * 6.283, rr = 260 + Math.random() * 380, s = Math.sqrt(1 - u * u);
			p.set([rr * s * Math.cos(th), rr * u, rr * s * Math.sin(th)], i * 3);
			m.setHSL(0.55 + Math.random() * 0.2, 0.55, 0.72 + Math.random() * 0.28); cl.set([m.r, m.g, m.b], i * 3);
		}
		const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(p, 3)); g.setAttribute("color", new THREE.BufferAttribute(cl, 3));
		scene.add(new THREE.Points(g, new THREE.PointsMaterial({ size: 2.4, vertexColors: true, map: texSang("rgba(220,235,255,.9)"), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false })));
		[["rgba(160,123,255,.9)", -160, 40, -260, 340], ["rgba(56,225,255,.8)", 220, -30, -200, 300], ["rgba(255,95,210,.7)", 40, 120, -320, 260], ["rgba(56,120,255,.7)", -260, -80, 120, 300]]
			.forEach(([mau, x, y, z, co]) => { const s = anhSang(mau, co, 0.16); s.position.set(x, y, z); s.material.fog = false; scene.add(s); });
	})();
	const nhomKH = new THREE.Group(); scene.add(nhomKH);
	"∑∫π√∞Δθ∂φλ≈∇ℝ∮".split("").forEach((k, i) => {
		const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: texChu(k, i % 2 ? "#a07bff" : "#38e1ff"), transparent: true, opacity: 0.32, depthWrite: false }));
		const a = Math.random() * 6.283, r = 46 + Math.random() * 50; s.position.set(Math.cos(a) * r, -22 + Math.random() * 44, Math.sin(a) * r); s.scale.setScalar(3.5 + Math.random() * 3.5); nhomKH.add(s);
	});

	/* ---------- Lõi Toán học (mặt trời) ---------- */
	const loi = new THREE.Group(); scene.add(loi);
	const loiDac = new THREE.Mesh(new THREE.IcosahedronGeometry(3.4, 2), new THREE.MeshStandardMaterial({ color: 0xffc94a, emissive: 0xffa21a, emissiveIntensity: 1.4, roughness: 0.4 }));
	const loiLuoi = new THREE.Mesh(new THREE.IcosahedronGeometry(4.6, 1), new THREE.MeshBasicMaterial({ color: 0xffe08a, wireframe: true, transparent: true, opacity: 0.35 }));
	loi.add(loiDac, loiLuoi, anhSang("rgba(255,190,80,.95)", 26, 0.75), anhSang("rgba(255,120,40,.6)", 52, 0.25));

	/* ---------- hành tinh ---------- */
	const HT = [
		{ lop: "10", c1: "#38e1ff", c2: "#0f2f80", r: 15, R: 2.5, toc: 0.06, goc: 0.5, vanh: false },
		{ lop: "11", c1: "#b18cff", c2: "#33127a", r: 24, R: 3.0, toc: 0.042, goc: 2.6, vanh: true },
		{ lop: "12", c1: "#ff6fae", c2: "#650d33", r: 33, R: 3.5, toc: 0.03, goc: 4.6, vanh: true }
	];
	const vsKhiQuyen = "varying vec3 vN; varying vec3 vV; void main(){ vec4 mv = modelViewMatrix * vec4(position,1.0); vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix * mv; }";
	const fsKhiQuyen = "uniform vec3 mau; uniform float manh; varying vec3 vN; varying vec3 vV; void main(){ float f = pow(1.0 - abs(dot(vN, vV)), 2.4); gl_FragColor = vec4(mau, f * manh); }";
	const geoHit = new THREE.SphereGeometry(1, 12, 8);
	const vatHit = new THREE.MeshBasicMaterial({ visible: false });
	HT.forEach((h, i) => {
		const pts = []; for (let k = 0; k <= 160; k++) { const a = k / 160 * 6.283; pts.push(new THREE.Vector3(Math.cos(a) * h.r, 0, Math.sin(a) * h.r)); }
		h.qd = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineDashedMaterial({ color: h.c1, dashSize: 0.7, gapSize: 0.9, transparent: true, opacity: 0.38 }));
		h.qd.computeLineDistances(); scene.add(h.qd);
		h.nhom = new THREE.Group(); scene.add(h.nhom);
		h.vat = new THREE.MeshStandardMaterial({ map: texHanhTinh(h.c1, h.c2, 977 * (i + 1) + 13), roughness: 0.85, metalness: 0.05, emissive: new THREE.Color(h.c1), emissiveIntensity: 0.1 });
		h.mesh = new THREE.Mesh(new THREE.SphereGeometry(h.R, 48, 32), h.vat); h.mesh.rotation.z = 0.35; h.nhom.add(h.mesh);
		h.khi = new THREE.Mesh(new THREE.SphereGeometry(h.R * 1.14, 48, 32), new THREE.ShaderMaterial({ uniforms: { mau: { value: new THREE.Color(h.c1) }, manh: { value: 1.25 } }, vertexShader: vsKhiQuyen, fragmentShader: fsKhiQuyen, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
		h.nhom.add(h.khi);
		if (h.vanh) {
			[[1.55, 2.05, 0.4], [2.12, 2.4, 0.22]].forEach(([a, b, mo]) => { const v = new THREE.Mesh(new THREE.RingGeometry(h.R * a, h.R * b, 96), new THREE.MeshBasicMaterial({ color: h.c1, transparent: true, opacity: mo, side: THREE.DoubleSide, depthWrite: false })); v.rotation.x = -Math.PI / 2 + 0.42; v.rotation.y = 0.18; h.nhom.add(v); });
		}
		h.sang = anhSang(h.c1, h.R * 5.5, 0.3); h.nhom.add(h.sang);
		h.hit = new THREE.Mesh(geoHit, vatHit); h.hit.scale.setScalar(h.R * 1.9); h.hit.userData.ht = h; h.nhom.add(h.hit);
		h.tram = new THREE.Group(); h.tram.rotation.x = 0.28; h.nhom.add(h.tram);
		h.dsTram = [];
		const b = document.createElement("button"); b.type = "button"; b.className = "nhanHT"; b.style.setProperty("--m", h.c1);
		b.innerHTML = "<small>HÀNH TINH</small><b></b><i></i>"; b.querySelector("b").textContent = "Lớp " + h.lop;
		b.addEventListener("click", () => bamHT(h)); lopNhan.appendChild(b); h.nhan = b;
	});

	/* ---------- trạm (chương) quanh hành tinh đang hạ cánh ---------- */
	const geoTram = new THREE.OctahedronGeometry(0.42, 0);
	const MAU_TRAM = { xong: "#35f0a6", mo: "#38e1ff", khoa: "#55607a" };
	const vatTram = {}; Object.entries(MAU_TRAM).forEach(([k, m]) => { vatTram[k] = new THREE.MeshStandardMaterial({ color: m, emissive: m, emissiveIntensity: k === "khoa" ? 0.1 : 0.9, roughness: 0.3, metalness: 0.4 }); });
	let DL = {}, dangHT = null, soiTram = -1;
	const trangThai = c => (c.xong ? "xong" : c.moKhoa ? "mo" : "khoa");
	function xoaTram(h) {
		h.dsTram.forEach(t => t.nhan.remove()); h.dsTram = [];
		while (h.tram.children.length) h.tram.remove(h.tram.children[0]);
	}
	function dungTram(h) {
		xoaTram(h);
		const ds = (DL[h.lop] && DL[h.lop].chuong) || [], n1 = Math.min(ds.length, 8), n2 = ds.length - n1;
		ds.forEach((c, i) => {
			const vong = i < 8 ? 0 : 1, so = vong ? n2 : n1, j = vong ? i - 8 : i, a = (j / so) * 6.283 + vong * 0.4;
			const rr = h.R * (h.vanh ? 2.9 : 2.3) + vong * 1.8, tt = trangThai(c);
			const g = new THREE.Group(); g.position.set(Math.cos(a) * rr, Math.sin(a * 2) * 0.25, Math.sin(a) * rr);
			const m = new THREE.Mesh(geoTram, vatTram[tt]); g.add(m);
			if (tt !== "khoa") g.add(anhSang(MAU_TRAM[tt], 2.4, 0.55));
			const hit = new THREE.Mesh(geoHit, vatHit); hit.scale.setScalar(0.95); hit.userData.tram = i; g.add(hit);
			h.tram.add(g);
			const b = document.createElement("button"); b.type = "button"; b.className = "nhanTram " + tt; b.textContent = i + 1; b.title = c.ten + (tt === "khoa" ? " (đang khoá)" : "");
			b.setAttribute("aria-label", "Hệ sao " + (i + 1) + ": " + c.ten + (tt === "khoa" ? ", đang khoá" : ""));
			b.addEventListener("click", () => bamTram(h, i)); b.addEventListener("mouseenter", () => soi(i)); b.addEventListener("mouseleave", () => soi(-1));
			lopNhan.appendChild(b);
			h.dsTram.push({ g, m, nhan: b, c });
		});
	}
	function soi(i) { soiTram = i; }
	function bamTram(h, i) {
		const c = DL[h.lop] && DL[h.lop].chuong[i]; if (!c) return;
		if (!c.moKhoa) { o.bao && o.bao("🔒 Hoàn thành hệ sao trước để mở khoá « " + c.ten + " »"); return; }
		o.am && o.am("chon"); o.chonChuong && o.chonChuong(h.lop, c.ten);
	}
	function bamHT(h) {
		const d = DL[h.lop];
		if (!d || !d.co) { o.bao && o.bao("Hành tinh Lớp " + h.lop + " chưa có nội dung — thầy cô cần đồng bộ Ngân hàng."); return; }
		if (dangHT !== h) tapTrung(h.lop);
	}

	/* ---------- camera: xoay quỹ đạo tự viết (không cần OrbitControls) ---------- */
	let W = 1, H = 1;
	const st = { theta: 0.55, phi: 1.02, r: 80, tg: new THREE.Vector3() }, muc = { theta: 0.55, phi: 1.02, r: 80, tg: new THREE.Vector3() };
	let lx = 0, ly = 0, mlx = 0, mly = 0, lanCham = 0;
	// khoảng cách toàn cảnh: đủ để quỹ đạo ngoài cùng (r=33) lọt khung theo chiều ngang
	const rTong = () => { const nuaNgang = Math.atan(Math.tan(25 * Math.PI / 180) * W / H); return Math.min(170, Math.max(74, 37 / Math.tan(nuaNgang))); };
	const phiTong = () => (W / H < 0.8 ? 0.78 : 1.02);
	const gioiHanR = () => (dangHT ? [dangHT.R * 5, dangHT.R * 20] : [38, 200]);
	function datLech() {
		if (!dangHT) { mlx = mly = 0; return; }
		const rong = W > 760; mlx = rong ? Math.min(200, W * 0.17) : 0; mly = rong ? 0 : H * 0.23;
	}
	function tapTrung(lop) {
		const h = HT.find(x => x.lop === lop); if (!h) return;
		if (dangHT && dangHT !== h) xoaTram(dangHT);
		dangHT = h; dungTram(h);
		// camera đứng giữa Lõi (mặt trời) và hành tinh: mặt trời sau lưng, hành tinh sáng mặt trước, không bị chói
		let th = Math.atan2(-Math.cos(h.goc), -Math.sin(h.goc)) + 0.55;
		while (th - st.theta > Math.PI) th -= 6.283185; while (th - st.theta < -Math.PI) th += 6.283185;
		muc.theta = th;
		const hep = W <= 760; muc.r = h.R * (W / H < 0.8 ? 16 : hep ? 14 : 9.5); muc.phi = hep ? 1.2 : 1.1;
		HT.forEach(x => (x.nhan.hidden = true)); datLech();
		o.am && o.am("chon"); o.khiTapTrung && o.khiTapTrung(lop);
	}
	function toanCanh() {
		if (dangHT) xoaTram(dangHT);
		dangHT = null; muc.tg.set(0, 0, 0); muc.r = rTong(); muc.phi = phiTong(); datLech();
		HT.forEach(x => (x.nhan.hidden = false));
		o.khiTapTrung && o.khiTapTrung(null);
	}

	/* ---------- chạm / kéo / thu phóng ---------- */
	const ray = new THREE.Raycaster(), ndc = new THREE.Vector2(), ngon = new Map();
	let keo = null, khoangCu = 0;
	function trungVao(x, y) {
		const r = canvas.getBoundingClientRect(); ndc.set((x - r.left) / r.width * 2 - 1, -((y - r.top) / r.height) * 2 + 1);
		ray.setFromCamera(ndc, cam);
		if (dangHT) { const k = ray.intersectObjects(dangHT.dsTram.map(t => t.g.children[t.g.children.length - 1]), false)[0]; if (k) return { tram: k.object.userData.tram }; }
		const k = ray.intersectObjects(HT.map(h => h.hit), false)[0]; return k ? { ht: k.object.userData.ht } : null;
	}
	canvas.addEventListener("pointerdown", e => {
		canvas.setPointerCapture(e.pointerId); ngon.set(e.pointerId, { x: e.clientX, y: e.clientY });
		if (ngon.size === 1) keo = { x: e.clientX, y: e.clientY, dx: 0 };
		if (ngon.size === 2) { const [a, b] = [...ngon.values()]; khoangCu = Math.hypot(a.x - b.x, a.y - b.y); keo = null; }
		lanCham = performance.now();
	});
	canvas.addEventListener("pointermove", e => {
		const p = ngon.get(e.pointerId);
		if (!p) { const t = trungVao(e.clientX, e.clientY); canvas.style.cursor = t ? "pointer" : "grab"; return; }
		const dx = e.clientX - p.x, dy = e.clientY - p.y; p.x = e.clientX; p.y = e.clientY;
		if (ngon.size === 2) {
			const [a, b] = [...ngon.values()], d = Math.hypot(a.x - b.x, a.y - b.y);
			if (khoangCu > 0) { const [lo, hi] = gioiHanR(); muc.r = Math.min(hi, Math.max(lo, muc.r * khoangCu / d)); }
			khoangCu = d; return;
		}
		if (keo) { keo.dx += Math.abs(dx) + Math.abs(dy); muc.theta -= dx * 0.006; muc.phi = Math.min(1.45, Math.max(0.35, muc.phi - dy * 0.004)); canvas.style.cursor = "grabbing"; }
		lanCham = performance.now();
	});
	const tha = e => {
		if (!ngon.has(e.pointerId)) return; ngon.delete(e.pointerId);
		if (keo && keo.dx < 8 && e.type === "pointerup") {
			const t = trungVao(e.clientX, e.clientY);
			if (t && t.tram != null) bamTram(dangHT, t.tram); else if (t && t.ht) bamHT(t.ht);
		}
		if (!ngon.size) keo = null;
	};
	canvas.addEventListener("pointerup", tha); canvas.addEventListener("pointercancel", tha);
	canvas.addEventListener("wheel", e => { e.preventDefault(); const [lo, hi] = gioiHanR(); muc.r = Math.min(hi, Math.max(lo, muc.r * (1 + Math.sign(e.deltaY) * 0.1))); lanCham = performance.now(); }, { passive: false });

	/* ---------- nhãn HTML bám theo vật thể ---------- */
	const v = new THREE.Vector3(), vc = new THREE.Vector3();
	function dat(el, x, y) { el.style.transform = "translate(" + Math.round(x) + "px," + Math.round(y) + "px) translate(-50%,-50%)"; }
	function veNhan() {
		if (!dangHT) HT.forEach(h => {
			v.copy(h.nhom.position); v.y -= h.R * 1.55; v.project(cam);
			const an = v.z > 1; h.nhan.style.visibility = an ? "hidden" : "visible";
			if (!an) dat(h.nhan, (v.x + 1) / 2 * W, (1 - v.y) / 2 * H + 18);
		});
		else {
			const dP = cam.position.distanceTo(dangHT.nhom.position);
			dangHT.dsTram.forEach((t, i) => {
				t.g.getWorldPosition(v); const sau = cam.position.distanceTo(v) > dP + dangHT.R * 0.35;
				vc.copy(v).project(cam);
				t.nhan.style.visibility = sau || vc.z > 1 ? "hidden" : "visible";
				t.nhan.classList.toggle("soi", i === soiTram);
				if (!sau) dat(t.nhan, (vc.x + 1) / 2 * W, (1 - vc.y) / 2 * H - 22);
			});
		}
	}

	/* ---------- vòng lặp ---------- */
	let raf = 0, tTruoc = 0, thoiGian = 0;
	function khungHinh(t) {
		raf = requestAnimationFrame(khungHinh);
		const dt = Math.min(0.05, Math.max(0, (t - tTruoc) / 1000)); tTruoc = t; thoiGian += dt;
		if (!giam) {
			if (!dangHT) { HT.forEach(h => (h.goc += h.toc * dt)); if (!keo && t - lanCham > 4000) muc.theta += dt * 0.035; }
			loiDac.rotation.y += dt * 0.2; loiLuoi.rotation.y -= dt * 0.12; loiLuoi.rotation.x += dt * 0.05;
			HT.forEach(h => { h.mesh.rotation.y += dt * 0.12; h.tram.rotation.y += dt * 0.1; });
			nhomKH.rotation.y += dt * 0.012;
		}
		HT.forEach(h => {
			h.nhom.position.set(Math.cos(h.goc) * h.r, 0, Math.sin(h.goc) * h.r);
			h.dsTram.forEach((tr, i) => { const s = i === soiTram ? 1.6 : 1; tr.m.scale.lerp(v.set(s, s, s), 0.2); if (!giam) tr.m.rotation.y += dt * 1.2; });
		});
		if (dangHT) muc.tg.copy(dangHT.nhom.position);
		const k = giam ? 1 : 1 - Math.exp(-dt * 4);
		st.theta += (muc.theta - st.theta) * k; st.phi += (muc.phi - st.phi) * k; st.r += (muc.r - st.r) * k; st.tg.lerp(muc.tg, k);
		lx += (mlx - lx) * k; ly += (mly - ly) * k;
		cam.position.set(st.tg.x + st.r * Math.sin(st.phi) * Math.sin(st.theta), st.tg.y + st.r * Math.cos(st.phi), st.tg.z + st.r * Math.sin(st.phi) * Math.cos(st.theta));
		cam.lookAt(st.tg);
		cam.setViewOffset(W, H, lx, ly, W, H);
		renderer.render(scene, cam);
		veNhan();
	}
	function coKichThuoc() {
		W = Math.max(1, khung.clientWidth); H = Math.max(1, khung.clientHeight);
		renderer.setSize(W, H, false); cam.aspect = W / H;
		if (!dangHT) { muc.r = rTong(); muc.phi = phiTong(); } datLech();
	}
	const ro = new ResizeObserver(coKichThuoc); ro.observe(khung); coKichThuoc();
	st.r = muc.r = rTong() * 1.6; st.phi = muc.phi; // mở màn: bay từ xa vào

	function chay() { if (raf) return; coKichThuoc(); tTruoc = performance.now(); raf = requestAnimationFrame(khungHinh); muc.r = dangHT ? muc.r : rTong(); }
	function dung() { if (raf) cancelAnimationFrame(raf); raf = 0; }
	let tamDung = false;
	document.addEventListener("visibilitychange", () => { if (document.hidden) { tamDung = !!raf; dung(); } else if (tamDung) { tamDung = false; chay(); } });

	/* ---------- dữ liệu ---------- */
	function capNhat(ds) {
		DL = {}; (ds || []).forEach(d => (DL[d.lop] = d));
		HT.forEach(h => {
			const d = DL[h.lop], co = !!(d && d.co);
			h.nhan.classList.toggle("khoa", !co);
			h.nhan.querySelector("i").textContent = co ? d.x + "/" + d.t + " trạm" : "Chưa có nội dung";
			h.vat.emissiveIntensity = co ? 0.1 : 0; h.vat.color.set(co ? 0xffffff : 0x666b80); h.sang.material.opacity = co ? 0.3 : 0.08;
		});
		if (dangHT) dungTram(dangHT);
	}
	function huy() { dung(); ro.disconnect(); renderer.dispose(); canvas.remove(); HT.forEach(h => { xoaTram(h); h.nhan.remove(); }); }

	return { capNhat, chay, dung, tapTrung, toanCanh, soi, huy, dangTapTrung: () => (dangHT ? dangHT.lop : null) };
}
