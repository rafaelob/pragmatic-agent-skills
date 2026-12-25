# Shell equivalents cheat sheet: PowerShell / Git Bash / Python file

Same operation, three vehicles. The **Python file** column is the portable answer whenever
the operation is non-trivial, needs structured data, or must run identically on another OS.

The Git Bash column is for a script that is already Bash, not a reason to start one: to read or find
files use the runtime's own tools first ("Paths and shells" in `SKILL.md`).

Assume PowerShell 7+ (`pwsh`). Assume the Python column lives in a `.py` file that starts with:

```python
from pathlib import Path
import json, os, subprocess, sys
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass
```

---

## Files and directories

| Operation | PowerShell | Git Bash | Python file |
|---|---|---|---|
| List directory | `Get-ChildItem` / `ls` | `ls -la` | `list(Path(".").iterdir())` |
| List recursively | `git ls-files` or `rg --files p` | same | `subprocess.run(["git", "ls-files", "-z"], ...)` |
| Read a file | `Get-Content f` | `cat f` | `Path("f").read_text(encoding="utf-8")` |
| First N lines | `Get-Content f -TotalCount N` | `head -n N f` | `f.read_text(encoding="utf-8").splitlines()[:N]` |
| Last N lines | `Get-Content f -Tail N` | `tail -n N f` | `...splitlines()[-N:]` |
| Write a file | Runtime's file tool (inside a `.ps1`: `Set-Content f v -Encoding utf8`) | Runtime's file tool | `Path("f").write_text(v, encoding="utf-8")` |
| Append | Runtime's file tool (inside a `.ps1`: `Add-Content f v`) | Runtime's file tool | `open("f","a",encoding="utf-8").write(v)` |
| Create empty file | `if (-not (Test-Path f)) { New-Item -ItemType File f }` | `touch f` | `Path("f").touch()` |
| Make dirs (parents) | `New-Item -ItemType Directory -Force p` | `mkdir -p p` | `Path("p").mkdir(parents=True, exist_ok=True)` |
| Delete recursively | `Remove-Item -Recurse -Force p` | `rm -rf p` | `shutil.rmtree("p", ignore_errors=True)` |
| Copy tree | `Copy-Item a b -Recurse` | `cp -r a b` | `shutil.copytree("a","b")` |
| Move / rename | `Move-Item a b` | `mv a b` | `Path("a").rename("b")` |
| Exists? | `Test-Path p` | `[ -e p ]` | `Path("p").exists()` |
| Count lines | `(Get-Content f \| Measure-Object -Line).Lines` | `wc -l < f` | `sum(1 for _ in open("f",encoding="utf-8"))` |
| File size | `(Get-Item f).Length` | `stat -c%s f` | `Path("f").stat().st_size` |
| Symlink | `New-Item -ItemType SymbolicLink -Path l -Target t` | `ln -s t l` | `Path("l").symlink_to("t")` |
| Is a link? | `(Get-Item l).LinkType` | `[ -L l ]` | `Path("l").is_symlink()` |

> `New-Item -Force` on an **existing file truncates it**. Never use it as a `touch` substitute
> without the `Test-Path` guard shown above.

---

## Search

| Operation | PowerShell | Git Bash | Python file |
|---|---|---|---|
| Grep text | `Select-String -Pattern p -Path f` | `grep -n p f` | `re.finditer(p, text)` |
| Grep recursively | `git grep -n p` or `rg -n p dir` | same | `subprocess.run(["rg", "-n", p, dir], ...)` |
| Find by name | `git ls-files "*.py"` or `rg --files -g "*.py" dir` | same | `subprocess.run(["git", "ls-files", "-z", "*.py"], ...)` |
| Case-insensitive | `Select-String -Pattern p` (default) | `grep -i p f` | `re.I` |

The agent's own search tool comes before all three: it starts no shell and crosses no quoting
boundary. A recursive walk (`Get-ChildItem -Recurse`, `find`, `rglob`) is only for one small named
folder, never a repository root, profile or drive.

---

## Process and environment

| Operation | PowerShell | Git Bash | Python file |
|---|---|---|---|
| Read env var | `$env:NAME` | `$NAME` | `os.environ.get("NAME")` |
| Set env var (session) | `$env:NAME = "v"` | `export NAME=v` | `os.environ["NAME"] = "v"` |
| Prefix one command | `$env:V='x'; cmd` | `V=x cmd` | `subprocess.run(cmd, env={**os.environ,"V":"x"})` |
| Locate executable | `(Get-Command n).Source` | `which n` | `shutil.which("n")` |
| Run and capture | `$o = cmd 2>&1` | `o=$(cmd 2>&1)` | `subprocess.run([...], capture_output=True, text=True, encoding="utf-8")` |
| Exit code | `$LASTEXITCODE` | `$?` | `proc.returncode` |
| Discard stderr | `cmd 2>$null` | `cmd 2>/dev/null` | `stderr=subprocess.DEVNULL` |
| Chain on success | `cmd1 && cmd2` (PowerShell 7+ only; a parse error in 5.1: use `cmd1; if ($?) { cmd2 }`) | `cmd1 && cmd2` | `if a.returncode == 0: ...` |
| Sequential regardless | `cmd1; cmd2` | `cmd1; cmd2` | two statements |
| Is PID N alive? | `[bool](Get-CimInstance Win32_Process -Filter "ProcessId = $n")` | `tasklist //FI "PID eq $n" //NH \| grep -q $n` | `OpenProcess` + `WaitForSingleObject` (below) — **never `os.kill(pid, 0)`** |

`subprocess.run` with a **list** argument (not a string, and no `shell=True`) is the only form
with no quoting boundary at all. Prefer it for anything an agent generates.

### `os.kill(pid, 0)` is not a liveness probe on Windows

On POSIX, signal `0` is the null signal: delivery is checked, nothing is sent, and a dead PID
raises `ProcessLookupError`. That is why the idiom exists. **Windows has no null signal**, and
CPython reuses the same two low integers for something else entirely: `signal.CTRL_C_EVENT == 0`
and `signal.CTRL_BREAK_EVENT == 1`, so those values are routed to a console-control event aimed at
a process *group*, and every other value becomes an unconditional `TerminateProcess`.

Measured on CPython 3.13, `sys.platform == "win32"`:

| Call | Target | Caller | Verdict |
|---|---|---|---|
| `os.kill(live_pid, 0)` | survives | survives | returns normally — tells you nothing |
| `os.kill(dead_pid, 0)` | already gone | survives | **returns normally — the probe reports ALIVE for a reaped PID** |
| `os.kill(999999, 0)` | never existed | survives | raises `OSError: [WinError 87]` |
| `os.kill(live_pid, 1)` | observed alive after | **killed the calling interpreter** | `CTRL_BREAK_EVENT` hit the console group |
| `os.kill(live_pid, 15)` | terminated, `returncode == 15` | survives | `TerminateProcess`, exit code = the signal number |

Read rows 2 and 3 together: the idiom raises for a *bogus* PID and stays silent for a *recently
dead* one, so it passes a smoke test and then lies in production. It is a fail-open probe — the
answer is always "alive" in exactly the case you were asking about — and rows 4 and 5 mean a
"probe" can take down the caller or the target.

Two probes that actually answer the question:

```python
import ctypes, ctypes.wintypes as w
SYNCHRONIZE, WAIT_TIMEOUT = 0x00100000, 0x00000102
_k32 = ctypes.WinDLL("kernel32", use_last_error=True)
_k32.OpenProcess.restype = w.HANDLE
_k32.OpenProcess.argtypes = (w.DWORD, w.BOOL, w.DWORD)

def alive(pid: int) -> bool:
    h = _k32.OpenProcess(SYNCHRONIZE, False, pid)   # NULL when the PID is gone
    if not h:
        return False
    try:
        return _k32.WaitForSingleObject(h, 0) == WAIT_TIMEOUT   # still running
    finally:
        _k32.CloseHandle(h)
```

```powershell
# NOT $pid -- see the warning below.
[bool](Get-CimInstance Win32_Process -Filter "ProcessId = $targetPid" -ErrorAction SilentlyContinue)
```

Both were checked against a live child, a reaped child, and a nonexistent PID, and returned
`True/False/False`.

Two things that turn either probe back into a fail-open one:

- **`$PID` is a PowerShell automatic variable holding the CURRENT process id.** Name your variable
  `$pid` and the filter silently reads the shell's own id, so the probe returns `True` forever — a
  green light that cannot turn red, which is the very failure this section exists to prevent.
  Verified: `Get-CimInstance Win32_Process -Filter "ProcessId = $PID"` returns `True` in any live
  session. Use `$targetPid`, or any name that is not an automatic.
- **`tasklist` writes in the console OEM code page**, so decode its output explicitly (`cp850` on
  this host) rather than with `text=True`. Decoding it as UTF-8 raises `UnicodeDecodeError` and
  turns the probe into a crash — the cp1252 family from this skill's main page, arriving through
  the probe you added to be careful.

**PID reuse remains, on every platform.** Windows recycles PIDs aggressively, so "a process with
this PID exists" is never "my process is still running". When it matters, hold the handle (or the
`Popen` object) you got at spawn time, or check identity — start time, image name — alongside the
PID.

---

## Structured data

| Operation | PowerShell | Git Bash | Python file |
|---|---|---|---|
| Parse JSON | `Get-Content f \| ConvertFrom-Json` | `jq . f` | `json.loads(Path("f").read_text(encoding="utf-8"))` |
| Emit JSON | `$o \| ConvertTo-Json -Depth 10` | `jq -n ...` | `json.dumps(o, ensure_ascii=False, indent=2)` |
| Filter rows | `Where-Object { $_.k -eq "v" }` | `jq 'select(.k=="v")'` | list comprehension |
| Select fields | `Select-Object a,b` | `jq '{a,b}'` | dict comprehension |

`ensure_ascii=False` keeps accented characters readable in the output instead of escaping
them to `\uXXXX`. Pair it with an explicit UTF-8 write.

---

## Multi-line strings passed to a native command

A commit message, a PR body, a release note and a board post are **data**. The moment one is
typed inline into a double-quoted argument, a shell parses it, and the two shells damage the same
text in two different ways. Measured, one session, same string in both:

```text
intended   fix(auth): revert the `basename $PWD` regression; $HOME untouched
Git Bash   fix(auth): revert the scratchpad regression; $HOME untouched
PowerShell fix(auth): revert the asename regression; C:\Users\alex untouched
```

Git Bash ran `basename $PWD` as a command substitution and **injected its output** into the
message. PowerShell read the backtick as its escape character, **silently deleted the `b`**, and
expanded `$HOME`. Neither errored. Neither is recoverable by escaping harder, because the two
shells disagree about which character is dangerous.

**So write the message to a file, or hold it in a variable, and hand it over as one argv element.**
The portable form has no shell in it at all:

```python
msg = Path("msg.txt").read_text(encoding="utf-8")
subprocess.run(["git", "commit", "-m", msg], check=True)   # list, no shell=True
```

If the payload really must be inline, quote it so the shell cannot reach inside — and note that
these two forms are not interchangeable, they are each shell's *only* safe spelling:

```powershell
# PowerShell: SINGLE-quoted here-string. $ and backticks stay literal.
# The closing '@ MUST be at column 0 — indentation is a parse error.
git commit -m @'
Subject line.

Body with $variables and `backticks` preserved verbatim.
'@
```

```bash
# Git Bash: QUOTED heredoc. The quotes on 'EOF' are what disable expansion —
# unquoted <<EOF expands $var and backticks inside the body exactly like case A above.
git commit -m "$(cat <<'EOF'
Subject line.

Body with $variables and `backticks` preserved verbatim.
EOF
)"
```

Both forms were verified to round-trip backticks, `$`, apostrophes and accented characters
unchanged, and Git Bash was verified to hand embedded quotes, trailing backslashes and diacritics
to a native `.exe` intact. What the heredoc form still costs you is trailing newlines — command
substitution strips them, always. The argv-list form is the only one with no parsing step at all,
which is why it is the default and these two are the exceptions.

---

## Post a multi-line body to gh

1. Write the body with the runtime's file-writing tool, as UTF-8 with no BOM and LF line ends.
2. Pass the file, never the text: `gh issue comment N --body-file <f>`, `gh pr create --body-file <f>`, or `gh api ... -F body=@<f>`.
3. Read the stored body back and compare its length with the file's: `gh api repos/O/R/issues/comments/ID --jq '.body|length'`. `jq` counts code points; `(Get-Content f -Raw).Length` counts UTF-16 units, so a body with characters outside the BMP (an emoji) reads one higher per such character (`'a😀'.Length` is 3, two code points; pwsh 7.7.0). Count code points with `.EnumerateRunes()` when the body has any.

### Traps around that recipe

Each was run in pwsh 7.7.0 or read from `gh api --help` / `gh help api` (gh 2.98.0), checked 2026-11-26.

- **Field flag that does not read a file**
  - Trigger: `gh api <endpoint> -f body=@note.md`.
  - Wrong: `-f/--raw-field` adds a "static string" parameter, so the request carries the text `@note.md`, not the file's content.
  - Right: `-F body=@note.md`. Only `-F/--field` treats a leading `@` as a file to read (`@-` reads stdin). Read the stored body back, as in step 3. The help text was read; no request was sent to prove the literal.
- **Array or hashtable as the body argument**
  - Trigger: `$lines = @('line 1','line 2'); gh issue comment N --body $lines`, or a hashtable in the same place.
  - Wrong: pwsh passes each array element as its own argument (`--body`, `line 1`, `line 2`), so the body is only the first line and the rest becomes stray arguments; a hashtable arrives as the text `System.Collections.Hashtable`.
  - Right: write the text to a file and pass `--body-file <f>`, as in step 1.
- **Integer keys in an ordered hashtable**
  - Trigger: `$h = [ordered]@{1='a'; 2='b'}` then `$h[1]`.
  - Wrong: `$h[1]` indexes by position and returns `b`. With keys 5 and 9, `$h[1]` returns the value of 9.
  - Right: string keys (`@{'1'='a'}` then `$h['1']`), or `$h.Item([object]1)`, which looks up the key and returns `a`.
- **Variable names ignore case**
  - Trigger: a script that sets `$Body` for the title text and `$body` for the comment text.
  - Wrong: they are one variable; after `$Body = 'upper'; $body = 'lower'`, both read `lower`, so the first value is lost without an error.
  - Right: give each value a name that differs by more than case (`$titleText`, `$commentText`).

---

## Operations that do NOT translate

| Unix idiom | Why it fails on Windows shells | Do instead |
|---|---|---|
| `2>/dev/null` | PowerShell resolves it to `\dev\null` on the current drive: it writes a real file if that folder exists and throws `DirectoryNotFoundException` if not | `2>$null` (PowerShell), `NUL` (cmd) |
| `chmod` / `chown` | No POSIX permission model | `icacls` only if ACLs are genuinely required |
| `if [ -f x ]` | Not PowerShell syntax — parse error | `if (Test-Path x)` |
| `for x in *` | Not PowerShell syntax — parse error | `foreach ($x in Get-ChildItem)` |
| `` `cmd` `` substitution | Backtick is PowerShell's *escape* character | `$(cmd)` |
| `ln -s` without elevation | Requires admin or Developer Mode | Enable Developer Mode, or use a junction |
| `head` / `tail` / `which` / `wc` | Do not exist as PowerShell cmdlets | See the tables above |
| `sudo` | No equivalent | Launch an elevated shell explicitly |

---

## Scheduled tasks that run PowerShell 7

- **Trigger:** registering a Windows scheduled task whose action runs `pwsh`.
- **Wrong move:** `-Execute 'pwsh.exe'`. Task Scheduler does not inherit the user's `PATH`, so the first run ends with `LastTaskResult` 2147942402 (0x80070002, file not found). The other obvious fix, `(Get-Command pwsh.exe).Source`, resolves a Store install to a path under `C:\Program Files\WindowsApps\` whose folder name carries the package version, and the task breaks on the next PowerShell update.
- **Right move:** use the stable app-execution alias, `%LOCALAPPDATA%\Microsoft\WindowsApps\pwsh.exe`, as the `-Execute` value (expand the variable to the user's real path when registering). Measured 2026-09-18: a task registered this way returned 0.
- **Also:** right after `Start-ScheduledTask`, `LastTaskResult` 267009 (0x41301) means "still running", not a failure. Poll until it changes, with a timeout, then read the final value.
- **Detect:** `(Get-ScheduledTaskInfo -TaskName <name>).LastTaskResult` is 2147942402, or the action's executable has no directory part or sits under a versioned `WindowsApps` folder.

---

## Choosing quickly

```text
Is it one short command with no tricky quoting?      -> run it directly
Does it loop over literal paths and only read?       -> PowerShell: foreach ($f in 'a','b') { Get-Content $f } (the guard passes it)
Does it need a loop that writes, a conditional, or JSON? -> write a .py file
Is it Windows host administration?                   -> PowerShell (.ps1 if non-trivial)
Is it heavy log/pipeline I/O?                        -> PowerShell or a .py file, never Git Bash
Does the payload contain both quote styles?          -> write a file; there is no portable inline form
Will you run it more than twice?                     -> write a file
```

## Integrity labels

- A folder with an explicit Low mandatory integrity label makes every `.exe` under it start at LOW, because Windows takes the lower of the parent's level and the file's label: a `.venv\Scripts\python.exe` there cannot write `.git`, `%TEMP%` or the checkout (`No usable temporary directory found`, PermissionError 13) while `gh` and a system Python outside it work. `icacls` prints the label in the system language (pt-BR: `Rótulo Obrigatório\Nível Obrigatório Baixo`), so search its output for `(NW)`, never for `Mandatory`. Removing a stray label is a security-descriptor change: it needs the owner's order.
