function layNhom(s, b) { let d = 0; for (let k = b; k < s.length; k++) { const ch = s[k]; if (ch === "\\") { k++; continue; } if (ch === "{") d++; else if (ch === "}" && --d === 0) return { noi: s.slice(b + 1, k), het: k + 1 }; } return { noi: s.slice(b + 1), het: s.length }; }
		function donDe(s) {
			let s2 = String(s || "");
			const bangs = []; // bảo vệ bảng tabular/array khỏi bị dọn (giữ \\ & \hline cho game render)
			s2 = s2.replace(/\\begin\{(tabular|array)\}[\s\S]*?\\end\{\1\}/g, m => { bangs.push(m); return "\u0000" + (bangs.length - 1) + "\u0000"; });
			s2 = s2.replace(/(?<!\\)%[^\n]*/g, "")
				.replace(/\\(begin|end)\{(center|flushleft|flushright|minipage|itemize|enumerate)\}(\{[^}]*\}|\[[^\]]*\])?/g, " ")
				.replace(/\\(immini|impicinpar|centering|noindent|par|medskip|smallskip|bigskip|hfill|vfill|item|break|newline|linebreak)\b/g, " ")
				.replace(/\\(vspace|hspace)\*?\s*\{[^}]*\}/g, " ")
				.replace(/\\(textbf|textit|emph|text|mathrm|mbox|underline)\s*\{([^{}]*)\}/g, "$2")
				.replace(/\\rq\s*\\rq\s*\{\}/g, "\\rq\\rq ")
				.replace(/\\\\/g, " ")
				.replace(/[ \t]+/g, " ").replace(/\s*\n\s*/g, " ").trim();
			return s2.replace(/\u0000(\d+)\u0000/g, (m, i) => bangs[+i]);
		}
		function donDap(o) {
			return String(o || "").replace(/\\True\b/g, "").replace(/(?<!\\)%[^\n]*/g, "").replace(/\\(break|newline|linebreak)\b/g, " ").replace(/\\rq\s*\\rq\s*\{\}/g, "\\rq\\rq ")
				.replace(/\\(textbf|textit|emph|text|mathrm|mbox)\s*\{([^{}]*)\}/g, "$2")
				.replace(/\\\\/g, " ").replace(/[ \t]+/g, " ").trim();
		}
		const RE_TIKZ = /\\begin\{tikzpicture\}[\s\S]*?\\end\{tikzpicture\}/g;
		// \immini{đề}{hình} / \impicinpar{…}{…} → nối hai nhóm (hình đã được tách riêng)
		function moImmini(s) {
			for (let n = 0; n < 20; n++) {
				const m = /\\(immini|impicinpar)\s*(\[[^\]]*\])?\s*\{/.exec(s); if (!m) break;
				const g1 = layNhom(s, m.index + m[0].length - 1); let k = g1.het; while (k < s.length && /\s/.test(s[k])) k++;
				let g2 = { noi: "", het: k }; if (s[k] === "{") g2 = layNhom(s, k);
				s = s.slice(0, m.index) + g1.noi + " " + g2.noi + s.slice(g2.het);
			}
			return s;
		}
		/* tìm các hình: khối tikzpicture ngoài cùng (đếm lồng nhau) và \tikz nội dòng nằm ngoài chúng.
		   \tikz[opt]{…} / \tikz[opt] lệnh…; → đổi thành \begin{tikzpicture}[opt] … \end{tikzpicture} để vẽ như hình thường.
		   \tikz NẰM TRONG tikzpicture (vd \def\maybay{\tikz …}) là một phần của hình → giữ nguyên trong khối đó. */
		function timHinh(s) {
			const ra = [], re = /\\begin\{tikzpicture\}|\\tikz\b/g; let m;
			while ((m = re.exec(s))) {
				const b = m.index; let e = s.length, code;
				if (m[0].charAt(1) === "b") {
					const r2 = /\\(begin|end)\{tikzpicture\}/g; r2.lastIndex = b; let t, d = 0;
					while ((t = r2.exec(s))) { if (t[1] === "begin") d++; else if (--d === 0) { e = t.index + t[0].length; break; } }
					code = s.slice(b, e);
				} else {
					let k = b + m[0].length, opt = "";
					while (k < s.length && /\s/.test(s[k])) k++;
					if (s[k] === "[") { let d = 0, j = k; for (; j < s.length; j++) { const c = s[j]; if (c === "\\") { j++; continue; } if (c === "{" || c === "[") d++; else if ((c === "}" || c === "]") && --d === 0) break; } opt = s.slice(k, j + 1); k = j + 1; while (k < s.length && /\s/.test(s[k])) k++; }
					let noi;
					if (s[k] === "{") { const g = layNhom(s, k); noi = g.noi; e = g.het; }
					else { let d = 0, j = k; for (; j < s.length; j++) { const c = s[j]; if (c === "\\") { j++; continue; } if (c === "{") d++; else if (c === "}") d--; else if (c === ";" && d <= 0) break; } e = Math.min(s.length, j + 1); noi = s.slice(k, e); }
					code = "\\begin{tikzpicture}" + opt + "\n" + noi + "\n\\end{tikzpicture}";
				}
				ra.push({ b, e, code }); re.lastIndex = e;
			}
			return ra;
		}
		function boHinh(s, hinh) { for (let i = hinh.length - 1; i >= 0; i--) s = s.slice(0, hinh[i].b) + " " + s.slice(hinh[i].e); return s; }
		/* coHinh = true: nhận cả câu có hình TikZ (hình được vẽ thành ảnh ở bước sau, mã TikZ nằm trong q.hinhTikz) */
		function parseEx(than, coHinh) {
			const lo = QB.loai(than);
			if (lo !== "tn" && lo !== "tln" && lo !== "ds") return null;
			if (/includegraphics/.test(than)) return null; // ảnh ngoài: game không có
			const thanDe = QB.boLG(than), hinh = timHinh(thanDe), tikz = hinh.map(h => h.code);
			if (tikz.length && !coHinh) return null;
			let lg = ""; const im = than.search(/\\loigiai\s*\{/);
			if (im >= 0) { const b = than.indexOf("{", im), noiLG = layNhom(than, b).noi; lg = donDe(moImmini(boHinh(noiLG, timHinh(noiLG)))); } // giữ trọn lời giải, hình trong lời giải bỏ qua
			const body = moImmini(boHinh(thanDe, hinh));
			const q = parseThan(lo, body, lg); if (!q) return null;
			if ([].concat(q.pa || [], q.y || []).some(o => !String(o).trim())) return null; // phương án là hình → không chơi được
			if (tikz.length) q.hinhTikz = tikz;
			return q;
		}
		function parseThan(lo, body, lg) {
			if (lo === "ds") {
				const cm = body.search(/\\choiceTF\b/); if (cm < 0) return null;
				const mt = body.slice(cm).match(/^\\choiceTF(\s*\[[^\]]*\])?/); let q = cm + mt[0].length; const y = [];
				while (y.length < 4) { while (q < body.length && /\s/.test(body[q])) q++; if (body[q] !== "{") break; const g = layNhom(body, q); y.push(g.noi); q = g.het; }
				if (y.length !== 4) return null;
				const de = donDe(body.slice(0, cm)); if (!de) return null;
				return { de, loai: "ds", y: y.map(donDap), dungDS: y.map(o => /\\True\b/.test(o)), lg };
			}
			if (lo === "tn") {
				const cm = body.search(/\\choice(TF)?\b/); if (cm < 0) return null;
				const mt = body.slice(cm).match(/^\\choice(TF)?(\s*\[[^\]]*\])?/); let q = cm + mt[0].length;
				const opts = [];
				while (opts.length < 6) { while (q < body.length && /\s/.test(body[q])) q++; if (body[q] !== "{") break; const g = layNhom(body, q); opts.push(g.noi); q = g.het; }
				if (opts.length < 2) return null;
				let dung = opts.findIndex(o => /\\True\b/.test(o)); if (dung < 0) dung = 0;
				const de = donDe(body.slice(0, cm)); if (!de) return null;
				return { de, loai: "tn", pa: opts.map(donDap), dung, lg };
			}
			const sm = body.search(/\\shortans\b/);
			const de = donDe(sm < 0 ? body : body.slice(0, sm)); if (!de) return null;
			let dap = "";
			if (sm >= 0) { const mt = body.slice(sm).match(/^\\shortans(\s*\[[^\]]*\])?/); let q = sm + mt[0].length; while (q < body.length && /\s/.test(body[q])) q++; if (body[q] === "{") dap = layNhom(body, q).noi; }
			return { de, loai: "tln", dapAn: donDap(dap).replace(/^\$|\$$/g, ""), lg };
		}
		function parseLatex(src) {
			let ds = []; try { ds = QB.tachEx(src || ""); } catch (e) { ds = []; }
			if (!ds.length && /\\choice|\\shortans/.test(src || "")) ds = [{ than: src }]; // dán 1 câu không có \begin{ex}
			const ra = []; ds.forEach(x => { const c = parseEx(x.than != null ? x.than : x.raw || ""); if (c) ra.push(ganID(c, x.id)); });
			return ra;
		}
		// ID dạng [2D1H2-1]: ký tự thứ 4 là mức độ N/H/V/C → muc 1..4 (game chọn quái theo mức + loại câu)
		function ganID(c, id) { id = String(id || "").trim(); if (!id) return c; c.id = id; const m = /^\d[A-Z]\d([NHVC])/i.exec(id); if (m) c.muc = { N: 1, H: 2, V: 3, C: 4 }[m[1].toUpperCase()]; return c; }
		function demLatex(src) { let n = 0; try { n = QB.tachEx(src || "").length; } catch (e) { } if (!n && /\\choice|\\shortans/.test(src || "")) n = 1; return n; }

		/* ---------- dữ liệu ải ---------- */
		function aiMoi() { return { ten: "", muc: 1, boss: false, bossIco: 1, giay: 0, latex: "", cauNH: [] }; }
		function cauCua(a) { return parseLatex(a.latex).concat(a.cauNH || []); }
		function luu() { MD.ghiLS(KHO, { ten: $c("cpTen").value, ma: $c("cpMa").value, phut: $c("cpPhut").value, xemDA: $c("cpXemDA").value, ai: AI }); }
		function nap() { const d = MD.docLS(KHO, null); if (d && d.ai && d.ai.length) { AI = d.ai; $c("cpTen").value = d.ten || ""; $c("cpMa").value = d.ma || ""; $c("cpPhut").value = d.phut || 0; $c("cpXemDA").value = d.xemDA || "ai"; } else { AI = [aiMoi(), aiMoi(), aiMoi()]; AI[2].boss = true; } }

		/* ---------- nạp cả đề từ file .tex ---------- */
		function docFile(inp) { return new Promise(res => { const f = inp && inp.files && inp.files[0]; if (!f) { res(""); return; } const r = new FileReader(); r.onload = () => res(r.result || ""); r.onerror = () => res(""); r.readAsText(f, "utf-8"); }); }
		function mucTheoViTri(i, n) { return Math.min(4, 1 + Math.floor(i / Math.max(1, Math.ceil(n / 4)))); }
		/* vẽ một hình TikZ thành ảnh nhỏ (WebP nền trắng) để game hiện được — dùng bộ vẽ TikZ của KMath */
		async function anhTikz(code) {
			const T = window.__TDK || window.TDK; if (!T || typeof T.veTikz !== "function") throw new Error("bộ vẽ hình chưa sẵn sàng (cần đăng nhập)");
			const r = await Promise.race([T.veTikz(code, { doPhanGiai: 2 }), new Promise((_, no) => setTimeout(() => no(new Error("vẽ quá lâu")), 40000))]);
			if (!r || r.loi || !(r.png || r.svg)) throw new Error((r && r.loi) || "không vẽ được");
			const url = URL.createObjectURL(r.png ? new Blob([r.png], { type: "image/png" }) : new Blob([r.svg], { type: "image/svg+xml" }));
			try {
				const im = await new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error("ảnh hình hỏng")); i.src = url; });
				const wHien = r.wPt ? Math.round(r.wPt * 1.333) : 0; // độ rộng hiển thị (px CSS) theo kích thước thật của hình
				let w0 = im.naturalWidth || (wHien * 2) || 600, h0 = im.naturalHeight || Math.round(w0 * 0.75);
				const k = Math.min(1, 640 / w0), c = document.createElement("canvas"); c.width = Math.max(1, Math.round(w0 * k)); c.height = Math.max(1, Math.round(h0 * k));
				const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); g.drawImage(im, 0, 0, c.width, c.height);
				let u = c.toDataURL("image/webp", 0.85); if (!/^data:image\/webp/.test(u)) u = c.toDataURL("image/jpeg", 0.88);
				return { u, w: Math.min(560, wHien || Math.round(c.width / 2)) };
			} finally { URL.revokeObjectURL(url); }
		}
		/* Luyện tập: mỗi \begin{ex}…\end{ex} = 1 câu = 1 ải (TN, Đúng/Sai, Trả lời ngắn; câu có hình TikZ được vẽ thành ảnh) */
		async function tachDe() {
			const tt = $c("cpNapTT"), nut = $c("cpTachDe"), bao = (t, kieu) => { tt.textContent = t; tt.className = "cpAiTrangThai" + (kieu ? " " + kieu : ""); };
			const sC = await docFile($c("cpFileChinh"));
			if (!sC.trim()) { toastCP("⚠ Chưa chọn file đề .tex."); return; }
			let exs = []; try { exs = QB.tachEx(sC); } catch (e) { exs = []; }
			if (!exs.length) { bao("✗ Không thấy câu nào dạng \\begin{ex}…\\end{ex} trong file.", "loi"); return; }
			const A = [], bo = [];
			exs.forEach((x, i) => { const q = parseEx(x.than != null ? x.than : x.raw || "", true); if (q) { q.so = i + 1; A.push(ganID(q, x.id)); } else bo.push({ so: i + 1, ly: lyBo(x.than || "") }); });
			if (!A.length) { bao("✗ " + exs.length + " câu nhưng không câu nào chơi được (" + bo.map(b => "Câu " + b.so + ": " + b.ly).slice(0, 3).join("; ") + ")", "loi"); return; }
			if (AI.some(a => cauCua(a).length) && !confirm("Thay toàn bộ các ải hiện có bằng " + A.length + " câu từ file?")) return;
			const coHinh = A.filter(q => q.hinhTikz), tong = coHinh.reduce((s, q) => s + q.hinhTikz.length, 0);
			nut.disabled = true;
			try {
				let xong = 0;
				for (const q of coHinh) {
					q.hinh = [];
					for (const h of q.hinhTikz) {
						bao("⏳ Đang vẽ hình " + (++xong) + "/" + tong + " (câu " + q.so + ")…");
						try { q.hinh.push(await anhTikz(h)); } catch (e) { q.loiHinh = e.message; break; }
					}
				}
			} finally { nut.disabled = false; }
			const tot = A.filter(q => { if (q.loiHinh) { bo.push({ so: q.so, ly: "không vẽ được hình (" + q.loiHinh + ")" }); return false; } return true; });
			tot.forEach(q => { delete q.hinhTikz; delete q.loiHinh; });
			if (!tot.length) { bao("✗ Không vẽ được hình nào — " + (bo[0] ? bo[0].ly : ""), "loi"); return; }
			const n = tot.length;
			tot.forEach((q, i) => { q.muc = q.muc || mucTheoViTri(i, n); });
			CAU_LT = tot; chiaAiLT();
			const dem = l => tot.filter(q => q.loai === l).length, nAi = AI.length;
			bao("✓ " + exs.length + " câu → " + n + " câu chơi được, " + nAi + " ải (" + dem("tn") + " TN · " + dem("ds") + " ĐS · " + dem("tln") + " TLN" + (coHinh.length ? ", " + tot.filter(q => q.hinh).length + " câu có hình" : "") + ")"
				+ (bo.length ? " · bỏ " + bo.length + ": " + bo.sort((x, y) => x.so - y.so).map(b => "câu " + b.so + " – " + b.ly).join("; ") : ""), bo.length ? "" : "ok");
			toastCP("Đã tách " + n + " câu thành " + nAi + " ải" + (bo.length ? " (bỏ " + bo.length + " câu không chơi được)." : "."));
		}
		/* chia các câu đã nạp thành ải, mỗi ải N câu liên tiếp (ô "Số câu mỗi ải"; ải cuối có thể ít hơn).
		   Trong một ải, game xếp theo phần TN → ĐS → TLN; ải chỉ có một loại câu thì chỉ có một phần. */
		let CAU_LT = null;
		function soCauAi() { return Math.max(1, Math.min(200, Math.round(+$c("cpSoCauAi").value) || 1)); }
		function chiaAiLT() {
			if (!CAU_LT || !CAU_LT.length) return;
			const N = soCauAi(), TEN = { tn: "TN", ds: "ĐS", tln: "TLN" }, nhom = [];
			for (let i = 0; i < CAU_LT.length; i += N) nhom.push(CAU_LT.slice(i, i + N));
			AI = nhom.map((g, i) => {
				const muc = Math.max(1, Math.min(4, Math.round(g.reduce((s, q) => s + (q.muc || 1), 0) / g.length))), loai = [...new Set(g.map(q => TEN[q.loai]))].join("+");
				const ten = g.length === 1 ? "Câu " + g[0].so + " · " + loai : "Câu " + g[0].so + "–" + g[g.length - 1].so + " · " + loai;
				return { ten: ten.slice(0, 40), muc, boss: muc >= 3 || i === nhom.length - 1, bossIco: (i % 6) + 1, giay: 0, latex: "", cauNH: g.map(q => { const c = Object.assign({}, q); delete c.so; return c; }) };
			});
			veAi();
		}
		function lyBo(than) {
			const lo = QB.loai(than);
			if (lo === "tl") return "câu tự luận (không có \\choice / \\choiceTF / \\shortans)";
			if (/includegraphics/.test(than)) return "có ảnh chèn ngoài (\\includegraphics)";
			return "phương án là hình hoặc thiếu nội dung";
		}
