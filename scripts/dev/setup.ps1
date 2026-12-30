#requires -Version 5.1
[CmdletBinding()]
param([switch]$CheckOnly)

$ErrorActionPreference = 'Stop'
$root = (Resolve-Path -LiteralPath "$PSScriptRoot\..\..").Path
Push-Location -LiteralPath $root
try {
    $missing = @()
    foreach ($name in 'git', 'python', 'codex', 'rtk', 'rg', 'jq', 'gh', 'docker') {
        $tool = Get-Command $name -CommandType Application -ErrorAction SilentlyContinue |
            Select-Object -First 1
        if ($tool) {
            Write-Output "$name - $($tool.Source)"
        } elseif ($name -eq 'gh' -and (Test-Path -LiteralPath '.local/bin/gh.exe' -PathType Leaf)) {
            Write-Output 'gh - .local/bin/gh.exe (portable)'
        } elseif ($name -in 'git', 'python') {
            $missing += $name
        } else {
            Write-Warning "$name unavailable on PATH. See docs/development.md."
        }
    }
    if ($missing) { throw "Required tools missing: $($missing -join ', ')" }
    if (!(Test-Path -LiteralPath '.git')) { throw 'Run setup from a Git checkout.' }
    if ($env:GIT_DIR -or $env:GIT_WORK_TREE) { throw 'Unset Git directory overrides before setup.' }
    $top = git rev-parse --show-toplevel
    if ($LASTEXITCODE -ne 0 -or (Resolve-Path -LiteralPath $top).Path -ne $root) {
        throw 'Cannot verify the checkout root. Check Git ownership and permissions.'
    }

    # Match the interpreter and module lookup used by pre-commit.
    @'
import sys
if sys.version_info < (3, 11):
    sys.exit("Git hooks require Python 3.11 or newer.")
try:
    import yaml
except ImportError:
    sys.exit("Install PyYAML in the Python environment used by Git.")
import json, tomllib
from pathlib import Path

config = tomllib.loads(Path(".codex/config.toml").read_text(encoding="utf-8"))
server = config.get("mcp_servers", {}).get("context7", {})
if (server.get("url") != "https://mcp.context7.com/mcp"
        or set(server.get("enabled_tools", [])) != {"resolve-library-id", "query-docs"}
        or server.get("required", False) or not server.get("enabled", True)):
    sys.exit("Review the optional Context7 endpoint and tool allowlist.")
for path in (".codex/hooks.json", ".vscode/extensions.json", ".vscode/settings.json"):
    json.loads(Path(path).read_text(encoding="utf-8"))
print("Python, PyYAML, Context7 configuration and JSON files OK.")
'@ | python -E -P -
    if ($LASTEXITCODE -ne 0) { throw 'Prerequisite checks failed.' }

    foreach ($file in 'pre-commit', 'commit-msg', 'pre-push', 'reference-transaction', 'check.py') {
        if (!(Test-Path -LiteralPath ".githooks/$file" -PathType Leaf)) {
            throw "Missing .githooks/$file"
        }
    }
    $active = git config --get core.hooksPath
    if ($LASTEXITCODE -eq 0) {
        if ($active -cne '.githooks') {
            throw 'Another hooksPath is configured. Review it with the owner before proceeding.'
        }
        Write-Output 'Git hooks already active.'
    } elseif ($LASTEXITCODE -eq 1) {
        $common = git rev-parse --git-common-dir
        if ($LASTEXITCODE -ne 0) { throw 'Cannot locate the shared Git directory.' }
        $hooks = Join-Path $common 'hooks'
        if ((Test-Path -LiteralPath $hooks) -and
            (Get-ChildItem -LiteralPath $hooks -Force -File |
                Where-Object { $_.Name -notlike '*.sample' })) {
            throw 'Existing Git hooks detected. Resolve the conflict with the owner.'
        }
        if ($CheckOnly) { throw 'Git hooks inactive. Review .githooks before running setup.' }
        if (!(Test-Path -LiteralPath '.git' -PathType Container)) {
            throw 'Use the primary checkout to enable hooks shared by linked worktrees.'
        }
        git config --local core.hooksPath .githooks
        if ($LASTEXITCODE -ne 0 -or (git config --get core.hooksPath) -cne '.githooks') {
            throw 'Could not enable local Git hooks.'
        }
        Write-Output 'Enabled repository Git hooks.'
    } else {
        throw 'Could not inspect Git configuration.'
    }
} finally {
    Pop-Location
}
