# Studio video ECL – Decisioni

Più recenti in cima. Modello in `.claude/memory/README.md`.

### 2026-12-13 – Configurazione gratuita e a basso consumo di token
- **Decisione:** `WATCH_ENGINE=auto`, `WATCH_DETAIL=efficient`, `WATCH_WHISPER_BACKEND=none`.
  Metodo di studio in due passaggi: prima solo trascrizione, poi pochi fotogrammi mirati con
  `--timestamps`; 1024 px solo per testo piccolo.
- **Motivo:** richiesta dell'utente (soluzioni gratuite, pochi token). `auto` passa da solo a Gemini
  (piano gratuito, risposta in solo testo) quando c'è una chiave, altrimenti resta in locale senza
  chiavi. Groq e OpenAI sono esclusi perché a pagamento o con chiave.
- **Alternative scartate:** `balanced` (fino a 100 immagini per video); WhisperX in Cloud (1,5 GB da
  riscaricare a ogni container e Hugging Face bloccato dalla rete).
- **Stato:** attiva. Le impostazioni stanno in `~/.config/watch/.env`, che si perde col container:
  le riscrive `.claude/skills/watch/ecl-bootstrap.sh`.

### 2026-12-13 – Skill copiata nel repository, senza plugin e senza hook
- **Decisione:** copiati solo `SKILL.md`, `scripts/` e `LICENSE`; non installato come plugin.
- **Motivo:** nel repository la skill sopravvive al container. L'hook SessionStart del plugin serve
  solo a segnalare dipendenze mancanti; lo sostituisce `ecl-bootstrap.sh`, lanciato da `studio-video-ecl`.
- **Stato:** attiva
