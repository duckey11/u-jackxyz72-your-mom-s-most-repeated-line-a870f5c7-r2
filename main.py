#!/usr/bin/env python3
"""Entry round 2: kalimat ibu yang paling sering diulang.

Menulis satu baris ke /output/entry.txt.
"""

import os

ENTRY = "Nak, pulang sebelum magrib ya, lauk di meja ibu hitung, ayamnya tinggal tiga potong buat berempat."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
