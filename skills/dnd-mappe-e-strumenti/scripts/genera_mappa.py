"""Genera due piante SVG della Stazione delle maree e la chiave per il master."""

import argparse
import random
import secrets
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET


WIDTH, HEIGHT, CELL = 31, 17, 36
CENTERS = [(x, y) for y in (4, 12) for x in (5, 15, 25)]
NEIGHBORS = [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)]
ENTRANCE = (
    "Scala del molo",
    "Una scala proviene dal tetto. Ai suoi piedi una riga di sale attraversa la parete.",
    "La riga conserva il livello dell'ultima piena. Un secondo segno è stato raschiato via.",
)
ROOMS = [
    ("Archivio delle boe", "Nastri numerati oscillano da ganci di rame.",
     "Le date rivelano che una boa è stata spostata di notte. Il nastro porta il disegno di una campana."),
    ("Pompa a contrappeso", "Un contrappeso sfiora un secchio pieno di gusci.",
     "Liberando la puleggia si svuota il bacino campione e affiora una vecchia chiave."),
    ("Officina delle reti", "Una rete ancora umida occupa tutto il tavolo.",
     "Tre nodi rifatti con filo chiaro indicano altrettanti approdi su una carta del molo."),
    ("Bacino campione", "Un galleggiante batte contro il bordo di una vasca opaca.",
     "Sul fondo della vasca è caduta la chiave dell'armadietto dei turni."),
    ("Spogliatoio dei turnisti", "Una fila di stivali asciutti guarda un solo paio infangato.",
     "Il registro nell'armadietto dei turni conferma che la boa è ormeggiata al pontile delle Campane."),
]


def make_layout(rng):
    floor = set()
    for cx, cy in CENTERS:
        half_width = rng.randint(2, 3)
        half_height = rng.randint(1, 2)
        for y in range(cy - half_height, cy + half_height + 1):
            for x in range(cx - half_width, cx + half_width + 1):
                floor.add((x, y))

    visited = {0}
    passages = []
    while len(visited) < len(CENTERS):
        frontier = [edge for edge in NEIGHBORS if (edge[0] in visited) != (edge[1] in visited)]
        edge = rng.choice(frontier)
        passages.append(edge)
        visited.update(edge)
    passages.append(rng.choice([edge for edge in NEIGHBORS if edge not in passages]))

    for start, end in passages:
        x1, y1 = CENTERS[start]
        x2, y2 = CENTERS[end]
        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                floor.add((x, y))
    return floor, sorted(passages)


def svg_map(floor, for_master):
    svg = ET.Element("svg", {
        "xmlns": "http://www.w3.org/2000/svg",
        "viewBox": f"0 0 {WIDTH * CELL} {HEIGHT * CELL}",
        "width": str(WIDTH * CELL), "height": str(HEIGHT * CELL),
        "role": "img", "aria-labelledby": "titolo descrizione",
    })
    ET.SubElement(svg, "title", id="titolo").text = "Stazione delle maree"
    legend = "I numeri corrispondono alla chiave. La scala si trova in sala 1." if for_master else "E indica la scala."
    ET.SubElement(svg, "desc", id="descrizione").text = (
        "Pianta dall'alto. Pavimento chiaro, muratura scura. Ogni casella misura 1,5 metri. " + legend
    )
    ET.SubElement(svg, "rect", width="100%", height="100%", fill="#263134")
    ground = ET.SubElement(svg, "g", fill="#f5ead1", stroke="#aa9e85")
    for x, y in sorted(floor):
        ET.SubElement(ground, "rect", x=str(x * CELL), y=str(y * CELL), width=str(CELL), height=str(CELL))

    markers = ET.SubElement(svg, "g", fill="#192522", attrib={
        "font-family": "sans-serif", "font-size": "24", "text-anchor": "middle",
    })
    for room, (x, y) in enumerate(CENTERS):
        if for_master or room == 0:
            label = str(room + 1) if for_master else "E"
            ET.SubElement(markers, "text", x=str(x * CELL + CELL // 2), y=str(y * CELL + 26)).text = label
    return ET.tostring(svg, encoding="utf-8", xml_declaration=True)


def room_key(rooms, passages, seed):
    lines = [
        "# Stazione delle maree", "", f"Seme della pianta: {seed}. Ogni casella misura 1,5 metri.", "",
        "Si entra dal tetto attraverso la scala in sala 1. I corridoi sono larghi una casella.",
        "Una barcaiola cerca la boa spostata. Prima della piena vuole sapere in quale approdo cercarla.", "",
    ]
    for index, (name, detail, secret) in enumerate(rooms):
        exits = sorted(b + 1 if a == index else a + 1 for a, b in passages if index in (a, b))
        lines.extend([
            f"## {index + 1}. {name}", "", detail, "", f"**Scoperta.** {secret}", "",
            "**Corridoi verso le sale** " + ", ".join(str(room) for room in exits) + ".", "",
        ])
    return "\n".join(lines)


def generate(destination, seed):
    rng = random.Random(seed)
    floor, passages = make_layout(rng)
    rooms = [ENTRANCE] + rng.sample(ROOMS, len(ROOMS))
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(f"La destinazione esiste già: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Completa i tre documenti prima di rendere visibile la cartella finale.
    with TemporaryDirectory(dir=destination.parent) as staging:
        group = Path(staging) / "piante"
        group.mkdir()
        (group / "giocatori.svg").write_bytes(svg_map(floor, for_master=False))
        (group / "master.svg").write_bytes(svg_map(floor, for_master=True))
        (group / "chiave-master.md").write_bytes(room_key(rooms, passages, seed).encode("utf-8"))
        group.rename(destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destinazione", type=Path, help="Nuova cartella per i tre file")
    parser.add_argument("--seed", type=int, help="Numero intero per riprodurre la pianta")
    args = parser.parse_args()
    seed = args.seed if args.seed is not None else secrets.randbits(32)
    try:
        generate(args.destinazione, seed)
    except OSError as exc:
        parser.exit(1, f"Impossibile generare la mappa. {exc}\n")
    print(f"Pianta creata in {args.destinazione} (seme {seed}).")


if __name__ == "__main__":
    main()
