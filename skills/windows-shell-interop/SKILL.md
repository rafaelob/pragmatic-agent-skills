---
name: windows-shell-interop
description: "Use for UnicodeEncodeError, console mojibake (cp1252), PowerShell 5.1 vs 7, or a path/quoting trap across PowerShell, Git Bash, cmd and Windows paths. Not Linux-only. Compose volumes -> docker-compose"
license: Apache-2.0
metadata:
  author: coding-agent
  version: "1.11.3"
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

Identify the interpreter, working directory, filesystem and process domain: PowerShell, cmd, Git Bash or container. A Windows path is not a Linux path, and shared files do not mean shared processes, credentials, locks or dependencies.

Run every step natively, never through `wsl` (it is only Docker Desktop's engine): call `docker` and `docker compose` directly, and use Git Bash only where a step truly needs POSIX, such as a Git hook. A PowerShell script runs as `pwsh -NoProfile -File <script>` with a Windows path. PowerShell 7 may be a Microsoft Store install reached only through an alias in `%LOCALAPPDATA%\Microsoft\WindowsApps`, with no `C:\Program Files\PowerShell\7`: probe with `Get-Command pwsh`, never a guessed path. A scheduled-task action needs that alias spelled out (`references/shell_equivalents_cheatsheet.md`, "Scheduled tasks").

Prefer native file operations or direct argv; for complicated shell logic, a script file rather than nested quoting. A Python script run bare on Windows inherits the console's code page (often cp1252), so `UnicodeEncodeError` and mojibake on non-ASCII output are console-encoding symptoms, not a broken string: run `python -X utf8 script.py`.

Preserve the child's exit code before formatting output: an empty catch block, a trailing successful command or a pipeline hides a failure. File absence and access denied are different conditions.

## Find files and read logs without a shell
Starting a process, not the command, is the slow part on a loaded host: save calls instead of looking for a faster shell.

1. Use the runtime's own read, grep and glob tools first: they start no shell. Read the end of a log with an offset, not `tail`.
2. In a repository, ask the index: `git ls-files "*.py"`, `git grep -n <text>`. For untracked files use `rg --files -g "*.py" <folder>` or `rg -n <text> <folder>`; both skip what `.gitignore` names, and an ignored folder is searched only when you name it.
3. Never `Get-ChildItem -Recurse`, `find`, `grep -r` or `rglob` over a repository root, profile or drive: they enter `node_modules`, `.venv` and worktrees (measured: 7 s for the index, more than 5 h for the recursive listing of the same folder).
4. When a shell is needed, one call carries the whole step, each command a single executable (`rg -m 20 <text> <log>`): no pipe into a filter, no word `env`, no `sleep`, no second shell inside it.

## Traps measured on this kind of host

**Paths and shells**
- Git Bash (MSYS) rewrites an argument that starts with `/` into a Windows path: `tasklist /FI ...` and a value like `/root/x` arrive as `C:/Program Files/Git/...`, and the command fails or writes the wrong value quietly. Run Windows tools from PowerShell, or prefix that one command with `MSYS_NO_PATHCONV=1`, and read the result back.
- In PowerShell and cmd, a bare `bash` is the WSL launcher (`C:\Windows\system32\bash.exe`), not Git Bash: name Git Bash by its full path.
- Discard output to `$null` in PowerShell and `/dev/null` in Git Bash, never `nul`: in Git Bash `> nul` creates a real file named `nul` in the working directory; remove it from Git Bash with `rm nul`.

**Processes**
- Stopping a shell (a tool timeout, a task stop, `timeout N` in Git Bash) does not stop the processes it started: a dev server keeps its port. Python's `subprocess.run(..., timeout=N)` around `uv`, `cmd` or `pwsh` is the same: it kills the wrapper and the real `python.exe` runs on; use `Popen` and end its tree on timeout. Record the PID of what you launched, confirm it is still yours (same process start time), stop its tree (`taskkill /PID <pid> /T /F`), then confirm the port is free (`Get-NetTCPConnection -LocalPort <n>`). Never kill by port or name alone (`Stop-Process -Name`, `taskkill /IM`, `pkill`, `killall`): that process may belong to someone else.
- On a timeout, check before retrying: the actual shell version (`$PSVersionTable.PSVersion`; `powershell` can be 5.1 while `pwsh` is 7), the surviving process tree, and the command's effects (files written, remote objects created). A retry on top of a half-applied command duplicates its side effects.
- `python -m <module> --help` runs the module: one without an argument parser starts its real work (measured: a live crawl that rewrote 5.6 GB). Read its `__main__` first.
- To wait for one process, use `Wait-Process -Id <pid>` or the runtime's own wait, not a listing of every process (`Get-CimInstance Win32_Process`, `tasklist`).

**Text and encoding**
- Text with backslash escapes or non-ASCII goes into a file through the runtime's file-writing tool, not a heredoc or `echo`: the shell layer may rewrite both.
- A commit message or PR body that quotes code or spans lines breaks differently in each shell: pass it as a file (`git commit -F <file>`, `gh … --body-file <file>`). The measured cases, posting to `gh` (`-F body=@<f>` not `-f`, read the stored length back) and three PowerShell traps (an array or hashtable as the body argument; `[ordered]` integer keys index by position; `$Body` and `$body` are one variable) are in `references/shell_equivalents_cheatsheet.md`, "Post a multi-line body to gh".
- Python text I/O on Windows writes LF as CRLF: pass `newline='\n'` to `open()` or `Path.write_text()` when the bytes must be deterministic, and compare hashes or fixtures with `read_bytes()`, since `read_text()` hides the drift.

**gcloud**
- `gcloud storage rsync --exclude=<regex>` matches the local relative path with `\` separators, so an exclude written with `/` excludes nothing, silently, and a count check using the same regex agrees with the miss. Write the separator as `[\\/]`, and trust an upload that must leave files out only after its `--dry-run` prints no `Would copy` line for any of them; better still, move the excluded files out of the source first.
- In pwsh, `gcloud` resolves to `gcloud.ps1` before `gcloud.cmd`. An array variable passed to it (`gcloud storage cp $files $dst`) arrives as ONE space-joined argument, so nothing is copied. Splat it (`gcloud storage cp @files $dst`), pipe it (`$files | gcloud storage cp -I $dst`), or call `gcloud.cmd`. Then read `$LASTEXITCODE` and the remote object count back. Detect: `matched no objects or files:` lists several paths on one line.

**Integrity labels**
- A folder with an explicit Low mandatory integrity label makes every `.exe` under it start at LOW, because Windows takes the lower of the parent's level and the file's label: a `.venv\Scripts\python.exe` there cannot write `.git`, `%TEMP%` or the checkout (`No usable temporary directory found`, PermissionError 13) while `gh` and a system Python outside it work. `icacls` prints the label in the system language (pt-BR: `Rótulo Obrigatório\Nível Obrigatório Baixo`), so search its output for `(NW)`, never for `Mandatory`. Removing a stray label is a security-descriptor change: it needs the owner's order.

Read `references/encoding_fix_ladder.md` when a `UnicodeEncodeError` or mojibake needs the cheapest robust fix, and `references/shell_equivalents_cheatsheet.md` for the PowerShell, Git Bash and Python-file spelling of one operation.

## Test the relevant portability contract
Reproduce the actual command with the path or encoding that failed. Reusable interop code also covers spaces, Unicode, a failing exit and a wrong path domain; a one-time read command needs no cross-product of shells. Do not claim Windows behavior from a Linux-only test. Keep Windows and Linux dependency environments separate, and add no daemon, global shell configuration or dependency to finish a local task.
