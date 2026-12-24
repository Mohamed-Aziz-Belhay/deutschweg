"""Starts DeutschWeg on this computer. Only Python 3.11+ is needed (the web pages are already built).

    python run.py            -> http://localhost:8000
    python run.py --phone    -> also reachable from a phone on the same Wi-Fi
"""
import os
import secrets
import socket
import subprocess
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).parent / "backend"
VENV = ROOT / ".venv"
PYTHON = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")

if sys.version_info < (3, 11):
    sys.exit("Python 3.11 or newer is required.")
if not PYTHON.exists():
    print("First start: installing (needs internet)...")
    venv.create(VENV, with_pip=True)
subprocess.check_call([str(PYTHON), "-m", "pip", "install", "-q", "-r", str(ROOT / "requirements.txt")])

env_file = ROOT / ".env"
if not env_file.exists():
    text = (ROOT / ".env.example").read_text(encoding="utf-8")
    text = text.replace("SECRET_KEY=change-me-to-a-long-random-string-of-32-chars-or-more", f"SECRET_KEY={secrets.token_hex(32)}")
    text = text.replace("SHOW_RESET_LINK=", "SHOW_RESET_LINK=1")
    env_file.write_text(text, encoding="utf-8")

phone = "--phone" in sys.argv
print("Open http://localhost:8000")
if phone:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect(("192.0.2.1", 80))  # no packet is sent: only picks the local address
            print(f"On your phone (same Wi-Fi): http://{s.getsockname()[0]}:8000")
        except OSError:
            print("No network found for the phone.")
try:
    subprocess.call([str(PYTHON), "-m", "uvicorn", "app.main:app", "--env-file", ".env",
                     "--host", "0.0.0.0" if phone else "127.0.0.1", "--port", "8000"], cwd=ROOT)
except KeyboardInterrupt:
    pass
