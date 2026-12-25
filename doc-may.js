/* KMath — Bộ đọc trên máy (không cần khoá API, không gửi đề ra ngoài).
   Trang web cắt khối / hình trên ảnh trang, máy của người dùng chạy llama-server (cài bằng bo-doc/cai-bo-doc.bat) để đọc chữ và công thức.
   KM_DOC_MAY.pdfSangLatex(bytes, tuyChon) trả đúng định dạng của bộ luật: { tex, anh, canhBao, soTrang, trangChuaDoc }. */
(function (g) {
	"use strict";
	const GOC = "http://127.0.0.1:8766", CO_GPU = "kmath-gpu", CO_CPU = "kmath-cpu", DPI = 200;
/* ---- cắt khối, chỉnh khung hình ---- */
const L = (() => {
// Doc anh PGM, tach khoi chu / hinh, ghi PNG. Node thuan, khong thu vien ngoai.
// cat vung; xoa: danh sach o can to trang (hinh nam xen trong vung chu)
function cat(a, x0, y0, x1, y1, xoa, le = 0) {
	x0 = Math.max(0, x0); y0 = Math.max(0, y0); x1 = Math.min(a.w, x1); y1 = Math.min(a.h, y1);
	const w = x1 - x0, h = y1 - y0, W = w + 2 * le, H = h + 2 * le, d = new Uint8Array(W * H).fill(255);
	for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) d[(y + le) * W + x + le] = a.d[(y + y0) * a.w + x + x0];
	for (const o of xoa || []) for (let y = Math.max(o.y0, y0); y < Math.min(o.y1, y1); y++) for (let x = Math.max(o.x0, x0); x < Math.min(o.x1, x1); x++) d[(y - y0 + le) * W + x - x0 + le] = 255;
	return { w: W, h: H, d };
}
// thanh phan lien thong (8 huong) tren anh nhi phan
function lienThong(a, nguong = 150) {
	const { w, h, d } = a, nh = new Int32Array(w * h).fill(-1), ds = [], st = new Int32Array(w * h);
	for (let s = 0; s < w * h; s++) {
		if (nh[s] >= 0 || d[s] >= nguong) continue;
		let n = 0, x0 = w, x1 = 0, y0 = h, y1 = 0, dt = 0; const id = ds.length; st[n++] = s; nh[s] = id;
		while (n) {
			const p = st[--n], x = p % w, y = (p - x) / w; dt++;
			if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y;
			for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const X = x + i, Y = y + j; if (X < 0 || Y < 0 || X >= w || Y >= h) continue; const q = Y * w + X; if (nh[q] < 0 && d[q] < nguong) { nh[q] = id; st[n++] = q; } }
		}
		ds.push({ x0, y0, x1: x1 + 1, y1: y1 + 1, dt });
	}
	return ds;
}
const giao = (a, b, k = 0) => a.x0 - k < b.x1 && b.x0 - k < a.x1 && a.y0 - k < b.y1 && b.y0 - k < a.y1;
const gop = (a, b) => ({ x0: Math.min(a.x0, b.x0), y0: Math.min(a.y0, b.y0), x1: Math.max(a.x1, b.x1), y1: Math.max(a.y1, b.y1) });
function gopHet(ds, k) { let doi = true; while (doi) { doi = false; for (let i = 0; i < ds.length && !doi; i++) for (let j = i + 1; j < ds.length; j++) if (giao(ds[i], ds[j], k)) { ds[i] = gop(ds[i], ds[j]); ds.splice(j, 1); doi = true; break; } } return ds; }
// Dai chan trang trang tri (vach ngang dai + logo + chu) o sat day trang: xoa truoc khi cat khoi, khong de no nuot dong chu cuoi
function boChan(a, nguong = 208) {
	const chayDai = y => { let m = 0, n = 0; for (let x = 0; x <= a.w; x++) { if (x < a.w && a.d[y * a.w + x] < nguong) n++; else { if (n > a.w * .12) m += n; n = 0; } } return m; }; // tong cac doan vach dai (vach co the bi logo cat doi)
	const day = lienThong(a, nguong).filter(c => c.x1 - c.x0 > a.w * .6 && c.y0 > a.h * .89 && c.y1 - c.y0 < a.h * .09); if (!day.length) return a;
	const c = day.sort((p, q) => q.y1 - p.y1)[0]; /* dai duoi cung; khong lay nham gach duoi cua tieu de phan */ const h = []; for (let y = c.y0; y < c.y1; y++) if (chayDai(y) > a.w * .55) h.push(y);
	if (!h.length) return a; let nhom = 1; for (let i = 1; i < h.length; i++) if (h[i] - h[i - 1] > 12) nhom++; if (nhom > 2) return a; // tu 3 vach dai tro len: la bang that, giu nguyen
	const v = h[0], d = new Uint8Array(a.d), st = []; for (let x = c.x0; x < c.x1; x++) if (d[v * a.w + x] < 235) st.push(v * a.w + x); // phan logo nho len tren vach: chi xoa net dinh lien voi vach
	const tren = Math.max(0, v - Math.round(a.h * .03)); while (st.length) { const p = st.pop(); if (d[p] === 255) continue; d[p] = 255; const x = p % a.w, y = (p - x) / a.w; for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const X = x + i, Y = y + j; if (X < 0 || X >= a.w || Y < tren || Y > v) continue; const q = Y * a.w + X; if (d[q] < 235) st.push(q); } }
	d.fill(255, v * a.w); // logo rong ruot: xoa not net roi nam giua khung logo phia tren vach
	const lg = c.y0 < v - 3 ? (() => { let x0 = a.w, x1 = 0; for (let y = c.y0; y < v - 2; y++) for (let x = c.x0; x < c.x1; x++) if (a.d[y * a.w + x] !== d[y * a.w + x]) { if (x < x0) x0 = x; if (x > x1) x1 = x; } return x1 > x0 && x1 - x0 < a.w * .12 ? [x0, x1] : null; })() : null; if (lg) for (let y = c.y0; y < v; y++) d.fill(255, y * a.w + lg[0], y * a.w + lg[1] + 1);
	return { w: a.w, h: a.h, d, coChan: true };
}
function tachKhoi(a, soDong = 5) {
	a = boChan(a);	const tp = lienThong(a).filter(c => c.dt >= 8), rong = c => c.x1 - c.x0, cao = c => c.y1 - c.y0;
	const laKe = c => rong(c) > a.w * .45 && cao(c) < 14 && (c.y1 < a.h * .12 || c.y0 > a.h * .88);   // ke dau / chan trang
	const ke = tp.filter(laKe);
	// tim hinh tren nguong sang hon de bat net mo (bang bien thien, do thi nhat)
	const kin = c => rong(c) > a.w * .6 && cao(c) < a.h * .075 && cao(c) > 20 && c.dt > rong(c) * cao(c) * .4; // dai tieu de phan to kin: khong phai hinh, khong duoc keo chu gan do vao
	const t208 = lienThong(a, 208), vungKin = t208.filter(kin);
	const tm = t208.filter(c => c.dt >= 14 && !laKe(c) && !kin(c));
	const hat = tm.filter(c => (rong(c) > 95 && cao(c) > 60) || (rong(c) > 380 && cao(c) < 16) || (cao(c) > 100 && rong(c) < 9) || (rong(c) > 60 && cao(c) > 22 && c.dt < rong(c) * 7 && rong(c) < 400 && c.dt / (rong(c) * cao(c)) < .16));
	// cum chu: cac net nho noi tiep nhau tren mot dong
	const nho = tp.filter(c => !ke.includes(c) && cao(c) < 62 && rong(c) < 95).sort((p, q) => p.x0 - q.x0), cum = [];
	for (const c of nho) { const k = cum.find(k => c.x0 - k.x1 < 24 && c.y0 < k.y1 && c.y1 > k.y0 && Math.max(k.y1, c.y1) - Math.min(k.y0, c.y0) < 80); if (k) Object.assign(k, gop(k, c)); else cum.push({ ...c }); }
	const gachPS = tp.filter(g => !ke.includes(g) && rong(g) >= 16 && cao(g) <= 7 && rong(g) > 3 * cao(g) && rong(g) < 700);
	const chuDai = cum.filter(k => rong(k) > 175);
	let hinh = gopHet(hat.map(c => ({ x0: c.x0, y0: c.y0, x1: c.x1, y1: c.y1 })), 34);
	hinh = hinh.filter(h => rong(h) > 95 && cao(h) > 60);
	// cat bot phan khung de len dong chu dai o mep tren / duoi
	const tranh = h => { for (const k of chuDai) { if (!giao(h, k)) continue; const trong = (Math.min(h.x1, k.x1) - Math.max(h.x0, k.x0)) / rong(k); if (trong > .92 && k.y0 > h.y0 + 25 && k.y1 < h.y1 - 25) continue; const g = (k.y0 + k.y1) / 2; if (g < h.y0 + cao(h) * .2) h.y0 = Math.max(h.y0, k.y1 + 1); else if (g > h.y1 - cao(h) * .2) h.y1 = Math.min(h.y1, k.y0 - 1); else if ((k.x0 + k.x1) / 2 < h.x0) h.x0 = Math.max(h.x0, k.x1 + 2); } return h; };
	hinh = hinh.map(h => tranh({ ...h }));
	// nhan truc / ten dinh / so trong bang: cum ngan sat hinh, khong nam tren hang chu cua de bai
	for (let v = 0; v < 2; v++) hinh = hinh.map(h => { let r = { ...h }; for (const k of cum) {
		if (rong(k) > 175 || !giao(h, k, v ? 12 : 26)) continue;
		if (k.x0 >= r.x0 && k.x1 <= r.x1 && k.y0 >= r.y0 && k.y1 <= r.y1) continue;
		if (gachPS.some(g => g.x0 < k.x1 && g.x1 > k.x0 && (g.y0 >= h.y1 || g.y1 <= h.y0) && Math.min(Math.abs(g.y0 - k.y1), Math.abs(k.y0 - g.y1)) <= (g.x0 <= k.x0 + 4 && g.x1 >= k.x1 - 4 ? 36 : 16) && chuDai.some(z => z.x0 < a.w * .2 && z.y0 - 20 < g.y1 && z.y1 + 20 > g.y0 && !(z.x0 >= h.x0 && z.x1 <= h.x1)))) continue; // tu / mau so cua dong chu ke hinh
		const g = (k.y0 + k.y1) / 2, ngoai = g < h.y0 || g > h.y1;
		if (ngoai && cum.some(z => z !== k && z.y0 < k.y1 - 6 && z.y1 > k.y0 + 6 && (rong(z) > 175 || z.x1 < h.x0 - 40))) continue;
		if (!ngoai && cum.some(z => z !== k && z.y0 < k.y1 - 6 && z.y1 > k.y0 + 6 && z.x1 < k.x0 && k.x0 - z.x1 < 45 && rong(z) > 175)) continue;
		r = gop(r, k);
	} return r; });
	hinh = gopHet(hinh, 2).map(h => tranh({ x0: Math.max(0, h.x0 - 5), y0: Math.max(0, h.y0 - 5), x1: Math.min(a.w, h.x1 + 5), y1: Math.min(a.h, h.y1 + 5) }));
	// dong chu: chieu ngang cac thanh phan khong thuoc hinh
	const chu = tp.filter(c => !ke.includes(c) && !kin(c) && !hinh.some(h => (c.x0 + c.x1) / 2 > h.x0 && (c.x0 + c.x1) / 2 < h.x1 && (c.y0 + c.y1) / 2 > h.y0 && (c.y0 + c.y1) / 2 < h.y1));
	const hang = new Uint8Array(a.h); for (const c of chu) if (c.dt >= 20 && !vungKin.some(h => c.x0 >= h.x0 && c.x1 <= h.x1 && c.y0 >= h.y0 && c.y1 <= h.y1)) for (let y = c.y0; y < c.y1; y++) hang[y] = 1;
	// gach phan so va dau tich phan / ngoac cao: giu lien tu so, mau so, can tren, can duoi trong cung mot dong
	for (const g of chu) { const gach = rong(g) >= 16 && cao(g) <= 7 && rong(g) > 3 * cao(g) && rong(g) < 700, cot = cao(g) > 38 && rong(g) < 34; if (!gach && !cot) continue; const k = gach ? 16 : 12;
		for (const c of chu) { if (c === g || c.dt < 12 || cao(c) < 8 || c.x1 < g.x0 - (cot ? 10 : 0) || c.x0 > g.x1 + (cot ? 22 : 0)) continue; if (c.y0 >= g.y1 - 2 && c.y0 - g.y1 <= k) for (let y = g.y0; y < c.y1; y++) hang[y] = 1; else if (c.y1 <= g.y0 + 2 && g.y0 - c.y1 <= k) for (let y = c.y0; y < g.y1; y++) hang[y] = 1; } }
	let dong = []; for (let y = 0; y < a.h; y++) if (hang[y]) { let e = y; while (e < a.h && hang[e]) e++; dong.push({ y0: y, y1: e }); y = e; }
	dong = dong.filter(l => l.y1 - l.y0 >= 6).map(l => { const cs = chu.filter(c => c.y0 < l.y1 && c.y1 > l.y0); return { y0: Math.min(l.y0, ...cs.map(c => c.y0)), y1: Math.max(l.y1, ...cs.map(c => c.y1)), x0: Math.min(...cs.map(c => c.x0)), x1: Math.max(...cs.map(c => c.x1)), n: cs.length }; });
	// dau tach roi dong (dau thanh, dau cham): gop vao dong ke
	for (let i = 0; i < dong.length; i++) if (dong[i].y1 - dong[i].y0 < 16 && dong.length > 1) { const t = i ? dong[i].y0 - dong[i - 1].y1 : 1e9, s = i + 1 < dong.length ? dong[i + 1].y0 - dong[i].y1 : 1e9, j = t < s ? i - 1 : i + 1; if (Math.min(t, s) < 22) { dong[j] = { ...gop(dong[j], dong[i]), n: dong[j].n + dong[i].n }; dong.splice(i--, 1); } else if (dong[i].n < 3) dong.splice(i--, 1); }
	// dau / chan trang nam ngoai duong ke
	const kt = ke.filter(k => k.y1 < a.h * .12).map(k => k.y1), kd = a.coChan ? [] : ke.filter(k => k.y0 > a.h * .88).map(k => k.y0);
	const T = kt.length ? Math.max(...kt) : 0, D = kd.length ? Math.min(...kd) : a.h;
	dong = dong.filter(l => l.y1 > T && l.y0 < D && (l.y0 + l.y1) / 2 > T && (l.y0 + l.y1) / 2 < D);
	// gop toi da soDong dong; ngat khi co hinh chen ngang giua hai dong
	const khoi = []; for (const l of dong) { const k = khoi[khoi.length - 1], chen = k && hinh.concat(vungKin).some(h => (h.y0 + h.y1) / 2 > k.y1 && (h.y0 + h.y1) / 2 < l.y0); if (k && k.so < soDong && !chen) Object.assign(k, gop(k, l), { so: k.so + 1 }); else khoi.push({ ...l, so: 1 }); }
	const dam = h => { let n = 0, m = 0; for (let y = h.y0; y < h.y1; y += 2) for (let x = h.x0; x < h.x1; x += 2) { m++; if (a.d[y * a.w + x] < 200) n++; } return n / m; };
	const dai = h => rong(h) > a.w * .75 && cao(h) < a.h * .075 && dam(h) > .4; // dai trang tri to kin (tieu de phan); bang that phan lon la nen trang
	return { hinh: hinh.filter(h => !dai(h)), khoi, dong: dong.length };
}
return { cat, tachKhoi };
})();
const mep = (() => {
// chinh khung hinh: net bi khung cat ngang -> mo khung theo net; nhan nho sat canh vua mo -> lay luon; chu cua doan van lan vao mep -> got bo
const NG=150;
function cumLT(im){const W=im.w,H=im.h,id=new Int32Array(W*H),C=[null],st=[];for(let i=0;i<W*H;i++){if(id[i]||im.d[i]>=NG)continue;const k=C.length,c={x0:W,x1:0,y0:H,y1:0,n:0};C.push(c);id[i]=k;st.push(i);while(st.length){const p=st.pop(),x=p%W,y=(p-x)/W;c.n++;if(x<c.x0)c.x0=x;if(x>c.x1)c.x1=x;if(y<c.y0)c.y0=y;if(y>c.y1)c.y1=y;for(let e=-1;e<=1;e++)for(let f=-1;f<=1;f++){const u=x+e,w=y+f;if(u<0||w<0||u>=W||w>=H)continue;const q=w*W+u;if(!id[q]&&im.d[q]<NG){id[q]=k;st.push(q);}}}}return C.slice(1).filter(c=>c.n>=6);}
return (im,hinh)=>{if(!hinh.length)return hinh;const C=cumLT(im),lon=c=>Math.max(c.x1-c.x0,c.y1-c.y0)>=60;
return hinh.map((h,k)=>{const q={x0:h.x0,y0:h.y0,x1:h.x1,y1:h.y1},khac=hinh.filter((_,i)=>i!==k),mo=new Set();const cham=(c,b)=>c.x0<=b.x1&&c.x1>=b.x0&&c.y0<=b.y1&&c.y1>=b.y0;
for(let v=0;v<6;v++){let doi=false;for(const c of C){if(!lon(c)||!cham(c,q))continue;if(c.x1-c.x0>im.w*.7&&c.y1-c.y0<12)continue;/* ke ngang trang */if(khac.some(b=>cham(c,b)&&!cham(b,q)))continue;for(const [e,s] of [["x0",-1],["y0",-1],["x1",1],["y1",1]]){const d=(c[e]-q[e])*s;if(d>3&&d<500){q[e]=c[e]+3*s;mo.add(e);doi=true;}}}
 // nhan nho sat canh da mo
 for(const e of mo){const doc=e[0]==="y",dau=e[1]==="1"?1:-1;const v2=C.filter(c=>{if(lon(c)||c.n<12||Math.max(c.x1-c.x0,c.y1-c.y0)>45)return false;const xa=dau>0?(doc?c.y0-q.y1:c.x0-q.x1):(doc?q.y0-c.y1:q.x0-c.x1);if(xa<-45||xa>20)return false;if((doc?(c.y1-q.y1)*(dau>0)+(q.y0-c.y0)*(dau<0):(c.x1-q.x1)*(dau>0)+(q.x0-c.x0)*(dau<0))<=0)return false;return doc?c.x0>=q.x0-2&&c.x1<=q.x1+2:c.y0>=q.y0-2&&c.y1<=q.y1+2;});
  if(v2.length&&v2.length<=8)for(const c of v2){q.x0=Math.min(q.x0,c.x0-3);q.x1=Math.max(q.x1,c.x1+3);q.y0=Math.min(q.y0,c.y0-3);q.y1=Math.max(q.y1,c.y1+3);doi=true;}}
 if(!doi)break;}
// nhan nho bi canh khung cat ngang (phan lon nam trong): lay tron
{const t=C.filter(c=>!lon(c)&&c.n>=12&&c.x0>=q.x0&&c.x1<=q.x1&&c.y0<q.y0&&q.y0-c.y0<=18&&c.y1>=q.y0),d=C.filter(c=>!lon(c)&&c.n>=12&&c.x0>=q.x0&&c.x1<=q.x1&&c.y1>q.y1&&c.y1-q.y1<=18&&q.y1-c.y0>=c.y1-q.y1);
if(t.length&&t.length<=4)q.y0=Math.min(...t.map(c=>c.y0))-3;const v=C.filter(c=>!lon(c)&&c.x0>=q.x0-20&&c.x1<=q.x1+20&&c.y1>q.y1&&c.y0<=q.y1&&q.y1-c.y0<c.y1-q.y1&&q.y1-c.y0<=14);
if(v.length>=2){const y=Math.min(...v.map(c=>c.y0))-2;if(!C.some(c=>c.n>=12&&!v.includes(c)&&cham(c,q)&&c.y1>y&&c.y0<y))q.y1=y;}else if(d.length&&d.length<=4)q.y1=Math.max(...d.map(c=>c.y1))+3;}
// got chu doan van o mep trai / phai: cac cum nho sat mep, ngay ngoai mep (<=14px, cung hang) con chu
let got=false;for(const s of [-1,1]){const bien=s<0?h.x0:h.x1,sat=C.filter(c=>!lon(c)&&c.y0>=q.y0&&c.y1<=q.y1&&(s<0?c.x0<=q.x0+45&&c.x1>=q.x0-2&&c.x1<=q.x0+60:c.x1>=q.x1-45&&c.x0<=q.x1+2&&c.x0>=q.x1-60)&&c.n>=12);if(sat.length<3)continue;const noi=sat.filter(c=>C.some(o=>o!==c&&!lon(o)&&o.n>=12&&Math.min(o.y1,c.y1)-Math.max(o.y0,c.y0)>4&&(s<0?o.x1<c.x0+2&&c.x0-o.x1<=16&&o.x0<q.x0:o.x0>c.x1-2&&o.x0-c.x1<=16&&o.x1>q.x1)));if(noi.length<3||noi.length<.5*sat.length)continue;const m=s<0?Math.max(...noi.map(c=>c.x1))+3:Math.min(...noi.map(c=>c.x0))-3;const net=C.some(c=>lon(c)&&cham(c,q)&&(s<0?c.x0<m-3:c.x1>m+3));if(!net){q[s<0?"x0":"x1"]=m;got=true;}}
for(const e of ["x0","y0"])q[e]=Math.max(0,q[e]);q.x1=Math.min(im.w-1,q.x1);q.y1=Math.min(im.h-1,q.y1);return{...h,...q,mo:[...mo],got};});};
})();
function thu(a,s){const w=Math.round(a.w*s),h=Math.round(a.h*s),d=new Uint8Array(w*h);for(let y=0;y<h;y++){const y0=y/s,y1=Math.min(a.h,(y+1)/s);for(let x=0;x<w;x++){const x0=x/s,x1=Math.min(a.w,(x+1)/s);let t=0,n=0;for(let j=Math.floor(y0);j<y1;j++){const wy=Math.min(j+1,y1)-Math.max(j,y0);for(let i=Math.floor(x0);i<x1;i++){const q=wy*(Math.min(i+1,x1)-Math.max(i,x0));t+=q*a.d[j*a.w+i];n+=q;}}d[y*w+x]=Math.round(t/n);}}return{w,h,d};}
const lap=s=>{const t=s.slice(-900),m=/([\s\S]{1,70}?)\1{12,}$/.exec(t);return!!m&&(/[\p{L}\d]/u.test(m[1])?m[0].length>=80:m[0].length>=400);};
/* ---- hậu xử lí chữ và ghép đề ex_test ---- */
const sua1 = (() => {
// Sua bang luat (khong AI): chi nhung cum toan pho thong khong the hieu cach khac, va dau ; trong toa do / khoang.
const CUM = [
	[/v[eẹéè]c?[ct][ -]?t?[oơ]r?(?![\p{L}])/giu, m => /^[vV][eẹéè]c/.test(m) ? (m[0] === "V" ? "Vectơ" : "vectơ") : m], [/vực tơ/g, "vectơ"], [/chi phương/g, "chỉ phương"], [/pháp tuyển/g, "pháp tuyến"],
	[/v[ưu][oơô]ng g[óo]c/g, "vuông góc"], [/hình v[ưu][oơô]ng/g, "hình vuông"], [/(mét) v[ưu]ơng/g, "$1 vuông"], [/tr[ựu]c (?=\$?\\?\(?O|t[oọ]a|to[aạ]|hoành|tung|đối xứng)/g, "trục "], [/đường th[aắă]ng/g, "đường thẳng"], [/Đường th[aắă]ng/g, "Đường thẳng"], [/đoạn th[aắă]ng/g, "đoạn thẳng"], [/mặt ph[aắăâ]ng/g, "mặt phẳng"], [/hình ph[aắăâ]ng/g, "hình phẳng"],
	[/bi[eêểế]n c[ốổôồ](?![\p{L}])/gu, "biến cố"], [/Bi[eêểế]n c[ốổôồ](?![\p{L}])/gu, "Biến cố"], [/xác su[áâạấ]t/g, "xác suất"], [/Xác su[áâạấ]t/g, "Xác suất"], [/bình đ[ẳăâ]ng(?= \$?\d| c[óo])/g, "bình đựng"], [/ngẫu nhi[eê]n/g, "ngẫu nhiên"], [/thí nghiệm/g, "thí nghiệm"],
	[/[Tt]h[ií] sinh/g, m => m[0] + "hí sinh"], [/l[aà]m tr[oôòỏ]n/g, "làm tròn"], [/k[eêế]t qu[aảà](?![\p{L}])/gu, "kết quả"], [/hàm s[oôốổ](?![\p{L}])/gu, "hàm số"], [/đồ th[iịì](?![\p{L}])/gu, "đồ thị"], [/[đĐ][óô] thị hàm/g, m => m[0] + "ồ thị hàm"], [/hình v[êeè](?![\p{L}])/gu, "hình vẽ"], [/diễn tích/g, "diện tích"], [/hình chữ nh[aấâ]t/g, "hình chữ nhật"], [/[Tt]i số/g, m => m[0] + "ỉ số"], [/[Tt]i l[ệê]/g, m => m[0] + "ỉ lệ"], [/bi (đò|dỏ|đo)(?![\p{L}])/gu, "bi đỏ"], [/quả bóng r[oôộ](?![\p{L}])/gu, "quả bóng rổ"], [/b[ềê] nước/g, "bể nước"], [/học sinh gi[ớơ]i/g, "học sinh giỏi"], [/đi[eêểẻ]m gi[ớơ]i/g, "điểm giỏi"], [/quăng đường/g, "quãng đường"], [/thứ t[ưựứ](?= (đến|kể|là giây))/g, "thứ t"], [/h[oôòồ] [Hh]ấp/g, "hô hấp"], [/c[aăâ]m bi[eêểế]n/g, "cảm biến"], [/cám biến/g, "cảm biến"]
];
// $(a,b;c)$ -> $(a;b;c)$ : dung 2 hoac 3 thanh phan, co it nhat mot dau ; hoac dung ba so nguyen
const so = "\\s*[-+]?(?:\\\\infty\\s*|\\\\frac\\{[^{}]*\\}\\{[^{}]*\\}|\\d*\\\\sqrt\\{[^{}]*\\}|\\d+|[a-z](?:_\\{?\\w\\}?)?)\\s*";
const BA = new RegExp(`\\((${so})[,;](${so})[,;](${so})\\)`, "g"), VC = new RegExp(`([(\\[])(${so}),(${so})([)\\]])`, "g");
const cham = (m, a, b, c) => { const d = m.match(/[,;]/g).join(""); if (d === ";;") return m; if (d === ",,") return /^\s*[-+]?\d+\s*$/.test(a) || /[a-z]/.test(a) ? `(${a};${b};${c})` : m; /* mot dau phay giua hai so tran: co the la so thap phan (-13,4;0) nen de nguyen */ const [x, y] = d === ",;" ? [a, b] : [b, c]; return /\d\s*$/.test(x) && /^\s*\d/.test(y) ? m : `(${a};${b};${c})`; };
const TOADO = /Oxyz|mặt phẳng|mặt cầu|\([^()]*;[^()]*;[^()]*\)/, BA3 = /\((\s*-?\d+\s*)([,;])(\s*-?\d+\s*)([,;])(\s*-?\d+\s*)\)/g;
const toaDo = s => { const n = (s.match(BA3) || []).length; return TOADO.test(s) || n > 1 ? s.replace(BA3, (m, a, p, b, q, c) => p === q && p === ";" ? m : `(${a};${b};${c})`) : s; };
const BD = "(?:\\\\\\(|\\$)?";
const kyHieu = s => s.replace(/\\(?:overline|bar)\s*\{?\s*([uvnabkij])(_\{?\d\}?)?\s*\}?(?=\s*(?:[=(,)$]|\\[,)]))/g, (m, a, b) => `\\vec{${a}}${b || ""}`).replace(/(?<![\p{L}\\{])[ũúû]\s*(?==\s*\()/gu, "\\vec{u}").replace(/(đường thẳng|Đường thẳng) (?:để|dễ|đề|dư|dế)(?![\p{L}])/gu, "$1 $d$").replace(/(giá trị (?:nào )?của|tham số|số thực|số nguyên(?: dương)?) (?:mụ|mũ|mở|mô|mỏ|mờ)(?![\p{L}])/gu, "$1 $m$").replace(/thời điểm (?:tư|tỉ|tờ|tủ|tổ|tố|từ)(?= (?:giây|giờ|năm|phút|ngày|tháng|là|được|tính|\())/g, "thời điểm $t$").replace(/(sau|Sau|trong|thời gian) (?:tư|tỉ|tờ|tủ|tố|tở)(?= (?:giây|giờ|năm|phút|ngày|tháng|\())/g, "$1 $t$").replace(/(liên tục trên|xác định trên|đạo hàm trên|biến trên) (?:ủ|ả|ⅱ|Ⅱ|პ|Შ|შ|R|IR)(?=[\s.,;]|$)/gm, "$1 $\\mathbb{R}$");
return s => { s = kyHieu(toaDo(s)); for (const [r, t] of CUM) s = s.replace(r, t); return s.replace(BA, cham).replace(VC, (m, o, a, b, d) => /infty/.test(a + b) ? `${o}${a};${b}${d}` : m).replace(/(?<![\d.,])(\d{1,3})\.(\d+)(?=\s*(?:\\\)|\$|$|[;)]))/gm, (m, a, b, o, S) => /\^/.test(S.slice(o + m.length, o + m.length + 2)) ? m : a + "," + b).replace(/\\nu\(t\)/g, "v(t)").replace(/trên \$?\\?\(?[ⅡⅱᲨშ]\\?\)?\$?/g, "trên $\\mathbb{R}$").replace(/∝/g, "α").replace(/ᵀ\s*,\s*ᵢ\s*,\s*ᵣ(\s*,\s*ᵣ)?/g, "$\\vec{i},\\vec{j},\\vec{k}$"); };
})();
const candola = (() => {
// Can dau $ tung dong: thu bo tung dau $ hoac them $ cuoi dong, chon cach it "chu Viet trong cong thuc" va "lenh toan ngoai cong thuc" nhat
const dem = s => (s.replace(/\\\$/g, "").match(/\$/g) || []).length;
const VIET = /[À-ỹ]|(?<![\\a-zA-Z])[a-zA-Z]{4,}/g;
function diem(d) { const p = d.split(/(?<!\\)\$/); let k = 0; p.forEach((x, i) => { if (i % 2) { const y = x.replace(/\\(?:text|mathrm|textbf|operatorname)\s*\{[^{}]*\}/g, "").replace(/\\[a-zA-Z]+/g, " "); k += 6 * (y.match(VIET) || []).length; if (!x.trim()) k += 8; if (/^\s*[.,;:]\s*$/.test(x)) k += 8; if (/[;,.]\s*$/.test(x)) k += 1; } else { k += 4 * (x.match(/\\[a-zA-Z]+|[\^_]/g) || []).length + 1.5 * (x.match(/[=<>+]/g) || []).length; } }); return k; }
return s => s.split("\n").map(d => {
	const q = d.replace(/\\[()]/g, "$"); if (dem(q) % 2 === 0) return d;
	const vt = []; for (let i = 0; i < q.length; i++) if (q[i] === "$" && q[i - 1] !== "\\") vt.push(i);
	const ung = vt.map(i => q.slice(0, i) + q.slice(i + 1)); ung.push(q.replace(/\s*([.;,]?)\s*$/, "$$$1")); // bo mot dau, hoac them dau dong o cuoi
	const cham = /[.;,]?\s+(?=[A-D]\.\s|[a-d]\)\s)/g; let m; while ((m = cham.exec(q))) ung.push(q.slice(0, m.index) + "$" + q.slice(m.index)); // hoac dong truoc nhan phuong an
	for (const m of q.matchAll(/\s(?=[a-zà-ỹđ]*[à-ỹđ][a-zà-ỹđ]*(?:\s|$))/g)) ung.push(q.slice(0, m.index) + "$" + q.slice(m.index)); // hoac dong truoc mot tieng Viet
	return ung.map((u, i) => [diem(u), i, u]).sort((a, b) => a[0] - b[0] || a[1] - b[1])[0][2];
}).join("\n");
})();
const keochu = (() => {
// chu tieng Viet bi mo hinh nhet vao trong he phuong trinh / bang gia tri -> dua ra ngoai cong thuc, sau he
const VN = /[À-ỹ]/, GIU = /^\s*(?:khi|nếu|với|và|hoặc)?\s*$/i;
const tach = s => { const o = []; let i = 0, m; const R = /\\text\{([^{}]*)\}/g; while ((m = R.exec(s))) { o.push(["t", s.slice(i, m.index)], ["c", m[1]]); i = R.lastIndex; } o.push(["t", s.slice(i)]); return o.map(([l, x]) => l === "c" ? x : x.replace(/\\q?quad/g, " ").trim() ? " $" + x.replace(/\\q?quad/g, " ").trim() + "$ " : " ").join("").replace(/\s+/g, " ").replace(/\$([.,;])\$/g, "$1").trim(); };
return t => t.replace(/(\$\$?|\\\[)((?:(?!\1)[\s\S])*?\\begin\{(cases|array|aligned)\}[\s\S]*?\\end\{\3\}(?:(?!\$|\\\])[\s\S])*)(\$\$?|\\\])/g, (m, a, g, k, b) => {
	let duoi = "", dau = "";
	g = g.replace(/(\\begin\{(?:cases|array|aligned)\}(?:\{[^{}]*\})?)([\s\S]*?)(\\end\{(?:cases|array|aligned)\})/, (_, x, than, y) => x + than.split("\\\\").map(d => {
		// diem cat: \text{…} co tu 2 chu tieng Viet tro len va khong phai dieu kien "khi/neu/voi …"
		const R = /\\text\{([^{}]*)\}/g; let q, v = -1; while ((q = R.exec(d))) if (VN.test(q[1]) && (q[1].match(/\p{L}+/gu) || []).length >= 2 && !/^\s*(khi|nếu|với)\b/i.test(q[1])) { v = q.index; break; }
		if (v < 0) { const w = /(?:\\q?quad|,|\s{2,}|~)\s*\(?\s*[a-z]\s*\\in\s*\\mathbb\{R\}\s*\)?\s*[.,]?\s*$/.exec(d); if (w && !/\\text/.test(d)) v = w.index; }
		if (v <= 0) return d; let c = d.slice(v), r = d.slice(0, v); const p = /(?:\\q?quad\s*|\s)(\(\s*[a-z]\s*\\in\s*\\mathbb\{R\}\s*\))\s*$/.exec(r); if (p) { c = p[1] + " " + c; r = r.slice(0, p.index); }
		duoi += " " + tach(c.replace(/^\s*(?:\\q?quad|,)\s*/, "")); return r.replace(/(?:\\q?quad|\s|,)+$/, " ") + (/\n\s*$/.test(d) ? "\n" : "");
	}).join("\\\\") + y);
	const h = /^\s*\\text\{([^{}]*)\}\s*/.exec(g); if (h && VN.test(h[1])) { dau = h[1].trim() + " "; g = g.slice(h[0].length); }
	return dau + "$" + g.trim().replace(/\s*\n\s*/g, " ") + "$" + (duoi ? " " + duoi.trim() : "");
});
})();
const taoSuaTv = BANG => {
// chon lai dau tieng Viet theo ngu canh (khong AI). Chi doi am tiet cung khung chu cai, khong dong vao cong thuc.
const {u,b,t}=BANG;
const khung=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/đ/g,"d");
const K=new Map();for(const w of Object.keys(u)){if(!/^\p{L}{2,}$/u.test(w))continue;const k=khung(w);if(!K.has(k))K.set(k,[]);K.get(k).push(w);}
const N=Object.values(u).reduce((x,y)=>x+y,0),pu=w=>((u[w]||0)+.05)/N;
const p=(x,y,z)=>{const c3=t[x+" "+y+" "+z]||0,c2=b[x+" "+y]||0,d2=b[y+" "+z]||0,d1=u[y]||0;const a2=(d2+2*pu(z)*50)/(d1+100);return(c3+4*a2)/((c2>=c3?c2:c3)+4);};
const DAU=o=>o.replace(/o([àáảãạ])(?![\p{L}])/gu,(_,a)=>"òóỏõọ"["àáảãạ".indexOf(a)]+"a").replace(/o([èéẻẽẹ])(?![\p{L}])/gu,(_,a)=>"òóỏõọ"["èéẻẽẹ".indexOf(a)]+"e").replace(/u([ỳýỷỹỵ])(?![\p{L}])/gu,(_,a)=>"ùúủũụ"["ỳýỷỹỵ".indexOf(a)]+"y");
const hoa=(g,m)=>g===g.toUpperCase()&&g.length>1?m.toUpperCase():/^\p{Lu}/u.test(g)?m[0].toUpperCase()+m.slice(1):m;
return (s,PHAT=4.5)=>{s=s.normalize("NFC");const R=/\\\([\s\S]*?\\\)|\$[^$]*\$|\\\[[\s\S]*?\\\]|\\[a-zA-Z]+|\p{L}+|\d+|[.,;:?!()]/gu,ds=[];let m;while((m=R.exec(s))){const g=m[0];ds.push({i:m.index,g,w:/^(\\|\$)/.test(g)?"#":DAU(g).toLowerCase(),chu:/^\p{L}{2,}$/u.test(g)});}
 // Viterbi bac hai
 const uv=ds.map(d=>{if(!d.chu||/^[A-Z]{2,}$/.test(d.g)||(PHAT>=9&&!/[^\x00-\x7F]/.test(d.w)))return[d.w];const c=(K.get(khung(d.w))||[]);return c.includes(d.w)?c:[...c,d.w];});let bang=new Map([["<\u0001<",{d:0,v:[]}]]);
 for(let i=0;i<ds.length;i++){const moi=new Map();for(const [k,o] of bang){const [x,y]=k.split("\u0001");for(const z of uv[i]){const d=o.d+Math.log(p(x,y,z))-(z===ds[i].w?0:PHAT),kk=y+"\u0001"+z,c=moi.get(kk);if(!c||d>c.d)moi.set(kk,{d,v:o,z});}}const top=[...moi].sort((a,b)=>b[1].d-a[1].d).slice(0,24);bang=new Map(top);}
 let o=[...bang.values()].sort((a,b)=>b.d-a.d)[0];const kq=[];while(o&&o.z!==undefined){kq.push(o.z);o=o.v;}kq.reverse();
	 // giu chu goc khi ngu canh ben phai khong noi gi (het dong, so, cong thuc, phuong an) ma chu goc di voi chu truoc la binh thuong
	 if(PHAT>=9)ds.forEach((d,i)=>{if(!d.chu||kq[i]===d.w)return;const n=ds[i+1],het=!n||!n.chu||/\n/.test(s.slice(d.i+d.g.length,n.i)),tr=i&&!/\n/.test(s.slice(ds[i-1].i,d.i))?ds[i-1].w:null;if(het&&tr&&(b[tr+" "+d.w]||0)>=3)kq[i]=d.w;});let r="",c=0;ds.forEach((d,i)=>{r+=s.slice(c,d.i)+(d.chu&&kq[i]!==d.w?hoa(d.g,kq[i]):d.g);c=d.i+d.g.length;});return r+s.slice(c);};
};
const trangDe = (() => {
// chuan bi ket qua doc NGUYEN TRANG (LightOnOCR) cho bo ghep de: bo dau/chan trang lap lai, markdown, doi nhan [HINHn] -> @@HINH tep@@
return (tep, de) => {
	const khoa = s => s.replace(/[#*_`]/g, "").replace(/\d+/g, "0").replace(/\s+/g, " ").trim().toLowerCase(), rong = d => /^\s*(?:[-_*]{3,})?\s*$/.test(d);
	const tr = tep.filter(j => j.khoi.length).map(j => ({ j, d: j.khoi[0].chu.replace(/<!--[\s\S]*?-->/g, "").replace(/!\[[^\]]*\]\([^)]*\)/g, "").split("\n").filter(d => !rong(d)) }));
	const tran = s => s.normalize("NFD").replace(/[\u0300-\u036f]/g, ""), dem = {}; for (const x of tr) for (const k of new Set([...x.d.slice(0, 4), ...x.d.slice(-4)].map(khoa).map(tran))) dem[k] = (dem[k] || 0) + 1;
	const lap = k => (dem[tran(k)] >= Math.max(3, tr.length * .3) || tr.length <= 6 && dem[tran(k)] >= 2 && k.length < 70 && /\p{L}{3}/u.test(k) && !/[=$]|phần|đáp án|điểm|thí sinh/.test(k)) && !/hinh ?0|^(câu|[a-d][.)])/.test(k) || /^\W*(?:[^\d|.;:]{0,60}[-–|]\s*)?(?:trang|page)\s*:?\s*\$?0\s*(?:(?:\/|trên|of)\s*0)?\$?(?:\s*[-–|]\s*[^\d.;:]{0,60})?\W*$/.test(k) || /^\$?\\latex\$? by @\S+$/.test(k), bao = { khoa: [], nhanMat: [], nhanLa: [], nhanCungHang: 0, bang: 0, boDong: Object.keys(dem).filter(lap) };
	for (const { j, d } of tr) {
		while (d.length && lap(khoa(d[0]))) d.shift(); while (d.length && lap(khoa(d[d.length - 1]))) d.pop();
		const cuoi = d.findIndex(x => /^[^\p{L}\d]*H[ẾÊE]T[^\p{L}\d]*$/u.test(x)); if (cuoi >= 0) d.splice(cuoi, 1);
		for (let i = d.length - 1; i >= 0; i--) if (/^[^\p{L}]*(?:(?:Thí|Học) sinh (?:không )?(?:được )?(?:phép )?(?:sử dụng|dùng) tài liệu|(?:Cán bộ coi thi|Giám thị)(?: coi (?:thi|kiểm tra))? không giải thích)[^$]{0,90}$/iu.test(d[i])) d.splice(i, 1);
		let s = d.map(x => x.replace(/^\s*#{1,6}\s*/, "").replace(/^\s*[-*]\s+(?=(?:\*\*)?[A-Da-d][.)])/, "").replace(/^```.*$/, "")).join("\n"); const co = new Set();
		s = s.replace(/(^|\n)[ \t]*(?:\*\*)?[A-ZĐ]{2,5}(?:\*\*)?[ \t]+(?=(?:\*\*)?Câu\s*\d)/g, "$1").replace(/(^|\n)[ \t]*(?:\*\*)?KQ(?:\*\*)?\s*:[^\n]*/g, "$1"); // logo dung truoc nhan cau, o ghi ket qua
		s = s.replace(/(?:\$ ?)?(?:\\?\[ *)?(?:\\(?:text|textbf|mathrm|mathbf)\{\s*)?(?:\*\*)?\[?\s*(?<![A-ZÀ-Ỹ])H[IÌÍl1]NH\s*[_-]?(\d{1,2})(?!\d)\s*\]?(?:\*\*)?(?: *\})?(?: *\\?\])?(?: ?\$)?/g, (m, n) => { n = +n; if (!j.hinh[n - 1] || co.has(n)) { bao.nhanLa.push(j.p + ":" + m); return " "; } co.add(n); return `\n@@HINH ${de}-${j.p}-h${n}.png@@\n`; });
		// nhan nao mo hinh bo sot: biet vi tri "Cau n" tu lop chu PDF thi dat dung cau do; khong thi uoc theo vi tri doc tren trang, uu tien cau co nhac "hinh ve / bang / do thi" ma chua co hinh
		const doanCau = () => { const m = [...s.matchAll(/(?:^|\n)[^\p{L}\n]*Câu\s*(\d+)\s*[.:]/gu)]; return m.map((x, k) => ({ so: x[1], a: x.index, b: k + 1 < m.length ? m[k + 1].index : s.length })); }, datCuoi = (d, n) => { const p = s.slice(d.a, d.b), q = /\n[^\p{L}\n]*(?:A\.|a\))/u.exec(p.slice(1)), v = d.a + (q ? q.index + 1 : p.replace(/\s+$/, "").length); s = s.slice(0, v) + "\n" + n + "\n" + s.slice(v); };
		j.hinh.forEach((h, i) => { if (co.has(i + 1)) return; const ke = j.hinh.findIndex((g, u) => co.has(u + 1) && Math.min(g.y1, h.y1) - Math.max(g.y0, h.y0) > .5 * Math.min(g.y1 - g.y0, h.y1 - h.y0));
			if (ke >= 0) { const n = `@@HINH ${de}-${j.p}-h${ke + 1}.png@@`, x = `@@HINH ${de}-${j.p}-h${i + 1}.png@@`; s = s.replace(n, h.x0 < j.hinh[ke].x0 ? x + "\n" + n : n + "\n" + x); co.add(i + 1); bao.nhanCungHang++; return; }
			bao.nhanMat.push(j.p + ":" + (i + 1)); { const n = `@@HINH ${de}-${j.p}-h${i + 1}.png@@`, D = doanCau(), moc = (j.moc || []).filter(m => m.y < h.y0 + 70 || m.y < (h.y0 + h.y1) / 2 - 20 && h.x0 < 300).pop();
				if (moc) { const d = D.filter(d => d.so === moc.so); if (d.length === 1) { datCuoi(d[0], n); co.add(i + 1); return; } }
				else if (D.length) { const thieu = D.filter(d => { const p = s.slice(d.a, d.b); return /hình (?:vẽ|bên|dưới|sau|minh)|như hình|bảng (?:sau|bên|dưới|biến thiên)|đồ thị như/i.test(p) && !p.includes("@@HINH"); }), con = j.hinh.filter((_, u) => !co.has(u + 1)); if (thieu.length && thieu.length === con.length) { datCuoi(thieu[0], n); co.add(i + 1); return; } } }
				co.add(i + 1); const tong = (j.bo || []).reduce((a, k) => a + (k.x1 - k.x0) * (k.y1 - k.y0), 0) || 1, tren = (j.bo || []).filter(k => k.y0 < h.y0).reduce((a, k) => a + (k.x1 - k.x0) * (k.y1 - k.y0), 0); let v = s.indexOf("\n", Math.floor(s.length * tren / tong)); if (v < 0) v = s.length; s = s.slice(0, v) + `\n@@HINH ${de}-${j.p}-h${i + 1}.png@@\n` + s.slice(v); });
		s = s.replace(/<table[\s\S]*?<\/table>/g, m => { bao.bang++; return " " + [...m.matchAll(/<tr[^>]*>([\s\S]*?)<\/tr>/g)].map(r => [...r[1].matchAll(/<t[hd][^>]*>([\s\S]*?)<\/t[hd]>/g)].map(c => c[1].trim()).join(" ; ")).join(" | ") + " "; });
		// bang dap an o cuoi de: tach rieng, khong de lan vao cau hoi
		{ const DA = /(?:^|\n)[^\p{L}\n]*(?:BẢNG\s+)?ĐÁP\s+ÁN(?:\s+(?:PHẦN|THAM|TRẮC|MÃ|ĐỀ|CHI)[^\n]{0,50})?[^\p{L}\n]*(?=\n|$)/u, that = x => /(?:^|\n)[^\p{L}\n]*Câu\s*\d+[.:][^\n|]{70,}/u.test(x) || (x.match(/(?:^|\n)\s*A\.\s[^\n]+/g) || []).length > 1 || /lời giải|hướng dẫn giải/i.test(x), m = DA.exec(s);
			if (m && !that(s.slice(m.index))) { const l = j.tinKhoa && DA.exec(j.lop || ""); bao.khoa.push(l ? j.lop.slice(l.index) : s.slice(m.index)); s = s.slice(0, m.index); bao.dangKhoa = j.p; }
			else if (!m && bao.dangKhoa === j.p - 1 && !that(s) && !/PHẦN\s+I(?![\p{L}])[^\n]*\n[^\n]*(?:Thí|Học) sinh/u.test(s) && /[ABCDĐS\d]/.test(s)) { bao.khoa[bao.khoa.length - 1] += "\n" + (j.tinKhoa && j.lop || s); s = ""; bao.dangKhoa = j.p; } }
		j.trang = keochu(s);
	}
	return bao;
};
})();
const soatLop = (() => {
// soat chu mo hinh doc voi lop chu san co trong PDF: tu nao doc sai dau / sai mot chu ma hai ben deu khop thi lay theo PDF; dau ngoac cua khoang lay theo PDF
return (chu, lop) => {
	const kq = { s: chu, tin: false, doi: [] }; if (!lop || !chu) return kq; lop = lop.normalize("NFC"); const thuong = s => s.toLowerCase(), tran = s => thuong(s).normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d");
	const che = chu.replace(/\$[^$]*\$|<[^>]*>|\\[a-zA-Z]+|\[HINH\d+\]/g, m => " ".repeat(m.length)), A = [...che.matchAll(/\p{L}+/gu)].map(m => ({ w: m[0].normalize("NFC"), i: m.index, n: m[0].length })), B = lop.match(/\p{L}+/gu) || [];
	const co = new Set(B.map(thuong)), dai = A.filter(a => a.w.length > 1); if (dai.length < 30 || dai.filter(a => co.has(thuong(a.w))).length < .85 * dai.length || (lop.match(/[à-ỹđ]/g) || []).length < 30 || A.length * B.length > 9e6) return kq; kq.tin = true;
	const n = A.length, m = B.length, W = m + 1, D = new Uint16Array((n + 1) * W), a = A.map(x => thuong(x.w)), b = B.map(thuong); for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) D[i * W + j] = a[i] === b[j] ? D[(i + 1) * W + j + 1] + 1 : Math.max(D[(i + 1) * W + j], D[i * W + j + 1]);
	const gan = (x, y) => { if (x === y) return true; if (Math.min(x.length, y.length) < 3 || Math.abs(x.length - y.length) > 1) return false; let i = 0; while (i < x.length && x[i] === y[i]) i++; let u = x.length, v = y.length; while (u > i && v > i && x[u - 1] === y[v - 1]) { u--; v--; } return u - i <= 1 && v - i <= 1; };
	const sua = []; let i = 0, j = 0, p = 0, q = 0; const khe = (i0, i1, j0, j1) => { if (i1 - i0 > 3 || j1 - j0 > 8) return; let k = j0; for (let u = i0; u < i1; u++) { if (A[u].w.length < 2) continue; for (let v = k; v < j1; v++) if (B[v].length > 1 && gan(tran(A[u].w), tran(B[v]))) { sua.push([A[u], B[v]]); k = v + 1; break; } } };
	while (i < n && j < m) { if (a[i] === b[j]) { if (i > p) khe(p, i, q, j); i++; j++; p = i; q = j; } else if (D[(i + 1) * W + j] >= D[i * W + j + 1]) i++; else j++; } if (p < n) khe(p, n, q, m);
	let s = chu; for (const [x, w] of sua.sort((x, y) => y[0].i - x[0].i)) { const c = x.w === x.w.toUpperCase() ? w.toUpperCase() : x.w[0] === x.w[0].toUpperCase() ? w[0].toUpperCase() + w.slice(1) : w; if (c === x.w) continue; s = s.slice(0, x.i) + c + s.slice(x.i + x.n); kq.doi.push(x.w + ">" + c); }
	const g = {}; for (const m of lop.replace(/\s+/g, "").replace(/[−–]/g, "-").matchAll(/([[(])(-?[\d.,]+;-?[\d.,]+)([\])])/g)) { const k = m[2]; g[k] = g[k] === undefined || g[k] === m[1] + m[3] ? m[1] + m[3] : ""; }
	s = s.replace(/([[(])(\s*-?[\d.,]+\s*;\s*-?[\d.,]+\s*)([\])])/g, (m, x, r, y) => { const k = g[r.replace(/\s+/g, "")]; if (!k || k === x + y) return m; kq.doi.push(m + ">" + k[0] + r + k[1]); return k[0] + r + k[1]; });
	kq.s = s; return kq;
};
})();
const chinhCuoi = (() => {
// chinh cuoi code de thi: dau cau sat cong thuc; ten diem bi bo luat dua ve chu thuong ma trong cung cau da la cong thuc; M$_1$; lop 12A; cuc dai / cuc tieu
// nguonTex: ban ma truoc khi qua bo luat (biet "vi tri $M$" von la cong thuc)
return (tex, nguonTex) => {
	const nguon = new Set([...String(nguonTex || "").matchAll(/(\p{L}+) \$([A-Z])\$/gu)].map(m => m[1] + " " + m[2]));
	let r = tex.replace(/(^|[^\p{L}\d$\\])([A-Za-z])\s?\$\s*_\{?(\w)\}?\s*\$/gu, "$1$$$2_{$3}$$").replace(/\b(lớp|khối) \$(\d{1,2})\$([A-Z]\d{0,2})(?![\p{L}\d])/giu, "$1 $2$3").replace(/(\$[^$\n]+\$)[ \t]*(?=(.))/g, (m, a, s) => /[.,;:?!)]/.test(s) ? a : m).replace(/\(\s+(?=\$)/g, "(").replace(/\$\(\s+([^$()]*?)\s*\)\$/g, "$($1)$");
	r = r.replace(/\\begin\{ex\}[\s\S]*?\\end\{ex\}/g, x => { const co = new Set(x.split(/(?<!\\)\$/).filter((_, i) => i % 2).flatMap(m => m.replace(/\\[a-zA-Z]+/g, " ").match(/[A-Z]/g) || [])); return x.split(/((?<!\\)\$[^$]*\$|\\[a-zA-Z]+(?:\[[^\]]*\])?(?:\{[^{}]*\})?)/).map((y, i) => i % 2 ? y : y.replace(/(\p{L}+) ([A-Z])(?![\p{L}\d])[ \t]?(?=([.,;:?!)])?)/gu, (m, a, b, s) => nguon.has(a + " " + b) && co.has(b) ? a + " $" + b + "$" + (s ? "" : /\s$/.test(m) ? " " : "") : m)).join(""); });
	if (/_\{?CT\}?|_\{\\text\{CT/.test(r)) r = r.replace(/_(?:\{\s*C[DĐ]\s*\}|C[DĐ](?![A-Za-z]))/g, "_{\\text{CĐ}}").replace(/_(?:\{\s*CT\s*\}|CT(?![A-Za-z]))/g, "_{\\text{CT}}"); return r;
};
})();
const docDapAn = (() => {
// doc bang dap an cuoi de: { tn: ["A", …], ds: [["S","Đ","S","Đ"], …], tln: ["9,5", …] } ; phan nao khong du dung so cau thi de null (khong doan)
return (chu, dem) => {
	const s = chu.normalize("NFC").replace(/@@HINH \S+?@@/g, " ").replace(/\{,\}/g, ",").replace(/\\text(?:bf)?\{([^{}]*)\}/g, "$1").replace(/[$*#]/g, "").replace(/−/g, "-"), kq = { tn: null, ds: null, tln: null };
	const moc = [...s.matchAll(/PH[ẦÀÂẤẨA]N\s+(III|II|I|[123])(?![\p{L}\d])[^\n;|]*/gu)], phan = k => { const i = moc.findIndex(m => (/\d/.test(m[1]) ? +m[1] : m[1].length) === k); return i < 0 ? (moc.length ? "" : s) : s.slice(moc[i].index + moc[i][0].length, i + 1 < moc.length ? moc[i + 1].index : s.length); };
	const du = (o, n) => { const r = []; for (let i = 1; i <= n; i++) { if (o[i] === undefined) return null; r.push(o[i]); } return Object.keys(o).length === n ? r : null; };
	// bang hai hang: hang so cau roi hang dap an
	const haiHang = (t, n, re) => { const h = t.split(/[\n|]/).map(x => x.replace(/^\s*(?:Câu|Đáp án|Chọn|ĐA)(?:\s*số)?\s*[:;]?/i, "").split(/[;\s]+/).filter(Boolean)).filter(x => x.length), o = {}; for (let i = 0; i + 1 < h.length; i++) if (h[i].length > 1 && h[i].every((v, k) => /^\d+$/.test(v) && (!k || +v === +h[i][k - 1] + 1)) && h[i + 1].length === h[i].length && h[i + 1].every(v => re.test(v))) h[i].forEach((v, k) => o[v] = h[i + 1][k]); return du(o, n); };
	const cau = t => { const o = {}, m = [...t.matchAll(/Câu\s*(\d+)\s*[.:]?/g)]; m.forEach((x, i) => { if (o[x[1]] !== undefined) o.trung = 1; o[x[1]] = t.slice(x.index + x[0].length, i + 1 < m.length ? m[i + 1].index : t.length); }); return o; };
	if (dem.tn) { const t = phan(1), o = {}; for (const m of t.matchAll(/(?<![\d,.])(\d{1,2})\s*[.):;–-]?\s*([ABCD])(?![\p{L}\d])/gu)) { if (o[m[1]] !== undefined && o[m[1]] !== m[2]) o.trung = 1; o[m[1]] = m[2]; } kq.tn = du(o, dem.tn) || haiHang(t, dem.tn, /^[ABCD]$/); }
	if (dem.ds) { const t = phan(2); let o = cau(t); if (Object.keys(o).length !== dem.ds) { o = {}; for (const h of t.split(/[\n|]/)) { const m = /^\s*(\d{1,2})\s*[.;:)]?\s+(.*)$/.exec(h); if (m) o[m[1]] = m[2]; } } for (const k in o) { const d = String(o[k]).match(/(?<!\p{L})(?:Đúng|ĐÚNG|Sai|SAI|[ĐS])(?!\p{L})/gu) || []; o[k] = d.map(x => x[0].toUpperCase()); if (o[k].length !== 4) o.hong = 1; } kq.ds = du(o, dem.ds); }
	if (dem.tln) { const t = phan(3), o = cau(t); for (const k in o) { const m = /^[\s;:.|]*(-?\d+(?:[.,]\d+)?(?:\/\d+)?)[\s;:|]*$/.exec(String(o[k])); if (m) o[k] = m[1].replace(".", ","); else o.hong = 1; } kq.tln = du(o, dem.tln) || haiHang(t, dem.tln, /^-?\d+(?:[.,]\d+)?$/); }
	return kq;
};
})();
function ghepDe(tep, de, TDK, suatv) {
const sua = s => sua1(suatv(sua1(s)));
const canDong = s => s.split("\n").map(d => { if ((d.replace(/\\\$/g, "").match(/\$/g) || []).length % 2 === 0) return d; const i = d.lastIndexOf("$"), sau = d.slice(i + 1); return sau.trim() && !/[À-ỹ]|[a-z]{4,}/i.test(sau.replace(/\\[a-zA-Z]+/g, "")) && /[=<>^_\\+]/.test(sau) ? d.replace(/\s*([.;,]?)\s*$/, "$$$1") : d; }).join("\n");
const canDola0 = s => ((s.replace(/\\\$/g, "").match(/\$/g) || []).length % 2) ? (/(^|\s)([A-Za-z]{1,4})\$(?=[\s.,;:?]|$)/.test(s) ? s.replace(/(^|\s)([A-Za-z]{1,4})\$(?=[\s.,;:?]|$)/, "$1$$$2$$") : s.replace(/\$([^$]*)$/, "$1")) : s;
const nhan = s => s.replace(/(?<=\p{L})\s?(?:\\\(|\$)\s*\\(?:underline|overline|hat|bar|dot|tilde)\s*\{\s*([a-zà-ỹ])\s*\}\s*(?:\\\)|\$)(?=\p{L})/gu, "$1").replace(/^\s*H[ẾÊE]T\s*$/gm, "").replace(/(?:\\\(|\$)\s*\\(?:mathbf|textbf|mathrm|text)\{\s*C[^\n$]{0,60}?(\d+(?:\.\d+)?)[\s.}]*(?:\\\)|\$)\s*[.:]?/g, "Câu $1.").replace(/(^|\n)\s*(?:\*\*)?C[âaăáàầấ]?u\s*(\d+(?:\.\d+)?)\s*[.:]/g, "$1Câu $2.").replace(/([.;?!$)])[ \t]+Câu (\d+(?:\.\d+)?)\.[ \t]+(?=[A-ZĐÀ-Ỹ])/g, "$1\nCâu $2. ");
const canDola = s => candola(nhan(s));
const doiDau = {}, suaDau = x => { const r = suatv(x, 10), a = x.normalize("NFC").split(/\s+/), b = r.split(/\s+/); if (a.length === b.length) a.forEach((w, i) => { if (w !== b[i]) doiDau[w + ">" + b[i]] = (doiDau[w + ">" + b[i]] || 0) + 1; }); return r; }; let t = ""; const H = {}, bao = tep.some(j => j.bo) ? trangDe(tep, de) : null;
for (const j of tep) {
	if (bao) { j.hinh.forEach((h, i) => { const n = `${de}-${j.p}-h${i + 1}.png`; H[n] = (h.x1 - h.x0) / 200 * 2.54; }); if (j.trang) t += (j.tin ? x => x : suaDau)(sua1(canDola(j.trang))) + "\n"; continue; }
	const hs = j.hinh.map((h, i) => ({ ...h, n: `${de}-${j.p}-h${i + 1}.png` })).sort((a, b) => a.y0 - b.y0); // hang ngang: cac hinh chong nhau theo chieu doc > 50%
	const hang = []; for (const h of hs) { const g = hang.find(g => Math.min(g.y1, h.y1) - Math.max(g.y0, h.y0) > .5 * Math.min(g.y1 - g.y0, h.y1 - h.y0)); if (g) g.ds.push(h); else hang.push({ y0: h.y0, y1: h.y1, ds: [h] }); }
	const m = j.khoi.map(k => ({ y: k.y0, s: sua(canDola(k.chu)) })).concat(hang.flatMap(g => g.ds.sort((a, b) => a.x0 - b.x0).map((h, i) => { H[h.n] = ((h.x1 - h.x0) / 200 * 2.54); const ben = j.khoi.find(k => k.y0 < h.y0 && k.y1 > h.y0 + 20); return { y: (ben ? ben.y0 : g.y0) + 1 + i * .01, s: `\n@@HINH ${h.n}@@\n` }; }))).sort((a, b) => a.y - b.y);
	t += m.map(x => x.s).join("\n") + "\n";
}
t = t.normalize("NFC").replace(/[\u2E80-\u9FFF\uF900-\uFAFF\uFF00-\uFFEF\u3000-\u30FF]+/g, "").replace(/<sup>(.*?)<\/sup>/g, "^{$1}").replace(/<sub>(.*?)<\/sub>/g, "_{$1}").replace(/\$\$/g, "$").replace(/\\[\[\]]/g, "$").replace(/\\[()]/g, "$").replace(/\$\s*([^$]*?)\s*\$/g, (_, a) => a.trim() ? "$" + a.replace(/\n/g, " ") + "$" : " ").replace(/\*\*/g, "");
const boKy = {}; t = t.replace(/[^\x00-\x7F\u00A0-\u01B0\u1EA0-\u1EF9\u0300-\u036F\u0370-\u03FF\u2010-\u2026\u2032\u2033\u2070-\u2094\u2100-\u214F\u2190-\u22FF\uE000-\uE001]/gu, c => { boKy[c] = (boKy[c] || 0) + 1; return ""; });
const kho = [], cat = m => { kho.push(m); return "\uE000" + (kho.length - 1) + "\uE001"; }; t = t.replace(/\$([^$]*)\$/g, (_, a) => cat(a));
const UNI = { "≤": "\\le ", "≥": "\\ge ", "≠": "\\ne ", "∞": "\\infty ", "∈": "\\in ", "∪": "\\cup ", "∩": "\\cap ", "Δ": "\\Delta ", "α": "\\alpha ", "β": "\\beta ", "π": "\\pi ", "°": "^{\\circ}", "ℝ": "\\mathbb{R}", "→": "\\to ", "×": "\\times ", "−": "-", "∆": "\\Delta ", "γ": "\\gamma ", "λ": "\\lambda ", "²": "^2", "³": "^3", "±": "\\pm ", "Ω": "\\Omega ", "φ": "\\varphi ", "⊥": "\\perp ", "μ": "\\mu ", "∅": "\\varnothing ", "∇": "v", "∖": "\\setminus ", "∥": "\\parallel ", "∠": "\\angle ", "≈": "\\approx ", "⇒": "\\Rightarrow ", "⇔": "\\Leftrightarrow ", "∉": "\\notin ", "⊂": "\\subset ", "∀": "\\forall ", "∃": "\\exists ", "∑": "\\sum ", "∫": "\\int ", "∗": "*", "′": "\u0027", "ω": "\\omega ", "θ": "\\theta ", "ε": "\\varepsilon ", "ρ": "\\rho ", "σ": "\\sigma ", "δ": "\\delta ", "ℕ": "\\mathbb{N}", "ℤ": "\\mathbb{Z}", "₁": "_1", "₂": "_2", "₃": "_3", "·": "\\cdot ", "∝": "\\alpha ", "√": "\\sqrt " }, RU = new RegExp("[" + Object.keys(UNI).join("") + "]", "g");
// --- trong cong thuc
const he = s => s.replace(/(?:\\left\s*\\\{\s*)?\\begin\{(array|cases|aligned)\}(?:\{[lcr| ]*\})?((?:(?!\\begin)[\s\S])*?)\\end\{\1\}(?:\s*\\right\s*\.)?/g, (m, k, r) => /\\left|cases/.test(m) ? "\\heva{" + r.split(/\\\\/).map(x => x.replace(/&/g, "").trim()).filter(Boolean).map(x => "&" + x).join("\\\\ ") + "}" : m);
const toan = s => he(s.replace(/\\overrightarrow\s*\{\s*((?:[A-Z]'*(?:_\{?\d\}?)?\s*){3})\}/g, "\\widehat{$1}").replace(/\\x(?:left|right)+arrow(?:\[[^\]]*\])?\{([^{}]*)\}/g, "\\text{$1}").replace(/√\s*(\d+|[a-z])/g, "\\sqrt{$1}").replace(RU, c => UNI[c]).replace(/[–]/g, "-").replace(/(?<!\\)%/g, "\\%").replace(/[\u0300-\u036f]/g, "").replace(/(?<!\\text\{[^{}]*)(?<![\\a-zA-ZÀ-ỹ])(?:[a-zA-Z]{3,} )*[a-zA-Z]*[À-ỹ][a-zA-ZÀ-ỹ]*(?: (?:[a-zA-Z]*[À-ỹ][a-zA-ZÀ-ỹ]*|[a-zA-Z]{3,}|[a-z](?= [a-zA-Z]*[À-ỹ])))*/g, m => "\\text{" + m + "}").replace(/\\d?frac/g, "\\dfrac").replace(/(\d),\s?(?=\d)/g, "$1{,}").replace(/\\nu(?=\s*\()/g, "v").replace(/\\text\{\s*\}/g, "").replace(/(?:\\text\{\s*|\\mathrm\{\s*)(khi|với|và|nếu|hoặc)\s*\}|(?<![a-zA-Z\\])(khi)(?![a-z])/g, "\\text{ $1$2 }")).trim();
const can = s => { let n = 0; for (const c of s.replace(/\\[{}]/g, "")) { if (c === "{") n++; if (c === "}" && --n < 0) return false; } return !n && (s.match(/\\left(?![a-z])/g) || []).length === (s.match(/\\right(?![a-z])/g) || []).length; };
const loiCan = []; const D$ = s => { let r = toan(s); if (!can(r)) { loiCan.push(r.slice(0, 80)); r = r.replace(/\\(left|right)\s*(\\[{}]|[.()[\]|])?/g, (m, a, b) => b && b !== "." ? b : ""); if (!can(r)) r = r.replace(/(?<!\\)[{}&]/g, " "); } return "$" + r + "$"; };
// --- cong thuc mo hinh tra ve dang chu thuong: gom lai va boc $…$
const PH = "\uE000\\d+\uE001", TEN = "(?:Oxyz|Oxy|Oyz|Oxz|Ox|Oy|Oz|sin|cos|tan|cot|ln|log|(?!II|III|IV|VI|TP|UAV|HET|AN|(?:THPT|THCS|THPTQG|TNTHPT|VDC|VD|HSG|GDPT|SGK|SBT|TPHCM|HCM|UBND|HĐND|CLB|KTX|TNHH|ATM|GPS|USD|VND|CEO|LED|WHO|KCN|AI|IQ|CO|PIN)(?![\\p{L}]))[A-Z]{2,4})", BIEN = "(?:" + TEN + "|[A-Za-zαβ]'?)(?![\\p{L}])", NUM = "\\d+(?:[.,]\\d+)?(?![\\p{L}]{2})", PAR = "[(\\[](?:[-+\\w\\s.,;=/*^|'{}\\\\√²³≤≥∞αβ]|" + PH + "|\\([^()]{0,20}\\)){1,45}[)\\]]", MU = "(?:\\s*\\^\\{?-?\\w+\\}?|[²³°₁₂₃]|_\\{?\\w\\}?)?", ATOM = `(?:(?:${PH}|√?${NUM}${MU}(?:[a-zA-Z](?![\\p{L}]))?|(?<![\\p{L}])${BIEN})${MU}(?:${PAR}${MU})?|${PAR}${MU})`, OP = "\\s*(?:[-+=<>≤≥≠∈∪∩|:∥⊥×·]|\\\\cup|\\\\le|\\\\ge)\\s*", RUN = new RegExp(`(?<![\\p{L}\\d\\\\])[-+]?${ATOM}(?:${OP}[-+]?${ATOM}|${ATOM})*`, "gu");
const boc = s => s.replace(RUN, (m, o, S) => { const tr = S.slice(0, o), r = m.trim();
	if (/^[-+]?\d+(?:[.,]\d+)?$/.test(r) || new RegExp("^" + PH + "$").test(r)) return m; // so tran: de chuanHoa lo
	if (/[a-z]{3,}/.test(r.replace(/\\[a-z]+|sin|cos|tan|cot|log|Oxyz|\uE000\d+\uE001/g, "")) || /km|cm|dm|m\/s|m\/h/.test(r)) return m;
	if (/^[mgshl]$/.test(r) && /[\d\uE001)\/]\s*$/.test(tr)) return m; if (/^\(?[A-Za-z]\/[a-z]\)?$/.test(r) || /^\d+[mgshl]$/.test(r)) return m;
	if (/^I$/.test(r) && /(máy|hộp|xưởng|loại|lô|kho|Hộp|Máy)\s*$/.test(tr)) return m; if (/^\(\s*[\d.,]+\s*\)$|^\(?[a-d]\)$/.test(r)) return m;
	if (!/[A-Za-z\uE000=<>≤≥;√²³°αβ^]/.test(r)) return m; if (/^[A-Z]$/.test(r) && /(?:lớp|khối)\s*\d+$/i.test(tr)) return m;
	const x = r.replace(/\uE000(\d+)\uE001/g, (_, i) => " " + kho[+i] + " "); return m.replace(r, () => cat(x)); });
const ngoai = s => s.replace(/\\(?:text|mathrm|textbf)\{([^{}]*)\}/g, "$1").replace(/(\\(?!cup|le|ge)[a-zA-Z]+(?:\{[^{}]*\})*)/g, m => cat(m));
const la = s => s.replace(/\uE000(\d+)\uE001/g, (_, i) => D$(kho[+i])), sach = s => s.replace(/[\\{}~]/g, " ").replace(/\^/g, " ").replace(RU, c => cat(UNI[c])).replace(/([%&#_])/g, "\\$1");
if (tep.taiLieu) return { toan: s => D$(s), dau: s => tep.taiLieu === "vanban" ? canDola(s) : (tep.every(j => j.tin || !j.khoi.length) ? x => x : suaDau)(sua1(canDola(s))), RU, UNI };
const hinhTex = (n, w) => `\\includegraphics[width=${(w || Math.min(15, H[n])).toFixed(1)}cm]{${n}}`;
const ghepChi = s => s.replace(/(^|[^\p{L}\d$])([A-Za-z])\s?\$\s*_\{?(\w)\}?\s*\$/gu, "$1$$$2_{$3}$$");
const xong = s => ghepChi(la(s.split(/(@@HINH \S+?@@)/).map((x, i) => i % 2 ? x : boc(ngoai(x)).split(new RegExp(`(${PH})`)).map((y, k) => k % 2 ? y : sach(y)).join("")).join(""))).replace(/\$\$/g, "$ $").replace(/[ \t]*\n(?!\s*@@|$)/g, " ").replace(/(?:\s*@@HINH \S+?@@\s*)+/g, m => "\n\\begin{center}\n" + [...m.matchAll(/HINH (\S+?)@@/g)].map(x => hinhTex(x[1])).join("\n") + "\n\\end{center}\n").replace(/ {2,}/g, " ").trim();
// hinh chen giua cau van (chu truoc chua het cau, chu sau viet thuong) -> dua xuong sau doan do
const doiHinh = s => s.replace(/([^\s.:?!;])(\s*)((?:@@HINH \S+?@@\s*)+)(?=[a-zà-ỹđ(\uE000])([^@]*?[.?!:](?=\s|$)|[^@]+$)/g, (m, x, k, h, y) => x + " " + y + "\n" + h.trim() + "\n");
// --- bo dau de, phan, huong dan
const tenDeDs = []; t = t.replace(/^[^\n\p{L}]*(ĐỀ\s*(?:[–-]|ÔN TẬP|THI|SỐ|KIỂM TRA|KHẢO SÁT)[^\n]*)$/gmu, (m, x) => { x = x.replace(/[*#]/g, "").replace(/^ĐỀ\s*[–-]\s*(?=ĐỀ)/, "").trim(); if (x.length < 90 && !/\uE000/.test(x.replace(/\uE000\d+\uE001/g, i => ""))) tenDeDs.push(la(x).replace(/\$/g, "")); return ""; });
	t = t.replace(/^[^\n\p{L}]*Ph[ầàâấẩảa]n\s*(?:\d|[IVX]+|\uE000\d+\uE001)\s*[.:][^\n]*(?:trắc nghiệm|tự luận|trả lời|đúng sai|lựa chọn)[^\n]*$/gmiu, "").replace(/^[^\n]*(?:Họ,? (?:và )?tên(?: thí sinh)?|Số báo danh)\s*[:.][^\n]*$/gmi, "").replace(/^[^\n]*(?:Đề thi gồm|Thời gian (?:làm bài|: ?\d))[^\n]*$/gmi, "");
	t = t.replace(/^[^\n]*PH[ẦÀÂẤẨA]{1,3}N\s+I+(?![\p{L}])[^\n]*$/gmu, "").replace(/^[^\n]*Th[íiì] sinh (trả lời|chỉ|chọn)[^\n]*$/gm, "").replace(/^[^\n]*Đ[ỀÊ] [ÔO]N T[ẬẠ]P[^\n]*$/gm, "").replace(/([-_*—–=]|\\_|\\hline|\s){3,}H[ẾÊE]T[^\n]*/g, "\n").replace(/^[^\n]*(lưu hành nội bộ|Tài liệu ôn tập thi)[^\n]*$/gmi, "");
const ds = t.split(/(?:^|\n)\s*C[âa]?u\s*(\d+(?:\.\d+)?)\s*[.:]/).slice(1), cau = []; for (let i = 0; i < ds.length; i += 2) cau.push({ so: ds[i], s: ds[i + 1] });
const nhay = []; cau.forEach((c, i) => { const p = i ? cau[i - 1].so.split(".").map(Number) : null, q = c.so.split(".").map(Number), u = q.length - 1; if (p && q[u] !== 1 && !(p.length === q.length && q[u] === p[u] + 1 && (!u || q[0] === p[0]))) nhay.push(cau[i - 1].so + "->" + c.so); });
const thieu = [], khoiPhuc = [], dem = { tn: 0, ds: 0, tln: 0 }; let paHinh = 0;
let ex = cau.map((c, k) => {
	for (const [n, m] of [["abc", "d)"], ["ABC", "D."]]) { const q = n === "abc" ? "\\)" : "\\.", co = z => new RegExp("(^|\\s)" + z + q + "(\\s|\uE000|$)").test(c.s); if ([...n].every(co) && !co(m[0])) { const i = c.s.search(new RegExp("(^|\\s)" + n[2] + q)), r = c.s.slice(i + 3), v = r.search(/\n(?=[A-ZĐÀ-Ỹ])/); if (v >= 0) { c.s = c.s.slice(0, i + 3) + r.slice(0, v) + "\n" + m + " " + r.slice(v + 1); khoiPhuc.push(c.so); } } }
	let h = []; const pa = c.s.split(/(?:^|[\s.])([ABCD])\.(?=\s|\uE000|\d|-|@|$)/), y = c.s.split(/(?:^|\n|\s)([abcd])\)(?=\s|\uE000|$)/);
	const gom = (a, ten) => { for (let s = a.length - 2; s >= 1; s -= 2) { if (a[s] !== ten[0]) continue; const vt = [s]; for (let i = s + 2; i < a.length && vt.length < 4; i += 2) if (a[i] === ten[vt.length]) vt.push(i); if (vt.length < 4) continue; const q = ten === "ABCD" ? "." : ")", doan = (u, v) => { let r = a[u + 1]; for (let i = u + 2; i < v; i += 2) r += " " + a[i] + q + a[i + 1]; return r; }; const o = { de: a[0] }; for (let i = 1; i < s; i += 2) o.de += " " + a[i] + q + a[i + 1]; vt.forEach((u, i) => o[ten[i]] = doan(u, i < 3 ? vt[i + 1] : a.length)); return o; } return null; };
	const bo = s => s.replace(/@@HINH (\S+?)@@/g, (_, n) => { h.push(n); return " "; }), dep = s => xong(bo(s)).replace(/\s+/g, " ").replace(/(?:\s*[.;])+\s*$/, "").replace(/\s*[.;]\s*\$$/, "$").trim();
	const than = (o, ten, lenh) => { const v = [...ten].map(z => dep(o[z])); let deBai = o.de;
		if (ten === "ABCD" && v.every(x => !x)) { const tr = [...deBai.matchAll(/@@HINH (\S+?)@@/g)].map(x => x[1]), all = tr.concat(h); if (all.length >= 4) { const bon = all.slice(-4); paHinh++; deBai = deBai.replace(/@@HINH (\S+?)@@/g, (m, n) => bon.includes(n) ? " " : m); bon.forEach((n, i) => v[i] = hinhTex(n, Math.min(4, H[n]))); h = all.slice(0, -4).filter(n => !tr.includes(n)); } }
		deBai = doiHinh(deBai); return `\\begin{ex}\n${xong(deBai + h.map(n => `\n@@HINH ${n}@@\n`).join(""))}\n\\${lenh}\n${v.map(x => "{" + x + "}").join("\n")}\n\\end{ex}`; };
	const A = gom(pa, "ABCD"), Y = gom(y, "abcd");
	if (A) { dem.tn++; return { l: "tn", x: than(A, "ABCD", "choice") }; } if (Y) { dem.ds++; return { l: "ds", x: than(Y, "abcd", "choiceTF") }; }
	if (pa.length > 1 || y.length > 2) thieu.push(k + 1 + ":" + c.so); dem.tln++; return { l: "tln", x: `\\begin{ex}\n${xong(doiHinh(c.s))}\n\\shortans{}\n\\end{ex}` };
});
// dien dap an tu bang dap an cuoi de (chi khi bang du dung so cau cua phan do)
let dapAn = null; if (bao && bao.khoa.length) { const nhom = [[]]; ex.forEach((e, i) => { if (e.l === "tn" && i && ex[i - 1].l !== "tn") nhom.push([]); nhom[nhom.length - 1].push(e); }); dapAn = { co: true, tn: 0, ds: 0, tln: 0, cau: ex.length };
	if (nhom.length === bao.khoa.length) nhom.forEach((g, i) => { const loc = l => g.filter(e => e.l === l), kq = docDapAn(bao.khoa[i], { tn: loc("tn").length, ds: loc("ds").length, tln: loc("tln").length }), danh = (e, lenh, dung) => { const [a, b] = e.x.split("\n\\" + lenh + "\n"), v = b.split("\n"); dung.forEach((d, u) => { if (d) v[u] = v[u].replace("{", "{\\True "); }); e.x = a + "\n\\" + lenh + "\n" + v.join("\n"); };
		if (kq.tn) loc("tn").forEach((e, u) => { danh(e, "choice", [..."ABCD"].map(z => z === kq.tn[u])); dapAn.tn++; }); if (kq.ds) loc("ds").forEach((e, u) => { danh(e, "choiceTF", kq.ds[u].map(z => z === "Đ")); dapAn.ds++; }); if (kq.tln) loc("tln").forEach((e, u) => { e.x = e.x.replace("\\shortans{}", "\\shortans{" + kq.tln[u] + "}"); dapAn.tln++; }); }); }
const P = { tn: "\\caulc", ds: "\\cauds", tln: "\\caukq" }; let cu = "", ma = ""; let soDe = 1; { const n = ex.filter((e, i) => e.l === "tn" && i && ex[i - 1].l !== "tn").length + 1; if (tenDeDs.length === n - 1 && n > 2) { const m = /^(.*SỐ\s*)(\d+)/.exec(tenDeDs[0]); tenDeDs.unshift(m && +m[2] === 2 ? m[1] + "1" : "ĐỀ SỐ 1"); } } for (const e of ex) { if (e.l !== cu) { if (tenDeDs.length > 1 && e.l === "tn" && cu) { soDe++; ma += "\\ketthucdethi\n\\tende{" + (tenDeDs[soDe - 1] || "ĐỀ SỐ " + soDe) + "}\\dethi\n"; } ma += P[e.l] + "\n\n"; cu = e.l; } ma += e.x + "\n\n"; }
const ch = TDK.chuanHoa(ma, { ghiChuSuaTay: false, khoiDinhDanh: false }); ch.ketQua = ch.ketQua.replace(/\\circ(?=[A-Za-z])/g, "\\circ ").replace(/\$([^$\n]+)\$\$([^$\n]+)\$/g, "$$$1 $2$$"); ch.ketQua = ghepChi(ch.ketQua);
ch.ketQua = chinhCuoi(ch.ketQua, ma);

return { tex: ch.ketQua, tho: ma, tenDe: tenDeDs, soCau: cau.length, dem, thieu, nhanNhay: nhay, loiCan, paHinh, bao, dapAn };
}
/* ---- đề cương, văn bản: bỏ khung trang trí khi tìm hình, gộp hình cùng hàng, dựng cấu trúc bằng luật (không dùng AI, không cần prompt) ---- */
const TL = (() => {
	// các nét liền nhau, có đánh số từng nét để xoá riêng được
	function net(im, NG) { const W = im.w, H = im.h, id = new Int32Array(W * H), st = new Int32Array(W * H), C = [null]; for (let i = 0; i < W * H; i++) { if (id[i] || im.d[i] >= NG) continue; const k = C.length, c = { k, x0: W, x1: 0, y0: H, y1: 0, n: 0 }; C.push(c); id[i] = k; let m = 0; st[m++] = i; while (m) { const p = st[--m], x = p % W, y = (p - x) / W; c.n++; if (x < c.x0) c.x0 = x; if (x > c.x1) c.x1 = x; if (y < c.y0) c.y0 = y; if (y > c.y1) c.y1 = y; for (let e = -1; e <= 1; e++) for (let f = -1; f <= 1; f++) { const u = x + e, v = y + f; if (u < 0 || v < 0 || u >= W || v >= H) continue; const q = v * W + u; if (!id[q] && im.d[q] < NG) { id[q] = k; st[m++] = q; } } } } return { id, C: C.slice(1) }; }
	/* Trả bản sao đã xoá khung bao chữ, dải tiêu đề tô kín, đường chấm cho học sinh viết. Chỉ dùng để TÌM hình; ảnh gửi cho mô hình đọc vẫn là ảnh gốc, chỉ bỏ đường chấm. */
	function goKhung(im) {
		const W = im.w, d = new Uint8Array(im.d), { id, C } = net(im, 208), xoa = c => { for (let y = c.y0; y <= c.y1; y++) for (let x = c.x0; x <= c.x1; x++) if (id[y * W + x] === c.k) d[y * W + x] = 255; };
		for (const c of C) {
			const w = c.x1 - c.x0, h = c.y1 - c.y0; if (h < 30) continue; const o = (x, y) => id[y * W + x] === c.k;
			// nhãn, dải tiêu đề thấp: có khung mà không có kẻ dọc ngăn ô như bảng số liệu
			if (h <= 130 && w >= 150 && w >= 3 * h) { const phu = new Float32Array(w + 1); for (let x = 0; x <= w; x++) { let n = 0; for (let y = c.y0; y <= c.y1; y++) if (o(c.x0 + x, y)) n++; phu[x] = n / (h + 1); } let ke = 0, vien = 0; for (let x = 14; x < w - 14; x++) if (phu[x] > .8 && phu[x - 12] < .4 && phu[x + 12] < .4) ke++; for (let x = 0; x <= w; x++) { let tr = 0, du = 0; for (let e = 0; e < 26 && e < h / 2; e++) { if (o(c.x0 + x, c.y0 + e)) tr = 1; if (o(c.x0 + x, c.y1 - e)) du = 1; } vien += tr & du; } if (!ke && vien > w * .85) { xoa(c); continue; } }
			if (w < W * .4) continue;
			// khung lớn dính vào đường kẻ chân trang, số trang: phần giữa chỉ có nét ngang
			if (h > 130) { let hang = 0; for (let y = c.y0; y <= c.y1; y++) { let doan = 0, le = false; for (let x = c.x0 + Math.round(w * .08); x <= c.x1 - w * .08; x++) { if (o(x, y)) doan++; else { if (doan && doan < 90) { le = true; break; } doan = 0; } } if (le) hang++; } if (hang < h * .08) { xoa(c); continue; } }
			let trong = 0; const muc = new Uint32Array(64); for (let y = c.y0; y <= c.y1; y++) for (let x = c.x0; x <= c.x1; x++) { const q = y * W + x; if (id[q] !== c.k) continue; muc[im.d[q] >> 2]++; if (x - c.x0 > 22 && c.x1 - x > 22 && y - c.y0 > 22 && c.y1 - y > 22) trong++; }
			let nhat = 0; for (let i = 0; i < 63; i++) nhat = Math.max(nhat, muc[i] + muc[i + 1]); if (trong < c.n * .12 || c.n > w * h * .4 && nhat > c.n * .5) xoa(c);
		}
		xoaCan(im, id, C, d);
		// đường chấm, khung nét đứt
		const chuoi = (ds, a0, a1, b0, b1, dai, it) => { const o = [], t = ds.map(c => ({ c, g: (c[b0] + c[b1]) / 2 })).sort((p, q) => p.g - q.g); let i = 0; while (i < t.length) { let j = i + 1; while (j < t.length && t[j].g - t[j - 1].g <= 1.5 && t[j].g - t[i].g <= 5) j++; const n = t.slice(i, j).map(x => x.c).sort((p, q) => p[a0] - q[a0]); let s = [n[0]]; const chot = () => { if (s.length >= it && s[s.length - 1][a1] - s[0][a0] > dai) o.push(s); }; for (let k = 1; k < n.length; k++) { if (n[k][a0] - s[s.length - 1][a1] > 26) { chot(); s = []; } s.push(n[k]); } chot(); i = j; } return o; };
		const nho = C.filter(c => c.x1 - c.x0 <= 45 && c.y1 - c.y0 <= 45), ngang = chuoi(nho.filter(c => c.y1 - c.y0 <= 7), "x0", "x1", "y0", "y1", W * .3, 14), bien = []; const xoaGoc = c => { for (let y = c.y0; y <= c.y1; y++) for (let x = c.x0; x <= c.x1; x++) if (id[y * W + x] === c.k) im.d[y * W + x] = 255; };   // đường chấm xoá luôn trong ảnh gửi đọc: mô hình khỏi chép hàng nghìn dấu chấm rồi bị kẹt
		for (const s of ngang) { s.forEach(xoa); s.forEach(xoaGoc); bien.push(s[0].x0, s[s.length - 1].x1); }
		if (bien.length) for (const s of chuoi(nho.filter(c => c.x1 - c.x0 <= 7), "y0", "y1", "x0", "x1", 40, 4)) if (bien.some(x => Math.abs(x - s[0].x0) < 20)) s.forEach(xoa);
		return { w: W, h: im.h, d };
	}
	// dấu căn lớn (căn của phân số) không phải hình: nét ngang ở đỉnh, nửa phải bên dưới trống
	function xoaCan(im, id, C, d) { const W = im.w; let n = 0; for (const c of C) { const w = c.x1 - c.x0, h = c.y1 - c.y0; if (h < 40 || h > 190 || w < 50 || w > 900 || c.n > w * 12 + h * 12) continue; const tren = new Uint8Array(w + 1); let phai = 0; for (let y = c.y0; y <= c.y1; y++) for (let x = c.x0; x <= c.x1; x++) if (id[y * W + x] === c.k) { if (y <= c.y0 + 9) tren[x - c.x0] = 1; else if (x > c.x0 + Math.max(34, w * .45)) phai++; } let co = 0, trai = 0; for (let x = 0; x <= w; x++) { co += tren[x]; if (x < 8) trai += tren[x]; } if (phai || co < w * .5 || trai > 4) continue; n++; for (let y = c.y0; y <= c.y1; y++) for (let x = c.x0; x <= c.x1; x++) if (id[y * W + x] === c.k) d[y * W + x] = 255; } return n; }
	function goCan(im) { const d = new Uint8Array(im.d), { id, C } = net(im, 208); return xoaCan(im, id, C, d) ? { w: im.w, h: im.h, d } : im; }
	// hình đứng cạnh nhau thành một ảnh, kèm hàng nhãn a) b) c) d) ngay bên dưới
	function gopHang(im, hinh) {
		const W = im.w, ds = hinh.map(h => ({ ...h, so: 1 })); let doi = true; while (doi) { doi = false; for (let i = 0; i < ds.length && !doi; i++) for (let j = i + 1; j < ds.length; j++) { const a = ds[i], b = ds[j], cao = Math.min(a.y1 - a.y0, b.y1 - b.y0); if (Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0) < .4 * cao || Math.max(a.x0, b.x0) - Math.min(a.x1, b.x1) > W * .14) continue; ds[i] = { x0: Math.min(a.x0, b.x0), y0: Math.min(a.y0, b.y0), x1: Math.max(a.x1, b.x1), y1: Math.max(a.y1, b.y1), so: a.so + b.so }; ds.splice(j, 1); doi = true; break; } }
		const nho = net(im, 170).C.filter(c => c.n >= 6 && c.y1 - c.y0 < 50); for (const h of ds) { if (h.so < 2) continue; const duoi = nho.filter(c => c.y0 >= h.y1 - 6 && c.y0 <= h.y1 + 55 && c.x1 > h.x0 - 30 && c.x0 < h.x1 + 30).sort((a, b) => a.x0 - b.x0), cum = []; for (const c of duoi) { const k = cum[cum.length - 1]; if (k && c.x0 - k.x1 < 20) { k.x1 = Math.max(k.x1, c.x1); k.y1 = Math.max(k.y1, c.y1); } else cum.push({ ...c }); } if (cum.length && cum.length <= h.so + 1 && cum.every(k => k.x1 - k.x0 < 60)) { h.y1 = Math.max(...cum.map(k => k.y1)) + 5; h.x0 = Math.min(h.x0, cum[0].x0 - 5); h.x1 = Math.max(h.x1, cum[cum.length - 1].x1 + 5); } }
		return ds.map(({ so, ...h }) => ({ ...h, x0: Math.max(0, h.x0), x1: Math.min(im.w - 1, h.x1), y1: Math.min(im.h - 1, h.y1) })).sort((a, b) => a.y0 - b.y0 || a.x0 - b.x0);
	}

	/* Hình đứng bên phải đoạn chữ: tên đỉnh, tên trục, chú thích ở mép trên / dưới nằm cùng hàng với chữ của đề nên bước tìm hình bỏ sót.
	   Hàng nào chữ bên trái dừng trước hình (cột chữ hẹp) thì cụm chữ ở cột phải, sát hình, là của hình. */
	function moNhan(im, hinh) {
		if (!hinh.length) return hinh; const nho = net(im, 170).C.filter(c => c.n >= 5 && c.y1 - c.y0 < 62 && c.x1 - c.x0 < 95).sort((p, q) => p.x0 - q.x0), cum = [];
		for (const c of nho) { const k = cum.find(k => c.x0 - k.x1 < 24 && c.y0 < k.y1 && c.y1 > k.y0 && Math.max(k.y1, c.y1) - Math.min(k.y0, c.y0) < 80); if (k) { k.x1 = Math.max(k.x1, c.x1); k.y0 = Math.min(k.y0, c.y0); k.y1 = Math.max(k.y1, c.y1); } else cum.push({ x0: c.x0, x1: c.x1, y0: c.y0, y1: c.y1 }); }
		const rong = k => k.x1 - k.x0;
		return hinh.map((h, i) => {
			const q = { ...h }, khac = hinh.filter((_, j) => j !== i); if (!cum.some(z => rong(z) > 175 && z.x1 < h.x0 - 10 && z.x0 < h.x0 - 180 && z.y1 > h.y0 && z.y0 < h.y1)) return q;
			for (let v = 0; v < 6; v++) { let doi = false; for (const k of cum) {
				if (k.x0 >= q.x0 && k.x1 <= q.x1 && k.y0 >= q.y0 && k.y1 <= q.y1 || k.x0 < h.x0 - 80 || k.x0 < h.x0 && k.x1 < h.x0 - 60) continue;
				if (k.y0 - q.y1 > 24 || q.y0 - k.y1 > 24 || k.x0 - q.x1 > 24 || q.x0 - k.x1 > 24 || h.y0 - k.y0 > 150 || k.y1 - h.y1 > 150) continue;
				const hang = cum.filter(z => z !== k && rong(z) >= 24 && z.x1 <= k.x0 + 4 && z.y0 < k.y1 - 6 && z.y1 > k.y0 + 6 && z.x0 < h.x0 - 80).sort((a, b) => a.x0 - b.x0), z = hang[hang.length - 1];
				if (z && (z.x1 > h.x0 - 12 || k.x0 - z.x1 < 36)) continue;   // hàng chữ chạy hết bề ngang trang
				if (hang.length > 1 && Math.abs(k.x0 - z.x0 - (z.x0 - hang[hang.length - 2].x0)) < 16) continue;   // hàng phương án A. B. C. D. chia đều
				const m = { x0: Math.min(q.x0, k.x0 - 5), y0: Math.min(q.y0, k.y0 - 5), x1: Math.max(q.x1, k.x1 + 5), y1: Math.max(q.y1, k.y1 + 5) }; if (khac.some(b => m.x0 < b.x1 && m.x1 > b.x0 && m.y0 < b.y1 && m.y1 > b.y0 && !(q.x0 < b.x1 && q.x1 > b.x0 && q.y0 < b.y1 && q.y1 > b.y0))) continue;
				Object.assign(q, m); doi = true; } if (!doi) break; }
			q.x0 = Math.max(0, q.x0); q.y0 = Math.max(0, q.y0); q.x1 = Math.min(im.w - 1, q.x1); q.y1 = Math.min(im.h - 1, q.y1); return q;
		});
	}
	/* ================= dựng cấu trúc ================= */
	const RONG = /^\s*(?:[-_*=]{3,}|[.…·_\s]{6,}|\\(?:hline|dotfill)\s*)?\s*$/, KH = "[☉☼✿❖◆◇➢➤►▶✓✔✦★☆●○■□▪▫◈❀❁⊙⊚⊛⚙🔷🔹🔸🔶💠📌📝\\uFE0F⚠✪❂✩]", TRON = "①②③④⑤⑥⑦⑧⑨⑩", NHAN = /(?:\$ ?)?(?:\\?\[ *)?(?:\\(?:text|textbf|mathrm|mathbf)\{\s*)?(?:\*\*)?\[?\s*(?<![A-ZÀ-Ỹ])H[IÌÍl1]NH\s*[_-]?(\d{1,2})(?!\d)\s*\]?(?:\*\*)?(?: *\})?(?: *\\?\])?(?: ?\$)?/g;
	const LA = { I: 1, II: 2, III: 3, IV: 4, V: 5, VI: 6, VII: 7, VIII: 8, IX: 9, X: 10, XI: 11, XII: 12 }, so = s => /^\d+$/.test(s) ? +s : LA[s] || 0, tran = s => s.replace(/\*+/g, "").replace(/\s+/g, " ").trim(), hoa = s => { const c = tran(s).replace(/\$[^$]*\$/g, "").replace(/[^\p{L}]/gu, ""); return c.length > 2 && (c.match(/\p{Lu}/gu) || []).length > c.length * .8; };
	// chép từng trang: bỏ đầu / chân trang lặp lại, đổi nhãn hình thành [[HINH trang.số]]
	function gomTrang(tep) {
		const khoa = s => s.replace(/[#*_`|]/g, "").replace(/\d+/g, "0").replace(/\s+/g, " ").trim().toLowerCase().replace(/^(?:0|[ivx]{1,5})\s+(?=\p{L}.{7})/u, "").replace(/(?<=.{9})\s0$/, ""), dem = {}, ds = tep.map(j => {
			let s; if (j.bo) s = j.khoi.map(k => k.chu).join("\n"); else { const hs = j.hinh.map((h, i) => ({ y: h.y0 + .5, s: "[HINH" + (i + 1) + "]" })); s = j.khoi.map(k => ({ y: k.y0, s: k.chu })).concat(hs).sort((a, b) => a.y - b.y).map(x => x.s).join("\n\n"); }
			return { j, d: s.replace(/\r/g, "").replace(/<!--[\s\S]*?-->/g, "").replace(/<\/?(?:div|p|center|span|img|b|i|u|strong|em)\b[^>\n]*>/gi, "").replace(/!\[[^\]]*\]\([^)]*\)/g, "").replace(/^```.*$/gm, "").replace(/<br\s*\/?>/g, " ").split("\n") }; });
		const dau = d => d.filter(x => !RONG.test(x)); for (const { d } of ds) { const c = dau(d); for (const k of new Set([...c.slice(0, 3), ...c.slice(-3)].map(khoa))) dem[k] = (dem[k] || 0) + 1; }
		const lap = x => { const k = khoa(x); return /^\s*[ivx]{1,5}\s*$/.test(x) || /^(?:trang )?0(?:\s*[/|]\s*0)?$/.test(k) || !/hinh ?0|^(?:câu|bài|ví dụ|lời giải|[a-d][.)])/.test(k) && dem[k] >= Math.max(3, ds.length * .3); };
		return ds.map(({ j, d }) => { const cat = tu => { for (let v = 0; v < 4; v++) { let i = tu ? d.findIndex(x => !RONG.test(x)) : d.length - 1; if (!tu) while (i >= 0 && RONG.test(d[i])) i--; if (i < 0 || !lap(d[i])) return; d.splice(i, 1); } }; cat(true); cat(false);
			// dòng chân trang chỉ xuất hiện một lần nhưng có số trang ở đầu / cuối và chữ in hoa
			{ let i = d.length - 1; while (i >= 0 && RONG.test(d[i])) i--; if (i >= 0 && /^\s*(?:\d{1,3}\s{1,}\p{Lu}[^.$]{6,80}|\d{0,2}\.?\s*\p{Lu}[^$]{6,120}\s\d{1,3})\s*$/u.test(d[i]) && hoa(d[i].replace(/\d+/g, ""))) d.splice(i, 1); }
			// trang mục lục: LaTeX tự dựng lại bằng \tableofcontents, chép vào sẽ thành chương / bài trùng
			{ const c = dau(d), so = c.filter(x => /[\s.…|]\d{1,3}\s*(?:\*\*|\|)?\s*$/.test(x)).length; if (c.length && (/^[#*\s]*mục lục[*\s]*$/i.test(c[0]) || c.length > 7 && so > c.length * .75 && c.filter(x => /(?:Dạng|Bài|Chương|§|\.{4})/i.test(x)).length > c.length * .4)) return { p: j.p, s: "" }; }
			const co = new Set(); let s = d.join("\n").replace(NHAN, (m, n) => { n = +n; if (!j.hinh[n - 1] || co.has(n)) return " "; co.add(n); return "\n\n[[HINH " + j.p + "." + n + "]]\n\n"; });
			j.hinh.forEach((h, i) => { if (co.has(i + 1)) return; const o = "\n\n[[HINH " + j.p + "." + (i + 1) + "]]\n\n", bo = j.bo || j.khoi, dt = k => (k.x1 - k.x0) * (k.y1 - k.y0), tong = bo.reduce((a, k) => a + dt(k), 0) || 1, tren = bo.filter(k => k.y0 < h.y0).reduce((a, k) => a + dt(k), 0); let v = s.indexOf("\n", Math.floor(s.length * tren / tong)); if (v < 0) v = s.length; s = s.slice(0, v) + o + s.slice(v); });
			return { p: j.p, s: s.replace(/^\s+|\s+$/g, "") }; });
	}
	const MT_DC = [[/^(?:định nghĩa|khái niệm)/i, "dn"], [/^định l[íý]/i, "dl"], [/^(?:tính chất)/i, "tc"], [/^hệ quả/i, "hq"], [/^bổ đề/i, "bd"], [/^mệnh đề/i, "md"], [/^quy tắc/i, "quytac"], [/^nhận xét/i, "nx"], [/^(?:chú ý|lưu ý)/i, "cy"], [/^phương pháp(?: giải)?/i, "pp"]], MT_VB = [[/^định nghĩa/i, "definition"], [/^định l[íý]/i, "theorem"], [/^bổ đề/i, "lemma"], [/^mệnh đề/i, "proposition"], [/^hệ quả/i, "corollary"], [/^(?:nhận xét|chú ý)/i, "remark"]];
	/* tep: [{p, hinh, khoi:[{chu}], bo?}] ; H: hàm { toan(s) → "$…$" đã dọn, dau(s) sửa dấu tiếng Việt, RU, UNI } */
	function dung(tep, loai, H) {
		const vb = loai === "vanban", trang = gomTrang(tep), canhBao = []; let t = "";
		for (const x of trang) { if (!x.s) continue; const c = t.replace(/\s+$/, ""), cuoi = c.slice(-1), noi = c && /[\p{Ll},$)]/u.test(cuoi) && /^[\p{Ll}(]/u.test(x.s) && !/\n\s*#[^\n]*$/.test(c) && !/^[a-z]\s*[).]/.test(x.s) && !/\]\]$/.test(c); t = c + (noi ? " " : "\n\n") + x.s; }   // câu vắt trang: nối liền
		t = H.dau(t.normalize("NFC").replace(/[\u2E80-\u9FFF\uF900-\uFAFF\uFF00-\uFFEF\u3000-\u30FF]+/g, "").replace(/<sup>(.*?)<\/sup>/g, "$^{$1}$").replace(/<sub>(.*?)<\/sub>/g, "$_{$1}$"));
		/* --- cất công thức, bảng --- */
		if (tep.some(j => j.bo)) { const lk = s => s.replace(/(\d),\s+(?=\d)/g, "$1\uE003"); t = t.replace(/\$[^$]*\$/g, lk); }
		t = t.replace(/^(\s*(?:#+\s*)?(?:\*\*)?\s*)(?:ĐẲNG|ĐẠNG|DẲNG|ĐANG|DANG)(?=\s+(?:TOÁN\s+)?\d)/gmu, "$1DẠNG").replace(/BÀI TẠP/g, "BÀI TẬP");
		const kho = [], cat = m => { kho.push(m); return "\uE000" + (kho.length - 1) + "\uE001"; }, hien = s => { s = s.trim(); if (!s) return " "; if (/^\\begin\{(?:align|eqnarray|gather|multline)\*?\}/.test(s)) return "\n\n" + cat(s.replace(/\{(align|eqnarray|gather|multline)\}/g, "{$1*}")) + "\n\n"; let duoi = ""; s = s.replace(/\s*\\tag\{([^{}]*)\}/g, (_, a) => { duoi = "\\tag{" + a + "}"; return ""; }); return "\n\n" + cat("\\[" + H.toan(s.replace(/\n/g, " ")).slice(1, -1) + duoi + "\\]") + "\n\n"; };
		t = t.replace(/\$\$([\s\S]*?)\$\$|\\\[([\s\S]*?)\\\]/g, (_, a, b) => hien(a === undefined ? b : a)).replace(/\\\(([\s\S]*?)\\\)|(?<!\\)\$([^$]*?)(?<!\\)\$/g, (_, a, b) => { const s = (a === undefined ? b : a).replace(/\n/g, " ").trim(); return s ? cat(H.toan(s)) : " "; }).replace(/(?<!\\)\$/g, "");
		const dam = s => s.replace(/\*\*([^*\n]+?)\*\*/g, (_, a) => a.trim() ? "\\textbf{" + a.trim() + "}" : "").replace(/\*\*/g, "").replace(/(^|[\s(])\*([^*\n]+?)\*(?=[\s.,;:)]|$)/g, "$1\\textit{$2}");
		// chữ thường: che ký tự đặc biệt của LaTeX, ký hiệu toán rời
		const chu = s => dam(String(s).replace(/\\textdollar|\\\$/g, "\uE002").replace(/\\(?:text|textbf|mathrm|textit)\{([^{}]*)\}/g, "$1").replace(/\\([%&#_{}])/g, "$1").replace(/\\[a-zA-Z]+(?:\{[^{}]*\})*/g, m => cat(H.toan(m))).replace(/[\\{}~]/g, " ").replace(/\^/g, " ").replace(/[①-⑩]/g, c => "(" + (c.charCodeAt(0) - 0x245F) + ")").replace(H.RU, c => cat("$" + H.UNI[c].trim() + "$")).replace(new RegExp(KH, "gu"), " ").replace(/([%&#_])/g, "\\$1")).replace(/\uE002/g, "\\$").replace(/`/g, "'").replace(/[ \t]{2,}/g, " ").trim();
		const bang = hang => { const r = hang.map(h => h.map(o => chu(o.replace(/<[^>]+>/g, " ").replace(/\s*\n\s*/g, " ")))).filter(h => h.length); if (!r.length) return ""; const n = Math.max(...r.map(h => h.length)); return "\n\n" + cat("\\begin{center}\n\\begin{tabular}{|" + "c|".repeat(n) + "}\n\\hline\n" + r.map(h => h.concat(Array(n - h.length).fill("")).join(" & ") + " \\\\\\hline").join("\n") + "\n\\end{tabular}\n\\end{center}") + "\n\n"; };
		t = t.replace(/<table[\s\S]*?<\/table>/g, m => { const hg = [...m.matchAll(/<tr[^>]*>([\s\S]*?)<\/tr>/g)].map(r => [...r[1].matchAll(/<t[hd][^>]*>([\s\S]*?)<\/t[hd]>/g)].map(c => c[1].replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim()).filter(Boolean)).filter(r => r.length), o = hg.flat();
			if (o.length > 1 && /^D[ẠA]NG(?:\s+TOÁN)?\s+\d+\s*[.:]?$/.test(o[0])) return "\n\n## " + o[0].replace(/^DANG/, "DẠNG").replace(/\s*[.:]?$/, ". ") + o[1] + "\n\n" + o.slice(2).join("\n\n").replace(/\s*([①-⑩])/g, "\n$1") + "\n\n";
			const yy = hg.filter(r => r.length === 1 && /^[a-d]\s*\)/.test(r[0])); if (yy.length > 1 && yy.length >= hg.length - 1) return "\n\n" + hg.map(r => r.join(" – ")).join("\n\n") + "\n\n";
			return m; }).replace(/<table[\s\S]*?<\/table>/g, m => bang([...m.matchAll(/<tr[^>]*>([\s\S]*?)<\/tr>/g)].map(r => [...r[1].matchAll(/<t[hd]([^>]*)>([\s\S]*?)<\/t[hd]>/g)].flatMap(c => [c[2]].concat(Array(Math.max(0, +(/colspan="?(\d+)/.exec(c[1]) || [0, 1])[1] - 1)).fill(""))))).replace(/<\/?[a-z][^>\n]*>/gi, " "));
		t = t.replace(/(?:^[ \t]*\|.*\|[ \t]*(?:\n|$)){2,}/gm, m => bang(m.trim().split("\n").filter(l => !/^[\s|:-]+$/.test(l)).map(l => l.trim().replace(/^\||\|$/g, "").split("|"))));
		// "…bảng sau: [công thức] [bảng] … theo công thức" (mô hình đọc công thức trước bảng) → trả công thức về cuối
		t = t.replace(/(bảng (?:sau|dưới đây|bên)[ .:]*\n\s*)(\uE000\d+\uE001)\s*\n\s*(\[\[HINH [\d.]+\]\])\s*\n\s*([^\n]*công thức[ :]*)\n(?!\s*\uE000)/g, "$1$3\n\n$4\n\n$2\n\n");
		/* --- chia dòng, tách các nhãn nằm chung dòng --- */
		const L = []; for (let l of t.split("\n")) {
			if (RONG.test(l)) { L.push(""); continue; } if (/^\s*(?:[a-h]\s*[.)]\s*){2,}$/.test(l)) continue;   // hàng nhãn trơ của hình
			l = l.replace(/\s+$/, ""); if (/^\s*[a-z]\s*$/.test(l)) continue;   // tên trục, nhãn lẻ của hình
			const y = !/^[#*\s]*PHẦN\s/.test(l) && l.match(/(?:^|\s)a\s*\)/) && /\sb\s*\)/.test(l) ? tachY(l) : null; if (y) { if (y.dau) L.push(y.dau); L.push({ y: y.ds, ngang: true }); } else L.push(l);
		}
		function tachY(l) { const o = [], R = /(?:^|\s)([a-l])\s*\)\s*/g; let m, cho = 97, vt = []; while ((m = R.exec(l))) if (m[1].charCodeAt(0) === cho) { vt.push([m.index, R.lastIndex]); cho++; } if (vt.length < 2) return null; vt.forEach((v, i) => o.push(l.slice(v[1], i + 1 < vt.length ? vt[i + 1][0] : l.length).trim())); return o.every(x => /[\p{L}\d\uE000]/u.test(x)) ? { dau: l.slice(0, vt[0][0]).trim(), ds: o } : null; }
		/* --- máy trạng thái --- */
		const ra = [], ghi = s => ra.push(s); let ds = null, khoi = null, hop = null, dang = false, chuong = false, ds4 = false; const dem = { chapter: 0, section: 0, subsection: 0, subsubsection: 0, dang: 0, vd: 0, bt: 0, ex: 0 };
		const dongDs = () => { if (!ds) return; const { k, muc, ngang } = ds; ds = null; const o = k === "itemize" ? "" : k === "tron" ? "[label=\\arabic*)]" : "", ten = k === "itemize" ? "itemize" : "enumerate", than = "\\begin{" + ten + "}" + o + "\n" + muc.map(m => "\\item " + m.join("\n")).join("\n") + "\n\\end{" + ten + "}", nho = ngang && muc.length > 1 && muc.every(m => m.join(" ").replace(/\uE000\d+\uE001/g, "xxxxxx").length < 34 && !/\[\[HINH|\\begin/.test(m.join(" "))); dat(nho ? "\\begin{multicols}{" + Math.min(4, Math.max(2, ngang)) + "}\n" + than + "\n\\end{multicols}" : than); };
		const muc = (k, s, ngang) => { if (ds && ds.k !== k) dongDs(); if (!ds) ds = { k, muc: [], ngang: ngang || 0 }; ds.ngang = Math.max(ds.ngang, ngang || 0); ds.trong = false; ds.muc.push([s]); };
		const dat = s => { if (khoi) (khoi.giai || khoi.de).push(s); else if (hop) hop.nd.push(s); else ghi(s); };
		const dongHop = () => { if (!hop) return; dongDs(); const h = hop; hop = null; const nd = h.nd.join("\n\n").trim(); if (nd) dat("\\begin{" + h.k + "}" + (h.ten ? "[" + h.ten + "]" : "") + "\n" + nd + "\n\\end{" + h.k + "}"); else if (h.ten) dat("\\textbf{" + h.ten + "}"); };
		const chotKhoi = () => { if (!khoi) return; dongDs(); const k = khoi; khoi = null; let de = k.de.join("\n\n").trim(), pa = ""; const giai = k.giai ? k.giai.join("\n\n").trim() : "";
			if (k.pa) { const dung = /(?:chọn|đáp án)\s*(?:đáp án|là|câu)?\s*:?\s*(?:\\textbf\{)?\s*([A-D])\b/i.exec(giai), n = dung ? "ABCD".indexOf(dung[1].toUpperCase()) : -1; pa = "\n\\choice\n" + k.pa.map((x, i) => "{" + (i === n ? "\\True " : "") + x.replace(/\s*\.{1,2}\s*$/, "").trim() + "}").join("\n"); }
			if (k.tf) pa = "\n\\choiceTF\n" + k.tf.map(x => "{" + x.replace(/\s*\.{1,2}\s*$/, "").trim() + "}").join("\n");
			if (!de && !pa && !giai) return; if (dem[k.k] + 1 !== k.so && k.so) ghi("\\setcounter{" + k.k + "}{" + (k.so - 1) + "}"); dem[k.k] = k.so || dem[k.k] + 1; ghi((k.k === "ex" ? "" : "% " + (k.k === "vd" ? "Ví dụ" : "Bài") + " " + dem[k.k] + "\n") + "\\begin{" + k.k + "}" + (k.ten ? "[" + k.ten + "]" : "") + "\n" + de + pa + (k.giai ? "\n\\loigiai{\n" + giai + "\n}" : "") + "\n\\end{" + k.k + "}"); };
		const xong = () => { dongHop(); chotKhoi(); dongDs(); }, dongDang = () => { xong(); if (dang) { ghi("\\end{dang}"); dang = false; } };
		const deMuc = (cap, s, n, sao) => { (["chapter", "section", "subsection"].includes(cap) ? dongDang : xong)(); if (n && dem[cap] + 1 !== n) ghi("\\setcounter{" + cap + "}{" + (n - 1) + "}"); if (!sao) dem[cap] = n || dem[cap] + 1; const thu = ["chapter", "section", "subsection", "subsubsection"], i = thu.indexOf(cap); thu.slice(i + 1).forEach(k => dem[k] = 0); if (i < 2) dem.dang = dem.vd = dem.bt = dem.ex = 0; ghi("\\" + cap + (sao ? "*" : "") + "{" + chu(s.replace(/\*+/g, "")).replace(/\s*[.:]\s*$/, "") + "}"); };
		// tên đề mục nằm ở (các) dòng sau
		const laMoi = s => /^(?:#+\s*)?(?:\*\*)?\s*(?:CHƯƠNG|BÀI|DẠNG|PHẦN|CHỦ ĐỀ|[A-F]\s*[.)]|\d+\s*[.)]|Câu\s*\d|Bài\s*\d|Ví dụ|\[\[HINH|[-•+]\s)/u.test(s.trim());
		const tenSau = (i, daCo) => { let ten = daCo, j = i, can = !tran(daCo); for (let v = 0; v < 3; v++) { let q = j + 1; while (q < L.length && L[q] === "") q++; if (q >= L.length || typeof L[q] !== "string" || q - j > 3) break; const s = L[q].replace(/^\s*#+\s*/, ""); if (laMoi(L[q]) || tran(s).length > 110) break; if (can ? !(hoa(s) || /^\s*#|^\s*\*\*/.test(L[q])) : !(hoa(ten) && hoa(s))) break; ten = (ten + " " + tran(s)).trim(); j = q; can = false; } return [ten, j]; };
		for (let i = 0; i < L.length; i++) {
			const l0 = L[i]; if (l0 === "") { if (ds) ds.trong = true; if (hop) hop.trong = true; continue; }
			if (typeof l0 !== "string") { l0.y.forEach((s, k) => { if (k === 0 && ds && ds.k === "y" && ds.muc.length && !ds.ngang) dongDs(); muc("y", chu(s), l0.y.length); }); continue; }
			const de = /^\s*(#+)\s*/.exec(l0), l = l0.replace(/^\s*#+\s*/, "").replace(new RegExp("^\\s*(?:" + KH + "\\s*)+", "u"), "").replace(/^\s*(?:[-•*+–]|\d{1,2}\)|[①-⑩])\s+(?=(?:\*\*)?\s*(?:Bài|Câu|Ví dụ)\s+\d+\s*(?:\*\*)?\s*[.:])/u, "").trim(), damHet = /^\*\*[^*]+\*\*\s*:?$/.test(l), s = l.replace(/^\*\*\s*/, "**"), T = tran(l), nang = !!de || damHet; let m; if (!T) continue;
			if ((m = /^\[\[HINH (\d+)\.(\d+)\]\]$/.exec(T))) { if (ds && ds.trong && ds.k !== "itemize") { ds.muc[ds.muc.length - 1].push(T); } else { dongDs(); dat(T); } continue; }
			if (/^\uE000\d+\uE001$/.test(T) && /^\\\[|^\\begin/.test(kho[+T.slice(1, -1)])) { if (ds) ds.muc[ds.muc.length - 1].push(T); else dat(T); if (hop) hop.trong = false; if (ds) ds.trong = false; continue; }
			/* đề mục */
			if ((m = /^(?:CHƯƠNG|Chương|CHUYÊN ĐỀ|Chuyên đề|CHỦ ĐỀ|Chủ đề)\s+(\d+|[IVX]+)\s*[.:–—-]*\s*(.*)$/u.exec(T)) && (nang || hoa(T)) && T.length < 160) { const tr = i, [ten, j] = tenSau(i, m[2]); i = j; let q = j + 1; while (q < L.length && L[q] === "") q++; const lz = !vb && typeof L[q] === "string" && /^(?:#+\s*)?(?:\*\*)?\s*B[àÀ][iI]\s+(\d+)\s*(?:\*\*)?\s*$/.exec(L[q]); let z = q + 1; while (z < L.length && L[z] === "") z++;
				if (lz && typeof L[z] === "string" && /^(?:#+\s*)?(?:\*\*)?\s*[AI]\s*[.)]/.test(L[z])) { const cuoi = tran(L[j].replace(/^\s*#+\s*/, "")); if (cuoi.length < ten.length && ten.endsWith(cuoi)) { chuong = true; deMuc("chapter", ten.slice(0, -cuoi.length).trim(), so(m[1])); deMuc("section", cuoi, +lz[1]); i = q; continue; } }
				if (ten || !vb) { chuong = true; deMuc("chapter", ten || T, so(m[1])); } continue; }
			// tên bài in hoa đứng một mình ngay trước mục "A. …" (số bài nằm trong hình trang trí hoặc ở dòng dưới)
			if (!vb && de && hoa(T) && T.length > 12 && T.length < 160 && !laMoi(L[i]) && !/^(?:L[ÝÍ] THUYẾT|TÓM TẮT|TRẮC NGHIỆM|TỰ LUẬN|LUYỆN TẬP|CÂU HỎI|KIẾN THỨC)/.test(T)) { const sau = v => { v++; while (v < L.length && L[v] === "") v++; return v; }, q = sau(i), lb = typeof L[q] === "string" && /^(?:#+\s*)?(?:\*\*)?\s*B[àÀ][iI]\s+(\d+)\s*(?:\*\*)?\s*$/.exec(L[q]), z = lb ? sau(q) : q; if (typeof L[z] === "string" && /^(?:#+\s*)?(?:\*\*)?\s*[AI]\s*[.)]/.test(L[z])) { deMuc("section", T, lb ? +lb[1] : 0); if (lb) i = q; continue; } }
			if (!vb && (m = /^(?:BÀI|Bài|§)\s*(\d+|[IVX]+)\s*[.:–—-]*\s*(.*)$/u.exec(T)) && (/^BÀI/.test(T) || m[2] && hoa(m[2])) && T.length < 160) { const [ten, j] = tenSau(i, m[2]); i = j; deMuc("section", ten || T, so(m[1])); continue; }
			if (!vb && (m = /^(?:DẠNG|Dạng)(?:\s+(?:TOÁN|toán))?\s+(\d+|[IVX]+)\s*[.:–—-]*\s*(.*)$/u.exec(T)) && (nang || /^DẠNG/.test(T) || /^Dạng\s+\d+\s*[.:]/.test(T)) && T.length < 200) { const [ten, j] = tenSau(i, m[2]); i = j; dongDang(); const n = so(m[1]); if (n && dem.dang + 1 !== n) ghi("\\setcounter{dang}{" + (n - 1) + "}"); dem.dang = n || dem.dang + 1; dem.vd = 0; ghi("\\begin{dang}{" + chu(ten) + "}"); dang = true; continue; }
			if ((m = /^PHẦN\s+(\d+|[IVX]+)\s*[.:–—-]*\s*(.*)$/u.exec(T))) { xong(); ds4 = /đúng\s*(?:hoặc|,|–|-|\/)?\s*sai/i.test(T); ghi("\\textbf{" + chu(T) + "}"); continue; }
			if (vb && (m = /^(\d{1,2}(?:\.\d{1,2}){0,3})\s*[.)]?\s+(\p{Lu}.*)$/u.exec(T)) && (nang || /^\d+\.\d/.test(T)) && T.length < 150 && !/[.;,]$/.test(T)) { const q = m[1].split(".").map(Number), cap = ["section", "subsection", "subsubsection"][Math.min(2, Math.max(0, q.length - (chuong || q.length > 1 && dem.section === 0 && dem.chapter ? 2 : 1)))]; deMuc(cap, m[2], q[q.length - 1]); continue; }
			if (!vb && (m = /^([A-H]|[IVX]+)\s*[.)]\s*(.+)$/u.exec(T)) && T.length < 130 && !/\sB\s*[.)].*\sC\s*[.)]/.test(T) && (hoa(m[2]) || nang) && !(khoi && khoi.k === "ex" && !hoa(m[2]))) { deMuc("subsection", m[2], /^[A-H]$/.test(m[1]) && !(m[1] === "C" || m[1] === "D") || dem.subsection ? /^[A-H]$/.test(m[1]) ? m[1].charCodeAt(0) - 64 : so(m[1]) : so(m[1])); continue; }
			if (!vb && (nang || /^\*\*\s*\d{1,2}\s*[.)]?\s*\*\*\s*\p{L}/u.test(l) && !/[.;,]$/.test(T)) && (m = /^(\d{1,2})\s*[.)]?\s+(\p{L}.*)$/u.exec(T)) && T.length < 130) { deMuc("subsubsection", m[2], +m[1]); continue; }
			/* khối bài toán */
			if ((m = /^(?:\*\*)?\s*(Ví dụ|VÍ DỤ|Bài tập|Bài toán|Bài|Câu)(?:\s+(\d{1,3})(?:\.\d+)?)?\s*((?:\(|\[)[^)\]]{1,50}[)\]])?\s*(?:[.:]\s*(?:\*\*)?|\*\*\s*[.:]?)\s*(.*)$/u.exec(s)) && !vb && (m[2] || /^ví dụ/i.test(m[1]))) { xong(); khoi = { k: /^ví/i.test(m[1]) ? "vd" : /^Câu/.test(m[1]) ? "ex" : "bt", so: +m[2] || 0, ten: m[3] ? chu(m[3].slice(1, -1)) : "", de: [], giai: null }; const c = m[4]; if (tran(c)) { const y = tachY(" " + c); if (y) { if (y.dau) khoi.de.push(chu(y.dau)); y.ds.forEach(z => muc("y", chu(z), y.ds.length)); } else khoi.de.push(chu(c)); } continue; }
			if (/^(?:Lời giải|LỜI GIẢI|Bài giải|BÀI GIẢI|Hướng dẫn giải|HƯỚNG DẪN GIẢI|Giải|Hướng dẫn)(?:\s+chi tiết)?\s*[.:]?$/.test(T) || (m = /^(?:\*\*)?\s*(?:Lời giải|Bài giải|Hướng dẫn giải)\s*(?:[.:]\s*(?:\*\*)?|\*\*\s*[.:]?)\s*(\S.*)$/.exec(s))) { dongHop(); dongDs(); if (khoi && !khoi.giai) khoi.giai = []; else if (!khoi) ghi("\\textbf{Lời giải.}"); if (m && m[1]) dat(chu(m[1])); continue; }
			if (!vb && /^(?:BÀI TẬP|LUYỆN TẬP|CÂU HỎI|TỰ LUẬN|TRẮC NGHIỆM)/.test(T) && hoa(T) && T.length < 90) { xong(); ghi("\\begin{center}\n\\textbf{" + chu(T) + "}\n\\end{center}"); if (nang || 1) dem.bt = dem.bt; continue; }
			/* phương án trắc nghiệm */
			if (khoi && khoi.k === "ex" && !khoi.giai && /^(?:\*\*)?\s*A\s*[.)]/.test(l)) { const g = []; let j = i; for (; j < L.length && j < i + 14; j++) { if (typeof L[j] !== "string") break; if (L[j] === "") { continue; } if (j > i && laMoi(L[j]) && !/^\s*(?:\*\*)?\s*[B-D]\s*[.)]/.test(L[j]) && !/\[\[HINH/.test(L[j])) break; g.push(L[j]); if (/(?:^|\s)(?:\*\*)?D\s*[.)]/.test(L[j]) && !/D\s*[.)](?:\*\*)?\s*$/.test(L[j])) { j++; break; } } const x = (" " + g.join(" ")).replace(/\*\*\s*([A-D])\s*([.)])\s*\*\*/g, " $1$2 ").replace(/\*\*/g, "").split(/\s([A-D])\s*[.)](?=\s|\uE000|\d|-|\[|\p{L}|$)/u); const pa = []; for (let q = 1, c = 0; q < x.length; q += 2) { if (x[q] === "ABCD"[c]) { pa.push(x[q + 1] || ""); c++; } else if (pa.length) pa[pa.length - 1] += " " + x[q] + "." + (x[q + 1] || ""); } if (pa.length === 4 && pa.every(z => z.trim())) { dongDs(); khoi.pa = pa.map(chu); i = j - 1; continue; } }
			/* định nghĩa, định lí, chú ý… */
			{ const bo = (vb ? MT_VB : MT_DC).find(([r]) => r.test(T)); if (bo && (m = /^(?:\*\*)?\s*(\p{L}+ \p{L}+(?: giải)?)\s*(\d+(?:\.\d+)*)?\s*(\([^)]{1,60}\))?\s*(?:[.:]\s*(?:\*\*)?|\*\*\s*[.:]?)\s*(.*)$/u.exec(s) || nang && (m = /^(\p{L}+ \p{L}+(?: giải)?)\s*(\d+(?:\.\d+)*)?\s*(\([^)]{1,60}\))?()$/u.exec(T))) && bo[0].test(m[1]) && !(khoi && khoi.giai && bo[1] !== "cy" && bo[1] !== "nx")) { if (khoi) { dongDs(); if (khoi.giai) { dat("\\textbf{" + chu(m[1]) + ":} " + chu(m[4] || "")); continue; } xong(); } dongHop(); dongDs(); hop = { k: bo[1], ten: m[3] ? chu(m[3].slice(1, -1)) : "", nd: [], mo: !tran(m[4] || "") || /:\s*$/.test(tran(m[4])) }; if (tran(m[4] || "")) hop.nd.push(chu(m[4])); continue; } }
			if (vb && /^(?:\*\*|\*)?\s*Chứng minh\s*(?:\*\*|\*)?\s*[.:]/.test(l)) { xong(); hop = { k: "proof", ten: "", nd: [], mo: true, cm: true }; const c = l.replace(/^[*\s]*Chứng minh[*\s]*[.:][*\s]*/, ""); if (tran(c)) hop.nd.push(chu(c)); continue; }
			/* gạch đầu dòng, ý a) b), ①② */
			if ((m = /^([-•*+–])\s+(\S.*)$/.exec(l)) && !/^\*\*/.test(l)) { muc("itemize", chu(m[2])); if (hop) hop.trong = false; continue; }
			if ((m = new RegExp("^([" + TRON + "])\\s*(\\S.*)$").exec(l)) || (m = /^(\d{1,2})\)\s+(\S.*)$/.exec(l))) { muc("tron", chu(m[2])); if (hop) hop.trong = false; continue; }
			if ((m = /^(?:\*\*)?\s*([a-l])\s*\)\s*(?:\*\*)?\s*(\S.*)$/.exec(l))) { const n = m[1].charCodeAt(0) - 97; if (ds && ds.k === "y" && n === ds.muc.length || (!ds || ds.k !== "y") && n === 0) { muc("y", chu(m[2])); if (hop) hop.trong = false; continue; } if (n === 0) { dongDs(); muc("y", chu(m[2])); continue; } }
			if (!de && (m = /^(?:\*\*)?\s*([a-l])\s*\.\s*(?:\*\*)?\s*(\S.*)$/.exec(l))) { const n = m[1].charCodeAt(0) - 97; if (ds && ds.k === "y" && n === ds.muc.length || khoi && n === 0 && !(ds && ds.k === "y")) { muc("y", chu(m[2])); continue; } }
			/* đề mục không đánh số */
			if (de && T.length < 110 && !/[.;,:]$/.test(T) && !/^\uE000/.test(T)) { deMuc(vb ? "subsection" : "subsubsection", T, 0, true); continue; }
			/* đoạn văn thường */
			const c = chu(l); if (!c) continue;
			if (/^Hình\s+\d+[^.]{0,60}\.?$/.test(T) && /(?:\]\]|\\textit\{Hình \d[^}]*\}\n\\end\{center\})$/.test(((khoi ? khoi.giai || khoi.de : hop ? hop.nd : ra).slice(-1)[0] || ""))) { dat("\\begin{center}\n\\textit{" + T + "}\n\\end{center}"); continue; }
			if (ds) { const o = ds.muc[ds.muc.length - 1]; if (!ds.trong || /^\p{Ll}/u.test(T)) { o[o.length - 1] = /\uE001$/.test(o[o.length - 1]) && o.length > 1 ? o[o.length - 1] + "\n" + c : o[o.length - 1] + " " + c; ds.trong = false; continue; } dongDs(); }
			if (hop && !hop.mo && hop.trong && !/^\p{Ll}/u.test(T)) { if (!hop.cm) dongHop(); } if (hop) { if (hop.mo && !hop.cm && !/:\s*$/.test(T)) hop.mo = false; hop.trong = false; }
			const o = khoi ? khoi.giai || khoi.de : hop ? hop.nd : ra, cu = o[o.length - 1]; if (L[i - 1] && L[i - 1] !== "" && typeof L[i - 1] === "string" && cu && !/(?:\]\]|\})$/.test(cu) && !/^\\(?:begin|end|chapter|section|sub|set)/.test(cu)) o[o.length - 1] = cu + (khoi && khoi.giai || /[.:;!?]$/.test(cu) ? "\n\n" : " ") + c; else dat(c);
			if (hop && hop.cm && /(?:\uE000\d+\uE001|□|■|∎)\s*$/.test(T) && /\\(?:square|blacksquare|Box|qed)\$?$/.test((kho[+(/\uE000(\d+)\uE001\s*$/.exec(T) || [0, -1])[1]] || "").replace(/\s/g, ""))) dongHop();
		}
		dongDang(); let r = ra.join("\n\n"); for (let k = 0; k < 4 && /\uE000/.test(r); k++) r = r.replace(/\uE000(\d+)\uE001/g, (_, i) => kho[+i]);
		r = r.replace(/\uE003/g, ", ").replace(/\$\$/g, "$ $").replace(/(\S)[ \t]+(?=[.,;:!?](?:\s|$))/gm, "$1").replace(/[ \t]+$/gm, "").replace(/\n{3,}/g, "\n\n");
		// câu Đúng/Sai: bốn ý a) b) c) d) ngay sau Câu trong PHẦN II
		if (ds4 || /PHẦN II[^I]/.test(r)) { let bat = false; r = r.split(/(?=\\textbf\{PHẦN )/).map(p => { bat = /^\\textbf\{PHẦN [^}]*(?:đúng|Đúng)[^}]*sai/i.test(p); return bat ? p.replace(/(\\begin\{ex\}(?:(?!\\end\{ex\}|\\choice)[\s\S])*?)(?:\\begin\{multicols\}\{\d\}\s*)?\\begin\{enumerate\}\s*\\item ((?:(?!\\end\{enumerate\}|\\begin)[\s\S])*?)\\end\{enumerate\}(?:\s*\\end\{multicols\})?/g, (m, a, b) => { b = b.replace(/((?:\s*\[\[HINH [\d.]+\]\])+)\s*$/, (_, h) => { a = a.replace(/\s*$/, "\n\n") + h.trim() + "\n\n"; return "\n"; }); const y = b.split(/\n\\item /).map(z => z.trim().replace(/\s*\.$/, "")); return y.length === 4 ? a + "\\choiceTF\n" + y.map(z => "{" + z + "}").join("\n") + "\n" : m; }) : p; }).join(""); }
		return { vb: r.trim() + "\n", canhBao };
	}
	return { goKhung, goCan, gopHang, moNhan, dung, gomTrang };
})();

const NHAN_B64 = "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";

	const ngu = t => new Promise(r => setTimeout(r, t)), dungLai = s => { if (s && s.aborted) throw Object.assign(new Error("đã dừng"), { dung: true }); };
	const nap = async (u, o) => { try { return await fetch(GOC + u, o); } catch (e) { throw Object.assign(new Error("chưa kết nối được bộ đọc trên máy — mở biểu tượng “KMath - Bộ đọc trên máy” ngoài màn hình rồi thử lại (trình duyệt hỏi quyền truy cập mạng cục bộ thì bấm Cho phép)"), { chuaMo: true }); } };
	const goi = async (u, b) => { const r = await nap(u, b ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(b) } : {}); if (!r.ok) throw new Error("bộ đọc trên máy báo lỗi " + r.status + ": " + (await r.text()).slice(0, 160)); return r.json(); };
	const dsMay = async () => (await goi("/models")).data || [], tt = async m => { const x = (await dsMay()).find(d => d.id === m); return x ? x.status : null; };
	// { mo: true, che: "gpu" | "cpu" } — ném lỗi có .chuaMo khi máy chưa chạy bộ đọc
	async function kiemTra() { const ds = (await dsMay()).map(d => d.id), m = ds.includes(CO_GPU) ? CO_GPU : ds.includes(CO_CPU) ? CO_CPU : null; if (!m) throw new Error("cổng 8766 đang do chương trình khác dùng"); return { mo: true, moHinh: m, che: m === CO_GPU ? "gpu" : "cpu", ds }; }
	async function napMay(m, bao) { let s = await tt(m); if (!s) throw new Error("bộ đọc trên máy thiếu mô hình " + m + " — cài lại bộ đọc"); if (s.value === "loaded") return; if (s.value !== "loading") { for (const d of await dsMay()) if (d.id !== m && d.status.value === "loaded") await goMay(d.id); await goi("/models/load", { model: m }); } if (bao) bao("Đang mở bộ đọc trên máy…"); for (let i = 0; i < 900; i++) { s = await tt(m); if (s.value === "loaded") return; if (s.value !== "loading" && i > 3) throw new Error("không mở được mô hình đọc (máy có thể thiếu bộ nhớ trống)"); await ngu(200); } throw new Error("mô hình đọc mở quá lâu"); }
	async function goMay(m) { try { await goi("/models/unload", { model: m }); } catch (e) { return; } for (let i = 0; i < 100; i++) { const s = await tt(m); if (!s || s.value === "unloaded") return; await ngu(100); } }
	/* ---- ảnh ---- */
	const tam = (w, h) => { if (typeof OffscreenCanvas < "u") return new OffscreenCanvas(w, h); const c = document.createElement("canvas"); c.width = w; c.height = h; return c; };
	const png = async c => new Uint8Array(await (c.convertToBlob ? await c.convertToBlob({ type: "image/png" }) : await new Promise(r => c.toBlob(r, "image/png"))).arrayBuffer());
	const b64 = u => { let s = ""; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); };
	const xamPng = async a => { const c = tam(a.w, a.h), x = c.getContext("2d"), d = x.createImageData(a.w, a.h); for (let i = 0, j = 0; i < a.d.length; i++, j += 4) { d.data[j] = d.data[j + 1] = d.data[j + 2] = a.d[i]; d.data[j + 3] = 255; } x.putImageData(d, 0, 0); return b64(await png(c)); };
	// lớp chữ có sẵn trong PDF (đề soạn bằng Word / LaTeX): để soát lại chữ mô hình đọc và biết "Câu n" nằm ở đâu
	async function layLop(t, v) { try { const it = (await t.getTextContent()).items.filter(x => x.str !== undefined), o = it.filter(x => x.str.trim()).map(x => { const [X, Y] = v.convertToViewportPoint(x.transform[4], x.transform[5]); return { s: x.str, x: X, y: Y, r: (x.width || 0) * DPI / 72 }; }).sort((a, b) => a.y - b.y), h = []; for (const x of o) { const k = h[h.length - 1]; if (k && x.y - k.y < 7) k.ds.push(x); else h.push({ y: x.y, ds: [x] }); }
		const dong = h.map(k => { let s = "", e = null; for (const x of k.ds.sort((a, b) => a.x - b.x)) { s += (e !== null && x.x - e > 3 ? " " : "") + x.s; e = x.x + x.r; } return { y: k.y, s: s.normalize("NFC") }; }); return { chu: it.map(x => x.str + (x.hasEOL ? "\n" : "")).join(""), dong: dong.map(d => d.s).join("\n"), moc: dong.map(d => { const m = /^\W*(?:Câu|CÂU)\s*(\d+)\s*[.:]/u.exec(d.s); return m && { so: m[1], y: d.y }; }).filter(Boolean) }; } catch (e) { return null; } }
	const soat = (j, im) => { const l = im.lop; if (!l || !j.khoi.length) return j; const N = "\n\u0001\n", r = soatLop(j.khoi.map(k => k.chu).join(N), l.chu); if (r.tin) { r.s.split(N).forEach((s, i) => j.khoi[i].chu = s); j.tin = true; j.moc = l.moc; if (r.doi.length) console.info("[KMath] trang " + j.p + ": sửa theo lớp chữ PDF", r.doi); } if (/ĐÁP\s+ÁN/.test(l.dong)) { j.tinKhoa = true; j.lop = l.dong; } return j; };
	async function layTrang(pdf, p) { const t = await pdf.getPage(p), v = t.getViewport({ scale: DPI / 72 }), c = tam(Math.round(v.width), Math.round(v.height)), x = c.getContext("2d", { willReadFrequently: true }); x.fillStyle = "#fff"; x.fillRect(0, 0, c.width, c.height); await t.render({ canvasContext: x, viewport: v, canvas: c, intent: "print" }).promise; const q = x.getImageData(0, 0, c.width, c.height).data, d = new Uint8Array(c.width * c.height); for (let i = 0, j = 0; i < d.length; i++, j += 4) d[i] = (q[j] * 299 + q[j + 1] * 587 + q[j + 2] * 114 + 500) / 1000; const lop = await layLop(t, v); if (t.cleanup) t.cleanup(); return { w: c.width, h: c.height, d, c, lop }; }
	async function catHinh(im, h, sach) { const w = h.x1 - h.x0, k = h.y1 - h.y0, c = tam(w, k), x = c.getContext("2d", { willReadFrequently: true }); x.fillStyle = "#fff"; x.fillRect(0, 0, w, k); x.drawImage(im.c, h.x0, h.y0, w, k, 0, 0, w, k); if (sach) { const d = x.getImageData(0, 0, w, k), q = d.data; for (let i = 0; i < q.length; i += 4) { const m = Math.min(q[i], q[i + 1], q[i + 2]); if (m > sach && Math.max(q[i], q[i + 1], q[i + 2]) - m < 24) q[i] = q[i + 1] = q[i + 2] = 255; } x.putImageData(d, 0, 0); } return png(c); }
	let NHAN = null, SUATV = null; const giaiNen = async u8 => new Uint8Array(await new Response(new Blob([u8]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer());
	async function chuanBi() { if (!NHAN) NHAN = await giaiNen(Uint8Array.from(atob(NHAN_B64), c => c.charCodeAt(0))); if (!SUATV) { const r = await fetch(g.KM_DOC_MAY.bangTv || "tv.json.gz?v=1"); if (!r.ok) throw new Error("không tải được bảng chữ tiếng Việt (tv.json.gz)"); SUATV = taoSuaTv(JSON.parse(new TextDecoder().decode(await giaiNen(new Uint8Array(await r.arrayBuffer()))))); } }
	// xoá vùng hình, đóng nhãn [HINHn] vào giữa để mô hình chép lại đúng chỗ hình
	const NW = 230, NH = 60; function dong(a, h, i) { if (i > 20) return; const r = NHAN.subarray((i - 1) * NW * NH, i * NW * NH); for (let y = h.y0; y <= Math.min(h.y1, a.h - 1); y++) for (let x = h.x0; x <= Math.min(h.x1, a.w - 1); x++) a.d[y * a.w + x] = 255; const s = Math.min(1, (h.x1 - h.x0) / NW, (h.y1 - h.y0) / NH), w = Math.round(NW * s), hh = Math.round(NH * s), X = Math.round((h.x0 + h.x1 - w) / 2), Y = Math.round((h.y0 + h.y1 - hh) / 2); for (let y = 0; y < hh; y++) for (let x = 0; x < w; x++) a.d[(Y + y) * a.w + X + x] = r[Math.min(NH - 1, Math.floor(y / s)) * NW + Math.min(NW - 1, Math.floor(x / s))]; }
	/* ---- hỏi mô hình (đọc theo dòng chảy để bắt sớm khi mô hình lặp) ---- */
	async function hoi(m, anh, chu, toiDa, signal) {
		const ac = new AbortController(), dung = () => ac.abort(); if (signal) signal.addEventListener("abort", dung); let s = "", het = "";
		try {
			const r = await nap("/v1/chat/completions", { method: "POST", signal: ac.signal, headers: { "Content-Type": "application/json" }, body: JSON.stringify({ model: m, temperature: 0, max_tokens: toiDa, cache_prompt: false, stream: true, messages: [{ role: "user", content: [{ type: "image_url", image_url: { url: "data:image/png;base64," + anh } }].concat(chu ? [{ type: "text", text: chu }] : []) }] }) });
			if (!r.ok) throw new Error("bộ đọc trên máy báo lỗi " + r.status + ": " + (await r.text()).slice(0, 160)); const doc = r.body.getReader(), gm = new TextDecoder(); let dem = "", n = 0;
			while (!het) { const k = await doc.read(); if (k.done) break; dem += gm.decode(k.value, { stream: true }); let i; while ((i = dem.indexOf("\n")) >= 0) { const d = dem.slice(0, i).trim(); dem = dem.slice(i + 1); if (!d.startsWith("data:") || d.includes("[DONE]")) continue; const h = (JSON.parse(d.slice(5)).choices || [])[0]; if (!h) continue; if (h.delta && h.delta.content) { s += h.delta.content; if (++n % 20 === 0 && lap(s)) { het = "lap"; ac.abort(); break; } } if (h.finish_reason) het = h.finish_reason; } }
		} catch (e) { dungLai(signal); if (het !== "lap") throw e; } finally { if (signal) signal.removeEventListener("abort", dung); }
		dungLai(signal); return { s, het };
	}
	// Trang làm mô hình lặp có thể làm bẩn bộ nhớ của nó: chờ các trang đang đọc xong, nạp lại mô hình, đọc lại bằng cỡ ảnh khác
	function taoMay(m, signal) {
		let dang = 0, ban = false, cho = null; const st = { mo: 0 };
		st.hoi = async (anh, chu, toiDa) => { for (;;) { dungLai(signal); if (!ban) break; if (!cho) cho = (async () => { try { while (dang) await ngu(50); await goMay(m); await napMay(m); st.mo++; ban = false; } finally { cho = null; } })(); await cho; } dang++; try { const q = await hoi(m, anh, chu, toiDa, signal); if (q.het === "lap") ban = true; return q; } catch (e) { if (!e.dung && !e.chuaMo) ban = true; throw e; } finally { dang--; } };
		return st;
	}
	async function docGpu(may, im) { let q, lan = 0; for (const co of [1540, 1512, 1456]) { lan++; q = await may.hoi(await xamPng(thu(im, co / Math.max(im.w, im.h))), "", 4000); if (q.het === "stop") return { ...q, lan }; }
		// vẫn kẹt: cắt đôi trang ở khoảng trắng rộng nhất gần giữa
		let gi = Math.round(im.h / 2), t = 0, tot = -1; for (let y = Math.round(im.h * .3); y < im.h * .7; y++) { let d = 0; for (let x = 0; x < im.w; x += 3) if (im.d[y * im.w + x] < 140) d++; if (!d) t++; else { if (t > tot) { tot = t; gi = y - (t >> 1); } t = 0; } }
		const nua = async a => may.hoi(await xamPng(thu(a, 1400 / Math.max(a.w, a.h))), "", 4000), a = await nua(L.cat(im, 0, 0, im.w - 1, gi)), b = await nua(L.cat(im, 0, gi + 1, im.w - 1, im.h - 1)); return { s: a.s + "\n" + b.s, het: a.het === "stop" && b.het === "stop" ? "stop" : "lap", lan: lan + 1 }; }
	async function docTrangMay(may, che, pdf, p, sach, tl) {
		const im = await layTrang(pdf, p), tim = tl ? TL.goKhung(im) : che === "gpu" ? TL.goCan(im) : im, K = L.tachKhoi(tim, che === "gpu" ? 2 : 3); if (che === "gpu") K.hinh = mep(tl ? tim : im, K.hinh); K.hinh = TL.moNhan(tl ? tim : im, K.hinh); if (tl) K.hinh = TL.gopHang(tim, K.hinh); const anh = {}; for (let i = 0; i < K.hinh.length; i++) { const h = K.hinh[i]; anh["trang-" + p + "-h" + (i + 1) + ".png"] = { png: await catHinh(im, h, sach), wPt: (h.x1 - h.x0) * 72 / DPI, hPt: (h.y1 - h.y0) * 72 / DPI, p, vung: [h.x0, h.y0, h.x1, h.y1].map(v => v * 72 / DPI) }; } im.c = null;
		if (!K.khoi.length && !K.hinh.length) return { j: { p, hinh: [], khoi: [], ...(che === "gpu" ? { bo: [] } : {}) }, anh, ok: true };
		if (che === "gpu") { const goc = im.d.slice(); K.hinh.forEach((h, i) => dong(im, h, i + 1)); let q = await docGpu(may, im); if (!tl && K.hinh.length && /ĐÁP\s+ÁN/.test(q.s) && !/Câu\s*\d+[.:][^\n|<]{70,}/.test(q.s) && !(im.lop && /ĐÁP\s+ÁN/.test(im.lop.dong))) { /* trang chỉ có bảng đáp án: đọc cả bảng, không cất thành hình */ im.d = goc; q = await docGpu(may, im); K.hinh = []; } return { j: soat({ p, hinh: K.hinh, bo: K.khoi, khoi: [{ x0: 0, y0: 0, x1: im.w, y1: im.h, chu: q.s }] }, im), anh, ok: q.het === "stop", lan: q.lan }; }
		const khoi = []; let ok = true; for (const k of K.khoi) { const q = await may.hoi(await xamPng(thu(L.cat(im, k.x0 - 8, k.y0 - 6, k.x1 + 8, k.y1 + 6, K.hinh, 12), .6)), "OCR:", 900); if (q.het !== "stop") ok = false; khoi.push({ ...k, chu: q.s }); } return { j: soat({ p, hinh: K.hinh, khoi }, im), anh, ok };
	}
	// đề cương, văn bản: { vb, hinh (theo mẫu của tai-lieu.js), anh, trangTho }
	function ghepTaiLieu(kq, loai) { const tep = kq.map(r => JSON.parse(JSON.stringify(r.j))).sort((a, b) => a.p - b.p), H = ghepDe(Object.assign([], { taiLieu: loai }), "trang", null, SUATV), r = TL.dung(tep, loai, H), hinh = [], anh = {}; let so = 0; for (const x of kq.slice().sort((a, b) => a.j.p - b.j.p)) x.j.hinh.forEach((h, i) => { const ma = x.j.p + "." + (i + 1); if (!r.vb.includes("[[HINH " + ma + "]]")) return; const ten = "hinh" + (++so) + ".png", rong = Math.max(1, Math.min(15, +((h.x1 - h.x0) / DPI * 2.54).toFixed(1))); anh[ten] = Object.assign({}, x.anh["trang-" + x.j.p + "-h" + (i + 1) + ".png"], { rong }); hinh.push({ ma, ten, rong, chuThich: "", y: 1 }); }); return { vb: r.vb, hinh, anh, trangTho: tep }; }
	const nhoTrang = new Map(); const vanTay = async u8 => Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256", u8)).slice(0, 12), x => x.toString(16).padStart(2, "0")).join("");
	async function pdfSangLatex(bytes, tc) {
		tc = tc || {}; const tl = tc.loai === "decuong" || tc.loai === "vanban", bao = tc.baoTienDo || (() => { }), bt = tc.baoTrang || (() => { }), T = tc.boLuat, signal = tc.signal; bao("Đang kết nối bộ đọc trên máy…"); const k = await kiemTra(), khoa = await vanTay(bytes); await Promise.all([chuanBi(), napMay(k.moHinh, bao)]);
		const pdf = await g.pdfjsLib.getDocument({ data: bytes.slice(), isEvalSupported: false }).promise, kq = [], canhBao = [], hong = [], t0 = Date.now();
		try {
			const ds = (tc.trangChon || Array.from({ length: pdf.numPages }, (_, i) => i + 1)).slice(), n = ds.length, may = taoMay(k.moHinh, signal); let i = 0, xong = 0, doc = 0; const lai = new Set(tc.docLai || []);
			bao("Bộ đọc trên máy (" + (k.che === "gpu" ? "card đồ hoạ" : "CPU") + "): đang đọc " + n + " trang…"); const tho = async () => { while (i < n) { const p = ds[i++], id = khoa + "|" + p + "|" + k.che + "|" + (tc.lamSachNen || 0) + (tl ? "|tl" : ""); let r = lai.has(p) ? null : nhoTrang.get(id); const cu = !!r; if (!r) { bt(p, "dang"); dungLai(signal); try { r = await docTrangMay(may, k.che, pdf, p, tc.lamSachNen || 0, tl); doc++; if (r.ok) nhoTrang.set(id, r); else canhBao.push("Trang " + p + ": mô hình đọc bị lặp, nội dung có thể thiếu — đối chiếu với bản gốc."); } catch (e) { if (e.dung || e.chuaMo) throw e; console.error("[KMath] bộ đọc trên máy, trang " + p, e); hong.push(p); canhBao.push("Trang " + p + ": không đọc được (" + e.message + ")"); bt(p, "loi", e.message); xong++; continue; } } kq.push(r); xong++; bt(p, cu ? "nho" : "xong"); const con = doc ? Math.round((Date.now() - t0) / doc * (n - xong) / 1000) : 0; bao("Bộ đọc trên máy (" + (k.che === "gpu" ? "card đồ hoạ" : "CPU") + "): xong " + xong + "/" + n + " trang" + (con ? " · còn khoảng " + (con > 90 ? Math.round(con / 60) + " phút" : con + " giây") : "")); } };
			await Promise.all(Array.from({ length: k.che === "gpu" ? 3 : 1 }, tho)); if (!kq.length) throw new Error(canhBao[0] || "không đọc được trang nào"); if (nhoTrang.size > 400) nhoTrang.clear();
			if (tl) { bao("Đang dựng cấu trúc tài liệu…"); await ngu(0); return Object.assign(ghepTaiLieu(kq, tc.loai), { canhBao, soTrang: n, trangChuaDoc: hong, giay: (Date.now() - t0) / 1000 }); } bao("Đang ghép đề theo gói ex_test…"); await ngu(0); const tep = kq.map(r => JSON.parse(JSON.stringify(r.j))).sort((a, b) => a.p - b.p), r = ghepDe(tep, "trang", T, SUATV), anh = {}; if (T.suaUnicode) r.tex = T.suaUnicode(r.tex); r.tex = r.tex.replace(/\\sqrt\$(\d+(?:\{,\}\d+)?)/g, "\\sqrt{$1}$$"); for (const x of kq) for (const t in x.anh) if (r.tex.includes(t)) anh[t] = x.anh[t];
			r.thieu.forEach(c => canhBao.push("Câu " + c.split(":")[1] + ": chưa tách đủ bốn phương án — đối chiếu với bản gốc.")); if (r.dapAn) { const d = r.dapAn, n = d.tn + d.ds + d.tln; canhBao.push(n ? "Đã điền đáp án cho " + n + "/" + d.cau + " câu theo bảng đáp án ở cuối đề" + (n < d.cau ? " (chưa điền được: " + [["tn", "trắc nghiệm"], ["ds", "đúng sai"], ["tln", "trả lời ngắn"]].filter(([l]) => r.dem[l] > d[l]).map(([l, t]) => r.dem[l] - d[l] + " câu " + t).join(", ") + ")" : "") + " — đối chiếu lại trước khi dùng." : "Cuối đề có bảng đáp án nhưng không khớp số câu nên chưa điền vào đề."); } r.nhanNhay.forEach(c => canhBao.push("Số câu nhảy " + c + " — kiểm tra có sót câu không."));
			console.info("[KMath] bộ đọc trên máy:", { che: k.che, trang: n, docMoi: doc, giay: (Date.now() - t0) / 1000, napLai: may.mo, soCau: r.soCau, dem: r.dem, loiCan: r.loiCan }); return { tex: r.tex, tho: r.tho, anh, canhBao, soTrang: n, trangChuaDoc: hong, soCau: r.soCau, giay: (Date.now() - t0) / 1000, trangTho: tep };
		} finally { try { pdf.destroy(); } catch (e) { } if (tc.xongThiGo) goMay(k.moHinh); }
	}
	g.KM_DOC_MAY = { pdfSangLatex, kiemTra, goMay, xoaNho: () => nhoTrang.clear(), ghepDe, taoSuaTv, chinhCuoi, _soatLop: soatLop, _L: L, _TL: TL, GOC };
})(typeof window < "u" ? window : globalThis);
