#!/usr/bin/env bash
# ECL: prepara la skill watch in un ambiente nuovo (il container Cloud è temporaneo).
# Idempotente, senza sudo, senza chiavi. Uso: bash .claude/skills/watch/ecl-bootstrap.sh
set -euo pipefail
SKILL_DIR="$(cd "$(dirname "$0")" && pwd)"

command -v ffmpeg >/dev/null 2>&1 || { echo "[ecl] ffmpeg mancante: installalo (apt install ffmpeg / brew install ffmpeg)." >&2; exit 2; }

if ! command -v yt-dlp >/dev/null 2>&1; then
  echo "[ecl] installo yt-dlp…" >&2
  python3 -m pip install -q --disable-pip-version-check "yt-dlp[default]" >&2
fi

# YouTube richiede un runtime JavaScript: yt-dlp usa Deno di default, qui abilitiamo Node se Deno manca.
YTDLP_CONF="${XDG_CONFIG_HOME:-$HOME/.config}/yt-dlp/config"
if ! command -v deno >/dev/null 2>&1 && command -v node >/dev/null 2>&1 && [ ! -e "$YTDLP_CONF" ]; then
  mkdir -p "$(dirname "$YTDLP_CONF")"
  printf -- '--js-runtimes node\n' > "$YTDLP_CONF"
fi

# Preferenze ECL (gratis, pochi token): motore auto (Gemini se c'è una chiave gratuita, altrimenti
# locale), dettaglio efficient, nessuna trascrizione a pagamento. Non tocca una configurazione esistente.
if ! grep -q '^SETUP_COMPLETE=.*true' "$HOME/.config/watch/.env" 2>/dev/null; then
  python3 "$SKILL_DIR/scripts/setup.py" --engine auto --backend none --detail efficient >&2
fi
python3 "$SKILL_DIR/scripts/setup.py" --check && echo "[ecl] watch pronta."
