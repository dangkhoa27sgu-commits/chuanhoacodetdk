@echo off
chcp 65001 >nul
title KMath - Cai bo doc tren may
set "KM_TEP=%~f0"
powershell -NoProfile -Command "$t=[IO.File]::ReadAllText($env:KM_TEP,[Text.Encoding]::UTF8); $i=$t.LastIndexOf('#KMATH'+'-CAI#'); & ([scriptblock]::Create($t.Substring($i)))"
set "KM_MA=%errorlevel%"
if not defined KM_BO_DOC_KHONG_DUNG pause
exit /b %KM_MA%
#KMATH-CAI#
$ErrorActionPreference = 'Stop'; $ProgressPreference = 'SilentlyContinue'
[Console]::OutputEncoding = [Text.Encoding]::UTF8
function Ghi-Buoc($m) { Write-Host ''; Write-Host "== $m" -ForegroundColor Cyan }
function Dung-Loi($m) { Write-Host ''; Write-Host "KHÔNG CÀI ĐƯỢC: $m" -ForegroundColor Red; exit 1 }
Write-Host 'KMath - Bộ đọc đề trên máy (không cần khoá API)' -ForegroundColor Green
Write-Host 'Tải từ GitHub (llama.cpp) và Hugging Face (mô hình đọc), kiểm mã SHA-256 từng tệp. Không cần quyền quản trị.'
if (-not [Environment]::Is64BitOperatingSystem) { Dung-Loi 'cần Windows 64-bit.' }
if (-not (Get-Command curl.exe -ErrorAction SilentlyContinue)) { Dung-Loi 'Windows quá cũ (thiếu curl). Cần Windows 10 bản 1803 trở lên.' }
$D = $env:KM_BO_DOC_THU_MUC; if (-not $D) { $D = Join-Path $env:LOCALAPPDATA 'KMathBoDoc' }
$null = New-Item -ItemType Directory -Force $D, "$D\mo-hinh"; Write-Host "Thư mục cài: $D"

function Lay-Tep($url, $dich, $co, $sha) {
	if ((Test-Path -LiteralPath $dich) -and (Get-Item -LiteralPath $dich).Length -eq $co -and (Get-FileHash -LiteralPath $dich).Hash -eq $sha) { Write-Host "Đã có sẵn: $(Split-Path $dich -Leaf)"; return }
	$o = [IO.Path]::GetPathRoot($dich); $trong = (New-Object IO.DriveInfo $o).AvailableFreeSpace; if ($trong -lt $co * 1.2 + 500MB) { Dung-Loi "ổ $o chỉ còn trống $([math]::Round($trong / 1GB, 1)) GB, không đủ chỗ." }
	Write-Host "Đang tải $(Split-Path $dich -Leaf) ($([math]::Round($co / 1MB)) MB)..."
	$tam = "$dich.tai"; if ((Test-Path -LiteralPath $tam) -and (Get-Item -LiteralPath $tam).Length -ge $co) { Remove-Item -LiteralPath $tam }
	& curl.exe -L --fail --retry 5 --retry-delay 3 -C - --progress-bar -o $tam $url
	if ($LASTEXITCODE -ne 0) { Dung-Loi "mạng bị ngắt khi tải. Chạy lại tệp này để tải tiếp phần còn thiếu." }
	if ((Get-Item -LiteralPath $tam).Length -ne $co -or (Get-FileHash -LiteralPath $tam).Hash -ne $sha) { Remove-Item -LiteralPath $tam; Dung-Loi "tệp tải về không đúng mã kiểm tra nên đã xoá. Chạy lại để tải lại." }
	Move-Item -LiteralPath $tam -Destination $dich -Force
}

Ghi-Buoc '1/4 Chương trình chạy mô hình'
Lay-Tep 'https://github.com/ggml-org/llama.cpp/releases/download/b13708/llama-b13708-bin-win-vulkan-x64.zip' "$D\llama-b13708.zip" 31191924 '0A3DA03BB171C3E587044B727765617C1822F0198318DD86B9F4476A761BB680'
$B = "$D\llama-b13708"; if (-not (Test-Path -LiteralPath "$B\xong.txt")) { Expand-Archive -LiteralPath "$D\llama-b13708.zip" -DestinationPath $B -Force; 'ok' | Out-File -LiteralPath "$B\xong.txt" -Encoding ascii }
$sv = Get-ChildItem -LiteralPath $B -Recurse -Filter llama-server.exe | Select-Object -First 1; if (-not $sv) { Dung-Loi 'không thấy llama-server.exe trong gói tải về.' }

Ghi-Buoc '2/4 Nhận card đồ hoạ'
$ErrorActionPreference = 'Continue'; $tb = @(& $sv.FullName --list-devices | ForEach-Object { "$_" }); $ma = $LASTEXITCODE; $ErrorActionPreference = 'Stop'
if ($ma -ne 0) { Dung-Loi "chương trình không khởi động được (mã $ma). Thường là máy thiếu Microsoft Visual C++ Redistributable x64: tải tại https://aka.ms/vs/17/release/vc_redist.x64.exe, cài xong chạy lại tệp này." }
$card = @($tb | Where-Object { $_ -match '^\s+Vulkan\d+:' } | ForEach-Object { $_.Trim() }); $card | ForEach-Object { Write-Host "  $_" }
# card tích hợp đời cũ chạy mô hình lớn thường chậm hơn CPU -> mặc định dùng CPU, vẫn cho người dùng đổi
$manh = @($card | Where-Object { $_ -notmatch 'UHD|HD Graphics|Iris|Vega|Radeon\(TM\) Graphics|llvmpipe|SwiftShader|Basic Render' -and $_ -match '\((\d+) MiB' -and [int]$Matches[1] -ge 6000 })
$che = if ($manh.Count) { 'gpu' } else { 'cpu' }
if ($env:KM_BO_DOC_CHE -in 'gpu', 'cpu') { $che = $env:KM_BO_DOC_CHE }
elseif ($card.Count) { $ten = if ($che -eq 'gpu') { 'CARD ĐỒ HOẠ' } else { 'CPU' }; $tl = Read-Host "Đề nghị chạy bằng $ten. Nhấn Enter để đồng ý, hoặc gõ G (card đồ hoạ) / C (CPU)"; if ($tl -match '^\s*g') { $che = 'gpu' } elseif ($tl -match '^\s*c') { $che = 'cpu' } }
Write-Host "Chế độ: $(if ($che -eq 'gpu') { 'card đồ hoạ' } else { 'chỉ CPU' })" -ForegroundColor Green

Ghi-Buoc '3/4 Mô hình đọc'
$M = "$D\mo-hinh"
if ($che -eq 'gpu') {
	Lay-Tep 'https://huggingface.co/richardyoung/LightOnOCR-3-1B-GGUF/resolve/main/LightOnOCR-3-1B-Q8_0.gguf' "$M\LightOnOCR-3-1B-Q8_0.gguf" 639443936 '7D59F5DDDD10897CD75871B8176F12BB0397A87375A3FD688A1BFA151F3EB0E6'
	Lay-Tep 'https://huggingface.co/richardyoung/LightOnOCR-3-1B-GGUF/resolve/main/mmproj-LightOnOCR-3-1B-F16.gguf' "$M\mmproj-LightOnOCR-3-1B-F16.gguf" 819312896 '4395F93581407D809BF5B64A3688EAD545667A652C0D13D7C13F17642E337C8C'
	$phan = "[kmath-gpu]`nmodel = $M\LightOnOCR-3-1B-Q8_0.gguf`nmmproj = $M\mmproj-LightOnOCR-3-1B-F16.gguf`nn-gpu-layers = 99`nctx-size = 24576`nparallel = 3`n"
} else {
	$q = "$M\PaddleOCR-VL-1.6-Q8_0.gguf"
	if (-not (Test-Path -LiteralPath $q) -or (Get-Item -LiteralPath $q).Length -ne 498319200) {
		$f = "$M\PaddleOCR-VL-1.6-GGUF.gguf"; Lay-Tep 'https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6-GGUF/resolve/main/PaddleOCR-VL-1.6-GGUF.gguf' $f 935769056 'F3AE46EC885050ACF4B3D31944431E1FD90D50664FB09126AF4A3C050BA14EE8'
		Write-Host 'Đang nén mô hình cho CPU...'; $ErrorActionPreference = 'Continue'; & (Join-Path $sv.DirectoryName 'llama-quantize.exe') $f "$q.tam" Q8_0 *> "$D\nen.log"; $ma = $LASTEXITCODE; $ErrorActionPreference = 'Stop'; if ($ma -ne 0) { Dung-Loi "nén mô hình lỗi (mã $ma), xem $D\nen.log." }
		Move-Item -LiteralPath "$q.tam" -Destination $q -Force; Remove-Item -LiteralPath $f
	}
	Lay-Tep 'https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6-GGUF/resolve/main/PaddleOCR-VL-1.6-GGUF-mmproj.gguf' "$M\PaddleOCR-VL-1.6-GGUF-mmproj.gguf" 881770560 '204D757D7610D9B3FAAB10D506D69E5B244E32BF765E2BAB2D0167E65E0A058A'
	$phan = "[kmath-cpu]`nmodel = $q`nmmproj = $M\PaddleOCR-VL-1.6-GGUF-mmproj.gguf`ndevice = none`nn-gpu-layers = 0`nmmproj-offload = false`nthreads = $([math]::Min(4, [Environment]::ProcessorCount))`nctx-size = 4096`nparallel = 1`n"
}

Ghi-Buoc '4/4 Tạo biểu tượng'
[IO.File]::WriteAllText("$D\bo-doc.ini", "version = 1`n`n[*]`ntemp = 0`njinja = true`ncache-ram = 0`ncache-prompt = false`n`n$phan", (New-Object Text.UTF8Encoding $false))
$goc = 'https://kmath.io.vn,https://www.kmath.io.vn'; if ($env:KM_BO_DOC_GOC_THU) { $goc += ',' + $env:KM_BO_DOC_GOC_THU }
$tu = $sv.FullName.Substring($D.Length + 1)
$cmd = "@echo off`r`ntitle KMath - Bo doc tren may`r`ncd /d `"%~dp0`"`r`necho Bo doc dang chay. DE CUA SO NAY MO trong luc dung kmath.io.vn; dong cua so la tat.`r`n`"$tu`" --models-preset bo-doc.ini --models-max 1 --no-models-autoload --host 127.0.0.1 --port 8766 --no-ui --cors-origins `"$goc`" 2>nhat-ki.log`r`necho.`r`necho Bo doc da dung. Neu vua mo da dung: co the mot cua so bo doc khac dang chay roi, hoac xem nhat-ki.log.`r`npause`r`n"
[IO.File]::WriteAllText("$D\mo-bo-doc.cmd", $cmd, [Text.Encoding]::ASCII)
$ban = $env:KM_BO_DOC_MAN_HINH; if (-not $ban) { $ban = [Environment]::GetFolderPath('Desktop') }
# tệp .cmd thay cho lối tắt .lnk: WScript.Shell không nhận đường dẫn có dấu tiếng Việt
$noi = if ($D -eq (Join-Path $env:LOCALAPPDATA 'KMathBoDoc')) { '%LOCALAPPDATA%\KMathBoDoc' } else { $D.Replace('%', '%%') }
[IO.File]::WriteAllText("$ban\KMath - Bo doc tren may.cmd", "@echo off`r`nchcp 65001 >nul`r`ncall `"$noi\mo-bo-doc.cmd`"`r`n", (New-Object Text.UTF8Encoding $false))
Write-Host ''; Write-Host 'XONG. Mở biểu tượng "KMath - Bo doc tren may" ngoài màn hình, để cửa sổ đó chạy, rồi vào kmath.io.vn chọn "Bộ đọc trên máy".' -ForegroundColor Green
Write-Host "Muốn gỡ: xoá thư mục $D và biểu tượng ngoài màn hình."
exit 0
