import subprocess

def get_wireless_interfaces() -> list:
    """Lista interfaces wireless compatíveis."""
    cmd = ["airmon-ng"]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        return proc.stdout.splitlines()
    except Exception as e:
        return [str(e)]
