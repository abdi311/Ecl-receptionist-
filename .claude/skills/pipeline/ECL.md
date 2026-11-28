# Profilo ECL per le skill Closer

Configurazione delle 11 skill Closer per ECL. Vale per tutte le skill: ogni `SKILL.md` rimanda qui.
Aggiornato: 2026-11-29.

## Regola n. 1: nessun invio senza autorizzazione

Decisione dell'utente (2026-11-28). Prevale su qualsiasi passo delle singole skill.

- Claude non invia mai email, messaggi, inviti o contratti. Prepara solo **bozze** (bozza Gmail,
  file `.ics`, PDF) e l'utente preme Invia dal proprio account.
- Non usare mai l'invio diretto del connettore Gmail (`send_message`, `reply`, `forward`), nemmeno dopo
  un "sì". Le frasi delle skill tipo "or sent through the Gmail connector right after that yes" non
  valgono per ECL.
- Prima di creare ogni bozza serve un "sì" (o "yes") scritto dall'utente per **quel** messaggio.
  "ok", "va bene", "sì a tutti", "sì, ma..." vengono rifiutati anche dagli script.
- Un evento in calendario si crea solo dopo il "sì" per quell'evento.
- Le esecuzioni programmate (es. ogni mattina) possono solo elencare e preparare bozze, mai inviare.
- Dopo che l'utente ha inviato, si registra con `record --approval "<il suo sì, parola per parola>"`.

## Obiettivo

Trovare nuovi clienti e collaborazioni con officine automobilistiche (garage, carrozzerie, gommisti,
officine indipendenti e di marca) nel **Canton Vallese (VS)** e nel **Canton Vaud (VD)**.

| Zona | Lingua dei messaggi | Località principali |
|---|---|---|
| Vallese romando | francese (`fr`) | Sion, Sierre, Martigny, Monthey, Conthey, Saint-Maurice |
| Alto Vallese (Oberwallis) | tedesco (`de`) | Brig-Glis, Visp, Naters, Leuk, Zermatt |
| Vaud | francese (`fr`) | Lausanne, Vevey, Montreux, Yverdon, Nyon, Morges, Aigle, Payerne |

## Servizi ECL (confermati dall'utente il 2026-11-29)

Da proporre alle officine come collaborazione: l'officina tiene il cliente, ECL fa il lavoro specialistico.

1. **Diagnosi avanzata** su guasti che l'officina non riesce a trovare (elettrici ed elettronici).
2. **Programmazione centraline con aumento di potenza.**
3. **Riparazione moduli FRM** (BMW/Mini, modulo vano piedi).
4. **Riparazione batterie 12 V al litio** (Porsche, Audi, Mercedes) bloccate in protezione o
   scaricate a fondo. Il nome esatto con cui l'utente le chiama ("0F") è da verificare.
5. **Diagnosi dei cambi automatici**, con revisione e riparazione se serve.
6. **Chiavi di avviamento.**

**Non proporre ancora:** codifiche online con interfaccia pass-through **J2534** (in arrivo, non ancora
operativa). Da aggiungere quando l'utente dice che è pronta.

**Attenzione:** l'aumento di potenza su un veicolo che circola su strada in Svizzera richiede in genere
un collaudo e l'aggiornamento della licenza di circolazione presso l'ufficio della circolazione.
Nei messaggi non presentarlo mai come legale senza queste condizioni. Come scriverlo va deciso con
l'utente.

Il receptionist multilingue (`PROJECTS/ecl-receptionist/`) è ancora un prototipo: non proporlo.

## Prezzi (decisione dell'utente, 2026-11-29)

- **Nessun prezzo nei messaggi.** Il costo dipende dal lavoro: una ricerca guasti può durare 1, 2 o 3
  ore; una clonazione dipende dalla centralina. Nei messaggi si dice solo che i prezzi sono competitivi
  e dipendono dal lavoro (frase già nei modelli FR/DE del primo contatto).
- Se un'officina chiede un prezzo: Claude non ne inventa; prepara una risposta che chiede i dettagli del
  veicolo e del guasto, e l'importo lo decide l'utente caso per caso.
- In `pipeline` il campo `price` è "sur devis" e il valore delle trattative resta 0 finché l'utente non
  dà una stima; per questo `forecaster` e `proposal-writer` non servono finché non ci sono importi.

Ancora da chiedere all'utente: `plan_b`, `value_line` e un caso reale per `proof`
(vuoto finché non c'è: il coach non inventa referenze). Il segnale `no-diag` del prospector segnala i
siti che non parlano di diagnosi, elettronica, cambi o chiavi.

## Mittente (2026-11-29)

ECL non ha ancora una ragione sociale registrata. Nel piè di pagina di ogni email ci vanno comunque il
nome vero della persona che scrive, il nome commerciale e un indirizzo postale reale (LCD art. 3 cpv. 1
lett. o: mittente indicato correttamente). Formato: "Nome Cognome, ECL" + indirizzo. Non scrivere mai
"SA", "Sàrl" o simili finché non esistono davvero. Quando la ditta sarà iscritta, aggiornare `me.company`.

## Prima configurazione

Chiedere all'utente ogni valore tra `[...]`; non indovinare. Poi:

```bash
python3 .claude/skills/pipeline/deals.py init --name "[nome e cognome]" --company "ECL" \
    --email "[email da cui vende]" --address "[indirizzo postale completo]" --timezone Europe/Zurich \
    --currency CHF --lang fr --offer "[offerta in francese]" --price "sur devis" \
    --plan_b "[opzione più piccola, in francese]" --value_line "[una frase vera su cosa rende]"
```

`--lang fr` vale per VS romando e VD. Per l'Alto Vallese passare `--lang de` ai comandi `draft`
(prospector, follow-up) e `--lang de` al coach durante la chiamata.

## Ricerca dei contatti (prospector)

- Fonti pubbliche: Google Maps, local.ch / search.ch, siti delle officine, Zefix (registro di commercio),
  elenchi pubblici dei membri UPSA/AGVS sezioni Valais e Vaud.
- Solo dati aziendali pubblici: email e telefono pubblicati sul sito dell'officina. Mai indirizzi
  personali indovinati, mai liste comprate, niente dietro login.
- `closer/leads.csv` con colonne `name, who, type, email, website, city`; in `type` scrivere
  "Garage", "Carrosserie", "Autowerkstatt" ecc. così scattano i segnali per officine.
- Massimo consigliato per ECL: **10 primi messaggi al giorno**, tutti personalizzati (lo script ne
  accetta fino a 50).

## Regole svizzere (non è consulenza legale)

- **LCD/UWG art. 3 cpv. 1 lett. o**: la pubblicità di massa per email senza consenso è sleale. Ogni
  messaggio deve essere individuale (una officina, un messaggio scritto per lei), indicare il mittente
  vero e offrire un modo semplice per rifiutare. Il piè di pagina con nome, ditta, indirizzo e
  "Répondez « non merci »" / "Antworten Sie «nein danke»" viene aggiunto dallo script.
- **nLPD/nDSG** (protezione dei dati): raccogliere solo dati aziendali necessari, cancellare o bloccare
  su richiesta. Una richiesta di stop ("ne plus nous contacter", "nicht mehr kontaktieren",
  "STOP", ...) mette l'indirizzo nella lista di soppressione per sempre.
- In caso di dubbio su un caso concreto, sentire un consulente.

## Lingue riconosciute dagli script

- Rifiuti e disiscrizioni in francese, tedesco, italiano e inglese (`pipeline/deals.py`).
- Orari: "jeudi à 14h", "Donnerstag um 14 Uhr", "giovedì alle 15:00", "le 3 décembre", 24 ore.
- Modelli: `prospector/openers.fr.json` e `.de.json`, `follow-up/templates.fr.json` e `.de.json`,
  `sales-coach/objections.fr.json` e `.de.json`, win-back in `win-back/winback.py`.
- Importi in CHF con `--currency CHF` (es. CHF 2'500).

## Limiti noti

- **Rete dell'ambiente Cloud**: i siti esterni sono bloccati, quindi `leads.py rank/audit` e
  `brief.py` qui non leggono i siti. Il risultato è "not checked (network blocked here)", mai
  "sito assente". Alternative: ricerca web di Claude, Claude in Chrome, oppure eseguire gli script sul
  computer dell'utente. Mai scrivere in un'email un difetto del sito non verificato.
- **Dati `closer/`**: esclusi da Git (contengono contatti). Nell'ambiente Cloud si perdono quando il
  container viene eliminato. Dove conservarli è una decisione aperta (vedi
  `PROJECTS/ecl-prospezione/TODO.md`).
- **Contratti e proposte** (`contract-writer`, `proposal-writer`): modelli in inglese pensati per gli
  USA. Da non usare con officine svizzere senza traduzione e revisione legale.
