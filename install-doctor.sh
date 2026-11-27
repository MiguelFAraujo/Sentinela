#!/usr/bin/env bash
# ==============================================================================
# 🩺 SENTINELA DOCTOR — 1-COMMAND UNIVERSAL INSTALLER
# Uso: curl -fsSL https://.../install-doctor.sh | bash
# ==============================================================================
set -e

DEST="/usr/local/bin/sentinela-doctor"
if [ ! -w "/usr/local/bin" ]; then
    DEST="$HOME/.local/bin/sentinela-doctor"
    mkdir -p "$HOME/.local/bin"
fi

echo "📦 Instalando Sentinela Doctor em $DEST..."
curl -fsSL "https://raw.githubusercontent.com/MiguelFAraujo/Sentinela/main/sentinela-doctor" -o "$DEST" 2>/dev/null || cp "$(dirname "$0")/sentinela-doctor" "$DEST"
chmod +x "$DEST"

echo "✅ Instalado com sucesso! Para usar em qualquer terminal:"
echo "   sentinela-doctor        (Diagnóstico)"
echo "   sentinela-doctor --heal (Autocura e Reparo)"
