---
name: windows-shell-interop
description: "Use for UnicodeEncodeError, console mojibake (cp1252), PowerShell 5.1 vs 7, or a path or quoting trap across PowerShell, Git Bash, cmd and Windows paths."
license: Apache-2.0
metadata:
  author: coding-agent
  version: "1.11.5"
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

- **PowerShell script:** `pwsh -NoProfile -File <script>` with a Windows path. Find it with `Get-Command pwsh`, never a guessed path: a Microsoft Store install exists only as an alias in `%LOCALAPPDATA%\Microsoft\WindowsApps`.
- **Complicated shell logic:** a script file, not nested quoting. Prefer native file operations or direct argv.
- **Python:** `python -X utf8 script.py`. A bare run inherits the console's code page (often cp1252), so `UnicodeEncodeError` and mojibake are console symptoms, not a broken string.
- **Exit code:** keep the child's before you format output. An empty catch block, a trailing successful command or a pipeline hides a failure. File absence and access denied are different conditions.
- **Find files** with `git ls-files`, `git grep` or `rg <folder>`, never a recursive listing of a repository root (measured: 7 s against more than 5 h).

## Traps measured on this kind of host

**Paths and shells**
- Git Bash (MSYS) rewrites an argument that starts with `/` into a Windows path: `tasklist /FI ...` and a value like `/root/x` arrive as `C:/Program Files/Git/...`. Run Windows tools from PowerShell, or prefix that one command with `MSYS_NO_PATHCONV=1`, and read the result back.
- In PowerShell and cmd, a bare `bash` is the WSL launcher, not Git Bash: name Git Bash by its full path.
- Discard output to `$null` in PowerShell and `/dev/null` in Git Bash, never `nul`: there `> nul` creates a real file, which Git Bash removes with `rm nul`.

**Processes**
- Stopping a shell (a tool timeout, `timeout N`, Python's `subprocess.run(..., timeout=N)` around `uv`, `cmd` or `pwsh`) does not stop what it started. Record the PID you launched, confirm it is still yours (same start time), stop its tree (`taskkill /PID <pid> /T /F`), then confirm the port is free (`Get-NetTCPConnection -LocalPort <n>`). Never kill by port or name alone (`Stop-Process -Name`, `taskkill /IM`, `pkill`, `killall`): it may belong to someone else.
- After a timeout, check before a retry: the surviving process tree and what took effect (files written, remote objects created). A retry on top of a half-applied command duplicates it.
- `python -m <module> --help` runs the module: one without an argument parser starts its real work (measured: a live crawl that rewrote 5.6 GB). Read its `__main__` first.
- Wait for one process with `Wait-Process -Id <pid>` or the runtime's own wait, not a listing of every process.

**Text and encoding**
- Write text with backslash escapes or non-ASCII through the runtime's file-writing tool, not a heredoc or `echo`.
- Pass a commit message or PR body as a file (`git commit -F <file>`, `gh ... --body-file <file>`). Posting through `gh api` and three PowerShell body traps: `references/shell_equivalents_cheatsheet.md`, "Post a multi-line body to gh".
- Python text I/O on Windows writes LF as CRLF: pass `newline='\n'` when the bytes must be deterministic, and compare with `read_bytes()`.

**gcloud** (before a bulk copy)
- `gcloud storage rsync --exclude=<regex>` matches the local relative path with `\` separators, so an exclude written with `/` excludes nothing, silently. Write the separator as `[\\/]` and trust it only after `--dry-run` prints no `Would copy` line for those files; better, move them out of the source first.
- In pwsh an array variable (`gcloud storage cp $files $dst`) arrives as ONE argument and nothing is copied. Splat it (`@files`), pipe it (`$files | gcloud storage cp -I $dst`) or call `gcloud.cmd`. Then read `$LASTEXITCODE` and the remote object count back.

**A process that cannot write `.git`, `%TEMP%` or the checkout** while `gh` or a system Python can: a Low integrity label on its folder. See `references/shell_equivalents_cheatsheet.md`, "Integrity labels".

Read `references/encoding_fix_ladder.md` for the cheapest robust fix of an encoding failure, and `references/shell_equivalents_cheatsheet.md` for one operation in PowerShell, Git Bash and Python, and for scheduled tasks. For Compose bind mounts and volumes, use `docker-compose`.

## Prove it
Reproduce the actual command with the path or encoding that failed. Reusable interop code also covers spaces, Unicode, a failing exit and a wrong path domain. Do not claim Windows behavior from a Linux-only test, keep Windows and Linux dependency environments apart, and add no daemon, global shell configuration or dependency to finish a local task.
