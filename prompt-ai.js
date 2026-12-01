/* prompt-ai.js — KMath 20.0: quy tắc HÌNH cho AI (dùng chung Gemini API và AI web) + prompt "lô lớn" (1 tệp PDF 10–20 trang, xuất theo nhịp).
   - Hình toán chuẩn (bảng biến thiên / xét dấu, đồ thị hàm số đơn giản, hình không gian cơ bản) → AI tự viết mã tkz-tab / TikZ THUẦN ngay trong câu.
   - Hình thực tế / minh hoạ phức tạp → chỉ ghi toạ độ trong HINH_JSON để KMath cắt ảnh.
   Gắn vào bộ luật qua TDK._suaNhac (engine 20.0 cho mọi prompt đi qua hàm này) — engine.js không phải chứa đoạn văn bản dài này. */
(function () {
	"use strict";
	const DAU = "QUY TẮC HÌNH KMATH";
	const TIKZ = `${DAU} (ƯU TIÊN HƠN mọi quy tắc về hình, bảng biến thiên ở trên):
A. CHỈ ĐƯỢC PHÉP VẼ BẰNG CODE (tkz-tab / TikZ thuần) đúng 5 LOẠI HÌNH TOÁN CƠ BẢN sau: (1) bảng biến thiên, (2) bảng xét dấu, (3) đồ thị hàm số cơ bản (bậc hai/parabol, bậc ba, bậc bốn trùng phương, phân thức bậc nhất/bậc nhất, bậc hai/bậc nhất), (4) hình chóp (tam giác, tứ giác cơ bản), (5) hình lăng trụ (lăng trụ tam giác, hộp chữ nhật, lập phương). Hình thuộc 5 loại này → TỰ VIẾT MÃ LaTeX ngay trong bài chép, đúng chỗ hình xuất hiện (sau đoạn đề của câu đó, trước các phương án / ý a) b) c) d)), viết TOÀN BỘ mã của MỘT hình trên MỘT dòng riêng (các lệnh nối tiếp, mỗi lệnh kết thúc bằng ";"), KHÔNG đưa hình này vào HINH_JSON:
 1. Bảng biến thiên, bảng xét dấu: tkz-tab, ví dụ \\begin{tikzpicture}\\tkzTabInit[nocadre=false,lgt=1.2,espcl=2]{$x$/0.7,$f'(x)$/0.7,$f(x)$/2}{$-\\infty$,$-1$,$1$,$+\\infty$}\\tkzTabLine{,+,z,-,z,+,}\\tkzTabVar{-/$-\\infty$,+/$3$,-/$-1$,+/$+\\infty$}\\end{tikzpicture} — n giá trị x thì \\tkzTabLine có đúng 2n−1 ô, \\tkzTabVar có đúng n ô (không xác định: +D-/…/… hoặc -D+/…/…); chép đúng mọi số, dấu, mũi tên.
 2. Đồ thị hàm số đơn giản (parabol, bậc ba, bậc bốn trùng phương, phân thức bậc nhất/bậc nhất, bậc hai/bậc nhất): TikZ THUẦN — trục \\draw[->] (-3,0)--(3,0) node[below]{$x$}; \\draw[->] (0,-3)--(0,3) node[left]{$y$}; gốc \\path (0,0) node[below left]{$O$}; đường cong \\draw[smooth,samples=100,domain=-1.6:2.6] plot (\\x,{(\\x)^3-3*(\\x)^2+2}); (biến \\x, lũy thừa (\\x)^3, nhân *, chia /); tiệm cận và đường gióng nét đứt [dashed]; chấm và ghi toạ độ các điểm nổi bật (cực trị, giao với trục) đúng như hình gốc; chọn domain để đồ thị nằm gọn trong khung trục.
 3. Hình học không gian cơ bản (hình chóp tam giác/tứ giác, lăng trụ đứng/xiên, hộp chữ nhật, lập phương): TikZ THUẦN, TUYỆT ĐỐI KHÔNG dùng tkz-euclide (cấm \\tkzDefPoint, \\tkzDrawPoints, \\tkzLabelPoints, \\tkzDrawSegments, \\tkzMarkRightAngle…). Khai báo điểm: \\path (0,0) coordinate (A) (3,0) coordinate (B) (4.2,1.3) coordinate (C) (1.2,1.3) coordinate (D) (1.2,4) coordinate (S); điểm chia / trung điểm: \\path ($(A)!0.5!(C)$) coordinate (O); cạnh THẤY nét liền \\draw (S)--(A)--(B)--(C)--cycle; cạnh KHUẤT nét đứt \\draw[dashed] (A)--(D)--(C) (S)--(D); chấm điểm và gán nhãn bằng MỘT vòng lặp \\foreach \\x/\\g in {A/180,B/-90,C/0,D/90,S/90} \\fill[black] (\\x) circle (1.3pt)+(\\g:.35) node {$\\x$}; (\\g = hướng đặt nhãn, độ); góc vuông \\draw pic[draw, angle radius=0.2cm]{right angle=M--H--I}; (H là đỉnh góc vuông). Giữ đúng tên điểm, cạnh khuất/thấy, ký hiệu góc vuông, độ dài ghi trên hình như hình gốc.
 Nhãn đặt theo hướng góc luôn viết +(\\g:.35) node {$\\x$} hoặc node[above]/node[below left]…; TUYỆT ĐỐI KHÔNG viết node[\\g], node[135], node[-45] (TikZ báo lỗi). Không đặt "\\\\" ở cuối lệnh TikZ.
 Mỗi hình viết dạng \\begin{tikzpicture}[scale=1,line join=round] … \\end{tikzpicture}; chỉ dùng thư viện calc, angles, quotes, intersections, arrows.meta; KHÔNG \\usepackage, \\documentclass, \\begin{document}, KHÔNG khối \`\`\`.
B. MỌI HÌNH CÒN LẠI (ngoài 5 loại ở mục A) — BẮT BUỘC xuất toạ độ trong HINH_JSON để KMath cắt ảnh gốc và chèn vào đúng câu; TUYỆT ĐỐI không bỏ qua, không tự vẽ sơ sài bằng TikZ: hình thực tế / đời sống (bồn dầu, máy bay, cậu bé, máy khoan, công trình, cầu đường, bản đồ…), sơ đồ lực vật lý, hình chóp cụt / hình ghép phức tạp có vật thể thực, đa giác nhiều đỉnh (24 đỉnh…), hình lưới ô vuông (3×5, 4×4…), ảnh chụp, biểu đồ màu, mô hình nhiều chi tiết, hình có hoạ tiết / màu, sơ đồ hoặc bảng số liệu phức tạp dạng ảnh. Chữ chú thích nằm BÊN TRONG ảnh (nhãn điểm, số đo, tên vật, chữ in trên ảnh) thuộc về ảnh: KHÔNG chép lại các chữ vụn đó vào bài chép. Nếu một trang có nhiều câu chứa hình thực tế, RÀ SOÁT LẠI TOÀN BỘ trang trước khi kết thúc để chắc chắn không sót hình nào trong HINH_JSON (mỗi hình một phần tử, đúng "cau" và khung bao trọn hình).
C. Không chắc hình thuộc 5 loại ở mục A hay không → coi là loại B (xuất toạ độ trong HINH_JSON để cắt ảnh).
D. BẢNG ĐÚNG/SAI KHÔNG PHẢI HÌNH: câu Đúng/Sai thường trình bày thành bảng kẻ khung (khung / hàng tiêu đề tô màu xanh hoặc xám) có hàng tiêu đề "Xét tính đúng sai các mệnh đề sau:" (hoặc "Mệnh đề" / "Phát biểu" / "Ý") | "Đúng" | "Sai", 4 hàng a) b) c) d) và cột ô vuông ☐. TUYỆT ĐỐI KHÔNG đưa bảng này (hay bất kỳ phần nào của nó: hàng tiêu đề, ô ☐, cả khung) vào HINH_JSON. Luôn chép 4 hàng thành văn bản / công thức LaTeX: a) …, b) …, c) …, d) … mỗi ý một dòng (KMath ghép thành \\choiceTF{…}{…}{…}{…}); bỏ hẳn tiêu đề cột "Đúng" / "Sai" và mọi ô vuông ☐ — không chép chúng, không vẽ lại bảng bằng tabular.
E. TRÌNH BÀY PHƯƠNG ÁN VÀ LỜI GIẢI (khi chép phần lời giải, hoặc khi viết \\choice / \\choiceTF / \\loigiai): KHÔNG đặt dấu chấm "." ở cuối các phương án của \\choice và \\choiceTF (gói ex_test.sty đã tự thêm dấu chấm cuối mỗi phương án); vẫn giữ nguyên dấu chấm lửng (..., \\dots), dấu "?" và "!". Nội dung \\loigiai{…} trình bày rõ ràng từng bước / từng câu, KẾT THÚC MỖI CÂU HOẶC MỖI BƯỚC GIẢI bằng "\\\\" để xuống dòng — trừ dòng cuối cùng của \\loigiai, và KHÔNG đặt "\\\\" ngay trước hoặc ngay sau công thức căn giữa \\[…\\] hay môi trường \\begin{…}…\\end{…} (tikzpicture, tabular, itemize, align*, cases…).`;
	const KM = window.KM_PROMPT_AI = {
		bat: true,
		TIKZ,
		/* engine 20.0 gọi T._suaNhac(prompt, n, a) khi dựng prompt đọc trang */
		suaNhac(nhac) { nhac = String(nhac || ""); if (!KM.bat || nhac.includes(DAU)) return nhac; return nhac + "\n\n" + TIKZ; },
		/* 20.6: prompt RIÊNG cho chế độ ẢNH (dán Ctrl+V / tải .png .jpg / "1–3 trang ảnh"): o = {soAnh} — số ảnh gửi kèm ở lượt này (1–3).
		   Không có chữ nào nhắc tới PDF (tải file, số trang của file, trang x–y). 1 ảnh: đọc trọn ảnh, không bắt buộc dòng "=== TRANG 1 ===";
		   2–3 ảnh: đọc lần lượt Ảnh 1…N, mở đầu mỗi ảnh bằng "=== TRANG i ===" và HINH_JSON ghi "trang" = "anh" = thứ tự ảnh. */
		nhacAnh(nhacGoc, o) {
			const n = Math.max(1, Math.min(3, Math.round(+(o && o.soAnh)) || 1));
			const dau = n === 1
				? `Bạn là bộ chép đề thi Toán. Kèm theo là MỘT ảnh (ảnh chụp / ảnh scan) của một trang đề thi Toán tiếng Việt. Hãy đọc trọn vẹn hình ảnh được gửi kèm, từ trên xuống dưới, từ trái sang phải. Không bắt buộc ghi dòng "=== TRANG 1 ===". Hình thực tế cần cắt (nếu có) ghi trong HINH_JSON với "trang": 1 và "anh": 1, khung "khung" tính theo phần nghìn chiều rộng và chiều cao của chính ảnh đó.`
				: `Bạn là bộ chép đề thi Toán. Kèm theo là ${n} ảnh (ảnh chụp / ảnh scan) liên tiếp của một đề thi Toán tiếng Việt, được gửi theo thứ tự Ảnh 1 … Ảnh ${n}. Hãy đọc lần lượt từ Ảnh 1 đến Ảnh ${n}. Trước nội dung của mỗi ảnh viết một dòng riêng "=== TRANG i ===" (i = 1..${n} theo đúng thứ tự ảnh gửi lên, kể cả khi ảnh trống), đứng một mình, có một dòng trống trước và sau. Mỗi phần tử HINH_JSON ghi "trang": i và "anh": i đúng bằng thứ tự của ảnh chứa hình; "khung" tính theo phần nghìn chiều rộng và chiều cao của chính ảnh i.`;
			let r = KM.suaNhac(nhacGoc);
			r = /^Bạn là bộ chép đề thi Toán\.[\s\S]*?(?=\nChép lại CHÍNH XÁC)/.test(r) ? r.replace(/^Bạn là bộ chép đề thi Toán\.[\s\S]*?(?=\nChép lại CHÍNH XÁC)/, dau) : dau + "\n" + r;
			return r.replace(/(?:tải\s+)?(?:file|tệp)\s+PDF(?:\s+gốc)?/gi, "ảnh").replace(/\bPDF\b/g, "ảnh");
		},
		/* 20.2: prompt nhịp 1 khi người dùng tải thẳng file PDF GỐC: o = {soTrang (cả file), tu, den, nhip, dau, cuoi} — mọi số trang theo file gốc */
		nhacLo(nhacGoc, o) {
			const dau0 = o.dau || 1, cuoi = o.cuoi || o.soTrang;
			let r = KM.suaNhac(nhacGoc);
			r = r.replace(/^Bạn là bộ chép đề thi Toán\.\s*Kèm theo là[\s\S]*?(?=\n|Chép lại CHÍNH XÁC)/, "")
				.replace(/ở CUỐI CÙNG ghi đúng MỘT dòng bắt đầu bằng HINH_JSON:/, "ở CUỐI MỖI TRANG ghi một dòng bắt đầu bằng HINH_JSON:")
				.replace(/theo phần nghìn chiều rộng và chiều cao của ảnh đó/g, "theo phần nghìn chiều rộng và chiều cao của CẢ trang PDF chứa hình")
				.replace(/Chỉ trả về nội dung đã chép và dòng HINH_JSON cuối cùng/, "Chỉ trả về nội dung đã chép, các dòng \"=== TRANG k ===\" và dòng HINH_JSON của từng trang");
			const dau = `Bạn là bộ chép đề thi Toán. Kèm theo là file PDF gồm ${o.soTrang} trang của một đề thi Toán tiếng Việt; cần chép trang ${dau0}–${cuoi}. Đề dài nên làm theo NHỊP, mỗi nhịp tối đa ${o.nhip} trang. LẦN NÀY chỉ chép trang ${o.tu}–${o.den} của file PDF — chép đủ từng câu, KHÔNG tóm tắt, KHÔNG bỏ câu, KHÔNG gộp câu, KHÔNG dừng giữa chừng.
QUY ƯỚC NHỊP (bắt buộc):
- Trước nội dung của mỗi trang viết một dòng riêng "=== TRANG k ===" (k = số thứ tự trang trong file PDF GỐC, ${o.tu}..${o.den}), kể cả trang trống; dòng này đứng MỘT MÌNH, có MỘT DÒNG TRỐNG ngay trước và ngay sau. Dòng này nằm NGOÀI khối code, đúng nguyên văn "=== TRANG k ===" (không thêm chữ khác, không đánh số lại từ 1).
- Liệt kê ĐỦ MỌI CÂU theo đúng thứ tự của đề gốc (Câu 1, Câu 2, Câu 3, …) trong từng phần — KHÔNG nhảy cóc, KHÔNG bỏ câu nào, kể cả câu có hình, bảng hay lời giải dài. Trước khi trả lời, tự kiểm tra lại dãy số câu của từng phần liên tục, không thiếu số nào.
- Ngay sau nội dung của mỗi trang viết dòng HINH_JSON của riêng trang đó; mỗi phần tử có thêm "trang": k (số trang trong tệp PDF) và "anh": 1; "khung" tính theo phần nghìn chiều rộng và chiều cao của CẢ trang k (0-1000, gốc trên trái). Trang không có hình cần cắt: HINH_JSON: [].
- MỌI ảnh thực tế và hình lưới (ảnh chụp, mô hình vật thật, máy bay, mũi khoan, cậu bé, lưới ô vuông 3×5…) PHẢI có phần tử trong HINH_JSON với ĐÚNG "trang" gốc chứa hình — không bỏ sót hình nào.
- Hình tích phân / diện tích (miền giới hạn bởi đồ thị): vẽ TikZ có TÔ MÀU miền đó (\\fill[gray!30] hoặc \\fill[cyan!20] theo đúng miền trong hình gốc), kèm lưới (\\draw[help lines]) nếu hình gốc có lưới.
- Nếu sắp hết độ dài trả lời: dừng ở CUỐI một trang trọn vẹn và viết dòng "=== DỪNG Ở TRANG k ===" (người dùng sẽ yêu cầu chép tiếp).
- Mỗi nhịp CHỈ chép đúng các trang được yêu cầu; KHÔNG chép lại các trang trước (kể cả trang ${dau0}), KHÔNG chép lại đề từ đầu.
- Câu trả lời ngắn: KHÔNG chép dòng "Trả lời: ……" để trống (chỗ học sinh điền); số thập phân viết liền, dấu phẩy: 23,7.
- Dòng "HẾT" cuối đề và tiêu đề "ĐÁP ÁN / LỜI GIẢI …" đầu trang sau là HAI dòng riêng; phần lời giải giữ nguyên nhãn "Câu n." và các ý a) b) c) d) đúng như bản gốc (kể cả khi không theo thứ tự).
`;
			return dau + r.replace(/^\s+/, "");
		},
		/* lệnh nhịp tiếp — dán vào CÙNG khung chat, không tải lại PDF; o = {tu, den, dau} theo số trang file gốc */
		nhacNhipTiep(o) {
			return `Tiếp tục với CÙNG file PDF ở trên, đúng mọi quy tắc như trước: chép đủ trang ${o.tu}–${o.den} của file PDF (không tóm tắt, không bỏ câu); KHÔNG chép lại các trang trước (trang ${o.dau || 1}–${o.tu - 1} đã chép xong) — bắt đầu ngay bằng dòng "=== TRANG ${o.tu} ===", tuyệt đối không lặp lại nội dung các trang của nhịp trước. Liệt kê ĐỦ mọi câu theo đúng thứ tự (không nhảy cóc số câu); dòng "=== TRANG k ===" đứng riêng, có dòng trống trước và sau; mọi ảnh thực tế / lưới ô vuông đều có trong HINH_JSON với đúng "trang" gốc; hình tích phân / diện tích vẽ TikZ có tô màu miền (\\fill[gray!30]).
Mỗi trang mở đầu bằng dòng "=== TRANG k ===" (k = số trang của file PDF gốc, nằm ngoài khối code) và kết thúc bằng dòng HINH_JSON có "trang": k; hình toán chuẩn tự vẽ TikZ thuần / tkz-tab ngay trong câu; bảng Đúng/Sai kẻ khung (cột Đúng | Sai, ô ☐) KHÔNG đưa vào HINH_JSON — chép 4 ý a) b) c) d) thành chữ, bỏ tiêu đề cột và ô ☐.`;
		}
	};
	const gan = () => { [window.TDK, window.__TDK].forEach(T => { if (T && T._suaNhac !== KM.suaNhac) T._suaNhac = KM.suaNhac; }); };
	gan(); KM.gan = gan;
})();
