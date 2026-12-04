/* KMath · Bản đồ "Hệ Mặt trời Toán học" cho Game Chinh phục (Three.js r160, chỉ tải khi mở bản đồ).
   Mặt trời plasma ở tâm; hành tinh Lớp 10 / 11 / 12 là cầu 3D thật (bề mặt sinh bằng nhiễu, khí quyển, vành có bóng),
   quỹ đạo là vệt sáng mờ dần, vành đai thiên thạch 3D, nền Ngân Hà + công thức KaTeX. Hạ cánh: chương = vệ tinh lục giác.
   choi.html gọi: const TH = await taoThienHa({ khung, nhan, giam, khiTapTrung, chonChuong, bao, am, loi })
   Trả về: { capNhat, chay, dung, tapTrung, toanCanh, soi, huy, dangTapTrung }.
   Cần importmap "three" → CDN_THREE trong choi.html để tải bloom; thiếu thì vẫn chạy, chỉ không có bloom. */
const CDN_THREE = "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.min.js";
let THREE = null, mergeVertices = null;

export function hoTroWebGL() {
	try { const c = document.createElement("canvas"); return !!(window.WebGLRenderingContext && (c.getContext("webgl2") || c.getContext("webgl"))); }
	catch (e) { return false; }
}

/* ================= NHIỄU GLSL (simplex 3D) ================= */
const GLSL_NHIEU = `
vec3 mod289(vec3 x){return x-floor(x*(1.0/289.0))*289.0;}
vec4 mod289(vec4 x){return x-floor(x*(1.0/289.0))*289.0;}
vec4 permute(vec4 x){return mod289(((x*34.0)+1.0)*x);}
vec4 taylorInvSqrt(vec4 r){return 1.79284291400159-0.85373472095314*r;}
float snoise(vec3 v){
  const vec2 C=vec2(1.0/6.0,1.0/3.0); const vec4 D=vec4(0.0,0.5,1.0,2.0);
  vec3 i=floor(v+dot(v,C.yyy)); vec3 x0=v-i+dot(i,C.xxx);
  vec3 g=step(x0.yzx,x0.xyz); vec3 l=1.0-g; vec3 i1=min(g.xyz,l.zxy); vec3 i2=max(g.xyz,l.zxy);
  vec3 x1=x0-i1+C.xxx; vec3 x2=x0-i2+C.yyy; vec3 x3=x0-D.yyy;
  i=mod289(i);
  vec4 p=permute(permute(permute(i.z+vec4(0.0,i1.z,i2.z,1.0))+i.y+vec4(0.0,i1.y,i2.y,1.0))+i.x+vec4(0.0,i1.x,i2.x,1.0));
  float n_=0.142857142857; vec3 ns=n_*D.wyz-D.xzx;
  vec4 j=p-49.0*floor(p*ns.z*ns.z);
  vec4 x_=floor(j*ns.z); vec4 y_=floor(j-7.0*x_);
  vec4 x=x_*ns.x+ns.yyyy; vec4 y=y_*ns.x+ns.yyyy; vec4 h=1.0-abs(x)-abs(y);
  vec4 b0=vec4(x.xy,y.xy); vec4 b1=vec4(x.zw,y.zw);
  vec4 s0=floor(b0)*2.0+1.0; vec4 s1=floor(b1)*2.0+1.0; vec4 sh=-step(h,vec4(0.0));
  vec4 a0=b0.xzyw+s0.xzyw*sh.xxyy; vec4 a1=b1.xzyw+s1.xzyw*sh.zzww;
  vec3 p0=vec3(a0.xy,h.x); vec3 p1=vec3(a0.zw,h.y); vec3 p2=vec3(a1.xy,h.z); vec3 p3=vec3(a1.zw,h.w);
  vec4 norm=taylorInvSqrt(vec4(dot(p0,p0),dot(p1,p1),dot(p2,p2),dot(p3,p3)));
  p0*=norm.x;p1*=norm.y;p2*=norm.z;p3*=norm.w;
  vec4 m=max(0.6-vec4(dot(x0,x0),dot(x1,x1),dot(x2,x2),dot(x3,x3)),0.0); m=m*m;
  return 42.0*dot(m*m,vec4(dot(p0,x0),dot(p1,x1),dot(p2,x2),dot(p3,x3)));
}
float fbm(vec3 p){ float f=0.0,a=0.5; for(int i=0;i<5;i++){ f+=a*snoise(p); p*=2.03; a*=0.5; } return f; }
`;

/* ================= NHIỄU JS (Perlin cải tiến) để vẽ kết cấu ================= */
function taoNhieu(seed) {
	const perm = [...Array(256).keys()]; let s = seed * 9301 + 49297;
	const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
	for (let i = 255; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [perm[i], perm[j]] = [perm[j], perm[i]]; }
	const p = new Uint8Array(512); for (let i = 0; i < 512; i++) p[i] = perm[i & 255];
	const fade = t => t * t * t * (t * (t * 6 - 15) + 10), lerp = (t, a, b) => a + t * (b - a);
	const grad = (h, x, y, z) => { const u = h < 8 ? x : y, v = h < 4 ? y : (h === 12 || h === 14 ? x : z); return ((h & 1) ? -u : u) + ((h & 2) ? -v : v); };
	return (x, y, z) => {
		const fx = Math.floor(x), fy = Math.floor(y), fz = Math.floor(z);
		const X = fx & 255, Y = fy & 255, Z = fz & 255; x -= fx; y -= fy; z -= fz;
		const u = fade(x), v = fade(y), w = fade(z);
		const A = p[X] + Y, AA = p[A] + Z, AB = p[A + 1] + Z, B = p[X + 1] + Y, BA = p[B] + Z, BB = p[B + 1] + Z;
		return lerp(w, lerp(v, lerp(u, grad(p[AA] & 15, x, y, z), grad(p[BA] & 15, x - 1, y, z)), lerp(u, grad(p[AB] & 15, x, y - 1, z), grad(p[BB] & 15, x - 1, y - 1, z))),
			lerp(v, lerp(u, grad(p[AA + 1] & 15, x, y, z - 1), grad(p[BA + 1] & 15, x - 1, y, z - 1)), lerp(u, grad(p[AB + 1] & 15, x, y - 1, z - 1), grad(p[BB + 1] & 15, x - 1, y - 1, z - 1))));
	};
}
const fbm = (N, x, y, z, o) => { let f = 0, a = 0.5; for (let i = 0; i < o; i++) { f += a * N(x, y, z); x *= 2.02; y *= 2.02; z *= 2.02; a *= 0.5; } return f; };
const ss = (a, b, t) => { t = Math.min(1, Math.max(0, (t - a) / (b - a))); return t * t * (3 - 2 * t); };
const tron = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t, a[3] == null ? 255 : a[3] + ((b[3] == null ? 255 : b[3]) - a[3]) * t];
const nhuong = () => new Promise(r => setTimeout(r, 0)); // nhường luồng giữa các bước nặng để màn chờ không đứng hình
let CL = 1; // hệ số độ phân giải kết cấu (máy yếu / điện thoại vẽ nhỏ hơn)
/* vẽ k kết cấu hình cầu (equirect) cùng lúc; fn(x,y,z) trả mảng k màu [r,g,b,(a)] */
function veCau(W0, H0, k, fn) {
	const W = Math.max(64, Math.round(W0 * CL)), H = Math.max(32, Math.round(H0 * CL));
	const cs = [], ds = [], ims = [];
	for (let n = 0; n < k; n++) { const c = document.createElement("canvas"); c.width = W; c.height = H; const x = c.getContext("2d"); const im = x.createImageData(W, H); cs.push(c); ims.push(im); ds.push(im.data); }
	for (let j = 0; j < H; j++) {
		const lat = (0.5 - (j + 0.5) / H) * Math.PI, cl = Math.cos(lat), sy = Math.sin(lat);
		for (let i = 0; i < W; i++) {
			const lon = (i + 0.5) / W * Math.PI * 2, v = fn(cl * Math.cos(lon), sy, cl * Math.sin(lon)), o = (j * W + i) * 4;
			for (let n = 0; n < k; n++) { const c = v[n]; ds[n][o] = c[0]; ds[n][o + 1] = c[1]; ds[n][o + 2] = c[2]; ds[n][o + 3] = c[3] == null ? 255 : c[3]; }
		}
	}
	cs.forEach((c, n) => c.getContext("2d").putImageData(ims[n], 0, 0));
	return cs;
}
const texTu = (c, srgb = true) => { const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };

/* ---------- kết cấu từng hành tinh ---------- */
function kcBang() { // Lớp 10: hành tinh đại dương – băng, có lục địa và mây
	const N = taoNhieu(11), M = taoNhieu(29);
	const sau = [5, 22, 66], nong = [22, 112, 190], d1 = [40, 140, 132], d2 = [140, 198, 196], bang = [232, 246, 255];
	const [map, cao] = veCau(640, 320, 2, (x, y, z) => {
		const n = fbm(N, x * 1.7 + 3, y * 1.7, z * 1.7, 6); let c;
		if (n < 0.05) c = tron(sau, nong, ss(-0.45, 0.05, n)); else { c = tron(d1, d2, ss(0.05, 0.34, n)); if (n > 0.26) c = tron(c, bang, ss(0.26, 0.48, n)); }
		const cuc = Math.abs(y) + fbm(M, x * 3, y * 3, z * 3, 4) * 0.2; if (cuc > 0.78) c = tron(c, bang, ss(0.78, 0.86, cuc));
		const h = n < 0.05 ? 0 : Math.min(255, (n - 0.05) * 700); return [c, [h, h, h]];
	});
	const [may] = veCau(512, 256, 1, (x, y, z) => { const c = fbm(M, x * 2.4 + 7, y * 3.4, z * 2.4, 6); return [[255, 255, 255, ss(0.02, 0.42, c) * 230]]; });
	return { map: texTu(map), bump: texTu(cao, false), may: texTu(may) };
}
function kcKhi() { // Lớp 11: hành tinh khí tím có dải mây và cơn bão
	const N = taoNhieu(5), M = taoNhieu(77);
	const pal = [[38, 14, 98], [96, 58, 196], [170, 134, 250], [236, 222, 255], [132, 88, 232], [66, 28, 140], [200, 170, 255]];
	const tb = [Math.cos(-0.38) * Math.cos(1.1), Math.sin(-0.38), Math.cos(-0.38) * Math.sin(1.1)];
	const [map] = veCau(768, 384, 1, (x, y, z) => {
		const t = y * 3.6 + fbm(N, x * 1.3, y * 3.2, z * 1.3, 5) * 0.5 + fbm(M, x * 6, y * 14, z * 6, 3) * 0.06;
		const k = ((t * 1.3) % 1 + 1) % 1 * pal.length, i = Math.floor(k), f = k - i;
		let c = tron(pal[i % pal.length], pal[(i + 1) % pal.length], ss(0.1, 0.9, f));
		const d = Math.acos(Math.max(-1, Math.min(1, x * tb[0] + y * tb[1] + z * tb[2]))), e = Math.sqrt(d * d + (y - tb[1]) * (y - tb[1]) * 7);
		if (e < 0.26) { c = tron(c, [80, 30, 150], ss(0.26, 0.2, e) * 0.6); c = tron(c, [246, 226, 255], ss(0.19, 0.05, e)); }
		return [c];
	});
	return { map: texTu(map) };
}
function kcLava() { // Lớp 12: hành tinh dung nham hồng – vỏ đá nứt phát sáng
	const N = taoNhieu(13), M = taoNhieu(51);
	const [map, emi, cao] = veCau(768, 384, 3, (x, y, z) => {
		const n = fbm(N, x * 2.2, y * 2.2, z * 2.2, 5), r = 1 - Math.abs(fbm(M, x * 3.0, y * 3.0, z * 3.0, 5) * 1.7), nut = ss(0.87, 0.985, r);
		const vo = tron([24, 10, 20], [86, 40, 60], ss(-0.4, 0.5, n));
		let g = tron([0, 0, 0], [255, 70, 150], nut); g = tron(g, [255, 196, 140], ss(0.93, 1.0, r));
		const h = 255 * (1 - nut) * (0.5 + n * 0.6); return [tron(vo, [70, 12, 30], nut * 0.8), g, [h, h, h]];
	});
	return { map: texTu(map), emi: texTu(emi), bump: texTu(cao, false) };
}
function kcVanh(mau, seed) { // dải vành (theo bán kính), có khe hở
	const N = taoNhieu(seed), c = document.createElement("canvas"); c.width = 1024; c.height = 4; const x = c.getContext("2d"), im = x.createImageData(1024, 4);
	for (let i = 0; i < 1024; i++) {
		const t = i / 1023; let a = (0.3 + 0.7 * (0.5 + 0.5 * N(t * 46, 0.3, 0.7))) * (0.55 + 0.45 * (0.5 + 0.5 * N(t * 9, 1.1, 2.2)));
		a *= ss(0, 0.05, t) * ss(1, 0.92, t); if (t > 0.6 && t < 0.655) a *= 0.05; if (t > 0.83 && t < 0.845) a *= 0.2;
		const col = tron(mau, [236, 226, 214], 0.35 + 0.35 * (0.5 + 0.5 * N(t * 30, 4.4, 1.3)));
		for (let j = 0; j < 4; j++) { const o = (j * 1024 + i) * 4; im.data[o] = col[0]; im.data[o + 1] = col[1]; im.data[o + 2] = col[2]; im.data[o + 3] = Math.min(255, a * 255); }
	}
	x.putImageData(im, 0, 0); return texTu(c);
}
function kcTinhVan() { // dải Ngân Hà + tinh vân nền
	const N = taoNhieu(91), M = taoNhieu(17);
	const [c] = veCau(1024, 512, 1, (x, y, z) => {
		const b = y - 0.22 * x + 0.1 * z, dai = Math.exp(-b * b * 9), n = fbm(N, x * 2.2, y * 2.2, z * 2.2, 6) * 0.5 + 0.5, m = fbm(M, x * 5, y * 5, z * 5, 4) * 0.5 + 0.5;
		const v = Math.max(0, dai * (n * 1.25 - 0.25)) + Math.max(0, m - 0.62) * 0.4;
		let col = tron([6, 6, 20], [72, 46, 150], ss(0.05, 0.5, v)); col = tron(col, [60, 150, 230], ss(0.35, 0.8, v * m)); col = tron(col, [230, 200, 255], ss(0.7, 1.1, v));
		return [col];
	});
	return texTu(c);
}
const boDom = {};
function texDom(mau) { if (boDom[mau]) return boDom[mau]; const c = document.createElement("canvas"); c.width = c.height = 128; const x = c.getContext("2d"), g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(0.2, mau); g.addColorStop(1, "rgba(0,0,0,0)"); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return (boDom[mau] = texTu(c)); }
function texSo(so, mau) { // số hologram nổi trên hành tinh
	const c = document.createElement("canvas"); c.width = c.height = 256; const x = c.getContext("2d");
	x.font = "900 150px 'Exo 2', sans-serif"; x.textAlign = "center"; x.textBaseline = "middle";
	x.shadowColor = "rgba(0,0,0,.95)"; x.shadowBlur = 18; x.lineWidth = 16; x.lineJoin = "round"; x.strokeStyle = "rgba(4,8,24,.88)"; x.strokeText(so, 128, 136);
	x.shadowColor = mau; x.shadowBlur = 26; x.lineWidth = 6; x.strokeStyle = mau; x.strokeText(so, 128, 136);
	const g = x.createLinearGradient(0, 60, 0, 200); g.addColorStop(0, "#ffffff"); g.addColorStop(1, mau); x.fillStyle = g; x.shadowBlur = 12; x.fillText(so, 128, 136);
	return texTu(c);
}

/* ================= VẬT LIỆU SHADER ================= */
const vatMatTroi = () => new THREE.ShaderMaterial({
	uniforms: { uT: { value: 0 } },
	vertexShader: `varying vec3 vP; varying vec3 vWN; varying vec3 vWP; void main(){ vP=position; vWN=normalize(mat3(modelMatrix)*normal); vec4 w=modelMatrix*vec4(position,1.0); vWP=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`,
	fragmentShader: GLSL_NHIEU + `uniform float uT; varying vec3 vP; varying vec3 vWN; varying vec3 vWP;
	void main(){
		vec3 p=normalize(vP);
		float w=fbm(p*2.1+vec3(0.0,uT*0.045,uT*0.03));
		float n=fbm(p*3.4+w*1.8+vec3(uT*0.07,-uT*0.05,uT*0.06));
		float g=snoise(p*26.0+vec3(uT*0.55))*0.5+0.5;
		float v=clamp(n*0.95+0.44,0.0,1.0)*0.8+g*0.2;
		vec3 c1=vec3(0.42,0.03,0.0), c2=vec3(1.0,0.28,0.02), c3=vec3(1.0,0.66,0.18), c4=vec3(1.0,0.96,0.8);
		vec3 col=mix(c1,c2,smoothstep(0.18,0.5,v)); col=mix(col,c3,smoothstep(0.52,0.78,v)); col=mix(col,c4,smoothstep(0.86,1.0,v));
		float vet=smoothstep(0.62,0.72,snoise(p*2.6+vec3(4.1,uT*0.01,1.7))); col*=1.0-vet*0.7;
		float mu=clamp(dot(normalize(vWN),normalize(cameraPosition-vWP)),0.0,1.0);
		col*=0.5+0.5*pow(mu,0.45); col+=vec3(1.0,0.38,0.06)*pow(1.0-mu,2.5)*0.9;
		gl_FragColor=vec4(col*1.35,1.0);
	}`
});
const vatQuangMien = () => new THREE.ShaderMaterial({ // lửa phun quanh mặt trời (mặt phẳng luôn quay về camera)
	uniforms: { uT: { value: 0 }, uR: { value: 0.2 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
	vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0); }`,
	fragmentShader: GLSL_NHIEU + `uniform float uT; uniform float uR; varying vec2 vUv;
	void main(){
		vec2 p=vUv*2.0-1.0; float r=length(p); vec2 d2=p/max(r,1e-4); float d=max(r-uR,0.0);
		float lua=fbm(vec3(d2*2.6, d*7.0-uT*0.5)+vec3(0.0,0.0,uT*0.05))*0.5+0.5;
		float luoi=smoothstep(0.0,0.55,lua-d*3.4);
		float hao=exp(-d*9.0)*0.85+exp(-d*2.6)*0.22;
		vec3 col=(vec3(1.0,0.5,0.12)*hao+vec3(1.0,0.36,0.05)*luoi*1.3)*0.75;
		float a=clamp(hao+luoi,0.0,1.0)*smoothstep(1.0,0.55,r);
		gl_FragColor=vec4(col*a,a);
	}`
});
const vatKhiQuyen = (mau, manh) => new THREE.ShaderMaterial({ // quầng khí quyển, sáng phía mặt trời
	uniforms: { uMau: { value: new THREE.Color(mau) }, uManh: { value: manh }, uMT: { value: new THREE.Vector3() } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
	vertexShader: `varying vec3 vWN; varying vec3 vWP; void main(){ vWN=normalize(mat3(modelMatrix)*normal); vec4 w=modelMatrix*vec4(position,1.0); vWP=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`,
	fragmentShader: `uniform vec3 uMau; uniform float uManh; uniform vec3 uMT; varying vec3 vWN; varying vec3 vWP;
	void main(){ vec3 v=normalize(cameraPosition-vWP); float f=dot(normalize(vWN),v);
		float i=smoothstep(0.0,0.4,f)*(1.0-smoothstep(0.36,0.62,f));
		float l=0.12+0.88*smoothstep(-0.35,0.55,dot(normalize(vWN),normalize(uMT-vWP)));
		gl_FragColor=vec4(uMau*i*l*uManh,1.0); }`
});
const vatVanh = (tex, R) => new THREE.ShaderMaterial({ // vành: dải màu + bóng của hành tinh đổ lên vành
	uniforms: { uTex: { value: tex }, uC: { value: new THREE.Vector3() }, uR: { value: R }, uSun: { value: new THREE.Vector3() } },
	transparent: true, depthWrite: false, side: THREE.DoubleSide,
	vertexShader: `attribute float aR; varying float vR; varying vec3 vWP; void main(){ vR=aR; vec4 w=modelMatrix*vec4(position,1.0); vWP=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`,
	fragmentShader: `uniform sampler2D uTex; uniform vec3 uC; uniform float uR; uniform vec3 uSun; varying float vR; varying vec3 vWP;
	void main(){ vec4 b=texture2D(uTex,vec2(vR,0.5)); vec3 s=normalize(uSun-vWP); vec3 oc=vWP-uC; float bb=dot(oc,s); float cc=dot(oc,oc)-uR*uR; float dd=bb*bb-cc;
		float bong=(bb<0.0)?smoothstep(-uR*0.3,uR*0.3,dd):0.0;
		gl_FragColor=vec4(b.rgb*(1.15-bong*0.92),b.a*0.92); }`
});

/* ================= ĐÁ THIÊN THẠCH (khối 3D lồi lõm, có hố) ================= */
function hinhDa(seed, chiTiet) {
	const N = taoNhieu(seed); let g = new THREE.IcosahedronGeometry(1, chiTiet); g.deleteAttribute("normal"); g.deleteAttribute("uv"); if (mergeVertices) g = mergeVertices(g);
	const p = g.attributes.position, mau = new Float32Array(p.count * 3), v = new THREE.Vector3(), k = [0.8 + (seed % 7) * 0.05, 0.62 + (seed % 5) * 0.06, 0.75];
	for (let i = 0; i < p.count; i++) {
		v.fromBufferAttribute(p, i).normalize();
		const n = fbm(N, v.x * 1.4, v.y * 1.4, v.z * 1.4, 4) * 0.55, ho = Math.max(0, -N(v.x * 3.2 + 9, v.y * 3.2, v.z * 3.2) - 0.25) * 0.5;
		const r = 1 + n - ho; p.setXYZ(i, v.x * r * k[0], v.y * r * k[1], v.z * r * k[2]);
		const s = 0.42 + n * 0.5 - ho * 0.6 + (N(v.x * 9, v.y * 9, v.z * 9)) * 0.08; mau.set([s * 1.0, s * 0.9, s * 0.82], i * 3);
	}
	g.setAttribute("color", new THREE.BufferAttribute(mau, 3)); g.computeVertexNormals(); return g;
}

/* ================= DỮ LIỆU CẢNH ================= */
const CONG_THUC = ["e^{i\\pi}+1=0", "\\int_a^b f(x)\\,dx=F(b)-F(a)", "\\sum_{n=1}^{\\infty}\\frac{1}{n^2}=\\frac{\\pi^2}{6}", "f'(x)=\\lim_{h\\to 0}\\frac{f(x+h)-f(x)}{h}",
	"a^2+b^2=c^2", "\\binom{n}{k}=\\frac{n!}{k!\\,(n-k)!}", "\\sin^2x+\\cos^2x=1", "x=\\frac{-b\\pm\\sqrt{b^2-4ac}}{2a}", "\\lim_{n\\to\\infty}\\left(1+\\frac{1}{n}\\right)^{n}=e",
	"\\log_a(xy)=\\log_a x+\\log_a y", "\\overrightarrow{AB}+\\overrightarrow{BC}=\\overrightarrow{AC}", "\\pi", "\\infty", "\\nabla", "\\varphi", "\\mathbb{R}", "\\sum", "\\int", "\\Delta"];
const DS_HT = [
	{ lop: "10", R: 2.4, quy: 18, toc: 0.12, tq: 0.22, nghieng: 0.41, mau: "#38e1ff", khi: "#6fd8ff", ten: "Hành tinh Băng Lam", goc: 0.6, quyDoc: 13 },
	{ lop: "11", R: 3.6, quy: 29, toc: 0.075, tq: 0.38, nghieng: 0.27, mau: "#b18cff", khi: "#c3a6ff", ten: "Hành tinh Khí Tím", goc: 2.7, quyDoc: 20.5, vanh: [1.45, 2.35, [178, 150, 240], 7] },
	{ lop: "12", R: 4.2, quy: 50, toc: 0.045, tq: 0.16, nghieng: 0.5, mau: "#ff6fae", khi: "#ff7fb8", ten: "Hành tinh Dung Nham", goc: 4.6, quyDoc: 30, vanh: [1.5, 2.1, [255, 140, 180], 23] }
];
const R_MT = 6.5;

export async function taoThienHa(o) {
	THREE = await import(CDN_THREE);
	const khung = o.khung, lopNhan = o.nhan, giam = !!o.giam;
	const yeu = (navigator.hardwareConcurrency || 4) <= 2 || (navigator.deviceMemory || 4) <= 2;
	const dienThoai = (window.matchMedia && matchMedia("(pointer: coarse)").matches) || Math.min(innerWidth, innerHeight) < 600;
	CL = yeu ? 0.45 : dienThoai ? 0.62 : 1;

	/* hậu kỳ bloom + gộp đỉnh (cần importmap); lỗi thì bỏ qua, cảnh vẫn chạy */
	let PP = null;
	try { ({ mergeVertices } = await import("three/addons/utils/BufferGeometryUtils.js")); } catch (e) { mergeVertices = null; }
	if (!yeu) {
		try {
			const [a, b, c, d] = await Promise.all([import("three/addons/postprocessing/EffectComposer.js"), import("three/addons/postprocessing/RenderPass.js"),
				import("three/addons/postprocessing/UnrealBloomPass.js"), import("three/addons/postprocessing/OutputPass.js")]);
			PP = { EffectComposer: a.EffectComposer, RenderPass: b.RenderPass, UnrealBloomPass: c.UnrealBloomPass, OutputPass: d.OutputPass };
		} catch (e) { console.warn("Bản đồ 3D: không tải được bloom, chạy bản thường.", e); }
	}
	try { await Promise.race([document.fonts.load("900 100px 'Exo 2'"), new Promise(r => setTimeout(r, 1500))]); } catch (e) { }

	/* ---------- trình vẽ, cảnh, camera ---------- */
	let renderer;
	try { renderer = new THREE.WebGLRenderer({ antialias: !yeu, powerPreference: "high-performance" }); }
	catch (e) { throw new Error("WebGL không khởi tạo được"); }
	renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, yeu ? 1 : dienThoai ? 1.5 : 2));
	renderer.outputColorSpace = THREE.SRGBColorSpace;
	renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 0.95;
	renderer.setClearColor(0x04060f, 1);
	const canvas = renderer.domElement;
	canvas.className = "th3dCanvas";
	canvas.setAttribute("aria-label", "Bản đồ thiên hà 3D: kéo để xoay, chạm hành tinh để hạ cánh");
	khung.appendChild(canvas);
	const lopCT = document.createElement("div"); lopCT.className = "thCT"; khung.appendChild(lopCT);
	canvas.addEventListener("webglcontextlost", e => { e.preventDefault(); dung(); o.loi && o.loi(new Error("Mất ngữ cảnh WebGL")); });

	const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(40, 1, 0.1, 3000); scene.add(cam);
	let composer = null, bloom = null;
	if (PP) {
		try {
			composer = new PP.EffectComposer(renderer); composer.addPass(new PP.RenderPass(scene, cam));
			bloom = new PP.UnrealBloomPass(new THREE.Vector2(256, 256), 0.62, 0.55, 0.86); composer.addPass(bloom); composer.addPass(new PP.OutputPass());
		} catch (e) { console.warn("Bản đồ 3D: bloom lỗi, chạy bản thường.", e); composer = null; bloom = null; }
	}

	/* ---------- nền: Ngân Hà + sao ---------- */
	await nhuong();
	const nen = new THREE.Mesh(new THREE.SphereGeometry(1500, 48, 24), new THREE.MeshBasicMaterial({ map: kcTinhVan(), side: THREE.BackSide, transparent: true, opacity: 0.4, depthWrite: false, fog: false }));
	nen.rotation.set(0.4, 0.2, 0.3); scene.add(nen);
	{
		const n = yeu ? 2200 : 5200, p = new Float32Array(n * 3), c = new Float32Array(n * 3), m = new THREE.Color();
		for (let i = 0; i < n; i++) { const u = Math.random() * 2 - 1, t = Math.random() * 6.283, r = 700 + Math.random() * 600, s = Math.sqrt(1 - u * u); p.set([r * s * Math.cos(t), r * u, r * s * Math.sin(t)], i * 3); m.setHSL(0.55 + Math.random() * 0.15 - (Math.random() < 0.15 ? 0.5 : 0), 0.5, 0.65 + Math.random() * 0.35); c.set([m.r, m.g, m.b], i * 3); }
		const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(p, 3)); g.setAttribute("color", new THREE.BufferAttribute(c, 3));
		scene.add(new THREE.Points(g, new THREE.PointsMaterial({ size: 2.2, sizeAttenuation: false, vertexColors: true, map: texDom("rgba(255,255,255,.9)"), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })));
	}
	scene.add(new THREE.AmbientLight(0x2a3560, 0.5));

	/* ---------- MẶT TRỜI: cầu plasma + lửa phun + quầng ---------- */
	const viTriMT = new THREE.Vector3();
	scene.add(new THREE.PointLight(0xfff1dc, 3.4, 0, 0));
	const matTroi = new THREE.Mesh(new THREE.SphereGeometry(R_MT, dienThoai ? 64 : 96, dienThoai ? 48 : 64), vatMatTroi()); scene.add(matTroi);
	const quangMien = new THREE.Mesh(new THREE.PlaneGeometry(36, 36), vatQuangMien()); quangMien.material.uniforms.uR.value = R_MT / 18; scene.add(quangMien);
	const haoMT = new THREE.Sprite(new THREE.SpriteMaterial({ map: texDom("rgba(255,150,50,.85)"), transparent: true, opacity: 0.2, blending: THREE.AdditiveBlending, depthWrite: false })); haoMT.scale.setScalar(44); scene.add(haoMT);

	/* ---------- HÀNH TINH ---------- */
	await nhuong(); const kc10 = kcBang();
	await nhuong(); const kc11 = kcKhi();
	await nhuong(); const kc12 = kcLava();
	await nhuong();
	const KC = { "10": kc10, "11": kc11, "12": kc12 };
	const geoHit = new THREE.SphereGeometry(1, 12, 8), vatHit = new THREE.MeshBasicMaterial({ visible: false });
	const HT = DS_HT.map(h0 => {
		const h = { ...h0, soi: 0, co: true, dsTram: [] };
		h.nhom = new THREE.Group(); scene.add(h.nhom);
		h.truc = new THREE.Group(); h.truc.rotation.z = h.nghieng; h.nhom.add(h.truc);
		const kc = KC[h.lop], vat = new THREE.MeshStandardMaterial({ map: kc.map, roughness: h.lop === "11" ? 0.85 : 0.7, metalness: 0.0 });
		if (kc.bump) { vat.bumpMap = kc.bump; vat.bumpScale = 3; }
		if (kc.emi) { vat.emissiveMap = kc.emi; vat.emissive = new THREE.Color(1, 1, 1); vat.emissiveIntensity = 1.4; }
		else vat.emissive = new THREE.Color(h.mau);
		h.vat = vat; h.mesh = new THREE.Mesh(new THREE.SphereGeometry(h.R, dienThoai ? 64 : 96, dienThoai ? 48 : 64), vat); h.truc.add(h.mesh);
		if (kc.may) { h.may = new THREE.Mesh(new THREE.SphereGeometry(h.R * 1.015, dienThoai ? 64 : 96, dienThoai ? 48 : 64), new THREE.MeshStandardMaterial({ map: kc.may, transparent: true, depthWrite: false, roughness: 1 })); h.truc.add(h.may); }
		h.khi = new THREE.Mesh(new THREE.SphereGeometry(h.R * 1.16, 64, 48), vatKhiQuyen(h.khi, 1.25)); h.nhom.add(h.khi);
		if (h.vanh) {
			const [a, b, mau, seed] = h.vanh, g = new THREE.RingGeometry(h.R * a, h.R * b, 160, 1), p = g.attributes.position, ar = new Float32Array(p.count);
			for (let k = 0; k < p.count; k++) ar[k] = (Math.hypot(p.getX(k), p.getY(k)) - h.R * a) / (h.R * (b - a));
			g.setAttribute("aR", new THREE.BufferAttribute(ar, 1));
			h.vanhM = new THREE.Mesh(g, vatVanh(kcVanh(mau, seed), h.R)); h.vanhM.rotation.x = -Math.PI / 2; h.truc.add(h.vanhM);
		}
		// số 10/11/12: luôn vẽ trên cùng (không bị bề mặt, vành, mây che)
		h.so = new THREE.Sprite(new THREE.SpriteMaterial({ map: texSo(h.lop, h.mau), transparent: true, depthWrite: false, depthTest: false, opacity: 1 })); h.so.renderOrder = 50; h.so.scale.setScalar(h.R); scene.add(h.so);
		h.sang = new THREE.Sprite(new THREE.SpriteMaterial({ map: texDom(h.mau), transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false })); h.sang.scale.setScalar(h.R * 6); h.nhom.add(h.sang);
		// quỹ đạo = vệt sáng mờ dần phía sau hành tinh
		const n = 90, p = new Float32Array(n * 3), cl = new Float32Array(n * 3), m = new THREE.Color(h.mau);
		for (let k = 0; k < n; k++) { const a = Math.pow(1 - k / (n - 1), 2.2) * 0.75; cl.set([m.r * a, m.g * a, m.b * a], k * 3); }
		const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(p, 3)); g.setAttribute("color", new THREE.BufferAttribute(cl, 3));
		h.vet = new THREE.Line(g, new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); h.vet.frustumCulled = false; scene.add(h.vet);
		h.hit = new THREE.Mesh(geoHit, vatHit); h.hit.scale.setScalar(h.R * 1.9); h.hit.userData.ht = h; h.nhom.add(h.hit);
		h.tram = new THREE.Group(); h.tram.rotation.x = 0.28; h.nhom.add(h.tram);
		// nhãn HTML dưới hành tinh (bấm được, đọc được bằng trình đọc màn hình)
		const bt = document.createElement("button"); bt.type = "button"; bt.className = "nhanHT"; bt.style.setProperty("--m", h.mau);
		bt.innerHTML = "<small></small><b></b><i></i>"; bt.querySelector("small").textContent = h.ten.toUpperCase(); bt.querySelector("b").textContent = "Lớp " + h.lop;
		bt.addEventListener("click", () => bamHT(h)); bt.addEventListener("mouseenter", () => (nhanTren = h)); bt.addEventListener("mouseleave", () => (nhanTren = null));
		lopNhan.appendChild(bt); h.nhan = bt;
		return h;
	});

	/* ---------- VÀNH ĐAI THIÊN THẠCH (giữa Lớp 11 và 12) + ĐÁ LỚN TIỀN CẢNH ---------- */
	await nhuong();
	const vatDa = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.96, metalness: 0.04, color: 0xb8a89a });
	const daiDa = new THREE.Group(); scene.add(daiDa); const dsDa = [];
	const soDa = yeu ? 60 : dienThoai ? 110 : 170;
	[hinhDa(3, 1), hinhDa(8, 1), hinhDa(15, 2)].forEach(g => {
		const im = new THREE.InstancedMesh(g, vatDa, soDa); daiDa.add(im);
		for (let k = 0; k < soDa; k++) {
			const a = Math.random() * 6.283, r = 35 + Math.random() * 8 + (Math.random() < 0.15 ? (Math.random() - 0.5) * 6 : 0), s = Math.pow(Math.random(), 3) * 0.55 + 0.1;
			dsDa.push({ im, k, a, r, y: (Math.random() + Math.random() - 1) * 1.2, s, q: new THREE.Euler(Math.random() * 6, Math.random() * 6, Math.random() * 6), w: (Math.random() - 0.5) * 1.2 });
		}
	});
	const daLon = [];
	[[-30, -12, -52, 4.2, 41], [27, 14, -62, 2.4, 57], [19, -15, -44, 1.3, 63], [-14, 15, -70, 1.6, 71]].forEach(([x, y, z, s, seed], i) => {
		if (yeu && i > 1) return;
		const m = new THREE.Mesh(hinhDa(seed, dienThoai ? 3 : 4), vatDa); m.scale.setScalar(s); m.position.set(x, y, z); cam.add(m);
		daLon.push({ m, x, y, z, w: new THREE.Vector3(Math.random() - 0.5, Math.random() - 0.5, Math.random() - 0.5).multiplyScalar(0.25), p: Math.random() * 6 });
	});

	/* ---------- CÔNG THỨC TOÁN TRÔI Ở NỀN (KaTeX; công thức lỗi bị loại, không hiện chữ lệnh) ---------- */
	const dsCT = [];
	if (window.katex) CONG_THUC.forEach((tex, i) => {
		const el = document.createElement("div"); el.className = "thCTi" + (tex.length < 10 ? " to" : "");
		try { window.katex.render(tex, el, { throwOnError: true, displayMode: false }); } catch (e) { return; }
		lopCT.appendChild(el);
		const t = (i * 2.399963) % 6.283, y = ((i * 0.618) % 1) * 0.9 - 0.35;
		dsCT.push({ el, v: new THREE.Vector3(Math.cos(t) * Math.sqrt(1 - y * y), y, Math.sin(t) * Math.sqrt(1 - y * y)).multiplyScalar(260) });
	});

	/* ---------- VỆ TINH LỤC GIÁC (chương) quanh hành tinh đang hạ cánh ---------- */
	const geoTram = new THREE.CylinderGeometry(0.55, 0.55, 0.28, 6);
	const MAU_TRAM = { xong: "#35f0a6", mo: "#38e1ff", khoa: "#4a5578" };
	const vatTram = {}; Object.entries(MAU_TRAM).forEach(([k, m]) => { vatTram[k] = new THREE.MeshStandardMaterial({ color: m, emissive: m, emissiveIntensity: k === "khoa" ? 0.28 : 0.9, roughness: 0.3, metalness: 0.5 }); });
	let DL = {}, dangHT = null, soiTram = -1, nhanTren = null;
	const trangThai = c => (c.xong ? "xong" : c.moKhoa ? "mo" : "khoa");
	function xoaTram(h) {
		h.dsTram.forEach(t => t.nhan.remove()); h.dsTram = [];
		while (h.tram.children.length) h.tram.remove(h.tram.children[0]);
	}
	function dungTram(h) {
		xoaTram(h);
		const ds = (DL[h.lop] && DL[h.lop].chuong) || [], n1 = Math.min(ds.length, 8), n2 = ds.length - n1;
		const rDau = h.R * (h.vanh ? h.vanh[1] + 0.55 : 2.2);
		ds.forEach((c, i) => {
			const vong = i < 8 ? 0 : 1, so = vong ? n2 : n1, j = vong ? i - 8 : i, a = (j / so) * 6.283 + vong * 0.4;
			const rr = rDau + vong * 1.9, tt = trangThai(c);
			const g = new THREE.Group(); g.position.set(Math.cos(a) * rr, Math.sin(a * 2) * 0.3, Math.sin(a) * rr);
			const m = new THREE.Mesh(geoTram, vatTram[tt]); m.rotation.x = 0.5; g.add(m); g.scale.setScalar(Math.max(0.7, h.R / 4)); // vệ tinh to nhỏ theo cỡ hành tinh
			if (tt !== "khoa") g.add(anhSang(MAU_TRAM[tt], 2.6, 0.5));
			const hit = new THREE.Mesh(geoHit, vatHit); hit.scale.setScalar(1.05); hit.userData.tram = i; g.add(hit);
			h.tram.add(g);
			const b = document.createElement("button"); b.type = "button"; b.className = "nhanTram " + tt; b.textContent = i + 1; b.title = c.ten + (tt === "khoa" ? " (đang khoá)" : "");
			b.setAttribute("aria-label", "Hệ sao " + (i + 1) + ": " + c.ten + (tt === "khoa" ? ", đang khoá" : ""));
			b.addEventListener("click", () => bamTram(h, i)); b.addEventListener("mouseenter", () => soi(i)); b.addEventListener("mouseleave", () => soi(-1));
			lopNhan.appendChild(b);
			h.dsTram.push({ g, m, hit, nhan: b, c });
		});
	}
	function anhSang(mau, co, mo) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: texDom(mau), transparent: true, opacity: mo, blending: THREE.AdditiveBlending, depthWrite: false })); s.scale.setScalar(co); return s; }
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

	/* ---------- camera quỹ đạo tự viết ---------- */
	let W = 1, H = 1, doc = false, kR = 1, kS = 1; // màn dọc: thu quỹ đạo, phóng to hành tinh (kR), thu mặt trời (kS) để cả hệ lọt khung
	const st = { theta: 0.25, phi: 1.12, r: 90, tg: new THREE.Vector3() }, muc = { theta: 0.25, phi: 1.12, r: 90, tg: new THREE.Vector3() };
	let lx = 0, ly = 0, mlx = 0, mly = 0, lanCham = -1e9;
	const rTong = () => { const nua = Math.atan(Math.tan(20 * Math.PI / 180) * W / H); return Math.min(230, Math.max(70, (doc ? 30 + 4.2 * kR : 55) / Math.tan(nua) * 0.92)); };
	const phiTong = () => (doc ? 0.62 : 1.12); // màn dọc: nhìn chếch từ trên xuống để quỹ đạo dùng cả chiều cao
	const gioiHanR = () => (dangHT ? [dangHT.R * kR * 5, dangHT.R * kR * 20] : [45, 260]);
	function datLech() {
		if (!dangHT) { mlx = mly = 0; return; }
		const rong = W > 760; mlx = rong ? Math.min(200, W * 0.17) : 0; mly = rong ? 0 : H * 0.23;
	}
	function tapTrung(lop) {
		const h = HT.find(x => x.lop === lop); if (!h) return;
		if (dangHT && dangHT !== h) xoaTram(dangHT);
		dangHT = h; dungTram(h);
		// camera đứng giữa mặt trời và hành tinh: hành tinh sáng mặt trước, không bị chói
		let th = Math.atan2(-Math.cos(h.goc), -Math.sin(h.goc)) + 0.55;
		while (th - st.theta > Math.PI) th -= 6.283185; while (th - st.theta < -Math.PI) th += 6.283185;
		muc.theta = th;
		const hep = W <= 760; muc.r = h.R * kR * (doc ? 21 : hep ? 13 : 9); muc.phi = doc ? 0.85 : hep ? 1.2 : 1.12;
		HT.forEach(x => (x.nhan.hidden = true)); datLech();
		o.am && o.am("chon"); o.khiTapTrung && o.khiTapTrung(lop);
	}
	function toanCanh() {
		if (dangHT) xoaTram(dangHT);
		dangHT = null; muc.tg.set(0, 0, 0); muc.r = rTong(); muc.phi = phiTong(); datLech();
		HT.forEach(x => (x.nhan.hidden = false));
		o.khiTapTrung && o.khiTapTrung(null);
	}

	/* ---------- chạm / kéo / thu phóng / rê chuột ---------- */
	const ray = new THREE.Raycaster(), ndc = new THREE.Vector2(), ngon = new Map();
	let keo = null, khoangCu = 0, chuotTren = null;
	function trungVao(x, y) {
		const r = canvas.getBoundingClientRect(); ndc.set((x - r.left) / r.width * 2 - 1, -((y - r.top) / r.height) * 2 + 1);
		ray.setFromCamera(ndc, cam);
		if (dangHT) { const k = ray.intersectObjects(dangHT.dsTram.map(t => t.hit), false)[0]; if (k) return { tram: k.object.userData.tram }; }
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
		if (!p) {
			if (e.pointerType !== "mouse") return;
			const t = trungVao(e.clientX, e.clientY); canvas.style.cursor = t ? "pointer" : "grab";
			chuotTren = t && t.ht && !dangHT ? t.ht : null; if (dangHT) soiTram = t && t.tram != null ? t.tram : -1; return;
		}
		const dx = e.clientX - p.x, dy = e.clientY - p.y; p.x = e.clientX; p.y = e.clientY;
		if (ngon.size === 2) {
			const [a, b] = [...ngon.values()], d = Math.hypot(a.x - b.x, a.y - b.y);
			if (khoangCu > 0) { const [lo, hi] = gioiHanR(); muc.r = Math.min(hi, Math.max(lo, muc.r * khoangCu / d)); }
			khoangCu = d; return;
		}
		if (keo) { keo.dx += Math.abs(dx) + Math.abs(dy); muc.theta -= dx * 0.006; muc.phi = Math.min(1.45, Math.max(0.35, muc.phi - dy * 0.004)); canvas.style.cursor = "grabbing"; }
		lanCham = performance.now();
	});
	canvas.addEventListener("pointerleave", () => { chuotTren = null; });
	const tha = e => {
		if (!ngon.has(e.pointerId)) return; ngon.delete(e.pointerId);
		if (keo && keo.dx < 8 && e.type === "pointerup") {
			const t = trungVao(e.clientX, e.clientY);
			if (t && t.tram != null) bamTram(dangHT, t.tram); else if (t && t.ht) bamHT(t.ht);
		}
		if (!ngon.size) keo = null;
	};
	canvas.addEventListener("pointerup", tha); canvas.addEventListener("pointercancel", tha);
	canvas.addEventListener("wheel", e => { e.preventDefault(); const [lo, hi] = gioiHanR(); muc.r = Math.min(hi, Math.max(lo, muc.r * (1 + Math.sign(e.deltaY) * 0.08))); lanCham = performance.now(); }, { passive: false });

	/* ---------- nhãn HTML bám theo vật thể ---------- */
	const v = new THREE.Vector3(), v2 = new THREE.Vector3(), vc = new THREE.Vector3();
	function dat(el, x, y) { el.style.transform = "translate(" + Math.round(x) + "px," + Math.round(y) + "px) translate(-50%,-50%)"; }
	function veNhan() {
		if (!dangHT) HT.forEach(h => {
			v.copy(h.nhom.position); v.y -= h.R * kR * 1.5; v.project(cam);
			const an = v.z > 1 || !h.so.visible; h.nhan.style.visibility = an ? "hidden" : "visible";
			if (!an) dat(h.nhan, (v.x + 1) / 2 * W, (1 - v.y) / 2 * H + 24);
		});
		else {
			const dP = cam.position.distanceTo(dangHT.nhom.position);
			dangHT.dsTram.forEach((t, i) => {
				t.g.getWorldPosition(v); const sau = cam.position.distanceTo(v) > dP + dangHT.R * 0.35;
				vc.copy(v).project(cam);
				t.nhan.style.visibility = sau || vc.z > 1 ? "hidden" : "visible";
				t.nhan.classList.toggle("soi", i === soiTram);
				if (!sau) dat(t.nhan, (vc.x + 1) / 2 * W, (1 - vc.y) / 2 * H - 24);
			});
		}
		dsCT.forEach(c => {
			vc.copy(c.v).project(cam);
			if (vc.z > 1 || Math.abs(vc.x) > 1.2 || Math.abs(vc.y) > 1.2) { c.el.style.opacity = 0; return; }
			c.el.style.opacity = ""; c.el.style.transform = "translate(" + Math.round((vc.x + 1) / 2 * W) + "px," + Math.round((1 - vc.y) / 2 * H) + "px) translate(-50%,-50%)";
		});
	}

	/* ---------- vòng lặp ---------- */
	let raf = 0, tTruoc = 0, tg = 0;
	const m4 = new THREE.Matrix4(), qq = new THREE.Quaternion(), sc = new THREE.Vector3(), ps = new THREE.Vector3();
	function khungHinh(t) {
		raf = requestAnimationFrame(khungHinh);
		const dt = Math.min(0.05, Math.max(0, (t - tTruoc) / 1000)); tTruoc = t; tg += giam ? dt * 0.25 : dt;
		const tren = dangHT ? null : (chuotTren || nhanTren);
		if (!giam && !dangHT && !keo && t - lanCham > 4000) muc.theta += dt * 0.02;

		matTroi.material.uniforms.uT.value = tg; quangMien.material.uniforms.uT.value = tg; quangMien.quaternion.copy(cam.quaternion);
		if (!giam) matTroi.rotation.y += dt * 0.06;
		matTroi.visible = quangMien.visible = haoMT.visible = !dangHT; // hạ cánh: mặt trời ở sau lưng camera, chỉ giữ ánh sáng

		HT.forEach(h => {
			h.soi += ((h === tren ? 1 : 0) - h.soi) * Math.min(1, dt * 6);
			if (!giam && !dangHT && h !== tren) h.goc += h.toc * dt;
			const q = doc ? h.quyDoc : h.quy; h.nhom.position.set(Math.cos(h.goc) * q, 0, Math.sin(h.goc) * q);
			const vp = h.vet.geometry.attributes.position, dai = 1.1 + h.soi * 0.6;
			for (let k = 0; k < vp.count; k++) { const a = h.goc - k / (vp.count - 1) * dai; vp.setXYZ(k, Math.cos(a) * q, 0, Math.sin(a) * q); }
			vp.needsUpdate = true; h.vet.visible = !dangHT;
			if (!giam) { h.mesh.rotation.y += h.tq * dt; if (h.may) h.may.rotation.y += h.tq * 1.35 * dt; h.tram.rotation.y += dt * 0.1; }
			h.khi.material.uniforms.uManh.value = 1.25 + h.soi * 1.6; h.khi.material.uniforms.uMT.value.copy(viTriMT); h.sang.material.opacity = h.soi * 0.55;
			if (h.vat.emissiveMap) h.vat.emissiveIntensity = h.co ? 0.85 + Math.sin(tg * 2) * 0.2 : 0.15; else h.vat.emissiveIntensity = h.soi * 0.18;
			if (h.vanhM) { h.vanhM.material.uniforms.uC.value.copy(h.nhom.position); h.vanhM.material.uniforms.uR.value = h.R * kR; h.vanhM.material.uniforms.uSun.value.copy(viTriMT); }
			// số nổi trên mặt hành tinh hướng về camera; ẩn khi cả hành tinh khuất sau mặt trời
			v.copy(cam.position).sub(h.nhom.position).normalize().multiplyScalar(h.R * kR * 1.04); h.so.position.copy(h.nhom.position).add(v);
			const dC = cam.position.distanceTo(h.nhom.position), hu = v.copy(h.nhom.position).sub(cam.position).normalize(), tS = hu.dot(v2.copy(viTriMT).sub(cam.position));
			const kcS = v2.copy(cam.position).addScaledVector(hu, tS).distanceTo(viTriMT); h.so.visible = !(tS > 0 && tS < dC && kcS < R_MT * kS * 1.05);
			const an = !!dangHT && h !== dangHT; h.nhom.visible = !an; if (an) h.so.visible = false; // hạ cánh: chỉ còn hành tinh đang chọn
			h.dsTram.forEach((tr, i) => { const s = i === soiTram ? 1.5 : 1; tr.m.scale.lerp(v.set(s, s, s), 0.2); if (!giam) tr.m.rotation.y += dt * 1.2; });
		});
		vatTram.mo.emissiveIntensity = giam ? 0.9 : 0.75 + Math.sin(tg * 4) * 0.35; // vệ tinh đang mở nhấp nháy

		daiDa.visible = !dangHT; // hạ cánh: ẩn vành đai để vệ tinh chương không bị đá che
		if (dsDa.length && !dangHT) {
			if (!giam) daiDa.rotation.y += dt * 0.012;
			const dirty = new Set();
			dsDa.forEach(d => { if (!giam) { d.q.x += d.w * dt; d.q.y += d.w * 0.7 * dt; } qq.setFromEuler(d.q); const rd = doc ? 23.5 + (d.r - 35) * 0.5 : d.r; ps.set(Math.cos(d.a) * rd, d.y, Math.sin(d.a) * rd); sc.setScalar(d.s); m4.compose(ps, qq, sc); d.im.setMatrixAt(d.k, m4); dirty.add(d.im); });
			dirty.forEach(im => (im.instanceMatrix.needsUpdate = true));
		}
		daLon.forEach(d => { if (!giam) { d.m.rotation.x += d.w.x * dt; d.m.rotation.y += d.w.y * dt; } d.m.position.set(d.x + Math.sin(tg * 0.15 + d.p) * 1.5, d.y + Math.cos(tg * 0.12 + d.p) * 1.0, d.z); d.m.visible = !dangHT; });

		if (dangHT) muc.tg.copy(dangHT.nhom.position);
		const k = giam ? 1 : 1 - Math.exp(-dt * 4);
		st.theta += (muc.theta - st.theta) * k; st.phi += (muc.phi - st.phi) * k; st.r += (muc.r - st.r) * k; st.tg.lerp(muc.tg, k);
		lx += (mlx - lx) * k; ly += (mly - ly) * k;
		cam.position.set(st.tg.x + st.r * Math.sin(st.phi) * Math.sin(st.theta), st.tg.y + st.r * Math.cos(st.phi), st.tg.z + st.r * Math.sin(st.phi) * Math.cos(st.theta));
		cam.lookAt(st.tg);
		cam.setViewOffset(W, H, lx, ly, W, H);
		if (bloom) bloom.strength += ((dangHT ? 0.42 : 0.62) - bloom.strength) * k;
		if (composer) composer.render(); else renderer.render(scene, cam);
		veNhan();
	}
	function coKichThuoc() {
		W = Math.max(1, khung.clientWidth); H = Math.max(1, khung.clientHeight);
		doc = W / H < 0.8; kR = doc ? 1.3 : 1; kS = doc ? 0.8 : 1;
		matTroi.scale.setScalar(kS); quangMien.scale.setScalar(kS); haoMT.scale.setScalar(44 * kS);
		HT.forEach(h => { h.nhom.scale.setScalar(kR); h.so.scale.setScalar(h.R * kR); });
		renderer.setSize(W, H, false); if (composer) composer.setSize(W, H); cam.aspect = W / H; cam.updateProjectionMatrix();
		if (!dangHT) { muc.r = rTong(); muc.phi = phiTong(); } datLech();
	}
	const ro = new ResizeObserver(coKichThuoc); ro.observe(khung); coKichThuoc();
	st.r = muc.r * 1.6; st.phi = muc.phi; // mở màn: bay từ xa vào

	function chay() { if (raf) return; coKichThuoc(); tTruoc = performance.now(); raf = requestAnimationFrame(khungHinh); if (!dangHT) muc.r = rTong(); }
	function dung() { if (raf) cancelAnimationFrame(raf); raf = 0; }
	let tamDung = false;
	document.addEventListener("visibilitychange", () => { if (document.hidden) { tamDung = !!raf; dung(); } else if (tamDung) { tamDung = false; chay(); } });

	/* ---------- dữ liệu ---------- */
	function capNhat(ds) {
		DL = {}; (ds || []).forEach(d => (DL[d.lop] = d));
		HT.forEach(h => {
			const d = DL[h.lop], co = !!(d && d.co); h.co = co;
			h.nhan.classList.toggle("khoa", !co);
			h.nhan.querySelector("i").textContent = co ? (d.chuong ? d.chuong.length + " hệ sao · " : "") + d.x + "/" + d.t + " trạm" : "Chưa có nội dung";
			h.vat.color.set(co ? 0xffffff : 0x5d6278); h.so.material.opacity = co ? 1 : 0.45;
		});
		if (dangHT) dungTram(dangHT);
	}
	function huy() {
		dung(); ro.disconnect(); if (composer) composer.dispose && composer.dispose(); renderer.dispose(); canvas.remove(); lopCT.remove();
		HT.forEach(h => { xoaTram(h); h.nhan.remove(); });
	}

	return { capNhat, chay, dung, tapTrung, toanCanh, soi, huy, dangTapTrung: () => (dangHT ? dangHT.lop : null) };
}
