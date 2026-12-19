---
name: windows-shell-interop
description: "Use for UnicodeEncodeError, console mojibake (cp1252), PowerShell 5.1 vs 7, or a path/quoting trap across PowerShell, Git Bash, cmd and Windows paths. Not Linux-only. Compose volumes -> docker-compose"
license: Apache-2.0
metadata:
  author: coding-agent
  version: "1.11.0"
  category: infrastructure
  subcategory: developer-environment
  vendor: universal
  lifecycle: active
  coding_agent: true
  audience: developer
  output_format: markdown
  modality: text
  tags:
  - windows
  - shell
  - powershell
  - git-bash
  - cmd
  - encoding
  - utf-8
  - cp1252
  - unicodeencodeerror
  - quoting
  - escaping
  - here-string
  - exit-code
  - ntfs
  - junction
  - symlink
  - long-path
  - cross-platform
  - developer-environment
---

# Resolve the execution boundary first

Identify the interpreter, working directory, filesystem and process domain: PowerShell, cmd, Git Bash or container. Do not pass a Windows path to a Linux tool as though it were a Linux path. Shared visibility of files is not shared process, credential, lock or dependency state.

Run every step natively on Windows, never through `wsl`: WSL is there only as Docker Desktop's engine. Call `docker` and `docker compose` directly, never through `wsl` or `bash`. Use Git Bash only where a step truly needs POSIX, such as a Git hook. PowerShell 7 may be a Microsoft Store install reached only through an alias in `%LOCALAPPDATA%\Microsoft\WindowsApps`, with no `C:\Program Files\PowerShell\7` — probe with `Get-Command pwsh`, never a guessed install path; but a scheduled-task action needs that alias spelled out (`references/shell_equivalents_cheatsheet.md`, "Scheduled tasks"). A PowerShell script runs as `pwsh -NoProfile -File <script>` with a Windows path.

Prefer native file operations or direct argv. For complicated shell logic, use an owned script with an explicit target rather than nested quoting. Keep file encoding explicit where needed and inspect pipe/console behavior instead of assuming one encoding for every Windows process: a Python script run bare on Windows inherits the console's code page (often cp1252), so `UnicodeEncodeError` and mojibake on non-ASCII output are console-encoding symptoms, not a broken string — run it as `python -X utf8 script.py` instead of `python script.py`.

Preserve the actual child exit code before formatting output. Catch only an expected condition that has a valid recovery; file absence and access denied are different. Do not use empty catch blocks, trailing successful commands or shell pipelines to conceal failure.

## Find files and read logs without a shell
Starting a shell is the slow part, not the command. Start to finish on a saturated 24-core host (median of 7 interleaved rounds, 2026-12-18; the child itself used 0 to 31 ms of CPU):

| Route | Seconds |
|---|---|
| Executable started directly, no shell | 5.6 |
| Git Bash | 20 |
| pwsh 7 | 21.5 |
| pwsh 7 with a native pipeline | 32 |
| Windows PowerShell 5.1 | 32 |
| Git Bash with `tail \| grep \| cut` | 75 |

1. Use the runtime's own read, grep and glob tools first: they start no shell. Read the end of a log with an offset, not `tail`.
2. In a repository, ask the index: `git ls-files "*.py"`, `git grep -n <text>`. For untracked files use `rg --files -g "*.py" <folder>` or `rg -n <text> <folder>`; both skip what `.gitignore` names, and an ignored folder is searched only when you name it.
3. Never `Get-ChildItem -Recurse`, `find`, `grep -r` or `rglob` over a repository root, profile or drive: they enter `node_modules`, `.venv` and worktrees. Measured: the index listed 31,389 files in 7 s, while a recursive listing of the same folder ran for more than 5 h.
4. When a shell is needed, one call carries the whole step, each command a single executable (`rg -m 20 <text> <log>`): no pipe into a filter, no word `env`, no `sleep`, no second shell inside it. What costs is the number of process creations in series, each 0.1 to 19 s (median 4.3 s) on that host whatever the image. A Claude Code Bash call makes 4 (wrapper bash, conhost, bash, program) and a PowerShell call 4 (cmd, conhost, chcp, pwsh); each pipe stage or `env` adds 2.
5. No shell is cheap: pwsh costs 0.4 to 0.9 s of CPU per start, and an MSYS pipe is the slowest row above. Save calls instead of looking for a faster shell.

## Traps measured on this kind of host
- Git Bash (MSYS) rewrites an argument that starts with `/` into a Windows path: `tasklist /FI ...` and a value like `/root/x` arrive as `C:/Program Files/Git/...`, and the command fails or writes the wrong value quietly. Run Windows tools from PowerShell, or prefix that one command with `MSYS_NO_PATHCONV=1`, and read the result back.
- In PowerShell and cmd, a bare `bash` is the WSL launcher (`C:\Windows\system32\bash.exe`), not Git Bash: never call it. A step that needs POSIX names Git Bash by its full path.
- Stopping a shell (a tool timeout, a task stop, `timeout N` in Git Bash) does not stop the processes it started: a dev server keeps its port. Python's `subprocess.run(..., timeout=N)` around `uv`, `cmd` or `pwsh` is the same: it kills the wrapper and the real `python.exe` runs on. Use `Popen` and end its tree on timeout. Record the PID of what you launched, confirm it is still yours (same process start time), stop its tree (`taskkill /PID <pid> /T /F`), then confirm the port is free (`Get-NetTCPConnection -LocalPort <n>`). Never kill by port or name alone (`Stop-Process -Name`, `taskkill /IM`, `pkill`, `killall`): that process may belong to someone else.
- `python -m <module> --help` runs the module: one without an argument parser starts its real work (measured: a live crawl that rewrote 5.6 GB). Read its `__main__` first.
- Do not start `pwsh` inside another shell for a plain executable: run it directly, since each extra shell costs about 0.28 CPU-s and 61 MB (measured 2026-12-16/17). When a child `pwsh` is needed, always pass `-NoProfile`.
- Do not list every process (`Get-CimInstance Win32_Process`, `tasklist`) to find one thing: wait on the PID you started (`Wait-Process -Id <pid>`, or the runtime's own wait).
- On a timeout, check before retrying: the actual shell version (`$PSVersionTable.PSVersion`; the `powershell` name can be 5.1 while `pwsh` is 7), the surviving process tree (a census by PID and start time), and the command's effects (files written, remote objects created). A retry on top of a half-applied command duplicates its side effects. CLI-specific recoveries belong to the runtime CLI interop guidance.
- Text with backslash escapes or non-ASCII goes into a file through the runtime's file-writing tool, not a heredoc or `echo`: the shell layer may rewrite both.
- A commit message or PR body that quotes code or spans lines breaks differently in each shell: Git Bash runs backticks, PowerShell eats them, and a PowerShell here-string sent through Git Bash is mangled. Pass it as a file (`git commit -F <file>`, `gh … --body-file <file>`); the measured cases are in `references/shell_equivalents_cheatsheet.md`.
- Posting a body to `gh` (file, `-F body=@<f>` not `-f`, read the stored length back) and three PowerShell traps (an array or hashtable as the body argument; `[ordered]` integer keys index by position; `$Body` and `$body` are one variable): "Post a multi-line body to gh" in `references/shell_equivalents_cheatsheet.md`.
- Discard output to `$null` in PowerShell and `/dev/null` in Git Bash, never `nul`: in PowerShell 7 `> nul` reaches the null device, but in Git Bash `> nul` creates a real file named `nul` in the working directory (measured 2026-12-08, Git Bash on Windows 11); remove it from Git Bash with `rm nul`.
- Python text I/O on Windows writes LF as CRLF: pass `newline='\n'` to `open()` or `Path.write_text()` when the bytes must be deterministic, and compare hashes or fixtures with `read_bytes()`, since `read_text()` hides the drift.
- `gcloud storage rsync --exclude=<regex>` matches the local relative path with `\` separators, so an exclude written with `/` excludes nothing, silently, and a count check using the same regex agrees with the miss. Write the separator as `[\\/]`, and trust an upload that must leave files out only after its `--dry-run` prints no `Would copy` line for any of them; better still, move the excluded files out of the source first.
- In pwsh, `gcloud` resolves to `gcloud.ps1` before `gcloud.cmd`. An array variable passed to it (`gcloud storage cp $files $dst`) arrives as ONE space-joined argument, because the wrapper forwards `$args` to python, so nothing is copied. Splat it (`gcloud storage cp @files $dst`), pipe it (`$files | gcloud storage cp -I $dst`), or call `gcloud.cmd`. Then read `$LASTEXITCODE` and the remote object count back; never trust the last output line alone. Detect: `matched no objects or files:` lists several paths on one line.
- A folder with an explicit Low mandatory integrity label makes every `.exe` under it start at LOW, because Windows takes the lower of the parent's level and the file's label: a `.venv\Scripts\python.exe` there cannot write `.git`, `%TEMP%` or the checkout (`No usable temporary directory found`, PermissionError 13) while `gh` and a system Python outside it work. `icacls` prints the label in the system language (pt-BR: `Rótulo Obrigatório\Nível Obrigatório Baixo`), so search its output for `(NW)`, never for `Mandatory`. Removing a stray label is a security-descriptor change: it needs the owner's order.

Read `references/encoding_fix_ladder.md` when a `UnicodeEncodeError` or mojibake needs the cheapest robust fix, ordered by cost; read `references/shell_equivalents_cheatsheet.md` when the same operation needs an equivalent PowerShell, Git Bash and Python-file spelling.

## Test the relevant portability contract
Reproduce the actual command with the path or encoding that failed. For reusable interop code, include the applicable spaces, Unicode, failure exit and path-domain negative case. Do not build an exhaustive cross-product of all shells for a one-time read command. Do not claim Windows behavior from a Linux-only test.

Preserve reparse points and unknown ownership; keep Windows and Linux dependency environments separate. No new daemon, global shell configuration or dependency installation merely to complete a local task. Remove only owned temporary artifacts.
