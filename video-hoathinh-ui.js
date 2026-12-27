// KMath — bảng "✨ Hoạt hình toán": chọn mẫu → điền ô → xem thử tại chỗ → chèn vào kịch bản (hoặc cập nhật dòng đang sửa)
(() => {
	"use strict";
	const K = window.KHoatHinh; if (!K) return;
	const { chuan } = K.cc, $ = id => document.getElementById(id), esc = s => String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
	// ba mục "Công thức" dùng lệnh riêng, cùng cách điền ô như kho hoạt hình
	const RIENG = [
		{ id: "biendoi", ten: "biến đổi công thức", nhom: "Công thức", mota: "Mỗi bước một dòng; số hạng chung tự trượt sang chỗ mới", o: [{ k: "buoc", nhan: "Các bước, mỗi dòng một công thức (LaTeX, không cần $)", mac: "x^2-6x+5=0\n(x-1)(x-5)=0\nx=1 \\text{ hoặc } x=5", kieu: "dai" }, { k: "kieu", nhan: "Kiểu", mac: "", kieu: "chon", ds: [["", "Thay tại chỗ"], ["xếp", "Xếp từng dòng, giữ dòng cũ"]] }], loi: () => "Biến đổi từng bước, các bạn để ý các số hạng di chuyển nhé.",
			lenh: (P, ts) => "biendoi" + ngoac([P.kieu, ts]) + ": " + String(P.buoc || "").split("\n").map(z => z.trim().replace(/^\$|\$$/g, "")).filter(Boolean).join(" -> "), doc: (ts, v) => ({ P: { buoc: v.split(/\s*(?:->|→)\s*/).join("\n"), kieu: /x[eế]p/i.test(ts) ? "xếp" : "" }, ts: ts.split("|").filter(z => !/x[eế]p/i.test(z)).join("|") }) },
		{ id: "ctnet", ten: "viết công thức từng nét", nhom: "Công thức", mota: "Công thức lớn hiện ra như đang viết tay", khongGiay: true, o: [{ k: "ct", nhan: "Công thức (LaTeX, không cần $)", mac: "\\int_0^1 x^2\\,dx=\\dfrac13", kieu: "dai" }], loi: () => "Các bạn ghi lại công thức này nhé.", lenh: P => "ct(net): " + String(P.ct || "").replace(/\s*\n\s*/g, " ").trim(), doc: (ts, v) => ({ P: { ct: v }, ts: "" }) },
		{ id: "hinhnet", ten: "dựng hình TikZ từng nét", nhom: "Công thức", mota: "Dán mã TikZ: từng đoạn, từng điểm, từng nhãn hiện theo thứ tự", khongGiay: true, o: [{ k: "ma", nhan: "Mã tikzpicture", mac: "\\begin{tikzpicture}\n\\draw[thick] (0,0)--(5,0)--(1.5,3)--cycle;\n\\draw[red,dashed] (1.5,3)--(1.5,0);\n\\fill (1.5,3) circle (1.5pt) node[above]{$A$};\n\\fill (0,0) circle (1.5pt) node[left]{$B$};\n\\fill (5,0) circle (1.5pt) node[right]{$C$};\n\\fill (1.5,0) circle (1.5pt) node[below]{$H$};\n\\end{tikzpicture}", kieu: "dai", dong: 8 }], loi: () => "Cùng dựng hình theo từng bước nhé.", lenh: P => "hinh(net):\n" + String(P.ma || "").trim() }
	];
	const ngoac = ds => { const z = ds.filter(Boolean); return z.length ? "(" + z.join(" | ") + ")" : ""; };
	const TAT = () => RIENG.concat(K.KHO), NHOM = () => [...new Set(TAT().map(m => m.nhom))], hoaDau = s => s.charAt(0).toUpperCase() + s.slice(1);
	const B = { mo: false, m: null, P: {}, giay: "", co: 1, loi: true, sua: null, phan: null, t0: 0, lan: 0, hen: 0, nhom: "" };

	const lenh = () => { const m = B.m, ts = [B.giay && !m.khongGiay ? String(B.giay).replace(".", ",") + " giây" : "", +B.co !== 1 && !m.khongGiay ? String(B.co) : ""].filter(Boolean).join(" | "); if (m.lenh) return m.lenh(B.P, ts); const P = {}; m.o.forEach(t => { const g = String(B.P[t.k] == null ? "" : B.P[t.k]).trim(); if (g !== "" && !(t.phu && g === t.mac)) P[t.k] = g; }); return K.viet(m, P, ts); };
	const tachLenh = s => { const m = s.match(/^\s*(hoathinh|biendoi|ct|hinh)\s*(?:\(([^)]*)\))?\s*:\s*([\s\S]*)$/i); return m && { k: m[1].toLowerCase(), ts: m[2] || "", v: m[3].trim(), tile: 1, toc: 0, vaos: /net/.test(m[2] || "") ? ["net"] : [] }; };

	function dungKhung() {
		const ban = $("vdHTBan"); if (ban.dataset.da) return; ban.dataset.da = 1;
		ban.innerHTML = '<div class="htNhom" role="tablist" aria-label="Nhóm hoạt hình">' + NHOM().map(n => '<button type="button" role="tab" data-nhom="' + esc(n) + '">' + esc(n) + "</button>").join("") + '</div><div class="htDs" id="htDs"></div><div class="htLam" id="htLam" hidden><div class="htXem"><canvas id="htCv" aria-label="Xem thử hoạt hình" title="Bấm để chạy lại"></canvas><div class="htNap" id="htNap" role="status" hidden><i></i><span></span></div><div class="htLoi" id="htLoi" role="status" hidden></div></div><div class="htForm" id="htForm"></div><div class="htChan"><code id="htLenh"></code><label class="htCo" id="htLoiHop"><input type="checkbox" id="htLoiDoc" checked> Kèm lời đọc gợi ý</label><button type="button" class="vdNutNho" id="htMoi" hidden>＋ Chèn thành dòng mới</button><button type="button" class="vdNutNho htChen" id="htChen">＋ Chèn vào kịch bản</button></div></div>';
		ban.addEventListener("click", e => { const n = e.target.closest("[data-nhom]"), m = e.target.closest("[data-ht]"); if (n) chonNhom(n.dataset.nhom); else if (m) chonMau(TAT().find(z => z.id === m.dataset.ht)); });
		$("htForm").addEventListener("input", docForm); $("htForm").addEventListener("change", docForm); $("htLoiDoc").addEventListener("change", () => { B.loi = $("htLoiDoc").checked; });
		$("htCv").addEventListener("click", () => { B.t0 = performance.now(); }); $("htChen").addEventListener("click", () => chen(false)); $("htMoi").addEventListener("click", () => chen(true));
		chonNhom(NHOM()[0]);
	}
	function chonNhom(n) { B.nhom = n; document.querySelectorAll("#vdHTBan [data-nhom]").forEach(b => { const c = b.dataset.nhom === n; b.classList.toggle("chon", c); b.setAttribute("aria-selected", c); }); $("htDs").innerHTML = TAT().filter(m => m.nhom === n).map(m => '<button type="button" data-ht="' + m.id + '"' + (B.m === m ? ' class="chon"' : "") + "><b>" + esc(hoaDau(m.ten)) + "</b><span>" + esc(m.mota) + "</span></button>").join(""); }
	const oNhap = (t, v) => { const id = "hto_" + chuan(t.k).replace(/[^a-z0-9]/g, "_"), dau = '<label class="htO' + (t.kieu === "dai" || t.kieu === "ham" || t.kieu === "chu" ? " rong" : "") + '"><span>' + esc(t.nhan) + "</span>";
		if (t.kieu === "chon") return dau + '<select id="' + id + '" data-k="' + esc(t.k) + '">' + t.ds.map(z => '<option value="' + esc(z[0]) + '"' + (z[0] === v ? " selected" : "") + ">" + esc(z[1]) + "</option>").join("") + "</select></label>";
		if (t.kieu === "dai") return dau + '<textarea id="' + id + '" data-k="' + esc(t.k) + '" rows="' + (t.dong || 4) + '" spellcheck="false">' + esc(v) + "</textarea></label>";
		return dau + '<input type="text" id="' + id + '" data-k="' + esc(t.k) + '" value="' + esc(v) + '" spellcheck="false" autocomplete="off"' + (t.mac ? ' placeholder="' + esc(t.mac) + '"' : "") + "></label>"; };
	function chonMau(m, P, giay, co, sua) {
		B.m = m; B.P = {}; m.o.forEach(t => { B.P[t.k] = P && P[t.k] != null ? P[t.k] : P ? (t.phu || t.mac === "" ? "" : t.mac) : t.mac; }); B.giay = giay != null ? giay : m.giay || ""; B.co = co || 1; B.sua = sua || null; chonNhom(m.nhom);
		$("htLam").hidden = false; $("htForm").innerHTML = m.o.map(t => oNhap(t, B.P[t.k])).join("") + (m.khongGiay ? "" : '<label class="htO"><span>Độ dài (giây)' + (m.giay ? "" : " — bỏ trống: tự tính") + '</span><input type="number" id="htGiay" min="2" max="60" step="0.5" value="' + esc(B.giay) + '"></label><label class="htO"><span>Cỡ</span><input type="range" id="htCo" min="0.5" max="1.3" step="0.05" value="' + B.co + '"></label>'); capNut(); capNhat();
	}
	function capNut() { const s = B.sua; $("htChen").textContent = s ? "Cập nhật dòng " + s.dong : "＋ Chèn vào kịch bản"; $("htMoi").hidden = !s; $("htLoiHop").hidden = !!s; }
	function docForm() { document.querySelectorAll("#htForm [data-k]").forEach(e => { B.P[e.dataset.k] = e.value; }); if ($("htGiay")) B.giay = $("htGiay").value; if ($("htCo")) B.co = +$("htCo").value; $("htLenh").textContent = lenh(); clearTimeout(B.hen); B.hen = setTimeout(capNhat, 260); }
	async function capNhat() {
		const lan = ++B.lan, s = lenh(), v = tachLenh(s), bao = [], o = { cw: 900, u: 1, doc: $("vdKho").value !== "ngang", hMax: 0 }; if (!o.doc) o.cw = 1744; $("htLenh").textContent = s; let e = null, loi = "";
		clearTimeout(B.henNap); B.henNap = setTimeout(() => { if (lan !== B.lan) return; $("htNap").lastChild.textContent = B.daNap ? "Đang vẽ…" : "Đang nạp bộ vẽ công thức… Lần đầu có thể mất khoảng 15 giây"; $("htNap").hidden = false; }, 250);
		try { e = await K.taoPhanTu(v, o, z => bao.push(z)); } catch (err) { loi = err.message || String(err); } if (lan !== B.lan) return; clearTimeout(B.henNap); $("htNap").hidden = true;
		if (e) { B.daNap = true; B.phan = e; B.cw = o.cw; B.t0 = performance.now(); } $("htLoi").hidden = !(loi || bao.length); $("htLoi").textContent = loi || bao.join(" · "); $("htLoi").classList.toggle("nang", !!loi); $("htChen").disabled = $("htMoi").disabled = !!loi;
	}
	function vong() {
		if (!B.mo) return; const c = $("htCv"), e = B.phan; if (!c || !c.offsetParent || !e) { setTimeout(vong, 250); return; }
		const r = c.parentNode.getBoundingClientRect(), d = Math.min(2, window.devicePixelRatio || 1), le = B.cw * .03, W = Math.round(r.width * d), s = W / (B.cw + 2 * le), H = Math.max(Math.round(W * .3), Math.round((e.h + 2 * le) * s)); if (c.width !== W || c.height !== H) { c.width = W; c.height = H; }
		const x = c.getContext("2d"); x.setTransform(1, 0, 0, 1, 0, 0); const g = x.createRadialGradient(W / 2, H * .4, 10, W / 2, H / 2, Math.max(W, H) * .8); g.addColorStop(0, "#1a2230"); g.addColorStop(1, "#090c12"); x.fillStyle = g; x.fillRect(0, 0, W, H);
		x.setTransform(s, 0, 0, s, 0, 0); const t = ((performance.now() - B.t0) / 1000) % (e.d + 1.6); try { e.ht.ve(x, le, Math.max(le, (H / s - e.h) / 2), B.cw, e.h, t, 1); } catch (err) { B.phan = null; $("htLoi").hidden = false; $("htLoi").textContent = "Không vẽ được: " + err.message; $("htLoi").classList.add("nang"); } requestAnimationFrame(vong);
	}
	// dòng kịch bản tại con trỏ (hinh(net) trải nhiều dòng)
	function dongConTro() { const ta = $("vdKB"), a = ta.selectionStart || 0, L = ta.value.split("\n"); let i = ta.value.slice(0, a).split("\n").length - 1, tu = i; for (let j = i; j >= 0 && i - j < 200; j--) { if (/^\s*hinh\s*\([^)]*net[^)]*\)\s*:/i.test(L[j])) { let k = j; while (k < L.length && !/\\end\{tikzpicture\}/.test(L[k])) k++; if (k >= i && k < L.length) return { L, tu: j, den: k, s: L.slice(j, k + 1).join("\n") }; break; } if (j < i && /^\s*[a-z]+\s*(?:\([^)]*\))?\s*:|^\s*(>>|---|===)/i.test(L[j])) break; } return { L, tu, den: tu, s: L[tu] || "" }; }
	function nhanDong() { // con trỏ đang ở dòng hoạt hình → mở để sửa
		const z = dongConTro(), v = tachLenh(z.s); if (!v) return false; const vt = { dong: z.tu + 1, tu: z.tu, den: z.den, s: z.s }; let giay = "", co = 1; const rest = []; v.ts.split("|").map(q => q.trim()).filter(Boolean).forEach(q => { const b = chuan(q); let m; if ((m = b.match(/^(\d+(?:[.,]\d+)?)\s*(?:s|giay)$/))) giay = m[1].replace(",", "."); else if (/^\d+(?:[.,]\d+)?$/.test(b)) co = +b.replace(",", "."); else rest.push(q); });
		if (v.k === "hoathinh") { const l = K.docLenh(v.v); if (!l.m) return false; chonMau(l.m, l.P, giay || l.m.giay, co, vt); return true; }
		if (v.k === "biendoi") { const q = RIENG[0].doc(v.ts, v.v); chonMau(RIENG[0], q.P, giay, co, vt); return true; }
		if (v.vaos.length && v.k === "ct") { chonMau(RIENG[1], { ct: v.v }, "", 1, vt); return true; } if (v.vaos.length && v.k === "hinh") { chonMau(RIENG[2], { ma: v.v }, "", 1, vt); return true; } return false;
	}
	function chen(moi) {
		const ta = $("vdKB"), s = lenh(), L = ta.value.split("\n"); let tu, den, chu;
		if (B.sua && !moi) { const z = B.sua; if (L.slice(z.tu, z.den + 1).join("\n") !== z.s) { B.sua = null; capNut(); K.bao("Dòng đang sửa đã đổi — bấm Chèn để thêm dòng mới"); return; } L.splice(z.tu, z.den - z.tu + 1, ...s.split("\n")); tu = z.tu; chu = "Đã cập nhật dòng " + z.dong; }
		else { const z = dongConTro(), trong = !z.s.trim(), them = (B.sua || !B.loi || !B.m.loi ? [] : [">> " + B.m.loi(B.P)]).concat(s.split("\n")); tu = trong ? z.tu : z.den + 1; L.splice(tu, trong ? 1 : 0, ...them); tu += them.length - s.split("\n").length; chu = "Đã chèn “" + hoaDau(B.m.ten) + "” vào kịch bản"; }
		ta.value = L.join("\n"); den = tu + s.split("\n").length - 1; const vt = L.slice(0, den + 1).join("\n").length; ta.focus({ preventScroll: true }); ta.setSelectionRange(vt, vt); ta.dispatchEvent(new Event("input", { bubbles: true })); if (B.sua && !moi) { B.sua = { dong: tu + 1, tu, den, s }; } else { B.sua = null; } capNut(); K.bao(chu);
	}
	K.bao = K.bao || (() => { });
	function gan() {
		const nut = $("vdHTMo"), ban = $("vdHTBan"), ta = $("vdKB"); if (!nut || !ban || !ta) return;
		const mo = (coMo, tuDong) => { ban.hidden = !coMo; nut.setAttribute("aria-expanded", coMo); const cu = B.mo; B.mo = coMo; if (!coMo) return; dungKhung(); if (!nhanDong() && !tuDong && !B.m) chonMau(K.KHO.find(z => z.id === "tieptuyen")); if (!cu) requestAnimationFrame(vong); };
		nut.addEventListener("click", () => mo(ban.hidden)); K.moBang = () => mo(true);
		["click", "keyup"].forEach(k => ta.addEventListener(k, () => { if (!B.mo) return; clearTimeout(B.henCT); B.henCT = setTimeout(() => { const z = dongConTro(); if (B.sua && B.sua.tu === z.tu && B.sua.s === z.s) return; if (!nhanDong() && B.sua) { B.sua = null; capNut(); } }, 200); }));
		$("vdKho").addEventListener("change", () => { if (B.mo && B.m) capNhat(); });
	}
	K.nhacAI = () => "biendoi(xếp): x^2-6x+5=0 -> (x-1)(x-5)=0 -> x=1 \\text{ hoặc } x=5\n                                                  (BIẾN ĐỔI CÔNG THỨC: các bước ngăn bằng ->, LaTeX không có $; số hạng chung tự trượt sang chỗ mới — dùng thay cho nhiều dòng dong: liên tiếp khi biến đổi phương trình, biểu thức. Bỏ \"xếp\" thì bước sau thay chỗ bước trước. Mỗi bước ≤ 30 ký tự hiển thị)\nct(net): …  ·  hinh(net): …                        (viết công thức / dựng hình TikZ từng nét)\nhoathinh(8 giây): tên hoạt hình; ô = giá trị; …    (HOẠT HÌNH TOÁN chạy thật, có 1–2 cái trong video thì rất cuốn hút; CHỈ dùng đúng các tên và ô dưới đây, hàm số viết kiểu máy tính x^3-3x+1, sqrt(x), khoảng viết -2..3)\n" + K.KHO.map(m => "   · " + K.viet(m, Object.fromEntries(m.o.filter(t => t.mac !== "").map(t => [t.k, t.mac])), "") + "\n").join("");
	if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", gan); else gan();
})();
