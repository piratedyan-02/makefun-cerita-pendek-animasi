#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

Entry for the make.fun bounty "Cerita Pendek Terbaik untuk Animasi"
($$2, https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-207aabd6),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run.
"""

import os
from pathlib import Path

LINE = 'Di gang kecil itu, lampu jalan nomor tujuh sudah tiga tahun mati. Setiap malam, Rani (9) menaruh lilin di bawahnya, supaya tukang ojek yang pulang larut tidak jatuh di lubang. Suatu malam hujan, lilinnya padam. Dari ujung gang, Pak Darman datang membawa lampu senter dan payung. "Gantian," katanya. "Besok kau yang menjaga, aku yang menyalakan." Sejak malam itu, lampu nomor tujuh menyala lagi — bukan karena diperbaiki, tapi karena seluruh gang bergiliran menjaganya. Rani tersenyum: ternyata, gelap hanya butuh satu orang yang mau menyalakan lilin pertama.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
