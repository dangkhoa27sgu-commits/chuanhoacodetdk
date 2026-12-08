/* sinhde/worker.js — chạy Python (Pyodide) trong Web Worker để sinh câu hỏi theo dạng.
   Nhận: { id, lenh: "nap" | "danhmuc" | "sinh", data }  →  trả { id, ok, kq | loi } */
const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v0.27.7/full/";
// thêm chương mới: thêm tên file ở đây (kmath_sinh, ham luôn đứng đầu)
const TEP = ["kmath_sinh.py", "ham.py", "d0D1.py", "d0D2.py", "d0D3.py", "d0D6.py", "d0D7.py", "d0D8.py", "d0D0.py", "d0H4.py", "d0H5.py", "d0H9.py", "d1D1.py", "d1D2.py", "d1D3.py", "d1D5.py", "d1D6.py", "d1D7.py", "d1D9.py", "d1H4.py", "d1H8.py", "d2D1.py", "d2D3.py", "d2D4.py", "d2D6.py", "d2H2.py", "d2H5.py"];
let san = null;

function nap(phienBan) {
	if (san) return san;
	san = (async () => {
		self.postMessage({ tienDo: "Đang tải bộ chạy Python (lần đầu khoảng 10 MB)…" });
		importScripts(PYODIDE + "pyodide.js");
		const py = await loadPyodide({ indexURL: PYODIDE });
		self.postMessage({ tienDo: "Đang nạp các dạng toán…" });
		const noiDung = await Promise.all(TEP.map(async t => {
			const r = await fetch(t + "?v=" + encodeURIComponent(phienBan || ""), { cache: "no-cache" });
			if (!r.ok) throw new Error("Không tải được " + t);
			return r.text();
		}));
		TEP.forEach((t, i) => py.FS.writeFile(t, noiDung[i]));
		py.runPython("import sys\nif '.' not in sys.path: sys.path.insert(0, '.')\n" + TEP.map(t => "import " + t.replace(/\.py$/, "")).join("\n"));
		return py;
	})();
	san.catch(() => { san = null; });
	return san;
}

self.onmessage = async e => {
	const { id, lenh, data, phienBan } = e.data || {};
	try {
		const py = await nap(phienBan);
		if (lenh === "nap") { self.postMessage({ id, ok: true, kq: true }); return; }
		const api = py.globals.get("kmath_sinh").api;
		const kq = JSON.parse(api(lenh, JSON.stringify(data || {})));
		self.postMessage({ id, ok: true, kq });
	} catch (err) {
		self.postMessage({ id, ok: false, loi: String(err && err.message || err) });
	}
};
