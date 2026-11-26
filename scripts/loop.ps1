param([string]$Tool, [int]$MaxIterations, [switch]$DryRun)
$ErrorActionPreference = "Stop"; Set-Location (Split-Path $PSScriptRoot -Parent)
$cfg = Get-Content state/loop_config.json -Raw | ConvertFrom-Json
if (-not $Tool) { $Tool = $cfg.tool }; if (-not $MaxIterations) { $MaxIterations = $cfg.max_iterations }
$env:OMP_NUM_THREADS = "4"; New-Item -ItemType Directory -Force state/logs | Out-Null
# keep the laptop awake while this process lives (released on exit)
Add-Type -Namespace W -Name P -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
[void][W.P]::SetThreadExecutionState([uint32]"0x80000001")   # ES_CONTINUOUS|ES_SYSTEM_REQUIRED
git switch $cfg.branch 2>$null; if ($LASTEXITCODE) { git switch -c $cfg.branch }
$spent = 0.0; $red = 0
function Next-Task {
  $done = @(Select-String state/backlog.md -Pattern '^- \[x\] (T\d+)' | % { $_.Matches[0].Groups[1].Value })
  foreach ($l in Get-Content state/backlog.md) {
    if ($l -match '^- \[ \] (T\d+) \| role=(\w+) \| deps=([^|]+)\|') {
      $deps = $Matches[3].Trim(); $ok = $deps -eq '-' -or (@($deps -split ',' | ? { $done -notcontains $_.Trim() }).Count -eq 0)
      if ($ok) { return @{ id = $Matches[1]; role = $Matches[2] } } } }
  return $null }
function Invoke-Agent($role, $taskId, $iter, $workdir) {
  $prompt = "ROLE: $role`nTASK: $taskId`nITERATION: $iter`n`n" + (Get-Content AGENTS.md -Raw) + "`n`n" + (Get-Content "agents/$role.md" -Raw)
  $pf = "state/logs/iter_$iter.prompt.txt"; Set-Content $pf $prompt -Encoding utf8
  $out = "state/logs/iter_$iter.$role.json"
  if ($Tool -eq "claude") {
    $allowed = "Read,Edit,Write,Glob,Grep,Bash(uv run *),Bash(git status*),Bash(git diff*),Bash(git log*)"
    $args = @("-p","--output-format","json","--max-turns",$cfg.max_turns,"--max-budget-usd",$cfg.per_run_budget_usd,
              "--permission-mode","dontAsk","--allowedTools",$allowed)
    if ($role -eq "verifier") { $args += @("--disallowedTools","Read(./src/dwt/solvers/**),Bash(git show*)") }
    $exe = "claude"
  } else { $args = @("exec","--sandbox","workspace-write","--json","-o","state/logs/iter_$iter.last.txt","-"); $exe = "codex" }
  if ($DryRun) { Write-Host "DRYRUN $exe $($args -join ' ') < $pf"; return 0 }
  $p = Start-Process -FilePath $exe -ArgumentList $args -WorkingDirectory $workdir -NoNewWindow -PassThru `
       -RedirectStandardInput (Resolve-Path $pf) -RedirectStandardOutput $out -RedirectStandardError "$out.err"
  if (-not $p.WaitForExit($cfg.timeout_minutes * 60000)) { $p.Kill($true); Write-Warning "timeout"; return 124 }
  if ($Tool -eq "claude") { try { $script:spent += [double]((Get-Content $out -Raw | ConvertFrom-Json).total_cost_usd) } catch {} }
  return $p.ExitCode }
for ($i = 1; $i -le $MaxIterations; $i++) {
  if (Test-Path state/STOP) { Write-Host "STOP file"; break }
  if (Test-Path state/DONE) { Write-Host "DONE written by referee — human must confirm"; break }
  if ($spent -ge $cfg.max_budget_usd) { Write-Host "budget cap $spent"; break }
  if ($i -gt 1 -and (($i - 1) % $cfg.checkpoint_every -eq 0)) { "Checkpoint at iter $i" | Set-Content state/CHECKPOINT; Write-Host "Human checkpoint: review, delete state/CHECKPOINT, rerun"; exit 3 }
  $t = if (($i % $cfg.planner_every) -eq 0) { @{ id = "PLAN"; role = "planner" } } else { Next-Task }
  if (-not $t) { $t = @{ id = "PLAN"; role = "planner" } }
  $iter = "{0:D4}" -f $i; $pre = git rev-parse HEAD; $wd = (Get-Location).Path
  if ($t.role -eq "verifier") {
    if (-not (Test-Path $cfg.verifier_worktree)) { git worktree add $cfg.verifier_worktree -b verify/main; git -C $cfg.verifier_worktree sparse-checkout set --no-cone '/*' '!/src/dwt/solvers/' '!/results/processed/' }
    git -C $cfg.verifier_worktree merge --no-edit $cfg.branch | Out-Null; $wd = (Resolve-Path $cfg.verifier_worktree).Path }
  Write-Host "[$iter] $($t.role) $($t.id) (spent `$$spent)"
  $code = Invoke-Agent $t.role $t.id $iter $wd
  if ($t.role -eq "verifier") { git -C $wd add -A; git -C $wd commit -qm "iter $iter verifier $($t.id)"; git merge --no-edit verify/main | Out-Null }
  uv run python scripts/check_protected.py
  if ($LASTEXITCODE) { git reset --hard $pre; git clean -fdq -- src tests docs state/backlog.md verify; "iter ${iter}: protected-file violation, reverted" | Add-Content state/decisions.md; $red++; continue }
  uv run pytest -m "not slow" -q -p no:cacheprovider *> "state/logs/iter_$iter.pytest.txt"
  $green = ($LASTEXITCODE -eq 0); if ($green) { $red = 0 } else { $red++ }
  git add -A; git commit -qm ("iter $iter $($t.role) $($t.id) " + $(if ($green) {"[green]"} else {"[red]"}) + " exit=$code")
  if ($red -ge $cfg.max_consecutive_red) { Write-Host "$red consecutive red iterations — stopping"; break } }
[void][W.P]::SetThreadExecutionState([uint32]"0x80000000")
