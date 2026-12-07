"""Hundred-Play Pitch Jam v2 entry writer.

Writes the 4-line pitch to /output/entry.txt as UTF-8.
Deterministic, stdlib only, no network, no randomness.
"""

import os

PITCH = [
    ("Name", "Dusk Chaser on Blackwater Veil"),
    ("Hook", "Ferry a foggy river rising 2 ft nightly; 300 kg limit drowns you at dawn."),
    ("Core loop", 'Pick up to 300 kg: Elias ("light sister\'s lighthouse"), Mara ("fetch satchel from Sunken Chapel"), Silas ("mail to Dockmaster at Dawnside Pier"), then cross as water claims docks.'),
    ("Why replay", 'Taking Elias displaces Mara by weight; her plea flips from "save satchel" to "sink it," because the wet papers name her in the chapel fire, unlocking new branches and endings.'),
]


def render(rows):
    return "\n".join("%s / %s" % (label, text) for label, text in rows) + "\n"


def main():
    text = render(PITCH)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote /output/entry.txt (%d bytes)" % len(text.encode("utf-8")))


if __name__ == "__main__":
    main()
