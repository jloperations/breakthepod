# BreakThePod on Windows: sets up WSL2 + Ubuntu and runs install.sh inside it.
#   powershell -ExecutionPolicy Bypass -File .\install.ps1          install
#   powershell -ExecutionPolicy Bypass -File .\install.ps1 -Check   diagnose only
# ASCII only on purpose: Windows PowerShell 5.1 misreads UTF-8 without BOM.
param([switch]$Check)

$distro = 'Ubuntu-24.04'
$repo = 'https://github.com/jloperations/breakthepod-free.git'
function Die($msg) { Write-Host "x $msg" -ForegroundColor Red; exit 1 }

if ([Environment]::OSVersion.Version.Build -lt 19041) { Die 'Windows 10 2004 (build 19041) or later is required.' }
if (-not (Get-Command wsl.exe -ErrorAction SilentlyContinue)) { Die 'wsl.exe not found. Update Windows and try again.' }

wsl.exe -d $distro --exec true *> $null
if ($LASTEXITCODE -ne 0) {
    if ($Check) { Die "$distro is not installed in WSL." }
    Write-Host "Installing WSL2 with $distro..."
    wsl.exe --install -d $distro
    if ($LASTEXITCODE -ne 0) { Die 'WSL install failed. Run PowerShell as Administrator (and check virtualization is enabled in the BIOS).' }
    Write-Host 'Reboot if Windows asks, create your Linux user, then run this script again.'
    exit 0
}

wsl.exe -d $distro --exec grep -qi wsl2 /proc/sys/kernel/osrelease
if ($LASTEXITCODE -ne 0) { Die "$distro runs on WSL 1. Run: wsl --set-version $distro 2" }

if (-not $Check) { wsl.exe --update *> $null }   # recent kernel: the cluster network (Cilium) needs it

$mode = ''
if ($Check) { $mode = '--check' }
$ref = ''
if ($env:BTP_BRANCH) { $ref = "-b $env:BTP_BRANCH" }   # to test a branch
$cmd = "cd ~ && { [ -d breakthepod-free ] || git clone $ref $repo; } && cd breakthepod-free && { git pull -q --ff-only || true; } && ./install.sh $mode"
wsl.exe -d $distro --exec bash -lc $cmd
if ($LASTEXITCODE -ne 0) { Die 'Installation failed inside Ubuntu (see the message above).' }

Write-Host "`nOpen '$distro' from the Start menu and run:"
Write-Host '  source ~/breakthepod-free/.venv/bin/activate'
Write-Host '  btp list'
