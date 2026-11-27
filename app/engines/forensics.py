import subprocess

def analyze_file_binary(file_path: str) -> dict:
    """Executa análise de assinaturas e strings em binários via binwalk."""
    cmd = ["binwalk", "-B", file_path]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return {"status": "success", "analysis": proc.stdout}
    except Exception as e:
        return {"status": "error", "message": str(e)}
