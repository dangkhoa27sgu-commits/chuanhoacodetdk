/* sinhde/worker.js — chạy Python (Pyodide) trong Web Worker để sinh câu hỏi theo dạng.
   Nhận: { id, lenh: "nap" | "danhmuc" | "sinh", data }  →  trả { id, ok, kq | loi } */
const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v0.27.7/full/";
const TEP = ["kmath_sinh.py", "d2H2.py"];          // thêm chương mới: thêm tên file ở đây
let san = null;

function nap(phienBan) {
	if (san) return san;
	san = (async () => {
		self.postMessage({ tienDo: "Đang tải bộ chạy Python (lần đầu khoảng 10 MB)…" });
		importScripts(PYODIDE + "pyodide.js");
		const py = await loadPyodide({ indexURL: PYODIDE });
		self.postMessage({ tienDo: "Đang nạp các dạng toán…" });
		for (const t of TEP) {
			const r = await fetch(t + "?v=" + encodeURIComponent(phienBan || ""), { cache: "no-cache" });
			if (!r.ok) throw new Error("Không tải được " + t);
			py.FS.writeFile(t, await r.text());
		}
		py.runPython("import sys\nif '.' not in sys.path: sys.path.insert(0, '.')\nimport kmath_sinh\n" + TEP.slice(1).map(t => "import " + t.replace(/\.py$/, "")).join("\n"));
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
