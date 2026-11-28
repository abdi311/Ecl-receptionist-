# ECL Prospezione officine – Cronologia

Più recente in cima.

### 2026-11-28
- Scaricato e analizzato `Jakeschincariol/closer-skill` (commit `0b01076`, MIT): solo Python standard,
  nessuna dipendenza, nessun codice che invia email; rete solo in `prospector` e `researcher`
  (lettura di pagine pubbliche); `contract-writer` lancia Chrome in locale per il PDF. Nessun
  problema di sicurezza trovato.
- Installate le 11 skill in `.claude/skills/`; adattato `test_repo.py` alla nuova posizione.
- Configurazione ECL (vedi [STATO.md](STATO.md)); 31 test nuovi; prova end-to-end con dati fittizi.
- Trovati e corretti 2 bug dell'originale (ID duplicati, blocco di rete letto come "sito assente").
