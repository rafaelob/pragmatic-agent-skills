#!/usr/bin/env python3
"""
Start one or more servers, wait for them to be ready, run a command, then clean up.

Usage:
    # Single server
    python scripts/with_server.py --server "npm run dev" --port 5173 -- python automation.py
    python scripts/with_server.py --server "npm start" --port 3000 -- python test.py

    # Multiple servers
    python scripts/with_server.py \
      --server "cd backend && python server.py" --port 3000 \
      --server "cd frontend && npm run dev" --port 5173 \
      -- python test.py

Exit codes: 3 when a --port already accepts connections (nothing is started),
4 when a server exits with a nonzero code before it is ready (a launcher that
detaches the server and exits 0 is still waited on), otherwise the command's own
status (1 for bad arguments or a readiness timeout). A daemon that a launcher
detached is not stopped by this script.
"""

import argparse
import os
import signal
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request

EXIT_PORT_IN_USE = 3
EXIT_SERVER_EXITED = 4


def is_port_open(port):
    """True when something already accepts connections on the port."""
    try:
        with socket.create_connection(('localhost', port), timeout=1):
            return True
    except OSError:
        return False


def exited_with_failure(process):
    """True when the spawned process has exited with a nonzero code.

    Exit 0 is not a failure: a launcher such as `docker compose up -d` may detach the
    server and exit, and the port was free before it ran, so whoever answers is ours.
    """
    code = process.poll() if process is not None else None
    return code is not None and code != 0


def is_server_ready(port, timeout=30, process=None):
    """Wait for server to be ready by polling the port; give up when `process` fails."""
    start_time = time.time()
    while time.time() - start_time < timeout:
        if exited_with_failure(process):
            return False
        if is_port_open(port):
            return True
        time.sleep(0.5)
    return False


def is_http_ready(url, timeout=30, process=None):
    """Wait until an HTTP endpoint returns any non-5xx response; give up when `process` fails."""
    start_time = time.time()
    while time.time() - start_time < timeout:
        if exited_with_failure(process):
            return False
        try:
            with urllib.request.urlopen(url, timeout=2) as response:
                if response.status < 500:
                    return True
        except urllib.error.HTTPError as error:
            if error.code < 500:
                return True
        except (OSError, urllib.error.URLError):
            pass
        time.sleep(0.5)
    return False


def stop_process_tree(process):
    """Stop the spawned shell and all server children."""
    if process.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/PID", str(process.pid), "/T", "/F"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
    else:
        os.killpg(process.pid, signal.SIGTERM)
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait()


def main():
    parser = argparse.ArgumentParser(description='Run command with one or more servers')
    parser.add_argument('--server', action='append', dest='servers', required=True, help='Server command (can be repeated)')
    parser.add_argument('--port', action='append', dest='ports', type=int, required=True, help='Port for each server (must match --server count)')
    parser.add_argument('--health-url', action='append', dest='health_urls', help='HTTP readiness URL for each server; repeat in server order')
    parser.add_argument('--timeout', type=int, default=30, help='Timeout in seconds per server (default: 30)')
    parser.add_argument('command', nargs=argparse.REMAINDER, help='Command to run after server(s) ready')

    args = parser.parse_args()

    # Remove the '--' separator if present
    if args.command and args.command[0] == '--':
        args.command = args.command[1:]

    if not args.command:
        print("Error: No command specified to run")
        sys.exit(1)

    # Parse server configurations
    if len(args.servers) != len(args.ports):
        print("Error: Number of --server and --port arguments must match")
        sys.exit(1)
    if args.health_urls and len(args.health_urls) != len(args.servers):
        print("Error: Repeat --health-url once per --server, or omit it")
        sys.exit(1)

    servers = []
    health_urls = args.health_urls or [None] * len(args.servers)
    for cmd, port, health_url in zip(args.servers, args.ports, health_urls):
        servers.append({'cmd': cmd, 'port': port, 'health_url': health_url})

    # A port that already accepts connections would pass the readiness check even if
    # the server we start dies, so the check would run against someone else's server.
    for server in servers:
        if is_port_open(server['port']):
            print(
                f"Error: port {server['port']} is already accepting connections; "
                "stop the other server or pick another --port"
            )
            sys.exit(EXIT_PORT_IN_USE)

    server_processes = []

    try:
        # Start all servers
        for i, server in enumerate(servers):
            print(f"Starting server {i+1}/{len(servers)}: {server['cmd']}")

            # Use shell=True to support commands with cd and &&
            process = subprocess.Popen(
                server['cmd'],
                shell=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=(os.name != "nt"),
                creationflags=(subprocess.CREATE_NEW_PROCESS_GROUP if os.name == "nt" else 0),
            )
            server_processes.append(process)

            # Wait for this server to be ready
            print(f"Waiting for server on port {server['port']}...")
            ready = (
                is_http_ready(server['health_url'], timeout=args.timeout, process=process)
                if server['health_url']
                else is_server_ready(server['port'], timeout=args.timeout, process=process)
            )
            if not ready and exited_with_failure(process):
                print(
                    f"Error: server {i+1} ({server['cmd']}) exited with code {process.returncode} "
                    f"before it was ready on port {server['port']}"
                )
                sys.exit(EXIT_SERVER_EXITED)
            if not ready:
                target = server['health_url'] or f"port {server['port']}"
                raise RuntimeError(f"Server failed readiness check at {target} within {args.timeout}s")

            print(f"Server ready on port {server['port']}")

        print(f"\nAll {len(servers)} server(s) ready")

        # Run the command
        print(f"Running: {' '.join(args.command)}\n")
        result = subprocess.run(args.command)
        sys.exit(result.returncode)

    finally:
        # Clean up all servers
        print(f"\nStopping {len(server_processes)} server(s)...")
        for i, process in enumerate(server_processes):
            stop_process_tree(process)
            print(f"Server {i+1} stopped")
        print("All servers stopped")


if __name__ == '__main__':
    main()
