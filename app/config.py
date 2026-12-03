"""Sentinela — Centralized configuration."""

import os
import platform
from pathlib import Path

# ── AI Model ──────────────────────────────────────────────────
MODEL: str = os.getenv("MODELO", "llama3.2")
OLLAMA_HOST: str = os.getenv("OLLAMA_HOST", "http://localhost:11434")

# Ensure full API URL
OLLAMA_API_URL: str = (
    OLLAMA_HOST
    if OLLAMA_HOST.endswith("/api/generate")
    else f"{OLLAMA_HOST}/api/generate"
)

# ── Scanner ───────────────────────────────────────────────────
_IS_DOCKER = Path("/.dockerenv").exists()


def resolve_nmap_path(is_docker: bool, system: str) -> list[str]:
    """Return platform-appropriate Nmap executable candidates."""
    if is_docker or system != "Windows":
        return ["nmap"]
    return [
        r"C:\Program Files (x86)\Nmap\nmap.exe",
        r"C:\Program Files\Nmap\nmap.exe",
        "nmap",
    ]


NMAP_PATH: list[str] = resolve_nmap_path(_IS_DOCKER, platform.system())

# ── Server ────────────────────────────────────────────────────
HOST: str = os.getenv("SENTINELA_HOST", "0.0.0.0")
PORT: int = int(os.getenv("SENTINELA_PORT", "3333"))
VERSION: str = "3.1.1"
