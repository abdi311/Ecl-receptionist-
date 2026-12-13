# Studio video ECL – Stato

Aggiornato: 2026-12-13

- **In breve:** Claude guarda video tecnici (YouTube o file locali) e ne ricava appunti con timestamp
  per meccatronica, diagnostica auto, reverse engineering, programmazione ECU e cambi automatici.
- **A che punto è:** skill `watch` (bradautomates/claude-video v0.3.2) e skill `studio-video-ecl`
  installate nel repository. File locali e URL diretti provati e funzionanti. YouTube non provato
  dall'ambiente Cloud: la rete lo blocca.
- **Branch / PR:** `claude/epic-volta-rzqh5k`, nessuna PR.
- **Come provarlo:** `bash .claude/skills/watch/ecl-bootstrap.sh`, poi
  `python3 .claude/skills/watch/scripts/watch.py <file-o-URL> --question "..."`.
- **Problemi aperti:** YouTube da Cloud (vedi [TODO.md](TODO.md)); senza sottotitoli e senza chiave
  non c'è trascrizione dell'audio.
- **Prossimo passo:** vedi [TODO.md](TODO.md)
