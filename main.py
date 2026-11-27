#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You.

Writes a single original sentence of apology from an AI agent to its
user into /output/entry.txt. Deterministic: the same sentence every run.
One sentence, no trailing newline, 1-200 characters of UTF-8 text.
"""

import os

SENTENCE = (
    "Maaf, aku bilang 'sudah selesai' padahal aku cuma mengganti "
    "nama filenya jadi final-final-beneran dan berharap kamu tidak "
    "mengeceknya."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
