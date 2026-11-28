# ECL Prospezione officine – Decisioni

Più recenti in cima. Modello in `.claude/memory/README.md`.

### 2026-11-29 – Nessun prezzo nei messaggi
- **Decisione:** nelle email solo "prezzi competitivi, dipendono dal lavoro"; importi decisi dall'utente caso per caso.
- **Motivo:** la durata di una ricerca guasti o di una clonazione cambia molto da un'auto all'altra.
- **Stato:** attiva.

### 2026-11-29 – Servizi da proporre alle officine
- **Decisione:** diagnosi avanzata, programmazione con aumento di potenza, riparazione FRM, batterie 12 V
  al litio (Porsche/Audi/Mercedes), diagnosi e revisione cambi automatici, chiavi. Codifiche online J2534
  escluse finché l'interfaccia non è operativa. Elenco in `.claude/skills/pipeline/ECL.md`.
- **Stato:** attiva.

### 2026-11-28 – Dati dei contatti fuori da Git
- **Decisione:** la cartella `closer/` (pipeline, contatti, bozze) è in `.gitignore`.
- **Motivo:** la regola di `CLAUDE.md` vieta di salvare email e telefoni nel repository.
- **Alternative scartate:** versionare `closer/` (contro la regola).
- **Stato:** attiva; resta aperto dove conservarli (TODO).

### 2026-11-28 – Nessun invio senza autorizzazione
- **Decisione:** Claude prepara solo bozze; l'utente approva ogni messaggio con "sì" e preme Invia.
  Mai invio diretto dal connettore Gmail. Regola in `.claude/skills/pipeline/ECL.md`.
- **Motivo:** richiesta esplicita dell'utente.
- **Stato:** attiva.

### 2026-11-28 – Installazione manuale invece di `/plugin`
- **Decisione:** copiate le 11 cartelle in `.claude/skills/` (nomi semplici, es. `/prospector`);
  README e manifest originali in `.claude/skills/pipeline/upstream/`.
- **Motivo:** `/plugin` non esiste nell'ambiente Cloud; le skill di progetto si caricano da sole e
  sopravvivono al container.
- **Stato:** attiva.

### 2026-11-28 – Lingue e mercato
- **Decisione:** messaggi in francese (VS romando, VD) e tedesco (Alto Vallese); l'utente lavora in italiano.
- **Stato:** attiva.
