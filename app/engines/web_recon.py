import subprocess

def run_quick_nikto(target: str) -> dict:
    """Executa auditoria web com Nikto."""
    cmd = ["nikto", "-h", target, "-Tuning", "1,2,3", "-timeout", "10", "-Format", "json"]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return {"status": "success", "raw_output": proc.stdout[:3000]}
    except Exception as e:
        return {"status": "error", "message": str(e)}
