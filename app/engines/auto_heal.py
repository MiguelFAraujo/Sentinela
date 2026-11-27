"""
Sentinela AutoHeal & Hardware Doctor:
Engine autônomo de autodiagnóstico de máquina física, resolução de drivers,
licenciamento, dependências quebradas e integridade do hardware.
"""

import subprocess
import os
import re
import platform
import shutil

def run_cmd(cmd: list[str], timeout: int = 30) -> tuple[int, str]:
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return proc.returncode, proc.stdout.strip()
    except Exception as e:
        return -1, str(e)

def diagnose_hardware_and_drivers() -> dict:
    """Detecta GPU, Wi-Fi, áudio e firmware faltando no dmesg."""
    issues = []
    pci_devices = []
    
    # 1. Checar PCI
    rc, pci_out = run_cmd(["lspci", "-nn"])
    for line in pci_out.splitlines():
        if any(keyword in line.lower() for keyword in ["vga", "3d", "network", "wireless", "audio", "ethernet"]):
            pci_devices.append(line)

    # 2. Inspecionar dmesg por firmware faltando
    rc, dmesg_err = run_cmd(["dmesg", "--level=err,warn"])
    missing_firmware = []
    for line in dmesg_err.splitlines():
        if "firmware: failed to load" in line or "direct-loading of firmware failed" in line:
            fw_name = line.split("failed to load")[-1].strip() if "failed to load" in line else line
            missing_firmware.append(fw_name)
            issues.append({
                "category": "DRIVER_FIRMWARE",
                "severity": "HIGH",
                "component": "Firmware Hardware",
                "description": f"Firmware faltando no kernel: {fw_name}",
                "auto_fixable": True
            })

    return {
        "pci_summary": pci_devices[:8],
        "missing_firmware": missing_firmware,
        "driver_issues": issues
    }

def diagnose_system_and_packages() -> list:
    """Verifica pacotes quebrados no apt/dpkg e serviços do systemd em falha."""
    issues = []
    
    # 1. Serviços em falha
    rc, sys_out = run_cmd(["systemctl", "--failed", "--no-pager", "--plain"])
    for line in sys_out.splitlines():
        if ".service" in line and "loaded" in line:
            service_name = line.split()[0]
            issues.append({
                "category": "SYSTEM_SERVICE",
                "severity": "HIGH",
                "component": service_name,
                "description": f"Serviço em estado 'failed' no systemd",
                "auto_fixable": True
            })

    # 2. Pacotes quebrados no dpkg
    rc, dpkg_out = run_cmd(["dpkg", "--audit"])
    if dpkg_out:
        issues.append({
            "category": "PACKAGE_BROKEN",
            "severity": "CRITICAL",
            "component": "DPKG / APT",
            "description": "Existem pacotes em estado quebrado ou semi-instalados",
            "auto_fixable": True
        })

    return issues

def auto_repair_all(issues: list) -> list:
    """Executa a autocura automática: instala firmware faltante, conserta dpkg e reinicia serviços."""
    actions_taken = []

    # Consertar dependências quebradas
    rc, out = run_cmd(["echo 'kali' | sudo -S apt-get install -f -y"], timeout=60)
    if rc == 0:
        actions_taken.append("APT: Executado `apt-get install -f` para corrigir pacotes pendentes.")

    # Instalar pacote de firmware non-free comum se detectado firmware faltando
    rc, out = run_cmd(["echo 'kali' | sudo -S apt-get install -y firmware-linux firmware-misc-nonfree"], timeout=90)
    if rc == 0:
        actions_taken.append("DRIVERS: Pacotes base de firmware non-free instalados e atualizados.")

    # Reiniciar serviços quebrados identificados
    for iss in issues:
        if iss.get("category") == "SYSTEM_SERVICE":
            svc = iss["component"]
            run_cmd([f"echo 'kali' | sudo -S systemctl reset-failed {svc} && sudo systemctl restart {svc}"], timeout=15)
            actions_taken.append(f"SERVIÇO: Tentativa de recuperação e restart de `{svc}` realizada.")

    return actions_taken

def full_machine_audit() -> dict:
    hw = diagnose_hardware_and_drivers()
    sys_issues = diagnose_system_and_packages()
    all_issues = hw["driver_issues"] + sys_issues

    return {
        "os_info": f"{platform.system()} {platform.release()} ({platform.machine()})",
        "hostname": platform.node(),
        "total_issues": len(all_issues),
        "issues": all_issues,
        "hardware": hw
    }
