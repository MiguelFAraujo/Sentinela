#!/usr/bin/env bash
# ==============================================================================
# 🛡️ SENTINELA 1-COMMAND BOOTSTRAP (ESTILO MASSGRAVE PARA LINUX)
# Uso: curl -fsSL https://raw.githubusercontent.com/MiguelFAraujo/Sentinela/main/doctor.sh | bash
# ==============================================================================
set -e

TMP_SCRIPT="/tmp/sentinela-doctor-$$"
curl -fsSL "https://raw.githubusercontent.com/MiguelFAraujo/Sentinela/main/sentinela-doctor" -o "$TMP_SCRIPT"
chmod +x "$TMP_SCRIPT"
exec "$TMP_SCRIPT" "$@"
