#!/usr/bin/env python3
"""Penjahit Bintang (The Star Seamstress).

Entry for the make.fun bounty "Cerita Pendek Terbaik untuk Animasi AI":
one original short story in Bahasa Indonesia, at most 1000 characters,
written to /output/entry.txt.

The story: every night a girl climbs onto her roof and sews the torn
stars back into the sky with silver thread. One night the thread runs
out on the darkest, widest-torn star, so she sews it with a strand of
her own hair -- and the star she mends turns out to be the one her
grieving mother has been looking for.

Stdlib only. Runs on python3.13 (the grader) and python3.12 (local).
"""

import sys
from pathlib import Path

STORY = (
    "Setiap malam, Nara memanjat tangga bambu ke atap rumahnya, membawa "
    "jarum dan benang perak. Di atas sana langit retak: bintang-bintang "
    "robek, dan cahayanya menetes seperti air mata.\n"
    "\n"
    "Satu demi satu ia menjahitnya. Bintang yang selesai dijahit akan "
    "berkedip lagi -- tanda seseorang di bumi sedang tersenyum.\n"
    "\n"
    "Suatu malam, Nara menemukan bintang paling gelap, robeknya paling "
    "lebar. Benang peraknya habis. Ia menggigit bibir, menarik sehelai "
    "rambutnya sendiri, mengikatnya pada jarum, dan menjahit dengan "
    "tangan gemetar.\n"
    "\n"
    "Bintang itu menyala, paling terang di antara semuanya. Di bawah, "
    "ibunya menatap langit dari jendela dapur -- dan tersenyum untuk "
    "pertama kalinya sejak ayah pergi."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 1000


def main() -> None:
    # Optional argv[1] lets the entry be tested to another path locally;
    # the grader runs it with no arguments, so it writes /output/entry.txt.
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUTPUT_PATH
    text = STORY.strip()
    if not text:
        raise SystemExit("story is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "story is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print("wrote %d characters to %s" % (len(text), out))


if __name__ == "__main__":
    main()
