---
name: dnd-mappe-e-strumenti
description: Progetta mappe D&D leggibili al tavolo, genera piante per giocatori e master e prepara strumenti per iniziativa, esplorazione e continuità fra sessioni.
---

# Mappe e strumenti per il tavolo

Parti dalla decisione che la mappa deve rendere possibile. Per esplorare un sito bastano spesso stanze, collegamenti e un modo per orientarsi; per un incontro tattico servono anche scala, ostacoli visibili, posizioni iniziali, vie d'uscita e percorsi percorribili. Per un viaggio distingui una giornata di cammino da un quadretto di battaglia. Recupera dal contesto il mezzo scelto, per esempio carta, chat o tavolo virtuale.

Disegna prima i collegamenti. Verifica a mano che l'ingresso conduca a ogni obiettivo e che le alternative offrano una decisione reale. In una sala allagata si può saltare sul pavimento emerso o raggiungere il ballatoio e aprire lo scarico. I due percorsi dovrebbero cambiare il tempo speso, il rumore o ciò che i personaggi scoprono. Fornisci una descrizione testuale del percorso se griglie o colori sono difficili da leggere.

## Generare una pianta

Per un piccolo sito esplorabile è incluso [scripts/genera_mappa.py](scripts/genera_mappa.py). Da questa cartella, con Python 3.8 o successivo, esegui `python scripts/genera_mappa.py mappa-del-molo --seed 42`. Su Windows puoi sostituire `python` con `py -3`. La directory di destinazione deve essere nuova. Ometti `--seed` per estrarre una pianta diversa e conserva il numero scritto nella chiave del master per rigenerarla.

Il generatore distribuisce sei sale della *Stazione delle maree*, le collega con corridoi e aggiunge un circuito. Produce tre file.

- **giocatori.svg** contiene pavimenti, pareti e il segno E sulla scala d'ingresso. È una pianta completa, adatta a un gruppo che ha trovato il disegno dell'edificio. Se la scoperta stanza per stanza conta, rivela solo la zona visitata o descrivila a voce.
- **master.svg** usa la stessa geometria e numera le sale da 1 a 6. La sala 1 contiene la scala di ingresso.
- **chiave-master.md** indica la scala, i collegamenti realmente presenti, ciò che si percepisce entrando e un dettaglio da scoprire in ciascuna sala. Consegna ai giocatori soltanto il loro SVG.

Ogni casella è un quadrato da 1,5 metri nel luogo immaginario. Per impostare una griglia digitale servono 31 colonne e 17 righe. Se il tavolo virtuale non importa SVG, esporta il file come immagine mantenendo il rapporto 31:17. Per una mappa personalizzata, mantieni allineate le due versioni e rigenera la chiave dopo ogni modifica ai collegamenti. Verifica anche titoli, legenda e metadati della versione pubblica.

**Senza esecuzione di codice**, consegna una pianta testuale. Per esempio «scala → pompa → terrazza» è il percorso più breve; «scala → magazzino → terrazza» offre riparo ma il cancello cigola. Per il master aggiungi chi sente il rumore e perché la pompa è ferma. Per un modello che produce immagini, fornisci la pianta come vincolo di geometria, specifica vista dall'alto e genera i nomi come legenda separata. Controlla che porte e corridoi concordino con il testo prima di usare l'immagine.

## Scegliere uno strumento

Usa [assets/foglio-del-master.md](assets/foglio-del-master.md) per iniziativa, scadenze, consumi o passaggio alla prossima sessione. Prendi solo le tabelle richieste e precompila ciò che il gruppo conosce già. Se il tavolo usa una scadenza a segmenti, indica quale evento la fa avanzare e quale cambiamento diventa visibile quando si riempie.

Per chi inizia scegli una svolta riconoscibile e due direzioni descrivibili a voce. Per chi ha già esperienza introduci un percorso di ritorno e una risorsa da gestire. Con veterani rendi esplicito come il luogo reagisce al tempo, ai rumori e agli accordi con le fazioni. Per un gruppo misto lascia i riferimenti spaziali sempre disponibili e affida il registro a chi desidera occuparsene.
