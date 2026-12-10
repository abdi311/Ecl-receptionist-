# Decisioni generali

Decisioni che valgono per tutto il lavoro. Più recenti in cima.
Le decisioni di un solo progetto stanno in `PROJECTS/<progetto>/DECISIONI.md`.

### 2026-12-10 – Archivio diagnosi per numero di telaio
- **Decisione:** ogni diagnosi auto si archivia sul PC dell'utente in
  `Documenti\Archivio Diagnosi\<VIN>_<Marca>_<Modello>\<AAAA-MM-GG>_<codici o sintomo>\`, con sottocartelle
  `codici`, `telemetria`, `script`, `documenti`, il rapporto PDF e, nella cartella del VIN, `storico.md`
  (una riga per intervento). Il VIN si legge dal libretto che l'utente manda sempre.
- **Inizio diagnosi:** se arriva un libretto, controllare se esiste già la cartella di quel VIN e leggere `storico.md`.
- **Se il PC non è collegato** (sessione Cloud): preparare la stessa struttura in `archivio-diagnosi/` nella cartella
  di lavoro (esclusa da Git con `.git/info/exclude`), mandarla all'utente come zip e indicare cosa copiare dal PC.
- **Mai** caricare l'archivio su GitHub: il repository è pubblico e l'archivio contiene telaio e targa.
- **Motivo:** se il problema si ripresenta, si hanno i dati vecchi per confrontare.
- **Stato:** attiva (decisa dall'utente il 2026-12-10, salvata anche nella memoria locale del PC).

### 2026-11-15 – Aggiornamenti della memoria tramite PR a fine sessione
- **Decisione:** a fine sessione gli aggiornamenti della memoria vanno su `main` con una Pull Request.
- **Motivo:** scelta dell'utente; più sicuro che caricare direttamente su `main`.
- **Alternative scartate:** push diretto su `main` dei soli file di memoria.
- **Stato:** attiva (regola in `CLAUDE.md`, "Fine sessione").

### 2026-11-15 – Memoria permanente nel repository GitHub
- **Decisione:** la memoria è fatta di file Markdown nel repository: `CLAUDE.md`, `MEMORY.md`,
  `.claude/memory/`, `PROJECTS/`, `.claude/skills/`. `CLAUDE.md` importa `MEMORY.md` con `@MEMORY.md`,
  così ogni sessione lo carica da sola.
- **Motivo:** il container Cloud è temporaneo; GitHub è l'unico archivio che sopravvive.
- **Alternative scartate:** memoria automatica di Claude Code (sta nel container); hook di avvio
  (non serve: l'import di `CLAUDE.md` basta ed è più semplice); skill di memoria di terzi
  (non verificabili da qui, vedi [PROJECTS/ambiente-claude/DECISIONI.md](../../PROJECTS/ambiente-claude/DECISIONI.md)).
- **Stato:** attiva.

### 2026-11-15 – Rispondere sempre in italiano
- **Decisione:** tutte le risposte in italiano, salvo richiesta diversa dell'utente.
- **Stato:** attiva (regola in `CLAUDE.md`).

### 2026-11-15 – Prima le skill
- **Decisione:** prima di ogni attività cercare una skill adatta; niente installazioni di terzi
  senza approvazione.
- **Stato:** attiva (regola in `CLAUDE.md`).
