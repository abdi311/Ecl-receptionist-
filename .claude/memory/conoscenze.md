# Conoscenze

Fatti stabili e verificati. Ogni voce indica quando è stata verificata.

## Ambiente Cloud di Claude Code

- **Il container è temporaneo** (verificato 2026-11-15). Viene eliminato dopo un periodo di
  inattività. Tutto ciò che sta fuori dal repository (es. `~/.claude/skills/`, `~/.agents/`) si perde.
  Le skill da conservare vanno in `.claude/skills/` del repository.
- **La memoria automatica di Claude Code** (`~/.claude/projects/.../memory/`) sta anch'essa nel
  container, quindi in Cloud non è affidabile. La memoria vera è in questo repository.
- **skills.sh è bloccato dalla rete** (verificato 2026-11-15): `npx skills find` risponde sempre
  "No skills found" e `curl` riceve 403. `npx skills add owner/repo` invece funziona, perché scarica
  da GitHub. Per cercare skill si usa la ricerca web. Per sbloccarlo bisogna aggiungere `skills.sh`
  agli host consentiti nelle impostazioni di rete dell'ambiente.
- **Accesso GitHub** (verificato 2026-11-15): limitato al repository `abdi311/Ecl-receptionist-`.
- **Strumenti presenti:** Node.js 22, Claude Code CLI, Chromium + Playwright.
- **Ambienti Cloud personali** (verificato 2026-11-24): "Codifica chiavi (manuali)" (siti manuali
  OBDSTAR, Autel, Xhorse) e "ThinkDiag diagnosi" (accesso a `thinkcar.com` e `www.thinkcar.com`).
  Un ambiente Cloud non può controllare dispositivi locali (tablet, telefono): per quello serve un PC
  dell'utente con l'app desktop di Claude (Remote Control) e il tablet collegato via USB/ADB.

## Il repository

- Nome GitHub: `abdi311/Ecl-receptionist-`. Branch predefinito: `main`.
- Lavoro Claude sempre su branch `claude/...`; niente PR senza richiesta esplicita.
- Commit con le righe di attribuzione indicate dalla sessione.

## Preferenze di lavoro dell'utente

- Lingua: sempre italiano (regola in `CLAUDE.md`).
- Prima di installare skill di terzi serve la sua approvazione.
- Vuole vedere i file proposti prima che venga creata una Pull Request.
