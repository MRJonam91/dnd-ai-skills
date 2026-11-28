# D&D al tavolo · Skill AI in italiano

Sette strumenti per preparare una serata, condurla o allenarsi a fare il Dungeon Master. Puoi lasciare all'AI il ruolo del Master, usarla dietro lo schermo mentre conduci tu, oppure farle interpretare i giocatori per provare una scena.

**Prima volta al tavolo?** Parti dalla [guida pratica con cinque video](docs/imparare-a-fare-il-master.md). La scena *L'ultima campana* dura circa 20–30 minuti. Ti bastano un foglio, una matita e un dado a venti facce o un simulatore.

**Vuoi usare subito una skill in chat?** [Scarica il pacchetto completo](https://github.com/MRJonam91/dnd-ai-skills/releases/latest/download/dnd-ai-skills.zip), estrailo e apri, per esempio, `modelli/chatgpt/dnd-palestra-dm.md`. Incolla il testo in una chat, poi scrivi *«È la mia prima volta da master. Interpreta una giocatrice, aspetta la mia risposta e aiutami a migliorare la scena».* Nello ZIP trovi anche le versioni per Claude, Gemini e Ollama.

## Scegli una skill

| Vuoi… | Skill | Una richiesta da provare |
| --- | --- | --- |
| Giocare con un DM o avere un assistente mentre conduci | [dnd-master](skills/dnd-master/SKILL.md) | «Fai da Master per noi due. Apri con il mulo della posta e fermati alla nostra prima scelta.» |
| Costruire una one-shot o una campagna | [dnd-avventure](skills/dnd-avventure/SKILL.md) | «Abbiamo 90 minuti e tre personaggi di 1° livello. Prepara un mistero con due modi di trovare ogni indizio indispensabile.» |
| Trovare un punto di partenza e dare peso al tema | [dnd-idee-e-temi](skills/dnd-idee-e-temi/SKILL.md) | «Tre aperture sul tema dell'ospitalità. In ciascuna qualcuno deve decidere a chi aprire la porta.» |
| Risolvere un dubbio di gioco | [dnd-regole](skills/dnd-regole/SKILL.md) | «Una sentinella è sorpresa e ha vinto l'iniziativa. Cosa fa al primo turno nel 2014 e nel 2024?» |
| Imparare da giocatore | [dnd-imparare-a-giocare](skills/dnd-imparare-a-giocare/SKILL.md) | «Non ho mai giocato. Fammi provare una scena e spiegami il primo tiro quando serve.» |
| Disegnare un luogo e gestire gli appunti di sessione | [dnd-mappe-e-strumenti](skills/dnd-mappe-e-strumenti/SKILL.md) | «Prepara un sito esplorabile, una mappa per il gruppo e gli appunti riservati per chi conduce.» |
| Allenarti a condurre | [dnd-palestra-dm](skills/dnd-palestra-dm/SKILL.md) | «Conduco da anni. Interpreta due giocatori con obiettivi incompatibili e dammi un riscontro dopo la scena.» |

La stessa avventura può servire a livelli di esperienza diversi. Alla prima partita presenta un dettaglio visibile e due azioni possibili. Con veterani puoi mostrare chi guadagna e chi perde da una decisione e lasciare a loro l'iniziativa. Indica separatamente esperienza del gruppo, livello dei personaggi ed edizione delle regole.

## Installazione in Codex, Claude Code e Gemini CLI

Dalla cartella del progetto o dello ZIP estratto, con Python 3.10 o successivo, esegui il comando per i programmi che usi.

```shell
python strumenti/installa.py --profilo codex claude gemini
```

Su Windows puoi usare `py -3` al posto di `python`. Codex e Gemini CLI leggono la stessa copia in `~/.agents/skills/`. Claude Code usa `~/.claude/skills/`. L'installer verifica le copie, riconosce quelle identiche e segnala eventuali cartelle omonime con contenuto diverso prima di copiarne altre. Per aggiornare una versione precedente o conservare una personalizzazione, sposta la relativa cartella in una directory di backup fuori da questi percorsi e ripeti il comando.

| Ambiente | Come iniziare |
| --- | --- |
| Codex | In una nuova chat digita `$dnd-master` oppure descrivi la sessione che vuoi giocare. L'elenco è disponibile con `/skills` nella CLI. [Guida di OpenAI](https://developers.openai.com/codex/skills/) |
| Claude Code | Nella sessione digita `/dnd-avventure` seguito dal tuo brief. [Guida di Anthropic](https://code.claude.com/docs/en/skills) |
| Gemini CLI | Digita `/skills reload`, controlla `/skills list` e chiedi a Gemini di usare la skill per nome. [Guida di Google](https://geminicli.com/docs/cli/using-agent-skills/) |
| ChatGPT, Claude o Gemini sul web | Nello ZIP, apri il Markdown corrispondente in `modelli/chatgpt`, `modelli/claude` o `modelli/gemini`. Copialo nella chat e aggiungi la richiesta. Il testo comprende gli eventuali fogli di lavoro. |

## Modelli locali con Ollama

Lo ZIP contiene sette `Modelfile`, uno per ruolo. Per usare il Master con la base Qwen3 da 8B già presente in Ollama, esegui dalla cartella estratta:

```shell
ollama create dnd-master-it -f modelli/ollama/dnd-master/Modelfile
ollama run dnd-master-it
```

Per costruire gli stessi file dal repository o scegliere un'altra base già presente in `ollama list`, usa per esempio `python strumenti/esporta.py --modello gemma4:latest`. Troverai le quattro varianti per ciascuna skill sotto `build/modelli/` e il pacchetto completo in `build/dnd-ai-skills.zip`. Per il servizio locale basta il testo del Modelfile e il modello base. [Documentazione Ollama](https://docs.ollama.com/modelfile)

## Una mappa da portare al tavolo

La *Stazione delle maree* è un sito di sei sale con un percorso ad anello. [Apri la pianta per i giocatori](docs/mappa-esempio/giocatori.svg). Chi conduce può consultare la [pianta numerata](docs/mappa-esempio/master.svg) e la [chiave delle sale](docs/mappa-esempio/chiave-master.md).

```shell
python skills/dnd-mappe-e-strumenti/scripts/genera_mappa.py la-mia-mappa --seed 42
```

Cambia il numero per ottenere una pianta diversa. Una chat priva di esecuzione Python può offrire lo stesso tipo di scelta con una mappa testuale. Per condividere una partita in chat, consegna al gruppo la versione giocatori e conserva chiave e pianta numerata in uno spazio privato.

## Fonti

La [guida per Dungeon Master](docs/imparare-a-fare-il-master.md) distingue i consigli personali dei creator dalle regole ufficiali, indica la lingua dei video e propone un esercizio per ciascuno. Le spiegazioni delle regole indicano l'edizione di riferimento. [Attribuzioni SRD](ATTRIBUZIONI.md)
