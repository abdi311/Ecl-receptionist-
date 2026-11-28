# ECL Prospezione officine – Stato

Aggiornato: 2026-11-28

- **In breve:** 11 skill Closer (Jakeschincariol/closer-skill, MIT, commit `0b01076`) installate in
  `.claude/skills/` e configurate per cercare clienti e collaborazioni con officine in Vallese e Vaud.
  Profilo e regole: [`.claude/skills/pipeline/ECL.md`](../../.claude/skills/pipeline/ECL.md).
- **A che punto è:** installate, riconosciute da Claude Code, 112 test superati (81 originali + 31 ECL),
  flusso completo provato con dati fittizi. Nessun contatto reale raccolto, nessun messaggio inviato.
- **Branch / PR:** `claude/plugin-marketplace-closer-skill-uqwfnb`.
- **Skill:** `pipeline`, `prospector`, `researcher`, `follow-up`, `scheduler`, `sales-coach`,
  `record-keeper`, `proposal-writer`, `contract-writer`, `win-back`, `forecaster`.
- **Modifiche ECL:** modelli FR/DE (primo contatto, follow-up, obiezioni, win-back); rifiuti e
  disiscrizioni riconosciuti in FR/DE/IT; "sì" accettato come approvazione; orari svizzeri a 24 ore;
  segnale `no-diag` per officine senza diagnosi/elettronica; telefoni svizzeri; importi in CHF;
  piè di pagina con regole LCD; nota "nessun invio" in ogni `SKILL.md`.
- **Correzioni di bug dell'originale:** contatto e trattativa con lo stesso ID quando manca il nome del
  referente; un blocco di rete veniva segnalato come "sito assente" (email con affermazione falsa).
- **Come provarlo:**
  ```bash
  cd .claude/skills/pipeline && python3 -m unittest discover -p 'test_*.py'   # e così per ogni skill
  ```
- **Problemi aperti:** rete Cloud blocca i siti delle officine; dati `closer/` non persistenti;
  contratti/proposte solo in inglese (USA). Vedi [TODO.md](TODO.md).
- **Prossimo passo:** vedi [TODO.md](TODO.md)
