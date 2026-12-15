"""with_server.py must never run a check against a server it did not start."""

from __future__ import annotations

import socket
import subprocess
import sys
import time
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "with_server.py"

FAKE_SERVER = """\
import socket, sys, time
from pathlib import Path

port, heartbeat, delay = int(sys.argv[1]), Path(sys.argv[2]), float(sys.argv[3])
stop = heartbeat.with_name("stop")
time.sleep(delay)
listener = socket.create_server(("127.0.0.1", port))
for _ in range(600):
    if stop.exists():
        break
    heartbeat.write_text(str(time.time()))
    time.sleep(0.1)
"""

# Starts the listener detached from this process and exits 0, like `docker compose up -d`.
DETACHING_LAUNCHER = """\
import os, subprocess, sys

detach = (
    {"creationflags": subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP}
    if os.name == "nt"
    else {"start_new_session": True}
)
subprocess.Popen(
    [sys.executable, *sys.argv[1:]],
    stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **detach,
)
"""


def free_port() -> int:
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


def run_helper(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-X", "utf8", str(SCRIPT), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=60,
        check=False,
    )


def python_cmd(code: str) -> str:
    return f'"{sys.executable}" -c "{code}"'


def fake_server_cmd(tmp_path: Path, port: int, heartbeat: Path, launcher: bool = False) -> str:
    script = tmp_path / "fake_server.py"
    script.write_text(FAKE_SERVER, encoding="utf-8")
    # A detached listener binds well after its launcher has exited, as a daemon does.
    server = f'"{script}" {port} "{heartbeat}" {2 if launcher else 0}'
    if not launcher:
        return f'"{sys.executable}" {server}'
    detaching = tmp_path / "launcher.py"
    detaching.write_text(DETACHING_LAUNCHER, encoding="utf-8")
    return f'"{sys.executable}" "{detaching}" {server}'


def wait_until_closed(port: int) -> None:
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        try:
            socket.create_connection(("127.0.0.1", port), timeout=0.5).close()
        except OSError:
            return
        time.sleep(0.2)


def test_refuses_an_occupied_port_without_spawning_or_running(tmp_path: Path) -> None:
    server_marker = tmp_path / "server-started"
    command_marker = tmp_path / "command-ran"
    with socket.socket() as other_instance:
        other_instance.bind(("127.0.0.1", 0))
        other_instance.listen()
        port = other_instance.getsockname()[1]

        result = run_helper(
            "--server", python_cmd(f"open(r'{server_marker}', 'w').close()"),
            "--port", str(port),
            "--timeout", "5",
            "--", sys.executable, "-c", f"open(r'{command_marker}', 'w').close()",
        )

    output = result.stdout + result.stderr
    assert result.returncode == 3
    assert f"port {port}" in output
    assert "already accepting connections" in output
    assert not server_marker.exists()
    assert not command_marker.exists()


def test_aborts_as_soon_as_the_server_exits_before_ready(tmp_path: Path) -> None:
    command_marker = tmp_path / "command-ran"

    started = time.monotonic()
    result = run_helper(
        "--server", python_cmd("import sys; sys.exit(7)"),
        "--port", str(free_port()),
        "--timeout", "30",
        "--", sys.executable, "-c", f"open(r'{command_marker}', 'w').close()",
    )
    elapsed = time.monotonic() - started

    output = result.stdout + result.stderr
    assert result.returncode == 4
    assert "exited with code 7" in output
    assert elapsed < 20
    assert not command_marker.exists()


def test_a_dead_second_server_stops_the_first_one(tmp_path: Path) -> None:
    heartbeat = tmp_path / "heartbeat"
    first_port = free_port()

    result = run_helper(
        "--server", fake_server_cmd(tmp_path, first_port, heartbeat),
        "--port", str(first_port),
        "--server", python_cmd("import sys; sys.exit(9)"),
        "--port", str(free_port()),
        "--timeout", "30",
        "--", sys.executable, "-c", "pass",
    )

    assert result.returncode == 4
    assert heartbeat.exists(), "the first server never started"
    last_beat = heartbeat.read_text()
    time.sleep(0.5)
    assert heartbeat.read_text() == last_beat, "the first server is still running"


def test_runs_the_command_and_returns_its_status_once_the_server_is_ready(tmp_path: Path) -> None:
    port = free_port()

    result = run_helper(
        "--server", fake_server_cmd(tmp_path, port, tmp_path / "heartbeat"),
        "--port", str(port),
        "--timeout", "30",
        "--", sys.executable, "-c", "import sys; sys.exit(5)",
    )

    assert result.returncode == 5
    assert f"Server ready on port {port}" in result.stdout


def test_a_launcher_that_detaches_the_server_and_exits_zero_is_waited_on(tmp_path: Path) -> None:
    port = free_port()
    heartbeat = tmp_path / "heartbeat"

    try:
        result = run_helper(
            "--server", fake_server_cmd(tmp_path, port, heartbeat, launcher=True),
            "--port", str(port),
            "--timeout", "30",
            "--", sys.executable, "-c", "import sys; sys.exit(6)",
        )
    finally:
        # The helper cannot stop a daemon its launcher detached; the test owns that process.
        (tmp_path / "stop").write_text("", encoding="utf-8")
        wait_until_closed(port)

    assert result.returncode == 6
    assert f"Server ready on port {port}" in result.stdout
