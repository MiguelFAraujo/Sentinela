import os
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from app.scanner import smart_audit, get_local_ip
from app.engines.vulnerability import run_nuclei_scan
from app.engines.wireless import get_wireless_interfaces
from app.engines.forensics import analyze_file_binary
from app.engines.auto_heal import full_machine_audit, auto_repair_all
from app.config import VERSION

web_app = FastAPI(title="Sentinela Ultimate Machine Doctor & EDR")

HTML_DASH = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>🩺 Sentinela — Machine Doctor & AutoHeal EDR</title>
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;800&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg: #06080e;
      --card: #0d1322;
      --card-border: #1a233a;
      --primary: #10b981;
      --accent: #38bdf8;
      --purple: #a855f7;
      --orange: #f97316;
      --red: #f43f5e;
      --text: #f8fafc;
      --text-muted: #94a3b8;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      background: var(--bg);
      color: var(--text);
      font-family: 'Inter', sans-serif;
      padding: 20px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }
    header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 1px solid var(--card-border);
      padding-bottom: 14px;
    }
    .brand {
      display: flex;
      align-items: center;
      gap: 12px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 20px;
      font-weight: 800;
      color: var(--primary);
    }
    .badge {
      background: rgba(56, 189, 248, 0.15);
      color: var(--accent);
      border: 1px solid var(--accent);
      padding: 3px 10px;
      border-radius: 999px;
      font-size: 11px;
      font-weight: 700;
    }
    .doctor-panel {
      background: linear-gradient(135deg, rgba(16,185,129,0.1) 0%, rgba(13,19,34,1) 100%);
      border: 1px solid var(--primary);
      border-radius: 12px;
      padding: 20px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }
    .doctor-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .btn {
      background: var(--primary);
      color: #000;
      font-weight: 700;
      border: none;
      padding: 10px 18px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 13px;
      transition: all 0.2s;
    }
    .btn:hover { opacity: 0.9; transform: translateY(-1px); }
    .btn-heal {
      background: var(--orange);
      color: #fff;
    }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 14px;
    }
    .card {
      background: var(--card);
      border: 1px solid var(--card-border);
      border-radius: 10px;
      padding: 16px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    pre {
      background: #020617;
      border: 1px solid var(--card-border);
      padding: 12px;
      border-radius: 6px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 11px;
      color: var(--text-muted);
      max-height: 220px;
      overflow-y: auto;
      white-space: pre-wrap;
    }
  </style>
</head>
<body>
  <header>
    <div class="brand">
      <span>🩺 SENTINELA MACHINE DOCTOR</span>
      <span class="badge">AUTODETECT & AUTOHEAL NATIVE</span>
    </div>
    <div style="font-family: 'JetBrains Mono', monospace; font-size: 12px; color: var(--accent);">
      AUTOCURA DE DRIVERS • DEPENDÊNCIAS • HARDWARE
    </div>
  </header>

  <!-- Painel do Doctor Autodetect -->
  <div class="doctor-panel">
    <div class="doctor-header">
      <div>
        <h2 style="font-size: 16px; font-weight: 700; font-family: 'JetBrains Mono', monospace;">🔍 Scanner de Saúde da Máquina</h2>
        <p style="font-size: 12px; color: var(--text-muted); margin-top: 4px;">Varre drivers, kernel dmesg, falhas no systemd e pacotes quebrados no hardware onde estiver instalado.</p>
      </div>
      <div style="display: flex; gap: 10px;">
        <button class="btn" onclick="runDoctorScan()">⚡ Diagnosticar Equipamento</button>
        <button class="btn btn-heal" onclick="runAutoHeal()">🛠️ Executar Autocura Geral</button>
      </div>
    </div>
    <pre id="out-doctor">Clique em "Diagnosticar Equipamento" para escanear a máquina física e componentes...</pre>
  </div>

  <!-- Outros Módulos do Arsenal -->
  <div class="grid">
    <div class="card">
      <div style="display: flex; justify-content: space-between; align-items: center; font-family: 'JetBrains Mono', monospace; font-size: 13px; font-weight: 700; color: var(--primary);">
        <span>Processos & Portas (EDR)</span>
        <button class="btn" style="padding: 6px 10px; font-size: 11px;" onclick="runEDR()">Scan</button>
      </div>
      <pre id="out-edr">Aguardando...</pre>
    </div>

    <div class="card">
      <div style="display: flex; justify-content: space-between; align-items: center; font-family: 'JetBrains Mono', monospace; font-size: 13px; font-weight: 700; color: var(--purple);">
        <span>Wireless & Espectro RF</span>
        <button class="btn" style="padding: 6px 10px; font-size: 11px; background: var(--purple); color: #fff;" onclick="runWireless()">Listar</button>
      </div>
      <pre id="out-wireless">Aguardando...</pre>
    </div>
  </div>

  <script>
    async function runDoctorScan() {
      const out = document.getElementById('out-doctor');
      out.textContent = '⏳ Diagnosticando barramento PCI, drivers de vídeo/rede, firmware e estado dos serviços...';
      try {
        const res = await fetch('/api/doctor/diagnose');
        const data = await res.json();
        out.textContent = JSON.stringify(data, null, 2);
      } catch (e) { out.textContent = 'Erro: ' + e; }
    }

    async function runAutoHeal() {
      const out = document.getElementById('out-doctor');
      out.textContent = '⏳ Executando protocolo de autocura: reparo de pacotes apt/dpkg, download de firmwares e reativação de serviços...';
      try {
        const res = await fetch('/api/doctor/heal', { method: 'POST' });
        const data = await res.json();
        out.textContent = '✅ AÇÕES DE AUTOCURA EXECUTADAS:\\n' + data.actions.join('\\n');
      } catch (e) { out.textContent = 'Erro: ' + e; }
    }

    async function runEDR() {
      const out = document.getElementById('out-edr');
      out.textContent = '⏳ Escaneando portas e processos...';
      try {
        const res = await fetch('/api/scan-now');
        const data = await res.json();
        out.textContent = data.result;
      } catch (e) { out.textContent = 'Erro: ' + e; }
    }

    async function runWireless() {
      const out = document.getElementById('out-wireless');
      out.textContent = '⏳ Consultando rádio Wi-Fi...';
      try {
        const res = await fetch('/api/wireless');
        const data = await res.json();
        out.textContent = data.interfaces.join('\\n');
      } catch (e) { out.textContent = 'Erro: ' + e; }
    }

    // Auto-run scan inicial
    runDoctorScan();
  </script>
</body>
</html>
"""

@web_app.get("/", response_class=HTMLResponse)
def index():
    return HTML_DASH

@web_app.get("/api/doctor/diagnose")
def api_diagnose():
    return full_machine_audit()

@web_app.post("/api/doctor/heal")
def api_heal():
    diag = full_machine_audit()
    actions = auto_repair_all(diag["issues"])
    return {"actions": actions}

@web_app.get("/api/scan-now")
def api_scan():
    ip = get_local_ip()
    data = smart_audit(ip)
    return {"ip": ip, "result": data}

@web_app.get("/api/wireless")
def api_wireless():
    return {"interfaces": get_wireless_interfaces()}
