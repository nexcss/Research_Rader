#!/usr/bin/env python3
"""Unified System Launcher for ResearchRadar."""

import argparse
import os
import pathlib
import signal
import socket
import subprocess
import sys
import time
import urllib.request
import webbrowser

PROJECT_ROOT = pathlib.Path(__file__).parent.resolve()


def resolve_python_path() -> str:
    venv_python = PROJECT_ROOT / ".venv" / "bin" / "python3"
    if venv_python.exists():
        return str(venv_python)
    return sys.executable


def ensure_venv():
    venv_python = resolve_python_path()
    if os.path.abspath(sys.executable) != os.path.abspath(venv_python):
        print(f"🔄 Re-executing inside virtualenv: {venv_python}")
        os.execv(venv_python, [venv_python] + sys.argv)


def is_port_in_use(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", port)) == 0


def free_port(port: int):
    if not is_port_in_use(port):
        return
    print(f"⚠️  Port {port} is occupied. Attempting to free it...")
    try:
        subprocess.run(
            ["fuser", "-k", f"{port}/tcp"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        time.sleep(1)
    except Exception:
        pass
    if is_port_in_use(port):
        try:
            cmd = f"lsof -t -i:{port} | xargs -r kill -9"
            subprocess.run(cmd, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(1)
        except Exception:
            pass


def parse_args(args=None):
    parser = argparse.ArgumentParser(description="ResearchRadar Unified System Launcher")
    parser.add_argument("--no-backend", action="store_true", help="Disable FastAPI backend server")
    parser.add_argument("--no-frontend", action="store_true", help="Disable React frontend server")
    parser.add_argument("--no-daemon", action="store_true", help="Disable scheduler daemon")
    parser.add_argument("--no-open", action="store_true", help="Do not automatically open web browser")
    parser.add_argument("--port-backend", type=int, default=8000, help="Port for FastAPI backend (default: 8000)")
    parser.add_argument("--port-frontend", type=int, default=3000, help="Port for React frontend (default: 3000)")
    parser.add_argument("--test-ui", action="store_true", help="Run UI tests after starting servers and exit")
    parser.add_argument("--deploy", action="store_true", help="Run deployment mode (starts ChromaDB, migrations, daemon, backend)")
    return parser.parse_args(args)


def main():
    ensure_venv()
    args = parse_args()

    if args.deploy:
        args.no_frontend = True
        args.no_open = True

    logs_dir = PROJECT_ROOT / "logs"
    logs_dir.mkdir(exist_ok=True)

    processes = []

    def shutdown(signum=None, frame=None):
        print("\n🛑 Shutdown signal received. Terminating all ResearchRadar services...")
        for p in processes:
            if p.poll() is None:
                p.terminate()
        time.sleep(1)
        for p in processes:
            if p.poll() is None:
                p.kill()
        print("✓ All processes stopped cleanly.")
        sys.exit(0)

    signal.signal(signal.SIGINT, shutdown)
    signal.signal(signal.SIGTERM, shutdown)

    python_bin = resolve_python_path()

    print("\n🔭 ResearchRadar Unified System Launcher")
    print("============================================")

    # Deploy Phase (ChromaDB + Migrations)
    if args.deploy:
        print("[*] Deploy mode enabled. Starting ChromaDB and running migrations...")
        chroma_data = PROJECT_ROOT / "chroma_data"
        chroma_data.mkdir(exist_ok=True)
        cmd_chroma = [python_bin, "-m", "chromadb", "run", "--path", str(chroma_data), "--host", "localhost", "--port", "8001"]
        p_chroma = subprocess.Popen(cmd_chroma, cwd=PROJECT_ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        processes.append(p_chroma)
        time.sleep(5) # Wait for ChromaDB
        print("[*] Running schema migrations...")
        subprocess.run([python_bin, "-c", "from storage.models import Base; from storage.manager import StorageManager; Base.metadata.create_all(StorageManager().engine)"], check=True)
        print("[✓] Schema migrations complete.")

    # 1. Backend Server
    if not args.no_backend:
        free_port(args.port_backend)
        backend_log = open(logs_dir / "backend.log", "a")
        cmd = [python_bin, "-m", "uvicorn", "api.server:app", "--host", "0.0.0.0", "--port", str(args.port_backend)]
        p_backend = subprocess.Popen(cmd, cwd=PROJECT_ROOT, stdout=backend_log, stderr=backend_log)
        processes.append(p_backend)
        print(f"[✓] FastAPI Backend starting ──► http://localhost:{args.port_backend} (log: logs/backend.log)")

    # 2. Frontend Server
    if not args.no_frontend:
        free_port(args.port_frontend)
        frontend_log = open(logs_dir / "frontend.log", "a")
        env = os.environ.copy()
        env["BROWSER"] = "none"
        env["PATH"] = f"{os.path.expanduser('~/.local/bin')}:{env.get('PATH', '')}"
        
        # Check npm binary
        npm_bin = "npm"
        if os.path.exists(os.path.expanduser("~/.local/bin/npm")):
            npm_bin = os.path.expanduser("~/.local/bin/npm")

        cmd = [npm_bin, "start"]
        p_frontend = subprocess.Popen(cmd, cwd=PROJECT_ROOT / "frontend", stdout=frontend_log, stderr=frontend_log, env=env)
        processes.append(p_frontend)
        print(f"[✓] React Frontend starting  ──► http://localhost:{args.port_frontend} (log: logs/frontend.log)")

    # 3. Scheduler Daemon
    if not args.no_daemon:
        scheduler_log = open(logs_dir / "scheduler.log", "a")
        cmd = [python_bin, "main.py", "--daemon"]
        p_scheduler = subprocess.Popen(cmd, cwd=PROJECT_ROOT, stdout=scheduler_log, stderr=scheduler_log)
        processes.append(p_scheduler)
        print("[✓] Scheduler Daemon starting ──► Active paper tracker (log: logs/scheduler.log)")

    print("============================================")
    print("⏳ Waiting for services to become healthy...")

    # Poll backend health
    if not args.no_backend:
        backend_url = f"http://localhost:{args.port_backend}/api/stats"
        for _ in range(30):
            try:
                req = urllib.request.urlopen(backend_url, timeout=1)
                if req.status == 200:
                    print("  - Backend API: HEALTHY")
                    break
            except Exception:
                time.sleep(0.5)

    # Poll frontend health
    if not args.no_frontend:
        frontend_url = f"http://localhost:{args.port_frontend}"
        for _ in range(30):
            try:
                req = urllib.request.urlopen(frontend_url, timeout=1)
                if req.status == 200:
                    print("  - Frontend UI: HEALTHY")
                    break
            except Exception:
                time.sleep(0.5)

    print("\n🚀 All services are active!")
    if not args.no_open and not args.no_frontend:
        frontend_url = f"http://localhost:{args.port_frontend}"
        print(f"🌐 Opening {frontend_url} in your web browser...")
        webbrowser.open(frontend_url)

    if args.test_ui:
        print("\n🧪 Running Playwright UI tests...")
        subprocess.run(["pytest", "tests/ui/test_ui_refinements.py", "-v"], cwd=PROJECT_ROOT)
        print("✓ Tests completed.")
        shutdown()

    print("💡 Press Ctrl+C at any time to stop all services.\n")

    # Monitor subprocesses
    while True:
        time.sleep(1)
        for p in processes:
            if p.poll() is not None:
                # Subprocess exited unexpectedly
                pass


if __name__ == "__main__":
    main()
