"""Offline contracts for platform-specific scanner configuration."""

from app.config import resolve_nmap_path


def test_linux_and_macos_use_path_lookup():
    assert resolve_nmap_path(False, "Linux") == ["nmap"]
    assert resolve_nmap_path(False, "Darwin") == ["nmap"]


def test_container_uses_path_lookup_even_on_windows_host():
    assert resolve_nmap_path(True, "Windows") == ["nmap"]


def test_windows_checks_both_standard_locations_then_path():
    candidates = resolve_nmap_path(False, "Windows")
    assert candidates == [
        r"C:\Program Files (x86)\Nmap\nmap.exe",
        r"C:\Program Files\Nmap\nmap.exe",
        "nmap",
    ]
