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
	/* ===== 20.9: AI web (đề thi) — đánh dấu chỗ hình trong bài chép + khung box_2d (định dạng gốc của Gemini) =====
	   App đổi "[[HINH k.m]]" + phần tử HINH_JSON cùng "ma" thành mốc [[HINH 1 x0 y0 x1 y1]] mà bộ luật đặt hình ĐÚNG chỗ mốc (đúng câu / đúng phương án). */
	const HINH_WEB = `ĐÁNH DẤU VÀ KHOANH HÌNH CẦN CẮT (bắt buộc; ưu tiên hơn mọi mô tả "khung" của HINH_JSON ở trên):
- Mỗi hình cần cắt (hình loại B) đặt MỘT dòng riêng "[[HINH k.m]]" ĐÚNG chỗ hình thuộc về trong bài chép: k = số trang (trang của file PDF gốc; chế độ ảnh: thứ tự ảnh), m = thứ tự hình trên trang đó (1, 2, …). Hình của đề bài → ngay sau đoạn đề của câu đó, TRƯỚC các phương án A. B. C. D. / các ý a) b) c) d); hình riêng của một phương án / một ý → ngay sau nội dung phương án / ý đó; hình nằm bên phải đoạn văn vẫn thuộc câu của đoạn văn đó; hình ở đầu trang thuộc câu bắt đầu từ trang trước → dòng đầu tiên của trang. Hình vẽ bằng TikZ / tkz-tab (loại A) KHÔNG đặt dấu này.
- Mỗi dấu có đúng MỘT phần tử HINH_JSON: {"ma": "k.m", "trang": k, "anh": 1, "cau": n, "phan": "I", "y": "", "box_2d": [ymin, xmin, ymax, xmax]} — box_2d là khung bao CHẶT quanh hình theo thang 0–1000 của CẢ trang / ảnh k (gốc ở góc trên trái; ymin, ymax theo chiều cao; xmin, xmax theo chiều rộng). Dùng "box_2d" thay cho "khung".
- Khung CHỈ chứa hình (gồm cả nhãn điểm, số đo, chữ chú thích nằm sát hình); KHÔNG lấn vào chữ của đề bài, phương án, số câu, bảng Đúng/Sai hay hình khác; hai hình đứng cạnh nhau → hai dấu, hai phần tử riêng. Trước khi trả lời, soát lại từng khung với vị trí thật của hình trên trang (hình ở nửa phải trang thì xmin > 500…).`;
	const suaHinhWeb = r => String(r)
		.replace(/"khung":\s*\[x0,\s*y0,\s*x1,\s*y1\][^"]*?\(0-1000, gốc trên trái\)/, '"box_2d": [ymin, xmin, ymax, xmax] khung bao chặt quanh hình (cả nhãn chữ sát hình) theo thang 0–1000 của cả trang / ảnh chứa hình (gốc trên trái)')
		.replace(/"khung":\s*\[(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\]/g, (m, a, b, c, d) => `"ma": "1.1", "box_2d": [${b}, ${a}, ${d}, ${c}]`)
		.replace(/KHÔNG chép, KHÔNG mô tả, KHÔNG ghi dấu gì vào bài chép \(bài chép chỉ có chữ và công thức\)\. Thay vào đó,/, "KHÔNG chép, KHÔNG mô tả; hình cần cắt chỉ đặt dòng [[HINH k.m]] đúng chỗ (xem mục ĐÁNH DẤU VÀ KHOANH HÌNH bên dưới), và")
		+ "\n\n" + HINH_WEB;
	/* ===== 20.7: prompt riêng cho ĐỀ CƯƠNG và VĂN BẢN (loaiTaiLieu = "decuong" | "vanban"); "dethi" / không ghi → prompt đề thi như 20.6 ===== */
	const R = String.raw;
	const TL_TOAN = R`CÔNG THỨC TOÁN
- Mọi biến, số, công thức đặt trong $...$; công thức đứng riêng một dòng viết \[ ... \]. Chuỗi biến đổi nhiều bước viết \begin{align*} ... \end{align*}, MỖI DÒNG TỐI ĐA 2–3 dấu = hoặc \Leftrightarrow để không tràn lề.
- Tổ hợp \mathrm{C}_{n}^{k}, chỉnh hợp \mathrm{A}_{n}^{k}, hoán vị \mathrm{P}_{n}; xác suất \mathrm{P}; khoảng cách \mathrm{d}; số Euler \mathrm{e}; vi phân \mathrm{d}x; dấu nhân \cdot (không dùng dấu chấm); phân số \dfrac, riêng trong số mũ và chỉ số dưới dùng \tfrac; vectơ \overrightarrow{AB}; số thập phân {,} (2{,}5); ngoặc kép \lq\lq ... \rq\rq.
- Hệ có dấu ngoặc nhọn viết \heva{&...\\&...}; tuyển có dấu ngoặc vuông viết \hoac{&...\\&...}. CẤM ghép dấu [ với \begin{matrix}, CẤM dùng \begin{cases}.
- Tự phục hồi công thức nhòe / vỡ theo mạch biến đổi: soát từng dấu =, \Leftrightarrow, \Rightarrow, từng hệ số, số mũ, chỉ số giữa hai dòng liên tiếp. Không đoán được thì ghi [?].
LIỆT KÊ VÀ XUỐNG DÒNG
- Ý a), b), c) dùng \begin{enumerate} \item ... \end{enumerate} (bỏ chữ a), b), c)); dòng bắt đầu bằng • hoặc - dùng \begin{itemize} \item ... \end{itemize}. Không đặt dấu hai chấm ngay trước danh sách liệt kê.
- Nối các dòng chỉ bị ngắt vì hết khổ giấy thành một dòng. \\ chỉ đặt CUỐI một câu / một bước trong lời giải; KHÔNG đặt \\ ngay trước hoặc sau \[...\], \begin{...}, \end{...}, \item, dòng trống, và không đặt ở cuối khối.
- Bảng số liệu viết \begin{center}\begin{tabular}{|c|c|...} ... \end{tabular}\end{center}, đủ hàng, cột, nội dung từng ô.
LỌC RÁC BẢN SCAN
- Bỏ hoàn toàn dòng đóng dấu "Scanned with CamScanner" (kèm logo CS), số trang ở đầu / chân trang, đầu trang và chân trang lặp lại, chữ mờ hoặc chữ ngược hằn từ mặt giấy bên kia, vết bẩn, ngón tay, mép giấy.
HÌNH VẼ
- Hình phẳng / không gian cơ bản (đường thẳng song song, đa giác đều nội tiếp đường tròn, tam giác, đường tròn, đồ thị hàm số cơ bản, bảng biến thiên, bảng xét dấu, hình chóp, lăng trụ, hình hộp): TỰ VẼ bằng TikZ THUẦN đúng chỗ hình xuất hiện, bọc \begin{center}\begin{tikzpicture}[scale=1,line join=round] ... \end{tikzpicture}\end{center}. Khai báo điểm \path (0,0) coordinate (A); dùng \foreach để chấm điểm và gán nhãn: \foreach \x/\g in {A/180,B/-90} \fill (\x) circle (1.3pt)+(\g:.35) node {$\x$}; góc vuông \draw pic[draw,angle radius=2mm]{right angle=A--H--B}; cạnh khuất [dashed]. CẤM tkz-euclide (\tkzDefPoint, \tkzDrawSegments…), CẤM node[135]. Bảng biến thiên / xét dấu dùng tkz-tab (\tkzTabInit, \tkzTabLine, \tkzTabVar).
- Hình thực tế, ảnh chụp, hình nhiều chi tiết hoặc tô màu phức tạp: KHÔNG vẽ, KHÔNG mô tả. Đặt đúng chỗ hình một dòng riêng [[HINH k.m]] (k = số trang, m = thứ tự hình trên trang đó) và ghi phần tử tương ứng trong HINH_JSON: {"ma": "k.m", "trang": k, "anh": 1, "khung": [x0, y0, x1, y1], "chu_thich": ""} — "khung" bao trọn hình (cả nhãn chữ), theo phần nghìn chiều rộng và chiều cao của cả trang (0–1000, gốc trên trái). Không khai báo logo, dấu đóng scan, số trang, dòng chữ, công thức, bảng số liệu. Không có hình cần cắt: HINH_JSON: [].`;
	const TL_VAT = R`NỘI DUNG VẮT TRANG
- Nếu trang BẮT ĐẦU bằng phần tiếp theo của ví dụ / lời giải / đoạn văn ở trang trước: dòng đầu tiên của trang ghi riêng "% TIẾP" rồi chép tiếp ngay, KHÔNG mở lại môi trường, KHÔNG viết lại đầu bài.
- Nếu trang KẾT THÚC khi ví dụ / lời giải chưa xong: dừng đúng chỗ, KHÔNG tự đóng ngoặc } của lời giải hay \end{...}; phần đóng được viết ở trang có dòng cuối cùng của lời giải đó.`;
	const TL_DC = R`CẤU TRÚC ĐỀ CƯƠNG (bắt buộc)
- CHƯƠNG k → \chapter{Tên chương} (bỏ chữ "CHƯƠNG k:"; nếu chương đầu tiên có k khác 1 thì ghi \setcounter{chapter}{k-1} với số cụ thể ngay trước \chapter). BÀI k → \section{Tên bài} (bỏ chữ "BÀI k:"). "A. TÓM TẮT LÝ THUYẾT", "B. CÁC DẠNG BÀI TẬP" → \subsection{...} (bỏ chữ A., B.). Tiểu mục "1. Hoán vị" → \subsubsection{Hoán vị} (bỏ số). Không có CHƯƠNG thì không tự thêm \chapter.
- "Loại k" / "Dạng k" → \begin{dang}{Tiêu đề dạng} ... \end{dang} (bỏ chữ "Loại k.", "Dạng k."); \end{dang} đặt ngay trước dạng kế tiếp, mục kế tiếp hoặc hết bài.
- Định nghĩa, khái niệm: \begin{dn} ... \end{dn} (có tên thì \begin{dn}[Tên]); định lý: dl; tính chất, hệ quả: tc; nhận xét: nx; chú ý, lưu ý: cy; phương pháp giải, các bước giải: pp.
- Ví dụ có lời giải ("Ví dụ n." … "Bài giải" / "Lời giải" / "Giải"): một dòng chú thích "% Ví dụ n" (đúng số n của bản gốc) rồi \begin{vd} Nội dung đề \loigiai{ Lời giải } \end{vd}. Bỏ chữ "Ví dụ n." và chữ "Bài giải" trong nội dung.
- Bài tập tự luyện: một dòng "% Bài n" rồi \begin{bt} Nội dung \loigiai{ ... } \end{bt} (không có lời giải thì bỏ \loigiai).
- Câu trắc nghiệm trong đề cương viết chuẩn ex_test: \begin{ex} Nội dung \choice {A} {\True B} {C} {D} \loigiai{ ... } \end{ex} (không có dấu chấm cuối phương án; chỉ đặt \True khi bản gốc có đánh dấu đáp án).
- Ví dụ / bài tập phải liên tục theo số của bản gốc trong từng dạng; KHÔNG bỏ, KHÔNG gộp, KHÔNG tóm tắt.`;
	const TL_VB = R`CẤU TRÚC VĂN BẢN (bắt buộc)
- Chương → \chapter{...}; các cấp mục 1., 1.1., 1.1.1. → \section{...}, \subsection{...}, \subsubsection{...}; đoạn có tiêu đề in đậm đầu dòng → \paragraph{...}. Bỏ tiền tố số thứ tự (Chương k, 1., 1.1, a)…) vì LaTeX tự đánh số. Không có chương thì không tự thêm \chapter.
- Dùng môi trường amsthm: definition (định nghĩa), theorem (định lý), lemma (bổ đề), proposition (mệnh đề), corollary (hệ quả), remark (nhận xét, chú ý), example (ví dụ), proof (chứng minh). Có tên thì ghi trong ngoặc vuông: \begin{theorem}[Tên]. Bỏ nhãn "Định lý 2.1." vì LaTeX tự đánh số; chứng minh đặt trong \begin{proof} ... \end{proof} ngay sau định lý.
- Giữ nguyên văn phong học thuật, chính tả, thứ tự đoạn; các đoạn cách nhau bằng một dòng trống; KHÔNG tóm tắt, KHÔNG diễn đạt lại, KHÔNG thêm lời.
- Chữ in đậm / nghiêng: \textbf{...}, \textit{...}. Chú thích cuối trang: \footnote{...}. Tài liệu tham khảo: \begin{thebibliography}{99} \bibitem{...} ... \end{thebibliography}.`;
	const TL_KET = `Chỉ trả về nội dung LaTeX đã chép (không \\documentclass, không \\usepackage, không \\begin{document}) cùng các dòng quy ước nêu trên; không lời dẫn, không giải thích, không dùng khối \`\`\`.`;
	const tlLoai = o => { const l = o && o.loaiTaiLieu; return l === "decuong" || l === "vanban" ? l : "dethi"; };
	const tlTen = l => l === "vanban" ? "một văn bản học thuật (giáo trình, báo cáo, luận văn)" : "một đề cương / chuyên đề Toán";
	const tlThan = l => [l === "vanban" ? TL_VB : TL_DC, TL_VAT, TL_TOAN, TL_KET].join("\n");
	// cả file PDF, chia nhịp — mọi số trang theo file gốc
	const tlNhacLo = (l, o) => {
		const dau0 = o.dau || 1, cuoi = o.cuoi || o.soTrang;
		return `Bạn là bộ chuyển tài liệu sang LaTeX. Kèm theo là file PDF gồm ${o.soTrang} trang của ${tlTen(l)} tiếng Việt (có thể là bản scan); cần chuyển trang ${dau0}–${cuoi}. Tài liệu dài nên làm theo NHỊP, mỗi nhịp tối đa ${o.nhip} trang. LẦN NÀY chỉ chuyển trang ${o.tu}–${o.den} của file PDF — CHÍNH XÁC, ĐẦY ĐỦ, theo đúng thứ tự đọc, không dừng giữa chừng.
QUY ƯỚC NHỊP (bắt buộc)
- Trước nội dung của mỗi trang viết một dòng riêng "=== TRANG k ===" (k = số thứ tự trang trong file PDF GỐC, ${o.tu}..${o.den}, KHÔNG phải số in ở chân trang), đứng một mình, có một dòng trống trước và sau, nằm ngoài khối code; không đánh số lại từ 1.
- Cuối mỗi trang viết một dòng HINH_JSON: [...] của riêng trang đó (không có hình cần cắt: HINH_JSON: []).
- Nếu sắp hết độ dài trả lời: dừng ở CUỐI một trang trọn vẹn và viết dòng "=== DỪNG Ở TRANG k ===".
- Mỗi nhịp CHỈ chuyển đúng các trang được yêu cầu; KHÔNG chép lại các trang trước.
` + tlThan(l);
	};
	const tlNhacNhipTiep = (l, o) => `${o.nhipSo ? "NHỊP " + o.nhipSo + " — " : ""}KHÔNG cần gửi lại file PDF. Tiếp tục với CÙNG file PDF ở trên (${tlTen(l)}), đúng mọi quy tắc như trước: chuyển đủ trang ${o.tu}–${o.den} của file PDF (không tóm tắt, không bỏ đoạn, không bỏ ví dụ); KHÔNG chép lại trang ${o.dau || 1}–${o.tu - 1}. Bắt đầu ngay bằng dòng "=== TRANG ${o.tu} ===".
Mỗi trang mở đầu bằng dòng "=== TRANG k ===" (số trang của file PDF gốc, đứng riêng, ngoài khối code) và kết thúc bằng dòng HINH_JSON của trang đó. Trang bắt đầu giữa chừng một lời giải / đoạn văn: dòng đầu ghi "% TIẾP" rồi viết tiếp, không mở lại môi trường; trang kết thúc khi lời giải chưa xong: không tự đóng ngoặc và môi trường. Bỏ dấu đóng scan và số trang; hình cơ bản vẽ TikZ thuần bọc center, hình thực tế đặt [[HINH k.m]] và khai báo trong HINH_JSON; hệ dùng \\heva, tuyển dùng \\hoac${l === "decuong" ? `; trước mỗi \\begin{vd} ghi "% Ví dụ n"` : ""}.`;
	// ảnh rời (1–3 ảnh)
	const tlNhacAnh = (l, o) => {
		const n = Math.max(1, Math.min(3, Math.round(+(o && o.soAnh)) || 1));
		return (n === 1
			? `Bạn là bộ chuyển tài liệu sang LaTeX. Kèm theo là MỘT ảnh (ảnh chụp / ảnh scan) của một trang thuộc ${tlTen(l)} tiếng Việt. Hãy đọc trọn vẹn hình ảnh được gửi kèm, từ trên xuống dưới, từ trái sang phải, chuyển CHÍNH XÁC, ĐẦY ĐỦ. Không bắt buộc ghi dòng "=== TRANG 1 ===". Cuối bài chép ghi một dòng HINH_JSON: [...]; trong đó "trang": 1, "anh": 1, mã hình dạng "1.m"; "khung" tính theo phần nghìn chiều rộng và chiều cao của chính ảnh đó.`
			: `Bạn là bộ chuyển tài liệu sang LaTeX. Kèm theo là ${n} ảnh (ảnh chụp / ảnh scan) liên tiếp của ${tlTen(l)} tiếng Việt, gửi theo thứ tự Ảnh 1 … Ảnh ${n}. Hãy đọc lần lượt từ Ảnh 1 đến Ảnh ${n}, chuyển CHÍNH XÁC, ĐẦY ĐỦ. Trước nội dung của mỗi ảnh viết một dòng riêng "=== TRANG i ===" (i = 1..${n} theo thứ tự ảnh gửi lên, kể cả khi ảnh trống), có dòng trống trước và sau. Cuối bài chép ghi một dòng HINH_JSON: [...]; mỗi phần tử ghi "trang": i và "anh": i đúng bằng thứ tự của ảnh chứa hình, mã hình dạng "i.m"; "khung" tính theo phần nghìn chiều rộng và chiều cao của chính ảnh i.`)
			+ "\n" + tlThan(l);
	};
	const KM = window.KM_PROMPT_AI = {
		bat: true,
		TIKZ,
		/* engine 20.0 gọi T._suaNhac(prompt, n, a) khi dựng prompt đọc trang */
		suaNhac(nhac) { nhac = String(nhac || ""); if (!KM.bat || nhac.includes(DAU)) return nhac; return nhac + "\n\n" + TIKZ; },
		/* 20.6: prompt RIÊNG cho chế độ ẢNH (dán Ctrl+V / tải .png .jpg / "1–3 trang ảnh"): o = {soAnh} — số ảnh gửi kèm ở lượt này (1–3).
		   Không có chữ nào nhắc tới PDF (tải file, số trang của file, trang x–y). 1 ảnh: đọc trọn ảnh, không bắt buộc dòng "=== TRANG 1 ===";
		   2–3 ảnh: đọc lần lượt Ảnh 1…N, mở đầu mỗi ảnh bằng "=== TRANG i ===" và HINH_JSON ghi "trang" = "anh" = thứ tự ảnh. */
		nhacAnh(nhacGoc, o) {
			if (tlLoai(o) !== "dethi") return tlNhacAnh(tlLoai(o), o);   // 20.7
			const n = Math.max(1, Math.min(3, Math.round(+(o && o.soAnh)) || 1));
			const dau = n === 1
				? `Bạn là bộ chép đề thi Toán. Kèm theo là MỘT ảnh (ảnh chụp / ảnh scan) của một trang đề thi Toán tiếng Việt. Hãy đọc trọn vẹn hình ảnh được gửi kèm, từ trên xuống dưới, từ trái sang phải. Không bắt buộc ghi dòng "=== TRANG 1 ===". Hình thực tế cần cắt (nếu có) ghi trong HINH_JSON với "trang": 1 và "anh": 1, khung "khung" tính theo phần nghìn chiều rộng và chiều cao của chính ảnh đó.`
				: `Bạn là bộ chép đề thi Toán. Kèm theo là ${n} ảnh (ảnh chụp / ảnh scan) liên tiếp của một đề thi Toán tiếng Việt, được gửi theo thứ tự Ảnh 1 … Ảnh ${n}. Hãy đọc lần lượt từ Ảnh 1 đến Ảnh ${n}. Trước nội dung của mỗi ảnh viết một dòng riêng "=== TRANG i ===" (i = 1..${n} theo đúng thứ tự ảnh gửi lên, kể cả khi ảnh trống), đứng một mình, có một dòng trống trước và sau. Mỗi phần tử HINH_JSON ghi "trang": i và "anh": i đúng bằng thứ tự của ảnh chứa hình; "khung" tính theo phần nghìn chiều rộng và chiều cao của chính ảnh i.`;
			let r = suaHinhWeb(KM.suaNhac(nhacGoc));   // 20.9
			r = /^Bạn là bộ chép đề thi Toán\.[\s\S]*?(?=\nChép lại CHÍNH XÁC)/.test(r) ? r.replace(/^Bạn là bộ chép đề thi Toán\.[\s\S]*?(?=\nChép lại CHÍNH XÁC)/, dau) : dau + "\n" + r;
			return r.replace(/(?:tải\s+)?(?:file|tệp)\s+PDF(?:\s+gốc)?/gi, "ảnh").replace(/\bPDF\b/g, "ảnh");
		},
		/* 20.2: prompt nhịp 1 khi người dùng tải thẳng file PDF GỐC: o = {soTrang (cả file), tu, den, nhip, dau, cuoi} — mọi số trang theo file gốc */
		nhacLo(nhacGoc, o) {
			if (tlLoai(o) !== "dethi") return tlNhacLo(tlLoai(o), o);   // 20.7
			const dau0 = o.dau || 1, cuoi = o.cuoi || o.soTrang;
			let r = suaHinhWeb(KM.suaNhac(nhacGoc));   // 20.9
			r = r.replace(/^Bạn là bộ chép đề thi Toán\.\s*Kèm theo là[\s\S]*?(?=\n|Chép lại CHÍNH XÁC)/, "")
				.replace(/ở CUỐI CÙNG ghi đúng MỘT dòng bắt đầu bằng HINH_JSON:/, "ở CUỐI MỖI TRANG ghi một dòng bắt đầu bằng HINH_JSON:")
				.replace(/theo phần nghìn chiều rộng và chiều cao của ảnh đó/g, "theo phần nghìn chiều rộng và chiều cao của CẢ trang PDF chứa hình")
				.replace(/Chỉ trả về nội dung đã chép và dòng HINH_JSON cuối cùng/, "Chỉ trả về nội dung đã chép, các dòng \"=== TRANG k ===\" và dòng HINH_JSON của từng trang");
			const dau = `Bạn là bộ chép đề thi Toán. Kèm theo là file PDF gồm ${o.soTrang} trang của một đề thi Toán tiếng Việt; cần chép trang ${dau0}–${cuoi}. Đề dài nên làm theo NHỊP, mỗi nhịp tối đa ${o.nhip} trang. LẦN NÀY chỉ chép trang ${o.tu}–${o.den} của file PDF — chép đủ từng câu, KHÔNG tóm tắt, KHÔNG bỏ câu, KHÔNG gộp câu, KHÔNG dừng giữa chừng.
QUY ƯỚC NHỊP (bắt buộc):
- Trước nội dung của mỗi trang viết một dòng riêng "=== TRANG k ===" (k = số thứ tự trang trong file PDF GỐC, ${o.tu}..${o.den}), kể cả trang trống; dòng này đứng MỘT MÌNH, có MỘT DÒNG TRỐNG ngay trước và ngay sau. Dòng này nằm NGOÀI khối code, đúng nguyên văn "=== TRANG k ===" (không thêm chữ khác, không đánh số lại từ 1).
- Liệt kê ĐỦ MỌI CÂU theo đúng thứ tự của đề gốc (Câu 1, Câu 2, Câu 3, …) trong từng phần — KHÔNG nhảy cóc, KHÔNG bỏ câu nào, kể cả câu có hình, bảng hay lời giải dài. Trước khi trả lời, tự kiểm tra lại dãy số câu của từng phần liên tục, không thiếu số nào.
- Ngay sau nội dung của mỗi trang viết dòng HINH_JSON của riêng trang đó; mỗi phần tử có "ma": "k.m" (khớp dòng [[HINH k.m]] trong bài chép), "trang": k (số trang trong tệp PDF), "anh": 1 và "box_2d": [ymin, xmin, ymax, xmax] theo thang 0–1000 của CẢ trang k (gốc trên trái). Trang không có hình cần cắt: HINH_JSON: [].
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
			if (tlLoai(o) !== "dethi") return tlNhacNhipTiep(tlLoai(o), o);   // 20.7
			return `${o.nhipSo ? "NHỊP " + o.nhipSo + " — " : ""}KHÔNG cần gửi lại file PDF (file đã có ở đầu cuộc trò chuyện này). Tiếp tục với CÙNG file PDF ở trên, đúng mọi quy tắc như trước: chép đủ trang ${o.tu}–${o.den} của file PDF (không tóm tắt, không bỏ câu); KHÔNG chép lại các trang trước (trang ${o.dau || 1}–${o.tu - 1} đã chép xong) — bắt đầu ngay bằng dòng "=== TRANG ${o.tu} ===", tuyệt đối không lặp lại nội dung các trang của nhịp trước. Liệt kê ĐỦ mọi câu theo đúng thứ tự (không nhảy cóc số câu); dòng "=== TRANG k ===" đứng riêng, có dòng trống trước và sau; mọi ảnh thực tế / lưới ô vuông đều có trong HINH_JSON với đúng "trang" gốc; hình tích phân / diện tích vẽ TikZ có tô màu miền (\\fill[gray!30]).
Mỗi trang mở đầu bằng dòng "=== TRANG k ===" (k = số trang của file PDF gốc, nằm ngoài khối code) và kết thúc bằng dòng HINH_JSON có "trang": k; mỗi hình cần cắt đặt dòng riêng [[HINH k.m]] ĐÚNG chỗ trong câu (sau đề bài, trước phương án; hình của riêng một phương án / ý thì sau phương án / ý đó) và phần tử HINH_JSON cùng "ma": "k.m" với "box_2d": [ymin, xmin, ymax, xmax] bao CHẶT quanh hình theo thang 0–1000 của cả trang k (không lấn chữ đề, phương án, hình khác); hình toán chuẩn tự vẽ TikZ thuần / tkz-tab ngay trong câu; bảng Đúng/Sai kẻ khung (cột Đúng | Sai, ô ☐) KHÔNG đưa vào HINH_JSON — chép 4 ý a) b) c) d) thành chữ, bỏ tiêu đề cột và ô ☐.`;
		}
	};
	const gan = () => { [window.TDK, window.__TDK].forEach(T => { if (T && T._suaNhac !== KM.suaNhac) T._suaNhac = KM.suaNhac; }); };
	gan(); KM.gan = gan;
})();
