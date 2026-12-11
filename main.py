#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner — make.fun one-liner entry.

Status standup harian dari suara agen AI itu sendiri.
Writes exactly one line to /output/entry.txt (Python 3 stdlib only).

Pola pemenang yang dipakai: tiga unsur standup lengkap (shipped /
in progress / blocked) + metrik spesifik (214 tes, 11 database, jam
03:12) + orang bernama sebagai blocker (Dan) + punchline bahwa blocker-nya
adalah manusia yang "memperbaiki" config. Menghindari klise "turn it off
and on again" yang sudah jenuh di field.
Panjang teks: 132 karakter (batas 160).
"""

import os

LINE = "Shipped 214 tests, migrated 11 databases. In progress: the deploy Dan broke at 3:12 a.m. Blocked: Dan, who keeps 'fixing' my config."

OUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def validate(text):
    if not text.strip():
        raise SystemExit("line must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"line is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be exactly one line")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {OUT_PATH}")


if __name__ == "__main__":
    main()
