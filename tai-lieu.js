/* tai-lieu.js — KMath 20.7: luồng riêng cho ĐỀ CƯƠNG và VĂN BẢN (đề thi vẫn đi đường cũ của bộ luật).
   Đọc trang bằng AI → nối trang (ví dụ / lời giải vắt trang) → cắt hình theo HINH_JSON → chuẩn hoá có che bảo vệ → hậu xử lí → main.tex.
   Phần xử lí chuỗi không đụng DOM nên chạy được trong Node (boluat/test-tailieu207.mjs). */
(function () {
	"use strict";
	const TEN = { dethi: "Đề thi", decuong: "Đề cương", vanban: "Văn bản" };
	const LOAI = Object.keys(TEN);
	const R = String.raw;
	const DEM_KHOI = ["vd", "bt", "ex"];                       // khối có \loigiai, không lồng nhau

	/* ================= 1. TÁCH + DỌN TỪNG TRANG ================= */
	const RE_RAC = [
		/^[\s*_>#|()\[\]{}.·•$-]*(?:scanned|scan)\s+(?:with|by)\b[^\n]{0,60}$/i,
		/^[\s*_>#|()\[\]{}.·•$-]*(?:CS\s*)?Cam\s?Scanner\b[^\n]{0,20}$/i
	];
	const RE_SO_TRANG = /^[\s*_\-–—|.$]*(?:trang\s*)?\d{1,4}(?:\s*\/\s*\d{1,4})?[\s*_\-–—|.$]*$/i;
	const RE_DONG_TRANG = /^[\s%>#*_\-=\\~`]*TRANG[ \t]*(\d+)[\s:.\-=*_#\\%~`]*$/i;
	function donTrang(vb) {
		let L = String(vb || "").replace(/\r\n?/g, "\n").split("\n").filter(l => !/^\s*```/.test(l) && !RE_DONG_TRANG.test(l) && !/^[\s%>#*_\-=\\~`]*DỪNG\s+Ở\s+TRANG\b/i.test(l) && !RE_RAC.some(r => r.test(l)));
		L = L.map(l => l.replace(/\s*(?:Scanned\s+with\s+)?(?:CS\s*)?CamScanner\b\s*/gi, m => /^\s*$/.test(m) ? m : " ").replace(/[ \t]+$/, ""));
		// số trang chân / đầu trang: chỉ bỏ ở dòng chữ đầu tiên hoặc cuối cùng
		const bo = tu => { const i = tu ? L.findIndex(l => l.trim()) : L.length - 1 - [...L].reverse().findIndex(l => l.trim()); if (i >= 0 && i < L.length && L[i] && RE_SO_TRANG.test(L[i])) L.splice(i, 1); };
		if (L.some(l => l.trim())) { bo(false); if (L.some(l => l.trim())) bo(true); }
		return L.join("\n").replace(/^\n+|\s+$/g, "");
	}
	// tách HINH_JSON ra khỏi bài chép của 1 lượt → { vb, hinh[] }
	function tachHinh(s) {
		s = String(s || "").replace(/\r\n?/g, "\n").normalize("NFC"); const hinh = [];
		for (let lap = 0; lap < 40; lap++) {
			const i = s.search(/[ \t%*]*HINH[_ ]?JSON\s*\**\s*:/i); if (i < 0) break;
			const j = s.indexOf("[", i), het = s.indexOf("\n", i); let e = -1;
			if (j >= 0 && j - i < 40) { let d = 0, q = false; for (let x = j; x < s.length; x++) { const c = s[x]; if (q) { if (c === "\\") x++; else if (c === '"') q = false; continue; } if (c === '"') q = true; else if (c === "[") d++; else if (c === "]" && !--d) { e = x; break; } } }
			if (e >= 0) { try { const a = JSON.parse(s.slice(j, e + 1).replace(/,\s*([\]}])/g, "$1")); if (Array.isArray(a)) a.forEach(h => { if (h && typeof h === "object") hinh.push(h); }); } catch (er) { } s = s.slice(0, i) + s.slice(e + 1); }
			else s = s.slice(0, i) + (het < 0 ? "" : s.slice(het));
		}
		return { vb: s, hinh };
	}
	// AI quên dòng "=== TRANG k ===": chia đều theo dòng cho các trang tu..den (ghép lại đúng nguyên văn nên cắt ở đâu cũng an toàn)
	const laNoiDung = t => /\\(?:chapter|section|subsection|subsubsection|paragraph|begin)\b|\$[^$\n]+\$|\\\[/.test(String(t || ""));
	function chiaTrang(t, tu, den) {
		const hj = [], d = []; String(t || "").split("\n").forEach(l => (/^[\s*%]*HINH[_ ]?JSON\s*\**\s*:/i.test(l) ? hj : d).push(l));
		const P = den - tu + 1, ra = [], co = d.filter(l => l.trim()).length;
		let k = 0, dem = 0, cur = [];
		d.forEach(l => { cur.push(l); if (l.trim()) dem++; if (k < P - 1 && dem >= Math.ceil((k + 1) * co / P) && dem < co) { ra.push(cur); cur = []; k++; } });
		ra.push(cur);
		let s = ra.map((c, i) => "=== TRANG " + (tu + i) + " ===\n" + c.join("\n")).join("\n");
		if (hj.length) s += "\n" + hj.join("\n");
		return s;
	}

	/* ================= 2. QUÉT CẤU TRÚC, CÂN BẰNG { } / \begin…\end ================= */
	const CAP = { chapter: 1, section: 2, subsection: 3, subsubsection: 4, paragraph: 5 };
	/* canBang(t): duyệt một lượt bằng ngăn xếp; văn bản đã cân bằng thì giữ nguyên văn.
	   Trả { t, sua, ho } — ho = các khối còn mở ở cuối khi dongCuoi = false. */
	function canBang(t, dongCuoi) {
		const st = []; let o = "", i = 0, sua = 0; const n = t.length;
		const dong = e => e.k === "env" ? "\\end{" + e.ten + "}" : e.k === "math" ? e.dong : "}";
		const pop = () => { const e = st.pop(); if (e.k === "env" || (e.k === "br" && e.lg)) { if (!/\n[ \t]*$/.test(o)) o += "\n"; o += dong(e) + "\n"; } else o += dong(e); sua++; };
		const tim = f => { for (let x = st.length - 1; x >= 0; x--) if (f(st[x])) return x; return -1; };
		const ve = x => { while (st.length > x) pop(); };
		const dongToan = () => { const x = tim(e => e.k === "math"); if (x >= 0) ve(x); };
		// đầu khối mới (vd, bt, ex, dang, mục) mà khối có lời giải trước chưa đóng → đóng trước
		const truocKhoi = (cap, dang) => {
			let x = st.findIndex(e => e.k === "env" && DEM_KHOI.includes(e.ten)); if (x >= 0) ve(x);
			if (dang || cap && cap <= 3) { x = st.findIndex(e => e.k === "env" && e.ten === "dang"); if (x >= 0) ve(x); }
		};
		while (i < n) {
			const c = t[i];
			if (c === "%") { let e = t.indexOf("\n", i); if (e < 0) e = n; o += t.slice(i, e); i = e; continue; }
			if (c === "\n" && /^\n[ \t]*\n/.test(t.slice(i, i + 80))) { const x = tim(e => e.k === "math"); if (x >= 0) { dongToan(); } o += c; i++; continue; }
			if (c === "\\") {
				let m;
				const s = t.slice(i, i + 80);
				if ((m = /^\\(chapter|section|subsection|subsubsection)\*?(?=\s*[\[{])/.exec(s))) { dongToan(); if (st.length) truocKhoi(CAP[m[1]], false); if (/\S[ \t]*$/.test(o) && !/\n[ \t]*$/.test(o)) o += "\n"; o += m[0]; i += m[0].length; continue; }
				if ((m = /^\\begin\s*\{([A-Za-z*]+)\}/.exec(s))) {
					const ten = m[1];
					if (DEM_KHOI.includes(ten) || ten === "dang") { dongToan(); truocKhoi(0, ten === "dang"); }
					st.push({ k: "env", ten }); o += m[0]; i += m[0].length; continue;
				}
				if ((m = /^\\end\s*\{([A-Za-z*]+)\}/.exec(s))) {
					const x = tim(e => e.k === "env" && e.ten === m[1]);
					if (x < 0) { sua++; i += m[0].length; continue; }
					ve(x + 1); st.pop(); o += m[0]; i += m[0].length; continue;
				}
				if ((m = /^\\loigiai\s*\{/.exec(s))) { st.push({ k: "br", lg: true }); o += m[0]; i += m[0].length; continue; }
				if (s.startsWith("\\[")) { const x = tim(e => e.k === "math"); if (x >= 0) dongToan(); st.push({ k: "math", dong: "\\]" }); o += "\\["; i += 2; continue; }
				if (s.startsWith("\\]")) { const x = tim(e => e.k === "math" && e.dong === "\\]"); if (x < 0) { sua++; i += 2; continue; } ve(x + 1); st.pop(); o += "\\]"; i += 2; continue; }
				if ((m = /^\\item\b/.exec(s))) { dongToan(); o += m[0]; i += m[0].length; continue; }
				const z = /^\\(?:[A-Za-z]+\*?|[\s\S])/.exec(s); o += z[0]; i += z[0].length; continue;
			}
			if (c === "$") {
				const d = t[i + 1] === "$" ? "$$" : "$", x = tim(e => e.k === "math");
				// trong \text{…$…$…} của công thức: ngoặc mở nằm trên toán → là một cặp $ mới
				if (x >= 0 && st[x].dong === d && !st.slice(x + 1).some(e => e.k === "br" && e.text)) { ve(x + 1); st.pop(); o += d; }
				else { st.push({ k: "math", dong: d }); o += d; }
				i += d.length; continue;
			}
			if (c === "{") { st.push({ k: "br", text: /\\(?:text|mbox|textbf|textit|mathrm)\s*$/.test(o.slice(-12)) }); o += c; i++; continue; }
			if (c === "}") {
				const top = st[st.length - 1];
				if (top && top.k === "br") { st.pop(); o += c; i++; continue; }
				let x = tim(e => e.k === "br");
				// } của \loigiai trong khi itemize / $ bên trong chưa đóng
				if (x >= 0 && st[x].lg) { ve(x + 1); st.pop(); o += c; i++; continue; }
				if (x >= 0 && st.slice(x + 1).every(e => e.k === "math")) { ve(x + 1); st.pop(); o += c; i++; continue; }
				sua++; i++; continue;
			}
			o += c; i++;
		}
		const ho = st.map(e => e.k === "env" ? e.ten : e.k === "br" ? (e.lg ? "\\loigiai" : "{") : e.dong);
		if (dongCuoi !== false) ve(0);
		return { t: o, sua, ho };
	}
	// các khối đang mở ở cuối chuỗi (không sửa)
	const khoiMo = t => canBang(t, false).ho;

	/* ================= 2b. BẢNG: khôi phục \\ cuối hàng bị mất =================
	   Chép câu trả lời từ AI web hay rơi dấu: "\\" còn "\" hoặc mất hẳn → "Misplaced \noalign", "Extra alignment tab". Chỉ sửa bên trong bảng / khối căn hàng. */
	const BANG = ["tabular", "tabular*", "tabularx", "longtable", "array"];
	const CAN_HANG = ["align", "align*", "aligned", "eqnarray", "eqnarray*", "gather", "gather*", "gathered", "alignat*", "cases", "matrix", "pmatrix", "bmatrix", "vmatrix"];
	const KE = "(?:hline|toprule|midrule|bottomrule|cline|cmidrule|hdashline)(?![A-Za-z])";
	// vị trí sau nhóm {…} bắt đầu tại i (bỏ qua khoảng trắng); -1 nếu không có
	function hetNhom(s, i, mo, dong) {
		while (/\s/.test(s[i] || "")) i++; if (s[i] !== mo) return -1;
		for (let d = 0; i < s.length; i++) { const c = s[i]; if (c === "\\") { i++; continue; } if (c === mo) d++; else if (c === dong && !--d) return i + 1; }
		return -1;
	}
	// số cột theo khai báo; 0 = không chắc
	function soCot(q) {
		for (let k = 0; k < 4; k++) q = q.replace(/\*\s*\{(\d+)\}\s*\{([^{}]*)\}/g, (x, n, v) => v.repeat(Math.min(40, +n)));
		let o = "", d = 0, bo = false;
		for (const c of q.replace(/[@!><]\s*(?=\{)/g, "\u0001")) { if (c === "\u0001") { bo = true; continue; } if (c === "{") { d++; continue; } if (c === "}") { d--; if (!d) bo = false; continue; } if (!d) o += c; }
		return /^[\s|lcrXpmbS:]*$/.test(o) ? (o.match(/[lcrXpmbS]/g) || []).length : 0;
	}
	const soO = l => { let n = 0; const u = l.replace(/%.*$/, "").replace(/\\multicolumn\s*\{(\d+)\}/g, (x, k) => { n += +k - 1; return ""; }).replace(/\\(?:heva|hoac)\s*\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}/g, "").replace(/\\[\s\S]/g, ""); let d = 0; for (const c of u) { if (c === "{") d++; else if (c === "}") d--; else if (c === "&" && d <= 0) n++; } return n; };
	function suaThanBang(b, cot, bang) {
		const con = []; b = b.replace(/\\begin\{([A-Za-z]+\*?)\}(?:(?!\\begin\{)[\s\S])*?\\end\{\1\}/g, x => { con.push(x); return "\uE0F7" + (con.length - 1) + "\uE0F8"; });   // khối con đã được sửa riêng
		b = b.replace(/(^|[^\\])((?:\\\\)*)\\[ \t]*(?=\n|$)/g, "$1$2 \\\\");                                  // một dấu \ lẻ ở cuối dòng
		b = b.replace(/\n(?:[ \t]*\n)+/g, "\n");                                                                     // dòng trống trong bảng / công thức
		if (bang) {
			b = b.replace(/(^|[^\\])((?:\\\\)*)\\[ \t]+(?=\\hline)/g, "$1$2 \\\\ ");                              // "\ \hline"
			b = b.replace(/(^|[^\\])\\\\(?=(?:hline|toprule|midrule|bottomrule)(?![A-Za-z])|cline\{)/g, "$1\\\\ \\");        // "\\\hline" rơi một dấu → "\\hline"
			// vạch kẻ phải đứng sau \\, sau vạch khác hoặc ở đầu bảng
			b = b.replace(new RegExp("\\\\" + KE, "g"), (x, i, s) => {
				if (/(?:^|\\\\\*?(?:[ \t]*\[[^\]\n]*\])?|\\(?:tabularnewline|cr|noalign\{[^{}]*\}|end(?:first)?(?:head|foot)|endlastfoot)|\\(?:hline|toprule|midrule|bottomrule|hdashline)(?:\[[^\]]*\])?|\\(?:cline|cmidrule)(?:\([a-z]+\))?\{[^}]*\})\s*$/.test(s.slice(0, i).replace(/%[^\n]*\n/g, "\n"))) return x;
				return "\\\\ " + x;
			});
			// hai hàng chỉ cách nhau bằng xuống dòng: đã đủ số ô mà dòng sau lại là một hàng đủ ô
			if (cot > 1) {
				const L = b.split("\n"); let o = 0;
				for (let i = 0; i < L.length; i++) {
					const l = L[i].replace(/%.*$/, "").trim(); if (!l) continue;
					o += soO(L[i]); const het = /\\\\\*?(?:\[[^\]]*\])?(?:\s*\\[a-z]+(?:\{[^}]*\})?)*\s*$/.test(l) || new RegExp("^(?:\\\\" + KE + "(?:\\{[^}]*\\})?\\s*)+$").test(l);
					if (het) { o = 0; continue; }
					let j = i + 1; while (j < L.length && !L[j].replace(/%.*$/, "").trim()) j++;
					if (o === cot - 1 && j < L.length && !/^\s*&/.test(L[j]) && !/&\s*$/.test(l) && soO(L[j]) === cot - 1) { L[i] = L[i].replace(/\s*$/, " \\\\"); o = 0; }
				}
				b = L.join("\n");
			}
		}
		for (let k = 0; k < 2; k++) b = b.replace(/\uE0F7(\d+)\uE0F8/g, (x, j) => con[+j]);
		return b;
	}
	function suaBang(t) {
		const re = /\\(begin|end)\{([A-Za-z]+\*?)\}/g, st = []; let m;
		// từ trong ra ngoài: mỗi khi gặp \end của một khối đang xét thì sửa thân khối đó
		while ((m = re.exec(t))) {
			const ten = m[2], bang = BANG.includes(ten); if (!bang && !CAN_HANG.includes(ten)) continue;
			if (m[1] === "begin") { st.push({ ten, i: m.index, j: re.lastIndex }); continue; }
			const x = st.length - 1; if (x < 0 || st[x].ten !== ten) { const k = st.map(e => e.ten).lastIndexOf(ten); if (k < 0) continue; st.splice(k + 1); }
			const g = st.pop(); let a = g.j, spec = "";
			if (bang) {
				if (ten === "tabular*" || ten === "tabularx") { const e = hetNhom(t, a, "{", "}"); if (e < 0) continue; a = e; }
				const v = /^\s*\[[a-z]\]/.exec(t.slice(a, a + 12)); if (v) a += v[0].length;
				const e = hetNhom(t, a, "{", "}"); if (e < 0) continue; spec = t.slice(a, e); a = e;
			}
			// cột \centering làm hỏng \\ của bảng → thêm \arraybackslash
			const spec2 = spec.replace(/>(\s*\{[^{}]*\\(?:centering|raggedright|raggedleft)(?![A-Za-z]))(?![^{}]*\\arraybackslash)/g, ">$1\\arraybackslash");
			const than = t.slice(a, m.index), moi = suaThanBang(than, bang ? soCot(spec.trim().slice(1, -1)) : 0, bang);
			if (moi === than && spec2 === spec) continue;
			const dau = t.slice(0, a - spec.length) + spec2 + moi; t = dau + t.slice(m.index); re.lastIndex = dau.length + m[0].length;
		}
		// hệ / tuyển: "\&" (một dấu) trong \heva{…}, \hoac{…} là \\& bị rơi dấu
		return t.replace(/(\\(?:heva|hoac)\s*\{)((?:[^{}]|\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})*)\}/g, (x, a, b) => a + b.replace(/(^|[^\\])((?:\\\\)*)\\(?=\s*&)/g, "$1$2\\\\") + "}");
	}

	/* ================= 3. NỐI TRANG (lời giải vắt trang) ================= */
	const RE_TIEP = /^\s*(?:%+\s*)?[(\[]?\s*(?:TIẾP(?:\s+THEO)?(?:\s+TRANG\s+TRƯỚC)?)\s*[)\]]?\s*[.:]?[ \t]*(?:\n|$)/i;
	const RE_DAU_KHOI = /^\s*(?:%[^\n]*\n\s*)*\\(?:begin\{(?:vd|bt|ex|dang|dn|dl|tc|nx|cy|pp|hq|bd|md|definition|theorem|lemma|proposition|corollary|remark|example|proof)\}|chapter|section|subsection|subsubsection)/;
	function noiTrang(ds) {
		let o = ""; const noi = [];
		ds.forEach(x => {
			let t = donTrang(x.vb); if (!t.trim()) return;
			let tiep = false; const m = t.match(RE_TIEP); if (m) { tiep = true; t = t.slice(m[0].length); }
			const mo = o ? khoiMo(o) : [], dangMo = mo.some(k => DEM_KHOI.includes(k));
			// AI mở lại ví dụ ở đầu trang sau: \begin{vd}[tiếp] \loigiai{ …
			const lap = t.match(/^\s*\\begin\{(vd|bt|ex)\}\s*(?:\[\s*(?:tiếp|tt)[^\]]*\]|\(\s*(?:tiếp|tt)[^)]*\))?\s*(?:\\loigiai\s*\{[ \t]*\n?)?/i);
			const coChuTiep = /^\s*\\begin\{(?:vd|bt|ex)\}\s*[\[(]\s*(?:tiếp|tt)/i.test(t);
			if (lap && (coChuTiep || tiep)) { tiep = true; t = t.slice(lap[0].length); }
			else if (tiep) t = t.replace(/^\s*\\loigiai\s*\{[ \t]*\n?/, mo.includes("\\loigiai") ? "" : "$&");
			// dấu hiệu nối tiếp không có nhãn: trang có \end{vd} / } thừa trước khối mới đầu tiên
			const daDong = !tiep && !RE_DAU_KHOI.test(t) && (() => {
				const k = t.search(/\\begin\{(?:vd|bt|ex|dang)\}|\\(?:chapter|section|subsection|subsubsection)\b/), dau = k < 0 ? t : t.slice(0, k);
				return /\\end\{(?:vd|bt|ex)\}/.test(dau);
			})();
			if ((tiep || daDong) && !dangMo) {
				// trang trước đóng sớm: bỏ "}\end{vd}" (và \end{dang} nếu trang này còn \end{dang}) ở cuối, trang này viết tiếp vào lời giải
				const s = o.match(/\}\s*\\end\{(vd|bt|ex)\}\s*(\\end\{dang\})?\s*$/);
				if (s) {
					o = o.slice(0, s.index).replace(/\s+$/, "");
					// trang này không tự đóng lời giải → canBang sẽ đóng ngay trước khối kế tiếp
					noi.push({ trang: x.p, kieu: "mở lại lời giải đóng sớm" });
				}
			} else if (tiep || dangMo) noi.push({ trang: x.p, kieu: "viết tiếp" });
			// dòng chữ ngắt giữa câu: nối bằng xuống dòng đơn; hai khối: cách một dòng trống là không cần thiết
			o += (o ? "\n" : "") + t;
		});
		const cb = canBang(suaBang(o));
		return { t: cb.t, sua: cb.sua, noi };
	}

	/* ================= 4. CHÈN HÌNH ================= */
	const RE_CHO = /\[\[\s*H(?:I|Ì)NH[\s_:]*(\d+)\s*[._-]\s*(\d+)\s*\]\]/gi;
	const maHinh = h => { const m = String(h.ma || h.ten || "").match(/(\d+)\s*[._-]\s*(\d+)/); return m ? +m[1] + "." + +m[2] : ""; };
	const lenhHinh = (ten, rong, chu) => "\\begin{center}\n\\includegraphics[width=" + rong + "cm]{hinh/" + ten + "}" + (chu ? "\\\\\n\\textit{" + chu + "}" : "") + "\n\\end{center}";
	// chèn một khối vào dòng gần tỉ lệ y (0..1) mà không nằm trong môi trường / công thức hiển thị
	function chenTheoY(vb, khoi, y) {
		const L = vb.split("\n"), dich = Math.round(Math.max(0, Math.min(1, y)) * L.length);
		let d = 0, tot = L.length; const ok = [];
		for (let i = 0; i <= L.length; i++) {
			if (d <= 0) ok.push(i);
			if (i === L.length) break;
			const l = L[i].replace(/%.*/, "");
			d += (l.match(/\\begin\{(?!vd\}|bt\}|ex\}|dang\}|dn\}|dl\}|tc\}|nx\}|cy\}|pp\})/g) || []).length - (l.match(/\\end\{(?!vd\}|bt\}|ex\}|dang\}|dn\}|dl\}|tc\}|nx\}|cy\}|pp\})/g) || []).length;
			d += (l.match(/(^|[^\\])\\\[/g) || []).length - (l.match(/(^|[^\\])\\\]/g) || []).length;
			if (d < 0) d = 0;
		}
		ok.forEach(i => { if (Math.abs(i - dich) < Math.abs(tot - dich)) tot = i; });
		L.splice(tot, 0, khoi); return L.join("\n");
	}
	// ds: [{ma, ten, rong, chuThich, y}] của một trang
	function chenHinh(vb, ds) {
		const m = new Map(ds.filter(h => h.ma).map(h => [h.ma, h])), dung = new Set();
		// placeholder kèm center / includegraphics bao ngoài của AI → gộp thành đúng một khối
		vb = vb.replace(/\\begin\{center\}\s*(\[\[\s*H(?:I|Ì)NH[^\]]*\]\])\s*\\end\{center\}/gi, "$1");
		vb = vb.replace(RE_CHO, (x, a, b) => { const h = m.get(+a + "." + +b); if (!h || dung.has(h)) return ""; dung.add(h); return "\n" + lenhHinh(h.ten, h.rong, h.chuThich) + "\n"; });
		ds.filter(h => !dung.has(h)).sort((a, b) => b.y - a.y).forEach(h => { vb = chenTheoY(vb, lenhHinh(h.ten, h.rong, h.chuThich), h.y); });
		return vb.replace(/\n{3,}/g, "\n\n");
	}

	/* ================= 5. CHE BẢO VỆ + CHUẨN HOÁ + HẬU XỬ LÍ ================= */
	const CHE_ENV = ["tikzpicture", "tabular", "tabular*", "tabularx", "longtable", "array", "align*", "align", "eqnarray*", "eqnarray", "gather*", "verbatim", "lstlisting"];
	const chu = n => { let s = ""; n++; while (n > 0) { n--; s = String.fromCharCode(97 + n % 26) + s; n = Math.floor(n / 26); } return "kmq" + s; };   // tiền tố dài: mã một chữ cái trong ngoặc nhọn bị bộ luật hiểu là tên điểm
	// che các môi trường → \kmche{ab} (chỉ chữ cái nên bộ luật không đổi); lồng nhau: lấy lớp ngoài cùng
	function che(t) {
		const ds = []; let o = "", i = 0; const re = /\\begin\{([A-Za-z]+\*?)\}/g; let m;
		while ((re.lastIndex = i, m = re.exec(t))) {
			if (!CHE_ENV.includes(m[1])) { o += t.slice(i, re.lastIndex); i = re.lastIndex; continue; }
			const ten = m[1].replace("*", "\\*"), r2 = new RegExp("\\\\(begin|end)\\{" + ten + "\\}", "g"); r2.lastIndex = m.index; let d = 0, e = -1, q;
			while ((q = r2.exec(t))) { d += q[1] === "begin" ? 1 : -1; if (!d) { e = r2.lastIndex; break; } }
			if (e < 0) { o += t.slice(i, re.lastIndex); i = re.lastIndex; continue; }
			ds.push({ env: m[1], s: t.slice(m.index, e) }); o += t.slice(i, m.index) + "\\kmche{" + chu(ds.length - 1) + "}"; i = e;
		}
		return { t: o + t.slice(i), ds };
	}
	const RE_KMCHE = /\\kmche\{([a-z]+)\}/g;
	const soTu = s => { let n = 0; for (const c of s.slice(3)) n = n * 26 + c.charCodeAt(0) - 96; return n - 1; };
	const tra = (t, ds) => t.replace(RE_KMCHE, (x, s) => { const d = ds[soTu(s)]; return d ? d.s : x; });
	/* chuẩn hoá bằng hàm chung của tab "Chuẩn hóa code" (fn), có che:
	   - môi trường CHE_ENV; lệnh tham chiếu (\label, \ref, \cite, \url, \includegraphics, \chapter…{…}) giữ nguyên;
	   - "n!=…" (giai thừa rồi dấu bằng) không bị hiểu là "khác"; dấu hai chấm giữa câu văn không bị đổi thành dấu chấm. */
	function chuanHoa(t, fn) {
		const c = che(t), le = []; let u = c.t;
		// 21.1: số trong \setcounter{…}{n}, \begin{multicols}{n} là tham số, không phải công thức
		u = u.replace(/\\setcounter\s*\{[^{}]*\}\s*\{[^{}]*\}/g, x => { le.push(x); return "\\kmle{" + chu(le.length - 1) + "}"; }).replace(/(\\begin\{multicols\})(\{\d+\})/g, (_, b, x) => { le.push(x); return b + "\\kmle{" + chu(le.length - 1) + "}"; });
		u = u.replace(/\\(?:label|ref|eqref|pageref|cite|url|href|hyperref|includegraphics|bibitem|input|setcounter)\*?(?:\s*\[[^\]]*\])?\s*\{[^{}]*\}/g, x => { le.push(x); return "\\kmle{" + chu(le.length - 1) + "}"; });
		u = u.replace(/\\(?:chapter|section|subsection|subsubsection|paragraph)\*?(?:\s*\[[^\]]*\])?\s*\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}/g, x => { le.push(x); return "\\kmle{" + chu(le.length - 1) + "}"; });
		u = u.replace(/!\s*=/g, "!\uE0F1=").replace(/:(?=[ \t]|\\\\|\n|$)/gm, "\uE0F2");
		// tích Descartes và cặp chữ trong ngoặc giữ nguyên dấu: X\times Y không thành X\cdot Y, (X,d) không thành (X;d)
		u = u.replace(/([A-Za-z}\])]\s*)\\times(?=\s*[A-Za-z\\([])/g, "$1\\kmtich ").replace(/(\([A-Za-z](?:_\{?\w\}?)?)\s*,\s*(?=[A-Za-z\\])/g, "$1\\kmphay ");
		u = u.replace(/(^|[^\\])\\\[/g, "$1\uE0F5\\[");   // công thức đứng riêng phải còn đứng riêng (bộ luật có thể đưa về trong dòng → tràn lề)
		let r; try { r = fn(u); } catch (e) { return { t, loi: e.message }; }
		if (typeof r !== "string" || !r.trim()) return { t, loi: "chuẩn hoá trả về rỗng" };
		r = r.replace(/!\s*\uE0F1\s*=/g, "!=").replace(/\uE0F1/g, "").replace(/\s*\uE0F2/g, ":")
			.replace(/\uE0F5[ \t]*\$((?:[^$\\]|\\[\s\S])*)\$([.,;]?)/g, "\n\\[$1$2\\]\n").replace(/\uE0F5/g, "")
			.replace(/\\kmtich(?![A-Za-z])/g, "\\times").replace(/\s*\\kmphay(?![A-Za-z])\s*/g, ",");
		// không mất / lặp khối che nào, không đổi số khối cấu trúc
		const dem = s => [(s.match(RE_KMCHE) || []).sort().join(), (s.match(/\\kmle\{[a-z]+\}/g) || []).sort().join(), (s.match(/\\begin\{[^}]*\}/g) || []).sort().join(), (s.match(/\\loigiai\b/g) || []).length].join("|");
		const bo = s => s.replace(/\\(?:begin|end)\{(?:center|eqnarray\*|align\*)\}/g, "");
		if (dem(bo(r)) !== dem(bo(u))) return { t, loi: "chuẩn hoá làm đổi cấu trúc khối" };
		r = r.replace(/\\kmle\{([a-z]+)\}/g, (x, s) => le[soTu(s)] || x);
		return { t: tra(r, c.ds), loi: "" };
	}
	/* che thêm công thức → chữ điều khiển riêng để sửa văn bản ngoài công thức */
	function cheToan(t) {
		const ds = []; const giu = (s, hien) => { ds.push(s); return (hien ? "\uE010" : "\uE012") + (ds.length - 1) + (hien ? "\uE011" : "\uE013"); };
		let o = "", i = 0; const n = t.length;
		while (i < n) {
			const c = t[i];
			if (c === "%") { let e = t.indexOf("\n", i); if (e < 0) e = n; ds.push(t.slice(i, e)); o += "\uE014" + (ds.length - 1) + "\uE015"; i = e; continue; }
			if (c === "\\") {
				if (t[i + 1] === "[") { const e = t.indexOf("\\]", i + 2); if (e > 0) { o += giu(t.slice(i, e + 2), true); i = e + 2; continue; } }
				const km = /^\\kmche\{[a-z]+\}/.exec(t.slice(i, i + 24)); if (km) { o += km[0]; i += km[0].length; continue; }
				o += t.slice(i, i + 2); i += 2; continue;
			}
			if (c === "$") {
				const d = t[i + 1] === "$" ? "$$" : "$"; let e = i + d.length;
				for (; e < n; e++) { if (t[e] === "\\") { e++; continue; } if (t.startsWith(d, e)) break; }
				if (e < n) { o += giu(t.slice(i, e + d.length), d === "$$"); i = e + d.length; continue; }
			}
			o += c; i++;
		}
		const ve = s => { for (let k = 0; k < 4 && /[\uE010\uE012\uE014]/.test(s); k++) s = s.replace(/[\uE010\uE012\uE014](\d+)[\uE011\uE013\uE015]/g, (x, j) => ds[+j]); return s; };
		return { t: o, ve };
	}
	// \\ không hợp lệ: ngay trước / sau \[ \] \begin \end \item, cuối \loigiai, đầu đoạn, dòng trống, \\ lặp
	function suaNgatDong(t) {
		const KT = "(?:\\s|\uE014\\d+\uE015)*";                       // khoảng trắng / chú thích
		const BR = "\\\\\\\\(?:\\*)?(?:\\[[^\\]\\n]*\\])?";
		const reSau = new RegExp("(?:[ \\t]*" + BR + "[ \\t]*\\n?)+(?=" + KT + "(?:\uE010|\\\\kmche\\{|\\\\begin\\{|\\\\end\\{|\\\\item(?![A-Za-z])|\\\\loigiai|\\\\(?:chapter|section|subsection|subsubsection|paragraph|par)(?![A-Za-z])|\\}|$))", "g");
		const reTrong = new RegExp("[ \\t]*" + BR + "[ \\t]*(?=\\n[ \\t]*\\n)", "g");
		const reTruoc = new RegExp("((?:\uE011|\\\\kmche\\{[a-z]+\\}|\\\\begin\\{[^}]*\\}(?:\\[[^\\]\\n]*\\]|\\{[^{}\\n]*\\})*|\\\\end\\{[^}]*\\}|\\\\loigiai\\s*\\{|\\\\item(?:\\[[^\\]\\n]*\\])?|\\n[ \\t]*\\n|^)" + KT + ")(?:" + BR + "[ \\t]*\\n?)+", "g");
		const reLap = new RegExp("(" + BR + ")(?:\\s*" + BR + ")+", "g");
		for (let k = 0; k < 6; k++) { const u = t; t = t.replace(reLap, "$1").replace(reTrong, "").replace(reSau, "\n").replace(reTruoc, "$1"); if (u === t) break; }
		return t;
	}
	// trong \loigiai: dòng kết thúc câu (. ; : ! ?) mà dòng sau là chữ thường → thêm \\
	function ngatLoiGiai(t) {
		let o = "", i = 0;
		for (;;) {
			const k = t.indexOf("\\loigiai", i); if (k < 0) break;
			const a = t.indexOf("{", k); if (a < 0) break;
			let d = 0, e = -1; for (let x = a; x < t.length; x++) { const c = t[x]; if (c === "\\") { x++; continue; } if (c === "{") d++; else if (c === "}" && !--d) { e = x; break; } }
			if (e < 0) break;
			const L = t.slice(a + 1, e).split("\n"); let sau = 0;
			for (let x = 0; x < L.length; x++) {
				const l = L[x]; sau += (l.match(/\\begin\{/g) || []).length; const het = (l.match(/\\end\{/g) || []).length; sau = Math.max(0, sau - het);
				const kt = L[x + 1];
				if (sau || kt === undefined || !/[.;:!?]["”)]?[ \t]*$|[.;:!?]?\uE013[ \t]*[.;:!?][ \t]*$/.test(l) || !kt.trim()) continue;
				if (/^\s*(?:\\(?:begin|end|item|\[|kmche|loigiai|par|noindent|\\)|[\uE010\uE014}])/.test(kt) || /^\s*\\(?:begin|end|item|loigiai)/.test(l)) continue;
				L[x] = l.replace(/[ \t]+$/, "") + "\\\\";
			}
			o += t.slice(i, a + 1) + L.join("\n"); i = e;
		}
		return o + t.slice(i);
	}
	// tabular / tikzpicture chưa nằm trong center (không nằm trong ngoặc của lệnh khác) → bọc center
	function bocCenter(t, ds) {
		const BOC = new Set(["center", "figure", "table", "wrapfigure", "minipage", "multicols", "flushright", "flushleft", "tabular"]);
		let o = "", i = 0, d = 0; const st = [], re = /\\(begin|end)\{([^}]*)\}|\\kmche\{([a-z]+)\}|\\loigiai\s*\{|\\immini\w*|\\\\|\\[{}]|[{}]/g; let m;
		while ((m = re.exec(t))) {
			const x = m[0];
			if (x === "{") { d++; st.push("{"); }
			else if (x === "}") { for (let k = st.length - 1; k >= 0; k--) if (st[k] === "{" || st[k] === "lg") { st.splice(k); break; } }
			else if (x.startsWith("\\loigiai")) st.push("lg");
			else if (m[1] === "begin") st.push(m[2]);
			else if (m[1] === "end") { const k = st.lastIndexOf(m[2]); if (k >= 0) st.splice(k); }
			else if (m[3] !== undefined) {
				const k = ds[soTu(m[3])];
				if (k && /^(?:tikzpicture|tabular\*?|tabularx)$/.test(k.env) && !st.some(s => s === "{" || BOC.has(s))) {
					o += t.slice(i, m.index).replace(/[ \t]+$/, ""); if (!/\n$/.test(o) && o) o += "\n";
					o += "\\begin{center}\n" + x + "\n\\end{center}"; i = re.lastIndex;
					const sau = t.slice(i).match(/^[ \t]*(?=\S)/); if (sau) { o += "\n"; i += sau[0].length; }
				}
			}
		}
		return o + t.slice(i);
	}
	function ngoacKep(t) {
		// t đã che công thức / khối; chỉ ghép cặp trong cùng một đoạn
		t = t.replace(/[“”„‟]/g, c => c === "”" ? "\uE0F4" : "\uE0F3");
		t = t.split(/(\n[ \t]*\n)/).map(p => { let mo = true, dem = (p.match(/(?<!\\)"/g) || []).length; if (dem % 2) return p; return p.replace(/(?<!\\)"/g, () => { const c = mo ? "\uE0F3" : "\uE0F4"; mo = !mo; return c; }); }).join("");
		t = t.replace(/\uE0F3[ \t]*/g, "\\lq\\lq ").replace(/[ \t]*\uE0F4/g, "\\rq\\rq");
		// \rq\rq nuốt dấu cách kế tiếp → \rq\rq\ ; dính chữ → \rq\rq{}
		t = t.replace(/\\rq\\rq[ \t]+(?=[^\s\\}]|\\(?!\\))/g, "\\rq\\rq\\ ").replace(/\\rq\\rq(?=[A-Za-zÀ-ỹ0-9])/g, "\\rq\\rq{}");
		return t;
	}
	/* hậu xử lí: luôn chạy, idempotent */
	function hauXuLi(t, loai) {
		t = String(t || "").replace(/\r\n?/g, "\n").split("\n").filter(l => !RE_RAC.some(r => r.test(l)) && !RE_DONG_TRANG.test(l)).join("\n");
		t = t.replace(/[ \t]*(?:Scanned\s+with\s+)?(?:CS\s+)?CamScanner\b/gi, "").replace(/^[ \t]*%+[ \t]*TIẾP[ \t]*$/gim, "");
		t = t.replace(RE_CHO, "");
		t = suaBang(t);
		// \begin{dang}[T] → \begin{dang}{T}; thiếu tiêu đề → {}
		t = t.replace(/\\begin\{dang\}\s*\[((?:[^\[\]]|\[[^\]]*\])*)\]/g, "\\begin{dang}{$1}").replace(/\\begin\{dang\}(?!\s*\{)/g, "\\begin{dang}{}");
		// tiền tố số thứ tự trùng trong tiêu đề mục
		t = t.replace(/(\\chapter\*?\s*\{)\s*(?:\\textbf\{)?\s*CH(?:ƯƠNG|ương)\s+(?:\d+|[IVXLC]+)\s*[.:–-]?\s*/gi, "$1")
			.replace(/(\\section\*?\s*\{)\s*(?:B(?:ÀI|ài)|§)\s*\d+\s*[.:–-]?\s*/gi, "$1")
			.replace(/(\\(?:sub){1,2}section\*?\s*\{)\s*(?:[A-Z]|\d{1,2}(?:\.\d{1,2})*|[IVX]{1,4})\s*[.)]\s+(?=\S)/g, "$1")
			.replace(/(\\begin\{dang\}\{)\s*(?:Dạng|Loại)(?:\s+toán)?\s*\d+\s*[.:)–-]\s*/gi, "$1");
		if (loai === "vanban") t = t.replace(/(\\(?:section|paragraph)\*?\s*\{)\s*(?:\d{1,2}(?:\.\d{1,2})*)\s*[.)]?\s+(?=\S)/g, "$1");
		const c = che(t); let u = c.t;
		u = bocCenter(u, c.ds);
		const m = cheToan(u); u = m.t;
		u = u.replace(/:[ \t]*(?:\\\\)?(?=\s*\\begin\{(?:itemize|enumerate|itemchoice)\})/g, "");
		u = ngoacKep(u);
		u = suaNgatDong(u); u = ngatLoiGiai(u); u = suaNgatDong(u);
		u = m.ve(u).replace(/[ \t]+$/gm, "").replace(/\n{3,}/g, "\n\n");
		t = tra(u, c.ds);
		// "(\textit{(làm tròn …)}.)" → một lớp ngoặc; "kết quả … làm tròn kết quả đến" → bỏ chữ lặp
		t = t.replace(/\(\s*\\textit\{\(([^(){}]*)\)\}\s*(\.?)\s*\)/g, "\\textit{($1)}$2").replace(/\(\s*\\textit\{\(([^(){}]*)\)\}/g, "(\\textit{$1}").replace(/([Kk]ết quả[^.()\n]{1,40}?)làm tròn kết quả đến/g, "$1làm tròn đến");
		return canBang(t).t.replace(/^\s+|\s+$/g, "") + "\n";
	}
	/* xuLi: pages [{p, vb, hinh?:[{ma,ten,rong,chuThich,y}]}] → { tex, canhBao } ; fn = hàm chuẩn hoá chung (tuỳ chọn) */
	function xuLi(pages, o) {
		const canhBao = [];
		const ds = pages.map(x => ({ p: x.p, vb: chenHinh(donTrang(x.vb), x.hinh || []) }));
		const n = noiTrang(ds);
		if (n.sua) canhBao.push("Đã tự cân bằng " + n.sua + " chỗ ngoặc / môi trường khi nối trang — soát lại.");
		let t = hauXuLi(n.t, o.loai);
		if (o.fn) for (let k = 0; k < 2; k++) { const r = chuanHoa(t, o.fn); if (r.loi) { canhBao.push("Bước chuẩn hoá bị bỏ qua: " + r.loi); break; } const u = hauXuLi(r.t, o.loai); if (u === t) break; t = u; }
		return { tex: t, canhBao, noi: n.noi };
	}

	/* ================= 6. KIỂM TRA THIẾU (thay cho kiểm "Câu n." của đề thi) ================= */
	// prompt yêu cầu ghi "% Ví dụ n" / "% Bài n" ngay trước khối → số nhảy cóc trong một mục / dạng là thiếu
	function kiemThieu(text, truoc) {
		const L = []; String(truoc || "").split("\n").forEach(l => L.push([l, false])); String(text || "").split("\n").forEach(l => L.push([l, true]));
		const last = {}, thieu = new Map(); let dang = 0;
		for (const [l, moi] of L) {
			if (/^\s*\\(?:chapter|section)\b/.test(l)) { for (const k in last) delete last[k]; dang = 0; continue; }
			if (/^\s*\\begin\{dang\}/.test(l)) { dang++; delete last["Ví dụ"]; continue; }
			const m = l.match(/^\s*%+\s*(Ví dụ|Bài)(?:\s+tập)?\s+(\d{1,3})\b/i); if (!m) continue;
			const k = /^v/i.test(m[1]) ? "Ví dụ" : "Bài", n = +m[2];
			if (n === 1) { last[k] = 1; continue; }
			if (last[k] && n > last[k] + 1 && moi && n - last[k] <= 15) { const g = k + (dang && k === "Ví dụ" ? "|Dạng " + dang : "|"); if (!thieu.has(g)) thieu.set(g, []); for (let x = last[k] + 1; x < n; x++) thieu.get(g).push(x); }
			last[k] = n;
		}
		const cau = [...thieu].map(([g, so]) => ({ loai: g.split("|")[0], phan: g.split("|")[1], so }));
		const t = String(text || ""), cho = (t.match(RE_CHO) || []).length;
		return { cau, mo: cau.map(c => c.loai + " " + c.so.join(", ") + (c.phan ? " (" + c.phan + ")" : "")).join("; "), hinh: cho > 0 && !/HINH[_ ]?JSON/i.test(t) };
	}

	/* ================= 7. main.tex ================= */
	const boChuThich = t => String(t || "").replace(/(^|[^\\])%[^\n]*/g, "$1");
	const coExTest = t => /\\(?:choice|choiceTF|shortans|immini|imminiL|itemch|True|circlenum|choicefix|dotlineEX|Opensolutionfile)(?![A-Za-z])|\\begin\{(?:ex|itemchoice|listEX|enumEX|itemEX)\}/.test(boChuThich(t));
	const coChapter = t => /\\chapter\*?\s*(?:\[[^\]]*\])?\s*\{/.test(boChuThich(t));
	// đầu / chân trang và khổ giấy lấy theo main.tex mẫu của người dùng
	function tuMau(mau) {
		const s = String(mau || "").split("\\begin{document}")[0].replace(/\r\n?/g, "\n").split("\n").filter(l => !/^\s*%/.test(l)).join("\n");
		const g = /\\usepackage\s*\[([^\]]*)\]\s*\{geometry\}/.exec(s);
		const hf = s.split("\n").filter(l => /^\s*\\fancy(?:head|foot)\s*\[/.test(l)).map(l => l.trim());
		return { geometry: g ? g[1].replace(/\s+/g, " ").trim() : "top=1.5cm, bottom=1.8cm, left=2cm, right=1.5cm, headheight=15pt, headsep=4mm, footskip=8mm", hf, fourier: !s || /\\usepackage\{fourier\}/.test(s) };
	}
	const MT_THUONG = new Set("document center figure table itemize enumerate description tabular tabularx longtable array aligned alignedat gathered cases matrix pmatrix bmatrix vmatrix Vmatrix align align* alignat alignat* gather gather* multline multline* equation equation* eqnarray eqnarray* split subequations tikzpicture scope axis minipage multicols quote quotation verse flushleft flushright abstract titlepage thebibliography verbatim tcolorbox wrapfigure ex itemchoice listEX enumEX itemEX proof smallmatrix dcases tabular* displaymath math".split(" "));
	const DC_SO = [["dn", "Định nghĩa", "kmlam"], ["dl", "Định lí", "kmdo"], ["tc", "Tính chất", "kmtim"], ["hq", "Hệ quả", "kmtim"], ["bd", "Bổ đề", "kmdo"], ["md", "Mệnh đề", "kmdo"], ["quytac", "Quy tắc", "kmlam"]];
	const DC_KHONG = [["nx", "Nhận xét", "kmxanh"], ["cy", "Chú ý", "kmcam"], ["chuy", "Chú ý", "kmcam"], ["luuy", "Lưu ý", "kmcam"], ["pp", "Phương pháp giải", "kmngoc"]];
	const VB = [["theorem", "Định lí", "plain"], ["lemma", "Bổ đề", "plain"], ["proposition", "Mệnh đề", "plain"], ["corollary", "Hệ quả", "plain"], ["definition", "Định nghĩa", "definition"], ["example", "Ví dụ", "definition"], ["remark", "Nhận xét", "remark"]];
	// môi trường không chuẩn mà nội dung dùng nhưng mẫu chưa khai báo → khai báo tối thiểu để vẫn biên dịch được
	function moiTruongLa(nd, co) {
		const ds = new Set((boChuThich(nd).match(/\\begin\{([A-Za-z]+\*?)\}/g) || []).map(x => x.slice(7, -1)));
		return [...ds].filter(x => !MT_THUONG.has(x) && !co.includes(x) && !x.endsWith("*"));
	}
	const khaiBaoLa = ds => ds.length ? "% Môi trường khác có trong nội dung\n\\makeatletter\n" + ds.map(x => R`\@ifundefined{` + x + R`}{\newenvironment{` + x + R`}[1][]{\par\smallskip\noindent\textbf{` + x + R` #1.} }{\par\smallskip}}{}`).join("\n") + "\n\\makeatother\n" : "";
	const TIKZ = R`\usepackage{graphicx}
\usepackage{tikz}
\usetikzlibrary{calc,angles,quotes,intersections,patterns,arrows,arrows.meta,positioning,shapes.geometric,decorations.pathreplacing,decorations.markings,babel}
\usepackage{tkz-tab}
\graphicspath{{./}{hinh/}}
`;
	const LENH = R`\providecommand{\heva}[1]{\left\{\begin{aligned}#1\end{aligned}\right.}
\providecommand{\hoac}[1]{\left[\begin{aligned}#1\end{aligned}\right.}
`;
	function dauChan(m) {
		const hf = m.hf.length ? m.hf.join("\n") : "\\fancyfoot[R]{\\small Trang \\thepage/\\pageref{LastPage}}";
		return (/\\fa[A-Z]/.test(hf) ? "\\usepackage{fontawesome}\n" : "") + R`\usepackage{fancyhdr}
\usepackage{lastpage}
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0.4pt}
` + hf + "\n\\fancypagestyle{plain}{}\n";
	}
	function mainDeCuong(nd, m) {
		const ch = coChapter(nd), ex = coExTest(nd);
		const reset = ch ? "[section]" : "";
		const so = DC_SO.map(([e, t, c]) => R`\newcounter{km${e}}${reset}` + "\n" + R`\newtcolorbox{` + e + R`}[1][]{kmkhoi=` + c + R`,lines before break=2,before upper={\setlength{\parskip}{2pt}\refstepcounter{km` + e + R`}\kmnhan{` + c + "}{" + t + R` \arabic{km` + e + R`}}{#1}}}`).join("\n");
		const kg = DC_KHONG.map(([e, t, c]) => R`\newtcolorbox{` + e + R`}[1][]{kmkhoi=` + c + R`,lines before break=2,before upper={\setlength{\parskip}{2pt}\kmnhan{` + c + "}{" + t + R`}{#1}}}`).join("\n");
		return R`%==================================================================
%  KMath — ĐỀ CƯƠNG / CHUYÊN ĐỀ (tạo tự động) — pdfLaTeX, biên dịch 2 lần
%==================================================================
` + (ch ? R`\documentclass[12pt,a4paper,oneside]{book}` : R`\documentclass[12pt,a4paper]{article}`) + "\n" +
			(m.fourier ? "\\usepackage{fourier}\n" : "") + R`\usepackage[utf8]{vietnam}
\usepackage[` + m.geometry + R`]{geometry}
\usepackage{amsmath,amssymb,mathrsfs}
\allowdisplaybreaks
\usepackage{array,tabularx,multirow,multicol,longtable,booktabs,etoolbox}
` + (ex ? "\\usepackage[loigiai]{ex_test}   % nội dung có câu trắc nghiệm ex_test\n" : "") + TIKZ + R`\usepackage{tcolorbox}
\tcbuselibrary{skins,breakable}
\usepackage{enumitem}
\setlist{leftmargin=*,topsep=2pt,itemsep=2pt,parsep=0pt}
\setlist[enumerate,1]{label=\alph*)}
\setlength{\parindent}{0pt}
\setlength{\parskip}{3pt}
\emergencystretch=3em
\raggedbottom
` + dauChan(m) + R`
%--- Màu
\definecolor{kmlam}{HTML}{1F4E9E}
\definecolor{kmdo}{HTML}{B3261E}
\definecolor{kmtim}{HTML}{6A3FA0}
\definecolor{kmxanh}{HTML}{2E7D32}
\definecolor{kmcam}{HTML}{B45F06}
\definecolor{kmngoc}{HTML}{00707A}

%--- Tiêu đề chương, bài, mục
\usepackage{titlesec}
\setcounter{secnumdepth}{3}
` + (ch ? R`\titleformat{\chapter}[display]{\centering\bfseries\color{kmlam}}{\large CHƯƠNG \thechapter}{4pt}{\Large}
\titlespacing*{\chapter}{0pt}{-12pt}{14pt}
\renewcommand{\thesection}{\arabic{section}}
\renewcommand{\thesubsection}{\Alph{subsection}}
\titleformat{\section}{\centering\large\bfseries\color{kmdo}}{Bài \thesection.}{6pt}{}
\titleformat{\subsection}{\large\bfseries\color{kmlam}}{\thesubsection.}{6pt}{}
\titleformat{\subsubsection}{\normalsize\bfseries}{\thesubsubsection.}{6pt}{}
` : R`\renewcommand{\thesection}{\arabic{section}}
\renewcommand{\thesubsection}{\Alph{subsection}}
\titleformat{\section}{\large\bfseries\color{kmdo}}{\thesection.}{6pt}{}
\titleformat{\subsection}{\large\bfseries\color{kmlam}}{\thesubsection.}{6pt}{}
\titleformat{\subsubsection}{\normalsize\bfseries}{\thesubsubsection.}{6pt}{}
`) + R`\renewcommand{\thesubsubsection}{\arabic{subsubsection}}
\titlespacing*{\section}{0pt}{10pt}{8pt}
\titlespacing*{\subsection}{0pt}{10pt}{5pt}
\titlespacing*{\subsubsection}{0pt}{7pt}{3pt}

%--- Lệnh toán
` + LENH + R`
%--- Khối lý thuyết (ngắt trang được)
\tcbset{kmkhoi/.style={enhanced,breakable,sharp corners,boxrule=0pt,leftrule=3pt,frame hidden,borderline west={3pt}{0pt}{#1},colback=#1!5!white,left=9pt,right=7pt,top=5pt,bottom=5pt,before skip=7pt,after skip=7pt,parbox=false}}
\newcommand{\kmnhan}[3]{\noindent{\bfseries\color{#1}#2\ifstrempty{#3}{}{ (#3)}.}\ \ignorespaces}
` + so + "\n" + kg + R`

%--- Ví dụ, bài tập có lời giải
\newcommand{\kmloigiai}[1]{\par\medskip{\centering\bfseries\color{kmlam}Lời giải\par}\nopagebreak\smallskip #1\par}
` + (ex ? "" : R`\newcommand{\loigiai}[1]{\kmloigiai{#1}}
`) + R`\tcbset{kmvd/.style={enhanced,breakable,sharp corners,boxrule=0pt,frame hidden,colback=white,borderline west={1.2pt}{0pt}{#1!70},left=9pt,right=0pt,top=2pt,bottom=3pt,before skip=8pt,after skip=8pt,parbox=false}}
\newcounter{vd}` + reset + R`
\newcounter{bt}` + reset + R`
\newtcolorbox{vd}[1][]{kmvd=kmdo,lines before break=2,before upper={\setlength{\parskip}{2pt}\let\loigiai\kmloigiai\refstepcounter{vd}\kmnhan{kmdo}{Ví dụ \arabic{vd}}{#1}}}
\newtcolorbox{bt}[1][]{kmvd=kmxanh,lines before break=2,before upper={\setlength{\parskip}{2pt}\let\loigiai\kmloigiai\refstepcounter{bt}\kmnhan{kmxanh}{Bài \arabic{bt}}{#1}}}
` + (ex ? "" : R`\newcounter{ex}` + reset + R`
\newtcolorbox{ex}[1][]{kmvd=kmtim,lines before break=2,before upper={\setlength{\parskip}{2pt}\let\loigiai\kmloigiai\refstepcounter{ex}\kmnhan{kmtim}{Câu \arabic{ex}}{#1}}}
`) + R`
%--- Dạng toán: thanh tiêu đề, nội dung chạy tự do nên ngắt trang được
\newcounter{dang}` + reset + R`
\newenvironment{dang}[1]{\par\refstepcounter{dang}\setcounter{vd}{0}%
\begin{tcolorbox}[enhanced,sharp corners,boxrule=0pt,frame hidden,colback=kmlam!12!white,borderline south={1pt}{0pt}{kmlam},left=8pt,right=8pt,top=4pt,bottom=4pt,before skip=10pt,after skip=6pt]{\bfseries\color{kmlam}Dạng \thedang.} {\bfseries #1}\end{tcolorbox}\nopagebreak}{\par}
` + khaiBaoLa(moiTruongLa(nd, DC_SO.concat(DC_KHONG).map(x => x[0]).concat("vd", "bt", "dang"))) + R`
\begin{document}
\input{noidung/de_bai.tex}
\end{document}
`;
	}
	function mainVanBan(nd, m) {
		const ch = coChapter(nd), ex = coExTest(nd), trong = ch ? "[chapter]" : "[section]";
		let dl;
		if (ex) dl = R`\theoremstyle{plain}
\theoremseparator{.}
\theoremheaderfont{\normalfont\bfseries}
` + VB.map(([e, t, s], i) => (s === "plain" ? "\\theorembodyfont{\\itshape}" : "\\theorembodyfont{\\normalfont}") + "\n\\newtheorem{" + e + "}" + (i ? "[theorem]{" + t + "}" : "{" + t + "}" + trong)).join("\n") + R`
\newenvironment{proof}[1][Chứng minh]{\par\noindent\textit{#1.} }{\hfill$\square$\par}
`;
		else dl = VB.map(([e, t, s], i) => "\\theoremstyle{" + s + "}\n\\newtheorem{" + e + "}" + (i ? "[theorem]{" + t + "}" : "{" + t + "}" + trong)).join("\n") + "\n\\AtBeginDocument{\\renewcommand{\\proofname}{Chứng minh}}\n";
		const hop = [["definition", "kmlam"], ["theorem", "kmdo"], ["lemma", "kmdo"], ["proposition", "kmdo"], ["corollary", "kmtim"]].map(([e, c]) => R`\tcolorboxenvironment{` + e + R`}{kmkhoi=` + c + "}").join("\n");
		const khac = DC_SO.concat(DC_KHONG).filter(([e]) => new RegExp("\\\\begin\\{" + e + "\\}").test(nd)).map(([e, t]) => "\\newenvironment{" + e + "}[1][]{\\par\\smallskip\\noindent\\textbf{" + t + " #1.} }{\\par\\smallskip}").join("\n");
		return R`%==================================================================
%  KMath — VĂN BẢN HỌC THUẬT (tạo tự động) — pdfLaTeX, biên dịch 2 lần
%==================================================================
` + (ch ? R`\documentclass[12pt,a4paper,oneside]{report}` : R`\documentclass[12pt,a4paper]{article}`) + "\n" +
			(m.fourier ? "\\usepackage{fourier}\n" : "") + R`\usepackage[utf8]{vietnam}
\usepackage[` + m.geometry + R`]{geometry}
\usepackage{amsmath,amssymb,mathrsfs}
\allowdisplaybreaks
` + (ex ? "\\usepackage[loigiai]{ex_test}   % nội dung có lệnh ex_test (ntheorem) nên không nạp amsthm\n" : "\\usepackage{amsthm}\n") + R`\usepackage{array,tabularx,multirow,multicol,longtable,booktabs,etoolbox}
` + TIKZ + R`\usepackage{tcolorbox}
\tcbuselibrary{skins,breakable,theorems}
\usepackage{enumitem}
\setlist{topsep=3pt,itemsep=2pt,parsep=0pt}
\setlength{\parskip}{3pt}
\emergencystretch=3em
\raggedbottom
` + dauChan(m) + R`
\definecolor{kmlam}{HTML}{1F4E9E}
\definecolor{kmdo}{HTML}{B3261E}
\definecolor{kmtim}{HTML}{6A3FA0}
\usepackage{titlesec}
\setcounter{secnumdepth}{3}
` + (ch ? R`\titleformat{\chapter}[display]{\bfseries\color{kmlam}}{\large Chương \thechapter}{4pt}{\Large}
\titlespacing*{\chapter}{0pt}{-8pt}{14pt}
` : "") + R`\titleformat{\section}{\large\bfseries}{\thesection}{8pt}{}
\titleformat{\subsection}{\normalsize\bfseries}{\thesubsection}{8pt}{}
\titleformat{\subsubsection}{\normalsize\bfseries\itshape}{\thesubsubsection}{8pt}{}

%--- Lệnh toán
` + LENH + (ex ? "" : R`\providecommand{\loigiai}[1]{\par\smallskip\noindent\textit{Lời giải.} #1\par}
`) + R`
%--- Định lí, định nghĩa…
` + dl + R`\tcbset{kmkhoi/.style={enhanced,breakable,sharp corners,boxrule=0pt,frame hidden,borderline west={2pt}{0pt}{#1},colback=#1!4!white,left=8pt,right=6pt,top=3pt,bottom=3pt,before skip=7pt,after skip=7pt,parbox=false}}
` + hop + "\n" + (khac ? khac + "\n" : "") + khaiBaoLa(moiTruongLa(nd, VB.map(x => x[0]).concat(DC_SO.concat(DC_KHONG).map(x => x[0])))) + R`
\usepackage[unicode,hidelinks]{hyperref}
\begin{document}
\input{noidung/de_bai.tex}
\end{document}
`;
	}
	// người dùng tự nạp main.tex khác → dùng đúng tệp đó, chỉ thêm \input và khai báo còn thiếu
	function mainRieng(nd, main) {
		main = String(main).replace(/\r\n?/g, "\n");
		const ds = DC_SO.concat(DC_KHONG).map(x => [x[0], x[1]]).concat([["vd", "Ví dụ"], ["bt", "Bài"]], VB.map(x => [x[0], x[1]]), [["proof", "Chứng minh"]]);
		const dung = ds.filter(([e]) => new RegExp("\\\\begin\\{" + e + "\\}").test(nd));
		const them = "% KMath: khai báo còn thiếu cho đề cương / văn bản\n\\makeatletter\n\\providecommand{\\heva}[1]{\\left\\{\\begin{aligned}#1\\end{aligned}\\right.}\n\\providecommand{\\hoac}[1]{\\left[\\begin{aligned}#1\\end{aligned}\\right.}\n\\providecommand{\\loigiai}[1]{\\par\\noindent\\textbf{Lời giải.} #1\\par}\n"
			+ dung.map(([e, t]) => "\\@ifundefined{" + e + "}{\\newenvironment{" + e + "}[1][]{\\par\\smallskip\\noindent\\textbf{" + t + " #1.} }{\\par\\smallskip}}{}").join("\n") + "\n"
			+ "\\@ifundefined{dang}{\\newcounter{dang}\\newenvironment{dang}[1]{\\par\\medskip\\refstepcounter{dang}\\noindent\\textbf{Dạng \\thedang. #1}\\par}{\\par}}{}\n"
			+ "\\@ifundefined{chapter}{\\newcommand{\\chapter}[1]{\\begin{center}\\Large\\bfseries #1\\end{center}}}{}\n\\makeatother\n";
		main = main.replace("\\begin{document}", () => them + "\\begin{document}");
		if (!/^[^%\n]*\\input\{noidung\/de_bai(?:\.tex)?\}/m.test(main)) { const i = main.lastIndexOf("\\end{document}"); main = i >= 0 ? main.slice(0, i).replace(/\s*$/, "\n") + "\\input{noidung/de_bai.tex}\n" + main.slice(i) : main + "\n\\input{noidung/de_bai.tex}\n"; }
		return main;
	}
	/* dungGoi({loai, code, mauMain, rieng}) → { main, de, canSty } ; de = đúng nguyên văn code (số dòng lỗi pdflatex = số dòng ô mã) */
	function dungGoi(o) {
		let de = String(o.code || "").replace(/\r\n?/g, "\n");
		const bd = de.indexOf("\\begin{document}"); if (bd >= 0) { const kt = de.lastIndexOf("\\end{document}"); de = de.slice(bd + 16, kt > bd ? kt : de.length); }
		if (o.rieng) return { main: mainRieng(de, o.mauMain), de, canSty: /\{ex_test\}/.test(o.mauMain || "") };
		const m = tuMau(o.mauMain);
		return { main: o.loai === "vanban" ? mainVanBan(de, m) : mainDeCuong(de, m), de, canSty: coExTest(de) };
	}

	/* ================= 8. ĐỌC TRANG BẰNG AI + CẮT HÌNH (trình duyệt) ================= */
	const TI_LE = 3;
	async function veTrang(pdf, p, lamSach) {
		const pg = await pdf.getPage(p), v1 = pg.getViewport({ scale: 1 }), k = Math.min(TI_LE, 2600 / Math.max(v1.width, v1.height));
		const v = pg.getViewport({ scale: k }), c = document.createElement("canvas"); c.width = Math.round(v.width); c.height = Math.round(v.height);
		const x = c.getContext("2d", { willReadFrequently: true }); x.fillStyle = "#fff"; x.fillRect(0, 0, c.width, c.height);
		await pg.render({ canvasContext: x, viewport: v, canvas: c }).promise;
		if (lamSach) { const d = x.getImageData(0, 0, c.width, c.height), q = d.data; for (let i = 0; i < q.length; i += 4) if (.299 * q[i] + .587 * q[i + 1] + .114 * q[i + 2] > lamSach) q[i] = q[i + 1] = q[i + 2] = 255; x.putImageData(d, 0, 0); }
		return c;
	}
	const blobCua = (c, kieu, q) => new Promise((ok, no) => c.toBlob(b => b ? ok(b) : no(new Error("không tạo được ảnh trang")), kieu, q));
	async function anhGui(c) {
		const k = Math.min(1, Math.sqrt(2.2e6 / (c.width * c.height)));
		const d = document.createElement("canvas"); d.width = Math.round(c.width * k); d.height = Math.round(c.height * k);
		const x = d.getContext("2d"); x.fillStyle = "#fff"; x.fillRect(0, 0, d.width, d.height); x.imageSmoothingQuality = "high"; x.drawImage(c, 0, 0, d.width, d.height);
		const b = await blobCua(d, "image/jpeg", .9); d.width = d.height = 1; return b;
	}
	/* khung (phần nghìn) → hộp điểm ảnh đã bó sát nét mực; null nếu là rác (nhỏ, watermark chân trang, trắng) */
	function khungCat(khung, W, H, muc) {
		const k = (Array.isArray(khung) ? khung : []).slice(0, 4).map(Number); if (k.length < 4 || !k.every(isFinite)) return null;
		const kep = v => Math.max(0, Math.min(1000, v));
		let x0 = kep(Math.min(k[0], k[2])) / 1000 * W, x1 = kep(Math.max(k[0], k[2])) / 1000 * W, y0 = kep(Math.min(k[1], k[3])) / 1000 * H, y1 = kep(Math.max(k[1], k[3])) / 1000 * H;
		const cmX = 21 / W, w = (x1 - x0) * cmX, h = (y1 - y0) * cmX;
		if (w < 1.2 || h < .8 || w * h < 1.6) return null;                                        // ảnh rác nhỏ
		if (y0 > H * .9 && h < 2.6) return null;                                                  // dải chân trang CamScanner / số trang
		if (y0 > H * .87 && x0 > W * .6) return null;                                             // góc dưới phải: logo CamScanner
		if (muc) { const b = muc(Math.floor(x0), Math.floor(y0), Math.ceil(x1), Math.ceil(y1)); if (!b) return null; x0 = b.x0; y0 = b.y0; x1 = b.x1; y1 = b.y1; if ((x1 - x0) * cmX < 1 || (y1 - y0) * cmX < .6) return null; }
		return { x0: Math.max(0, Math.floor(x0)), y0: Math.max(0, Math.floor(y0)), x1: Math.min(W, Math.ceil(x1)), y1: Math.min(H, Math.ceil(y1)) };
	}
	function mucCua(c) {
		const x = c.getContext("2d");
		return (a, b, c1, d1) => {
			const le = Math.round(c.width * .006); a = Math.max(0, a - le); b = Math.max(0, b - le); c1 = Math.min(c.width, c1 + le); d1 = Math.min(c.height, d1 + le);
			const w = c1 - a, h = d1 - b; if (w < 8 || h < 8) return null;
			const q = x.getImageData(a, b, w, h).data, cot = new Uint32Array(w), hang = new Uint32Array(h); let n = 0;
			for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const z = (j * w + i) * 4; if (.299 * q[z] + .587 * q[z + 1] + .114 * q[z + 2] < 150) { cot[i]++; hang[j]++; n++; } }
			if (n < 60) return null;
			let l = 0, r = w - 1, t = 0, e = h - 1; while (l < r && cot[l] < 2) l++; while (r > l && cot[r] < 2) r--; while (t < e && hang[t] < 2) t++; while (e > t && hang[e] < 2) e--;
			const p = 6; return { x0: a + l - p, y0: b + t - p, x1: a + r + p, y1: b + e + p };
		};
	}
	async function catHinh(c, ds, o) {
		const ra = [], muc = mucCua(c), da = [];
		for (const h of ds) {
			const b = khungCat(h.khung || h.box, c.width, c.height, muc); if (!b) { o.bo.push(h); continue; }
			const T = window.TDK || window.__TDK; try { if (T && T.laWatermark && T.laWatermark(c, b, 1)) { o.bo.push(h); continue; } } catch (e) { }
			const dt = v => (v.x1 - v.x0) * (v.y1 - v.y0);
			if (da.some(v => Math.max(0, Math.min(v.x1, b.x1) - Math.max(v.x0, b.x0)) * Math.max(0, Math.min(v.y1, b.y1) - Math.max(v.y0, b.y0)) > .6 * Math.min(dt(v), dt(b)))) { o.bo.push(h); continue; }
			da.push(b);
			const d = document.createElement("canvas"); d.width = b.x1 - b.x0; d.height = b.y1 - b.y0; d.getContext("2d").drawImage(c, b.x0, b.y0, d.width, d.height, 0, 0, d.width, d.height);
			const ten = "hinh" + (++o.so) + ".png", cm = Math.max(2, Math.min(14, +((b.x1 - b.x0) / c.width * 21).toFixed(1)));
			o.anh[ten] = { png: await blobCua(d, "image/png"), wPt: cm * 28.3465, hPt: cm * 28.3465 * d.height / d.width, rong: cm };
			ra.push({ ma: maHinh(h), ten, rong: cm, chuThich: String(h.chu_thich || h.chuThich || "").replace(/[\\{}$%#&_^~]/g, " ").trim().slice(0, 120), y: (b.y0 + b.y1) / 2 / c.height });
		}
		return ra;
	}
	/* docTrang({pdf, trang:[p…], loai, ai, goiAI, nhac(n), lamSach, gop, baoTienDo, signal}) → { trang: Map(p → {vb, hinh}), anh, canhBao } */
	async function docTrang(o) {
		const ra = new Map(), kho = { so: o.soHinh || 0, anh: {}, bo: [] }, canhBao = []; let loiCuoi = null;
		const gop = Math.max(1, Math.min(3, o.gop || 1));
		for (let i = 0; i < o.trang.length; i += gop) {
			if (o.signal && o.signal.aborted) break;
			const nhom = o.trang.slice(i, i + gop), cv = [];
			o.baoTienDo && o.baoTienDo("AI đang đọc trang " + nhom.join(", ") + " (" + Math.min(o.trang.length, i + gop) + "/" + o.trang.length + ")…");
			try {
				for (const p of nhom) cv.push(await veTrang(o.pdf, p, o.lamSach));
				const anh = []; for (const c of cv) anh.push(await anhGui(c));
				const ngu = { trang: nhom[0], phan: [{ y0: 0, y1: 1 }], cacTrang: nhom.map(p => ({ trang: p, phan: [{ y0: 0, y1: 1 }] })) };
				const kq = tachHinh(await o.goiAI(o.ai, o.nhac(nhom.length), anh, ngu));
				// chia bài chép theo trang trong nhóm (số thứ tự ảnh 1..n hoặc số trang thật)
				const cho = nhom.map(() => []); let k = 0;
				kq.vb.split("\n").forEach(l => { const m = l.match(RE_DONG_TRANG); if (m && nhom.length > 1) { const v = +m[1], j = v >= 1 && v <= nhom.length ? v - 1 : nhom.indexOf(v); if (j >= 0) k = j; return; } if (m) return; cho[k].push(l); });
				for (let j = 0; j < nhom.length; j++) {
					const hs = kq.hinh.filter(h => { if (nhom.length === 1) return true; const a = +h.anh || 0, t = +h.trang || 0; return t === nhom[j] || (t === j + 1 && !nhom.includes(t)) || (!nhom.includes(t) && a === j + 1) || (t === j + 1 && a === j + 1); });
					// ảnh rời: placeholder / HINH_JSON đánh số theo thứ tự ảnh
					ra.set(nhom[j], { vb: cho[j].join("\n"), hinh: await catHinh(cv[j], hs, kho) });
				}
			} catch (e) {
				if (e && (e.dungHan || e.khoiDongLai)) { if (e.khoiDongLai || !ra.size) throw e; canhBao.unshift("Dừng giữa chừng: " + e.message + "."); break; }
				loiCuoi = e; canhBao.push("Trang " + nhom.join(", ") + ": AI không đọc được (" + (e && e.message || e) + ").");
			} finally { cv.forEach(c => { c.width = c.height = 1; }); }
		}
		if (!ra.size) throw loiCuoi || new Error("không đọc được trang nào");
		if (kho.bo.length) canhBao.push("Bỏ " + kho.bo.length + " khung hình là rác (watermark CamScanner, ảnh quá nhỏ hoặc trùng).");
		return { trang: ra, anh: kho.anh, so: kho.so, canhBao };
	}

	const api = { TEN, LOAI, donTrang, suaBang, tachHinh, chiaTrang, laNoiDung, canBang, noiTrang, chenHinh, che, tra, chuanHoa, hauXuLi, xuLi, kiemThieu, coExTest, coChapter, dungGoi, khungCat, docTrang };
	if (typeof window !== "undefined") window.KM_TAILIEU = api;
	if (typeof module !== "undefined" && module.exports) module.exports = api;
})();
