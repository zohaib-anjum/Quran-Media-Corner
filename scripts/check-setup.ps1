# Quran Media Corner setup check (Windows PowerShell, e.g. C:\VideoAI). Read-only.
# Run:  powershell -ExecutionPolicy Bypass -File scripts\check-setup.ps1
function Check-Cmd($name, $optional=$false) {
  $c = Get-Command $name -ErrorAction SilentlyContinue
  if ($c) { Write-Host "OK      $name  $($c.Source)" }
  elseif ($optional) { Write-Host "MISSING $name (optional)" }
  else { Write-Host "MISSING $name" }
}
foreach ($c in @("ffmpeg","ffprobe","node","npm","python","git")) { Check-Cmd $c }
foreach ($c in @("magick","inkscape","piper")) { Check-Cmd $c $true }
$py = if (Test-Path ".venv\Scripts\python.exe") { ".venv\Scripts\python.exe" } else { "python" }
& $py -c "import importlib
for m in ['PIL','numpy','pydub','moviepy','edge_tts','faster_whisper']:
    try:
        mod=importlib.import_module(m); print('OK      python:'+m+' '+str(getattr(mod,'__version__','')))
    except Exception:
        print('MISSING python:'+m+'  (pip install -r requirements.txt in .venv)')"
$fonts = Get-ChildItem "$env:WINDIR\Fonts" -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Name
if ($fonts -match "Nastaleeq") { Write-Host "OK      font Jameel Noori Nastaleeq" } else { Write-Host "MISSING font Jameel Noori Nastaleeq" }
if ($fonts -match "qpc-hafs|Uthmanic|KFGQPC") { Write-Host "OK      font KFGQPC Uthmanic HAFS" } else { Write-Host "MISSING font KFGQPC Uthmanic HAFS (label substitute)" }
Write-Host "Editions: LOCKED ar-indopak / en-abdel-haleem (breakdown quran-uthmani/en.sahih/en.muyassar = Boss ruling pending, do not switch)"
Write-Host "Excluded: OpenMontage, MotionClone, OpenMotion. auto-editor skipped on recitations."
