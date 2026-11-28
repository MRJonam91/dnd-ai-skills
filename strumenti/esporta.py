"""Esporta le skill come prompt per chat o Modelfile Ollama e prepara uno ZIP."""

import argparse
import re
from html import escape
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from catalogo import ROOT, cartelle, materiali


REPO = "https://github.com/MRJonam91/dnd-ai-skills/blob/main"
PROFILI = ("chatgpt", "claude", "gemini", "ollama")
PREFISSO = "Rispondi nella lingua del tavolo. Usa solo le capacità disponibili nella chat."


def testo_portabile(path, folder):
    text = path.read_text(encoding="utf-8")
    if path.name == "SKILL.md":
        text = text.split("\n---\n", 1)[1].strip()

    def link(match):
        dest = match.group(1)
        if dest.startswith(("https:", "http:", "#")):
            return match.group()
        target = (path.parent / dest).resolve().relative_to(folder)
        return f"]({REPO}/skills/{folder.name}/{target.as_posix()})"

    return re.sub(r"\]\(([^()\s]+)\)", link, text).strip()


def istruzioni(folder):
    entry = folder / "SKILL.md"
    sections = [testo_portabile(entry, folder)]
    for path in materiali(folder):
        if path != entry and path.suffix == ".md":
            sections.extend([f"## Materiale allegato · {path.name}", testo_portabile(path, folder)])
    if (folder / "scripts").exists():
        sections.append("Se puoi eseguire il generatore, usa il file della skill distribuito nello ZIP. "
                        "In una chat di solo testo produci una pianta testuale. "
                        "Descrivi un file come generato solo quando esiste davvero.")
    return "\n\n".join(sections)


def variante(profilo, nome, body, modello):
    if profilo == "claude":
        return (f"<ruolo>{PREFISSO}</ruolo>\n<skill nome=\"{nome}\">\n{escape(body, quote=False)}\n</skill>\n"
                "Applica la skill alla richiesta successiva. In una chat condivisa mostra solo materiale "
                "destinato ai partecipanti presenti.\n")
    if profilo == "gemini":
        return (f"# Istruzioni per Gemini\n\n{PREFISSO}\n"
                "Usa gli eventuali allegati come schede o appunti del tavolo. Se una mappa e una descrizione "
                "sembrano contraddirsi, indica il dettaglio da chiarire prima di usarlo in gioco.\n\n"
                f"{body}\n")
    if profilo == "ollama":
        if '"""' in body:
            raise ValueError(f"Delimitatore SYSTEM presente nel testo di {nome}")
        turno = ""
        esempio = ""
        if nome == "dnd-master":
            turno = ("\nSe parlano più giocatori, rivolgiti a loro al plurale. Per la prima scena descrivi "
                     "un dettaglio visibile e un fatto che cambia. Riserva l'ultima frase alla scelta del gruppo. "
                     "Lascia che siano i giocatori a dire come reagiscono.\n")
            esempio = ("MESSAGE user Siamo alla prima partita. Apri una scena breve in biblioteca per noi due.\n"
                       "MESSAGE assistant Sulla scrivania del bibliotecario trovate un libro aperto, "
                       "con una pagina ancora bagnata. Una goccia risale dalla carta e sparisce nel soffitto. "
                       "Che cosa fate?\n")
        return (f'FROM {modello}\nPARAMETER num_ctx 8192\nSYSTEM """{PREFISSO}\n'
                'Lavora un turno alla volta. Quando manca una fonte, distingui i dati forniti dalle ipotesi.\n\n'
                f'{body}\n{turno}"""\n{esempio}')
    return (f"# Istruzioni per ChatGPT\n\n{PREFISSO}\n"
            "Usa questa procedura per la richiesta di gioco. Se la conversazione riprende da un'altra chat, "
            "usa il riepilogo che l'utente fornisce. In gioco fermati quando la scelta passa al giocatore.\n\n"
            f"{body}\n")


def esporta(dest, modello):
    files = {}
    for folder in cartelle():
        body = istruzioni(folder)
        for profile in PROFILI:
            suffix = f"{folder.name}/Modelfile" if profile == "ollama" else f"{folder.name}.md"
            key = f"modelli/{profile}/{suffix}"
            data = variante(profile, folder.name, body, modello).encode("utf-8")
            path = dest / key
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            files[key] = data
    for root in ("skills", "docs", "strumenti"):
        for path in materiali(ROOT / root):
            files[path.relative_to(ROOT).as_posix()] = path.read_bytes()
    for name in ("README.md", "ATTRIBUZIONI.md"):
        files[name] = (ROOT / name).read_bytes()
    archive = dest / "dnd-ai-skills.zip"
    with ZipFile(archive, "w") as bundle:
        for key, data in sorted(files.items()):
            entry = ZipInfo(key, date_time=(2026, 1, 1, 0, 0, 0))
            entry.compress_type = ZIP_DEFLATED
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            bundle.writestr(entry, data)
    print(f"{len(cartelle())} skill × {len(PROFILI)} profili. Pacchetto: {archive}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--modello", default="qwen3:8b", help="Nome e tag di un modello Ollama")
    parser.add_argument("--destinazione", type=Path, default=ROOT / "build")
    args = parser.parse_args()
    if not re.fullmatch(r"[\w.-]+(?:/[\w.-]+)*(?::[\w.-]+)?", args.modello):
        parser.error("Indica un nome di modello Ollama, per esempio qwen3:8b.")
    dest = args.destinazione.resolve()
    if any(dest.is_relative_to(ROOT / name) for name in ("skills", "docs", "strumenti", ".git")) or dest == ROOT:
        parser.error("Scegli una directory di build separata dai sorgenti.")
    esporta(dest, args.modello)


if __name__ == "__main__":
    main()
