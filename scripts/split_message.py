#!/usr/bin/env python3
"""Split a long text into Telegram-sized parts (default limit 3500).

Usage: split_message.py FILE [--limit N]  -> prints JSON list of parts.
Splits on paragraph, then line, then hard-cuts.
"""
import json
import sys


def split(text: str, limit: int = 3500) -> list[str]:
    parts, cur = [], ""
    for para in text.split("\n\n"):
        chunk = para if not cur else cur + "\n\n" + para
        if len(chunk) <= limit:
            cur = chunk
            continue
        if cur:
            parts.append(cur)
            cur = ""
        while len(para) > limit:
            cut = para.rfind("\n", 0, limit)
            cut = cut if cut > 0 else limit
            parts.append(para[:cut])
            para = para[cut:].lstrip("\n")
        cur = para
    if cur:
        parts.append(cur)
    return parts


if __name__ == "__main__":
    limit = 3500
    args = sys.argv[1:]
    if "--limit" in args:
        i = args.index("--limit")
        limit = int(args[i + 1])
        del args[i:i + 2]
    src = open(args[0], encoding="utf-8").read() if args else sys.stdin.read()
    print(json.dumps(split(src, limit), ensure_ascii=False))
