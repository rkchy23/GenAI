<#
.SYNOPSIS
    Resets the uv lesson sandbox to an empty state.

.DESCRIPTION
    Wipes uv-lesson/demo/ and recreates it empty, so the live demo can be run
    from scratch as many times as you like.

    It also sweeps stray demo artifacts out of uv-lesson/ itself -- it is easy to
    run `uv init demo-app` one directory too high, and a project left there is
    neither gitignored nor cleaned by the wipe. Only positively identified
    artifacts are removed: directories containing a pyproject.toml, and the
    known stray files (analyze.py, requirements.txt). The lesson's own files are
    on an explicit keep-list, and anything else you put in the folder is left
    alone.

    Nothing outside uv-lesson/ is touched -- the real module projects are never
    modified.

    Run this before every rehearsal and again right before you present.

.PARAMETER PreWarm
    Also pre-warms the uv cache and pre-installs the Python versions the demo
    uses (3.12). Do this ONCE before you present: it turns the on-stage
    `uv add` from "fast" into "instant", and avoids a 20 MB Python download
    pausing the demo in Act 2.

.PARAMETER RemoveTools
    Also uninstalls any uv tools left over from Act 3, so `uv tool list`
    reports "No tools installed" again for a clean demo.

.EXAMPLE
    .\reset-demo.ps1
    .\reset-demo.ps1 -PreWarm -RemoveTools
#>
[CmdletBinding()]
param(
    [switch]$PreWarm,
    [switch]$RemoveTools
)

$ErrorActionPreference = 'Stop'

$lessonRoot = $PSScriptRoot
$demo       = Join-Path $lessonRoot 'demo'

# --- Safety rail -----------------------------------------------------------
# This script deletes a directory tree. Make absolutely sure it is OUR sandbox
# and not, say, a module project someone renamed the folder into.
if ((Split-Path $demo -Leaf) -ne 'demo' -or (Split-Path $lessonRoot -Leaf) -ne 'uv-lesson') {
    throw "Refusing to run: expected <...>\uv-lesson\demo, got '$demo'."
}
if (Test-Path (Join-Path $demo 'uv.lock')) {
    # A lockfile directly in demo/ would mean someone turned the sandbox itself
    # into a project. Still fine to delete, but say so out loud.
    Write-Host "note: demo/ contains a uv.lock; it will be removed too." -ForegroundColor DarkYellow
}

Write-Host "Resetting sandbox: $demo" -ForegroundColor Cyan
if (Test-Path $demo) {
    Remove-Item -LiteralPath $demo -Recurse -Force
}
New-Item -ItemType Directory -Path $demo | Out-Null

# .gitkeep so the (otherwise empty) sandbox survives a clone.
Set-Content -Path (Join-Path $demo '.gitkeep') -Value '' -Encoding utf8

# --- Sweep strays that landed OUTSIDE the sandbox --------------------------
# It is easy to run `uv init demo-app` one directory too high and end up with a
# demo project in uv-lesson/ itself, where it is neither gitignored nor cleaned
# by the wipe above. Remove those, but only the ones we can positively identify.
#
# Anything on this list is a real lesson file and is never touched.
$keep = @(
    'README.md', 'RUNBOOK.md', 'reset-demo.ps1',
    'uv-cheatsheet.md', 'uv-cheatsheet.html', 'uv_lesson.ipynb',
    'snippets', 'demo', '.ipynb_checkpoints', '.gitignore'
)

# Files the demo is known to create when run from the wrong directory.
$strayFiles = @('analyze.py', 'requirements.txt')

$swept = @()
foreach ($item in Get-ChildItem -LiteralPath $lessonRoot -Force) {
    if ($keep -contains $item.Name) { continue }

    $isDemoProject = $item.PSIsContainer -and
                     (Test-Path (Join-Path $item.FullName 'pyproject.toml'))
    $isStrayFile   = (-not $item.PSIsContainer) -and ($strayFiles -contains $item.Name)

    if ($isDemoProject -or $isStrayFile) {
        Remove-Item -LiteralPath $item.FullName -Recurse -Force
        $swept += $item.Name
    }
}

if ($swept.Count) {
    Write-Host "Swept stray demo artifacts from uv-lesson\:" -ForegroundColor Cyan
    $swept | ForEach-Object { Write-Host "  removed $_" }
}

if ($RemoveTools) {
    Write-Host "Removing uv tools..." -ForegroundColor Cyan

    # `uv tool list` writes "No tools installed" to stderr. Under Windows PowerShell
    # 5.1, redirecting a native command's stderr wraps each line in a NativeCommandError
    # -- which $ErrorActionPreference='Stop' would turn fatal. So: don't redirect, and
    # relax the preference just around the native calls.
    $prev = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        # Output looks like:
        #     cowsay v6.1
        #     - cowsay          <- an executable the tool provides, not a tool
        # so only take rows that begin with a letter or digit.
        $tools = @(uv tool list) |
            Where-Object { $_ -match '^[A-Za-z0-9]' -and $_ -notmatch 'No tools installed' } |
            ForEach-Object { ($_ -split '\s+')[0] }

        if (-not $tools) {
            Write-Host "  none installed"
        }
        foreach ($t in $tools) {
            Write-Host "  uninstalling $t"
            uv tool uninstall $t | Out-Null
        }
    }
    finally {
        $ErrorActionPreference = $prev
    }
}

if ($PreWarm) {
    Write-Host "Pre-warming: installing Python 3.12..." -ForegroundColor Cyan
    uv python install 3.12

    Write-Host "Pre-warming: filling the package cache..." -ForegroundColor Cyan
    # Build the same project the demo builds, then throw it away. The downloads
    # stay in the global cache, so the real demo hardlinks instead of fetching.
    $warm = Join-Path $env:TEMP ("uv-prewarm-" + [guid]::NewGuid().ToString('N'))
    New-Item -ItemType Directory -Path $warm | Out-Null
    try {
        Push-Location $warm
        uv init warmup --app --vcs none --python 3.12 | Out-Null
        Push-Location warmup
        uv add requests "rich>=13" httpx | Out-Null
        uv add --dev pytest            | Out-Null
        uv add --group docs mkdocs     | Out-Null
        Pop-Location
        Pop-Location
    }
    finally {
        Remove-Item -LiteralPath $warm -Recurse -Force -ErrorAction SilentlyContinue
    }

    Write-Host "Pre-warming: caching the tools used in Act 3..." -ForegroundColor Cyan
    uvx cowsay -t "warm" | Out-Null
    uvx ruff --version   | Out-Null
}

Write-Host ""
Write-Host "Sandbox ready." -ForegroundColor Green
Write-Host "  cd '$demo'"
Write-Host "  then follow RUNBOOK.md"
