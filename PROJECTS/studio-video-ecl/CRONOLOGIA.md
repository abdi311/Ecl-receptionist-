# Studio video ECL – Cronologia

Più recente in cima.

### 2026-12-13
- Verificato il codice di `bradautomates/claude-video` (commit `03ceb42`, v0.3.2, MIT): solo libreria
  standard Python, comandi esterni passati come liste (niente shell), rete solo verso la fonte del
  video e, se scelti, Google Gemini / Groq / OpenAI. 249 test upstream superati.
- Copiata la skill in `.claude/skills/watch/` (senza `build-skill.sh`, test e hook del plugin).
- Installato `yt-dlp` 2026.12.12; `ffmpeg` 6.1.1 era già presente. Aggiunto `ecl-bootstrap.sh`.
- Prove: file locale (4 fotogrammi, testo tecnico letto correttamente), fotogrammi mirati con
  `--timestamps` a 1024 px, URL diretto scaricato con yt-dlp e intervallo `--start/--end`.
- YouTube: bloccato dal proxy dell'ambiente Cloud. L'utente ha rifiutato lo spostamento della
  sessione sull'ambiente "Ecl-receptionist-", quindi la rete non è stata modificata.
- Creata la skill `studio-video-ecl` e `appunti/_modello.md`.
