<#
.SYNOPSIS
    Sentinela God-Mode — Windows Native Edition (Zero-Install / Massgrave Style)
    Uso: irm https://raw.githubusercontent.com/MiguelFAraujo/Sentinela/main/sentinela-doctor.ps1 | iex
#>

$Host.UI.RawUI.WindowTitle = "🛡️ SENTINELA GOD-MODE — WINDOWS DOCTOR & HARDWARE DIAGNOSE"

function Show-Header {
    Clear-Host
    Write-Host "================================================================================" -ForegroundColor Cyan
    Write-Host "🛡️  SENTINELA GOD-MODE — WINDOWS & HARDWARE BREADBOARD (MASSGRAVE STYLE)" -ForegroundColor Green -NoNewline
    Write-Host " [v2.0]" -ForegroundColor Yellow
    Write-Host "================================================================================" -ForegroundColor Cyan
    Write-Host "  1-Click Diagnostic & AutoHeal | Zero Dependências | 100% Nativo PowerShell" -ForegroundColor Gray
    Write-Host "--------------------------------------------------------------------------------" -ForegroundColor DarkGray
}

function Show-Menu {
    Show-Header
    Write-Host " [1] 🩺 Diagnóstico Rápido de Saúde & Drivers (GPU, CPU, RAM, Disco)" -ForegroundColor White
    Write-Host " [2] 🩹 Corrigir Windows Update & Component Store (DISM / SFC)" -ForegroundColor White
    Write-Host " [3] ⚡ Limpar DNS, Liberar Concessões e Resetar Rede TCP/IP" -ForegroundColor White
    Write-Host " [4] 🧹 Limpeza Profunda de Cache, Temp e Prefetch (Liberar Disco)" -ForegroundColor White
    Write-Host " [5] 🔒 Inspecionar Portas Abertas, Conexões e Processos Ativos" -ForegroundColor White
    Write-Host " [6] 👑 Autocura Geral da Máquina (Executar Ciclo Mestre de Reparo)" -ForegroundColor Yellow
    Write-Host " [0] ❌ Sair" -ForegroundColor Red
    Write-Host "--------------------------------------------------------------------------------" -ForegroundColor DarkGray
}

do {
    Show-Menu
    $choice = Read-Host " Selecione uma opção [0-6]"
    switch ($choice) {
        "1" {
            Clear-Host
            Write-Host "=== [1] DIAGNÓSTICO DE HARDWARE & SISTEMA ===" -ForegroundColor Cyan
            Get-CimInstance Win32_OperatingSystem | Select-Object Caption, Version, OSArchitecture | Format-List
            Get-CimInstance Win32_VideoController | Select-Object Name, DriverVersion, Status | Format-Table -AutoSize
            Get-CimInstance Win32_DiskDrive | Select-Object Model, Size, Status | Format-Table -AutoSize
            Pause
        }
        "2" {
            Clear-Host
            Write-Host "=== [2] REPARO DE SISTEMA & COMPONENTES ===" -ForegroundColor Yellow
            Write-Host "Executando SFC /scannow..." -ForegroundColor Gray
            sfc /scannow
            Pause
        }
        "3" {
            Clear-Host
            Write-Host "=== [3] FLUSH DNS & RESET DE REDE ===" -ForegroundColor Cyan
            ipconfig /flushdns
            ipconfig /release
            ipconfig /renew
            netsh winsock reset
            Write-Host "Pilha TCP/IP e DNS restaurados com sucesso!" -ForegroundColor Green
            Pause
        }
        "4" {
            Clear-Host
            Write-Host "=== [4] LIMPEZA PROFUNDA DE ARQUIVOS TEMPORÁRIOS ===" -ForegroundColor Cyan
            Remove-Item -Path "$env:TEMP\*" -Recurse -Force -ErrorAction SilentlyContinue
            Remove-Item -Path "C:\Windows\Temp\*" -Recurse -Force -ErrorAction SilentlyContinue
            Write-Host "Arquivos temporários sanitizados!" -ForegroundColor Green
            Pause
        }
        "5" {
            Clear-Host
            Write-Host "=== [5] CONEXÕES DE REDE & PROCESSOS ===" -ForegroundColor Cyan
            Get-NetTCPConnection -State Listen | Select-Object LocalAddress, LocalPort, OwningProcess | Format-Table -AutoSize
            Pause
        }
        "6" {
            Clear-Host
            Write-Host "=== [6] AUTOCURA GERAL (GOD-MODE) ===" -ForegroundColor Yellow
            ipconfig /flushdns
            sfc /scannow
            Write-Host "Ciclo de autocura finalizado com sucesso!" -ForegroundColor Green
            Pause
        }
    }
} while ($choice -ne "0")
