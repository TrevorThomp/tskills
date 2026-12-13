# Links all personal skills in ./skills into Antigravity, T3 Code, and Claude Code.
$ErrorActionPreference = 'Stop'

$skillsRoot = Join-Path $PSScriptRoot 'skills'
$skillDirs = Get-ChildItem -Path $skillsRoot -Directory

$targets = @(
  (Join-Path $HOME '.gemini\config\skills'),
  (Join-Path $HOME '.claude\skills')
)

$t3AgRoot = Join-Path $HOME '.t3\userdata\providers\antigravity'
if (Test-Path $t3AgRoot) {
  Get-ChildItem -Path $t3AgRoot -Directory | ForEach-Object {
    $targets += (Join-Path $_.FullName 'config\skills')
  }
}

foreach ($targetRoot in $targets) {
  if (-not (Test-Path $targetRoot)) {
    New-Item -ItemType Directory -Path $targetRoot -Force | Out-Null
  }

  foreach ($skill in $skillDirs) {
    $dest = Join-Path $targetRoot $skill.Name
    if (Test-Path $dest) {
      $item = Get-Item $dest -Force
      if ($item.LinkType) {
        [System.IO.Directory]::Delete($dest, $false)
      } else {
        Write-Warning "Skipping existing non-link folder: $dest"
        continue
      }
    }
    New-Item -ItemType Junction -Path $dest -Target $skill.FullName | Out-Null
  }
  Write-Host "Linked $($skillDirs.Count) skills into $targetRoot"
}
