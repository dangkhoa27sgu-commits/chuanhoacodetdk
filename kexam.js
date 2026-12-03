/* ===== K-Exam — trang đề thi riêng của từng giáo viên (kexam.html?gv=<uid GV>) =====
   Học sinh đăng ký tài khoản (tên đăng nhập + mật khẩu + họ tên), máy nhớ đăng nhập,
   xem đề theo Khối 10/11/12 rồi vào làm bài bằng link Thi Online sẵn có (index.html?thi=MÃ). */
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js";
import { getAuth, onAuthStateChanged, signInWithEmailAndPassword, createUserWithEmailAndPassword, updateProfile, signOut } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js";
import { getFirestore, doc, getDoc, setDoc, collection, query, where, getDocs, serverTimestamp } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js";
import { firebaseConfig } from "./cauhinh.js";

const DUOI = "@kexam.local";
const RE_TEN = /^[a-z0-9]{3,20}$/;
const auth = getAuth(initializeApp(firebaseConfig)), db = getFirestore();
const $ = id => document.getElementById(id);
const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const docNho = k => { try { return localStorage.getItem(k); } catch (e) { return null; } };
const ghiNho = (k, v) => { try { localStorage.setItem(k, v); } catch (e) { } };

let GV = (new URLSearchParams(location.search).get("gv") || "").trim();
if (GV) ghiNho("kexam_gv", GV); else GV = docNho("kexam_gv") || "";
const GV_HOP_LE = /^[A-Za-z0-9]{10,64}$/.test(GV);

function man(ten) { ["manTai", "manLoi", "manTK", "manDe"].forEach(m => { $(m).hidden = m !== ten; }); }
const laKE = u => !!(u && u.email && u.email.endsWith(DUOI));
const tenDNCua = u => u.email.slice(0, -DUOI.length);

/* ---------- đăng ký / đăng nhập ---------- */
let CHE = "dk", DANG_DK = false, DANG_DN = false;
function datChe(che) {
	CHE = che;
	$("tabDK").setAttribute("aria-selected", che === "dk"); $("tabDN").setAttribute("aria-selected", che === "dn");
	document.querySelector(".hopTK").classList.toggle("dn", che === "dn");
	$("nutTK").textContent = che === "dk" ? "Đăng ký" : "Đăng nhập";
	$("oMk").autocomplete = che === "dk" ? "new-password" : "current-password";
	$("ghiTK").textContent = che === "dk" ? "Lần đầu vào K-Exam? Tạo tài khoản để làm bài. Đăng ký một lần, lần sau máy tự nhớ." : "Đăng nhập bằng tài khoản K-Exam đã đăng ký.";
	bao("");
}
const bao = (t, ok) => { const b = $("baoTK"); b.textContent = t; b.className = "bao" + (ok ? " ok" : ""); };
$("tabDK").addEventListener("click", () => datChe("dk"));
$("tabDN").addEventListener("click", () => datChe("dn"));
$("nutHienMk").addEventListener("click", () => { const o = $("oMk"), hien = o.type === "password"; o.type = hien ? "text" : "password"; $("nutHienMk").textContent = hien ? "Ẩn" : "Hiện"; });

// tên đăng nhập: tự chuyển chữ thường, báo ngay khi có dấu / ký tự đặc biệt / khoảng trắng
$("oTen").addEventListener("input", () => {
	const o = $("oTen"); o.value = o.value.toLowerCase();
	const sai = o.value && !/^[a-z0-9]*$/.test(o.value);
	o.classList.toggle("sai", sai); $("goiTen").classList.toggle("sai", sai);
	$("goiTen").textContent = sai ? "Chỉ dùng chữ không dấu (a–z) và số, viết liền, không khoảng trắng hay ký tự đặc biệt." : "Chữ không dấu và số, viết liền, 3–20 ký tự.";
});

const LOI = {
	"auth/email-already-in-use": "Tên đăng nhập đã tồn tại — hãy chọn tên khác.",
	"auth/invalid-credential": "Sai tên đăng nhập hoặc mật khẩu.",
	"auth/wrong-password": "Sai tên đăng nhập hoặc mật khẩu.",
	"auth/user-not-found": "Sai tên đăng nhập hoặc mật khẩu.",
	"auth/invalid-email": "Tên đăng nhập không hợp lệ.",
	"auth/weak-password": "Mật khẩu cần ít nhất 6 ký tự.",
	"auth/too-many-requests": "Thử sai quá nhiều lần — đợi vài phút rồi thử lại.",
	"auth/network-request-failed": "Không có mạng — kiểm tra kết nối rồi thử lại.",
	"auth/operation-not-allowed": "Hệ thống chưa bật đăng ký tài khoản. Báo giáo viên bật Email/Password trong Firebase."
};
const loiRa = e => LOI[e && e.code] || "Không thực hiện được (" + ((e && (e.code || e.message)) || e) + ").";

$("formTK").addEventListener("submit", async e => {
	e.preventDefault();
	const ten = $("oTen").value.trim().toLowerCase(), mk = $("oMk").value, hoTen = $("oHoTen").value.normalize("NFC").replace(/\s+/g, " ").trim();
	if (!RE_TEN.test(ten)) { bao("Tên đăng nhập gồm 3–20 chữ không dấu hoặc số, viết liền."); $("oTen").focus(); return; }
	if (CHE === "dk" && !/^[\p{L}\p{M} .'-]{2,60}$/u.test(hoTen)) { bao("Nhập Họ và tên (có dấu, có khoảng cách, không chứa số)."); $("oHoTen").focus(); return; }
	if (mk.length < 6) { bao("Mật khẩu cần ít nhất 6 ký tự."); $("oMk").focus(); return; }
	const nut = $("nutTK"); nut.disabled = true; bao(CHE === "dk" ? "Đang tạo tài khoản…" : "Đang đăng nhập…", true);
	try {
		if (CHE === "dk") {
			DANG_DK = true;
			const kq = await createUserWithEmailAndPassword(auth, ten + DUOI, mk);
			await updateProfile(kq.user, { displayName: hoTen });
			await setDoc(doc(db, "kexamTK", kq.user.uid), { tenDN: ten, hoTen, matKhau: mk, taoLuc: serverTimestamp() });
			await ganGV(kq.user, { tenDN: ten, hoTen, matKhau: mk });
			ghiNho("kexam_da_dk", "1");
			DANG_DK = false;
			await vao(kq.user);
		} else {
			DANG_DN = true;
			const kq = await signInWithEmailAndPassword(auth, ten + DUOI, mk);
			await damBaoHoSo(kq.user, mk);
			DANG_DN = false;
		}
		$("oMk").value = "";
	} catch (er) {
		console.warn("K-Exam tài khoản:", er);
		bao(loiRa(er));
		if (DANG_DK && auth.currentUser) { DANG_DK = false; await vao(auth.currentUser); }   // tài khoản đã tạo, chỉ lỗi ghi hồ sơ
	} finally { DANG_DK = false; DANG_DN = false; nut.disabled = false; }
});

// hồ sơ chung của học sinh (kexamTK/{uid}) + bản ghi trong danh sách của từng GV (kexamHS/{gv}_{uid})
async function damBaoHoSo(u, mk) {
	try {
		const s = await getDoc(doc(db, "kexamTK", u.uid));
		let tk = s.exists() ? s.data() : null;
		if (!tk || (mk && tk.matKhau !== mk)) {
			tk = { tenDN: tenDNCua(u), hoTen: (tk && tk.hoTen) || u.displayName || tenDNCua(u), matKhau: mk || (tk && tk.matKhau) || "" };
			await setDoc(doc(db, "kexamTK", u.uid), Object.assign({ taoLuc: serverTimestamp() }, tk));
		}
		await ganGV(u, tk);
	} catch (e) { console.warn("K-Exam hồ sơ:", e); }
}
async function ganGV(u, tk) {
	if (!GV_HOP_LE || GV === u.uid) return;
	const id = GV + "_" + u.uid, khoa = "kexam_gan_" + id;
	if (docNho(khoa)) return;
	const ref = doc(db, "kexamHS", id);
	if (!(await getDoc(ref)).exists())
		await setDoc(ref, { uid: u.uid, teacherId: GV, tenDN: tk.tenDN, hoTen: tk.hoTen, matKhau: tk.matKhau || "", taoLuc: serverTimestamp(), daXem: false });
	ghiNho(khoa, "1");
}

$("nutDoiTK").addEventListener("click", async () => {
	if (!confirm("Đăng xuất để đổi tài khoản khác?")) return;
	await signOut(auth);
});

/* ---------- danh sách đề ---------- */
let MUC = [], KHOI = docNho("kexam_khoi") || "";
const lucRa = s => { const d = new Date(s); return isNaN(d) ? "" : d.toLocaleString("vi-VN", { day: "2-digit", month: "2-digit", hour: "2-digit", minute: "2-digit" }); };
function trangThai(m) {
	const now = Date.now(), mo = m.moLuc ? new Date(m.moLuc).getTime() : NaN, dong = m.dongLuc ? new Date(m.dongLuc).getTime() : NaN;
	if (m.trangThai === "dong" || (isFinite(dong) && now > dong)) return "dong";
	if (isFinite(mo) && now < mo) return "sap";
	return "mo";
}
const THU_TU = { mo: 0, sap: 1, dong: 2 }, NHAN = { mo: "Đang mở", sap: "Sắp mở", dong: "Đã đóng" };
const daLam = ma => { try { return (JSON.parse(docNho("kmath_thi_" + ma) || "{}").lan || 0) > 0; } catch (e) { return false; } };

// cây thư mục của GV (kexamCay/{gv}): { "10": [{id, ten, con: [...]}], ... }
let CAY = {}, THU = "", TIM = "";
const boDau = t => String(t || "").normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/đ/g, "d").replace(/Đ/g, "D").toLowerCase();
function duyet(ds, f, cha) { (ds || []).forEach(n => { f(n, cha || null); duyet(n.con, f, n); }); }
function timThu(id) { let r = null; if (id) duyet(CAY[KHOI], (n, cha) => { if (n.id === id) r = { n, cha }; }); return r; }
function duongThu(id) { const p = []; let x = timThu(id); while (x) { p.unshift(x.n); x = x.cha ? timThu(x.cha.id) : null; } return p; }
function idsDuoi(n) { const a = [n.id]; duyet(n.con, m => a.push(m.id)); return a; }
const sapDe = (a, b) => (THU_TU[a._tt] - THU_TU[b._tt]) || ((b.taoLuc || 0) - (a.taoLuc || 0));

function theDe(m, hienViTri) {
	const gio = [m.moLuc ? "Mở: " + lucRa(m.moLuc) : "", m.dongLuc ? "Đóng: " + lucRa(m.dongLuc) : ""].filter(Boolean).join(" · ");
	const nut = m._tt === "mo" ? '<a class="nutVao" href="index.html?thi=' + encodeURIComponent(m.ma) + '">Vào làm bài →</a>'
		: '<span class="nutVao tat">' + (m._tt === "sap" ? "Mở lúc " + esc(lucRa(m.moLuc)) : "Đã đóng") + "</span>";
	const vt = hienViTri ? (m._thu ? duongThu(m._thu).map(n => n.ten).join(" › ") : "") : "";
	return '<article class="de ' + m._tt + '"><div class="deDau"><span class="nhan ' + m._tt + '">' + NHAN[m._tt] + '</span><span class="mon">' + esc(m.mon || "Toán") + "</span></div>"
		+ (vt ? '<div class="viTri">📁 ' + esc(vt) + "</div>" : "")
		+ "<h3>" + esc(m.tenDe || "Đề kiểm tra") + "</h3>"
		+ '<div class="ttin"><span>📝 ' + (m.soCau || 0) + " câu</span><span>⏱ " + (m.thoiLuong || 45) + " phút</span>" + (m.khoaMa ? "<span>🔒 Cần mã đề</span>" : "") + "</div>"
		+ (gio ? '<div class="gio">' + esc(gio) + "</div>" : "")
		+ (daLam(m.ma) ? '<div class="daLam">✓ Bạn đã làm đề này trên máy này</div>' : "")
		+ nut + "</article>";
}

function veDe() {
	const dem = { 10: 0, 11: 0, 12: 0 };
	MUC.forEach(m => { if (dem[m.khoi] != null) dem[m.khoi]++; });
	if (!dem[KHOI]) { KHOI = ["10", "11", "12"].find(k => dem[k]) || KHOI || "10"; THU = docNho("kexam_thu_" + KHOI) || ""; }
	document.querySelectorAll("#tabKhoi button").forEach(b => { b.setAttribute("aria-selected", b.dataset.k === KHOI); b.querySelector("i").textContent = dem[b.dataset.k]; });
	const ds = MUC.filter(m => m.khoi === KHOI).map(m => Object.assign({ _tt: trangThai(m), _thu: m.thuMuc && timThu(m.thuMuc) ? m.thuMuc : "" }, m));
	if (THU && !timThu(THU)) THU = "";
	const deDuoi = n => { const a = idsDuoi(n); return ds.filter(m => a.includes(m._thu)); };

	// cây bên trái (chỉ hiện thư mục có đề)
	const nut = (n, sau) => {
		const d = deDuoi(n); if (!d.length) return "";
		const con = (n.con || []).map(c => nut(c, sau + 1)).join(""), mo = THU === n.id || duongThu(THU).some(x => x.id === n.id);
		return '<li><button type="button" class="nutCay' + (THU === n.id ? " on" : "") + (mo ? " mo" : "") + '" data-thu="' + esc(n.id) + '" style="--sau:' + sau + '"><span class="icThu"></span><span class="tenCay">' + esc(n.ten) + "</span><i>" + d.length + "</i></button>"
			+ (con ? "<ul>" + con + "</ul>" : "") + "</li>";
	};
	const cay = (CAY[KHOI] || []).map(n => nut(n, 0)).join("");
	$("cayTM").innerHTML = '<div class="cayDau">Thư mục</div><ul><li><button type="button" class="nutCay goc' + (THU === "" ? " on" : "") + '" data-thu=""><span class="icNha"></span><span class="tenCay">Khối ' + esc(KHOI) + "</span><i>" + ds.length + "</i></button></li>" + cay + "</ul>";
	$("cayTM").hidden = !cay;
	document.querySelector(".khung2").classList.toggle("coCay", !!cay);

	// đường dẫn
	const p = duongThu(THU);
	$("duong").innerHTML = (p.length ? '<button type="button" data-thu="">Khối ' + esc(KHOI) + "</button>" : "<b>Khối " + esc(KHOI) + "</b>")
		+ p.map((n, i) => '<span class="cham">›</span>' + (i === p.length - 1 ? "<b>" + esc(n.ten) + "</b>" : '<button type="button" data-thu="' + esc(n.id) + '">' + esc(n.ten) + "</button>")).join("");

	const q = boDau(TIM.trim());
	let thuCon = [], de;
	if (q) de = ds.filter(m => boDau(m.tenDe).includes(q)).sort(sapDe);
	else {
		const goc = THU ? (timThu(THU).n.con || []) : (CAY[KHOI] || []);
		thuCon = goc.map(n => ({ n, d: deDuoi(n) })).filter(x => x.d.length);
		de = ds.filter(m => m._thu === THU).sort(sapDe);
	}
	$("dsThu").innerHTML = thuCon.map((x, i) => {
		const mo = x.d.filter(m => m._tt === "mo").length, soCon = (x.n.con || []).filter(c => deDuoi(c).length).length;
		return '<button type="button" class="oThu" data-thu="' + esc(x.n.id) + '" style="--mau:' + (i % 6) + '"><span class="oThuIc"></span><span class="oThuChu"><b>' + esc(x.n.ten) + "</b><small>"
			+ x.d.length + " đề" + (soCon ? " · " + soCon + " thư mục" : "") + "</small></span>" + (mo ? '<span class="oThuMo">' + mo + " đang mở</span>" : "") + "</button>";
	}).join("");
	$("khuThu").hidden = !thuCon.length;
	$("nhomDe").hidden = !(thuCon.length && de.length);
	$("nhomDe").textContent = q ? "Kết quả tìm kiếm" : "Đề thi";
	$("dsDe").innerHTML = de.length ? de.map(m => theDe(m, !!q)).join("")
		: thuCon.length ? "" : '<div class="trong">' + (q ? "Không tìm thấy đề nào khớp “" + esc(TIM.trim()) + "”." : THU ? "Thư mục này chưa có đề." : "Chưa có đề nào cho Khối " + esc(KHOI) + ".") + "</div>";
	if (q) { $("nhomDe").hidden = false; $("nhomDe").textContent = "Kết quả tìm kiếm · " + de.length + " đề"; }
}
function denThu(id) {
	THU = id || ""; TIM = ""; $("oTim").value = ""; ghiNho("kexam_thu_" + KHOI, THU); veDe();
	const top = document.querySelector(".khung2").getBoundingClientRect().top + scrollY - 80; if (scrollY > top) scrollTo({ top, behavior: "smooth" });
}
$("manDe").addEventListener("click", e => { const b = e.target.closest("[data-thu]"); if (b) denThu(b.dataset.thu); });
$("oTim").addEventListener("input", () => { TIM = $("oTim").value; veDe(); });
document.querySelectorAll("#tabKhoi button").forEach(b => b.addEventListener("click", () => { KHOI = b.dataset.k; ghiNho("kexam_khoi", KHOI); THU = docNho("kexam_thu_" + KHOI) || ""; TIM = ""; $("oTim").value = ""; veDe(); }));
async function taiDe() {
	$("dsDe").innerHTML = '<div class="trong">Đang tải danh sách đề…</div>';
	try {
		const [s, c] = await Promise.all([getDocs(query(collection(db, "kexamMuc"), where("teacherId", "==", GV))), getDoc(doc(db, "kexamCay", GV)).catch(() => null)]);
		try { CAY = c && c.exists() ? JSON.parse(c.data().cay || "{}") : {}; } catch (e) { CAY = {}; }
		MUC = s.docs.map(d => d.data()).filter(m => ["10", "11", "12"].includes(String(m.khoi))).map(m => Object.assign(m, { khoi: String(m.khoi) }));
		const gv = MUC.filter(m => m.ten1 || m.teacherName).sort((a, b) => (b.taoLuc || 0) - (a.taoLuc || 0))[0];
		if (gv) $("tenGV").textContent = [gv.ten1 || gv.teacherName, gv.ten2].filter(Boolean).join(" · ");
		if (KHOI) THU = docNho("kexam_thu_" + KHOI) || "";
		veDe();
	} catch (e) {
		console.warn("K-Exam tải đề:", e);
		$("dsDe").innerHTML = '<div class="trong">Không tải được danh sách đề (' + esc(e.code || e.message || e) + ").</div>";
	}
}
$("nutTaiLai").addEventListener("click", taiDe);
setInterval(() => { if (!$("manDe").hidden && MUC.length) veDe(); }, 60000);

/* ---------- vào trang ---------- */
async function vao(u) {
	const ke = laKE(u), ten = ke ? (u.displayName || tenDNCua(u)) : (u.displayName || u.email || "Tài khoản");
	$("tkChip").hidden = false; $("tkTen").textContent = ten; $("tkDN").textContent = ke ? tenDNCua(u) : (u.email || "");
	$("tkAv").textContent = (ten.trim().split(/\s+/).pop() || "?")[0].toUpperCase();
	$("chaoTen").textContent = ke || u.displayName ? (ten.trim().split(/\s+/).pop() || "bạn") : "bạn";
	man("manDe");
	if (ke && !DANG_DN) damBaoHoSo(u);
	await taiDe();
}
if (!GV_HOP_LE) { man("manLoi"); }
else onAuthStateChanged(auth, async u => {
	if (DANG_DK) return;
	if (!u || u.isAnonymous) {
		if (u) await signOut(auth);
		$("tkChip").hidden = true;
		datChe(docNho("kexam_da_dk") ? "dn" : "dk");
		man("manTK");
		return;
	}
	await vao(u);
});
