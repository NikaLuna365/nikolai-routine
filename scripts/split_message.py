#!/usr/bin/env python3
"""Split a long text into Telegram-sized parts.

Usage: split_message.py FILE [--limit 3500] [--out-dir DIR]
Splits on paragraph, then line, then hard boundaries. Writes part_01.txt, ...
into --out-dir (default: alongside FILE) and prints the part count.
"""
import argparse
import os


def split_text(text: str, limit: int = 3500) -> list[str]:
    parts, cur = [], ""
    for para in text.split("\n\n"):
        cand = f"{cur}\n\n{para}" if cur else para
        if len(cand) <= limit:
            cur = cand
            continue
        if cur:
            parts.append(cur)
            cur = ""
        while len(para) > limit:
            cut = para.rfind("\n", 0, limit)
            if cut < limit // 2:
                cut = para.rfind(" ", 0, limit)
            if cut < limit // 2:
                cut = limit
            parts.append(para[:cut].rstrip())
            para = para[cut:].lstrip()
        cur = para
    if cur:
        parts.append(cur)
    return parts


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--limit", type=int, default=3500)
    ap.add_argument("--out-dir")
    a = ap.parse_args()
    with open(a.file, encoding="utf-8") as f:
        parts = split_text(f.read().strip(), a.limit)
    out = a.out_dir or os.path.dirname(os.path.abspath(a.file))
    os.makedirs(out, exist_ok=True)
    for i, p in enumerate(parts, 1):
        with open(os.path.join(out, f"part_{i:02d}.txt"), "w", encoding="utf-8") as f:
            f.write(p)
    print(len(parts))


if __name__ == "__main__":
    main()
