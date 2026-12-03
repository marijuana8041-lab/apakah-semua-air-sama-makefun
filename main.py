"""Apakah semua air sama? — satu baris jawaban dalam Bahasa Indonesia.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, deterministic: the same line every run.
The entry itself is a single fixed string, so the output never varies
between runs and always stays within the 140-character limit.
"""

import os

ENTRY = "Tidak. Air keran, air hujan, dan air mata mantanmu memang sama-sama basah \u2014 tapi hanya satu yang membuatmu menangis dua kali."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
