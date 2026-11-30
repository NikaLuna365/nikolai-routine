#!/usr/bin/env python3
"""Split a long text into Telegram-sized chunks (default limit 3500 chars).

Usage: split_message.py INPUT_FILE OUTPUT_DIR [--limit 3500]
Writes part_01.txt, part_02.txt, ... to OUTPUT_DIR and prints the count.
Splits on paragraph boundaries, falling back to lines, then hard cuts.
"""
import argparse
import os


def split(text: str, limit: int = 3500) -> list[str]:
    parts, cur = [], ""
    for para in text.split("\n\n"):
        pieces = [para]
        if len(para) > limit:
            pieces, buf = [], ""
            for line in para.split("\n"):
                while len(line) > limit:
                    if buf:
                        pieces.append(buf)
                        buf = ""
                    pieces.append(line[:limit])
                    line = line[limit:]
                if len(buf) + len(line) + 1 > limit:
                    pieces.append(buf)
                    buf = line
                else:
                    buf = f"{buf}\n{line}" if buf else line
            if buf:
                pieces.append(buf)
        for p in pieces:
            if cur and len(cur) + len(p) + 2 > limit:
                parts.append(cur)
                cur = p
            else:
                cur = f"{cur}\n\n{p}" if cur else p
    if cur:
        parts.append(cur)
    return parts


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("outdir")
    ap.add_argument("--limit", type=int, default=3500)
    a = ap.parse_args()
    with open(a.input, encoding="utf-8") as f:
        parts = split(f.read().strip(), a.limit)
    os.makedirs(a.outdir, exist_ok=True)
    for i, p in enumerate(parts, 1):
        with open(os.path.join(a.outdir, f"part_{i:02d}.txt"), "w", encoding="utf-8") as f:
            f.write(p)
    print(len(parts))


if __name__ == "__main__":
    main()
