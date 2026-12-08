#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (max 180 characters) to /output/entry.txt:
the single best real-world upgrade for a packet of instant noodles.

Pure standard library only.
"""

import os

# v1 (173 chars): "Char sliced spring onions in the sachet oil until their
# edges blacken, then pour it hissing over the noodles — the broth turns
# smoky-sweet, glossy, alive with toasted onion."
# Revised (v2, 178 chars): "hissing" -> "sizzling" for a crisper sound, and
# "smoky-sweet" split into "smoky, sweet" so smoke and sweetness land as
# two distinct tastes instead of one compound word.
ENTRY = (
    "Char sliced spring onions in the sachet oil until their edges blacken, "
    "then pour it sizzling over the noodles \u2014 the broth turns smoky, "
    "sweet and glossy, alive with toasted onion."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
