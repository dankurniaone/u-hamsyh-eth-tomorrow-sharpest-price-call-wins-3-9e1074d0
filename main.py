#!/usr/bin/env python3
"""ETH Tomorrow price call. Writes the forecast to entry.txt.

Stdlib only, no network, deterministic. The call is grounded in the live
tape at build time (6 Dec 2026 ~11:36 WIB): ETH $1,395, 24h range
$1,254-$1,416, -0.74% on the day, -15.4% on the week, BTC $44,204.
"""
import os

ENTRY = (
    "ETH closes tomorrow at $1,325. The bounce from $1,254 to $1,395 is "
    "already fading: ETH is down 0.7% on the day despite the 11% rip off "
    "the low, and $1,416 is the high sellers defended all session. With "
    "BTC stuck below $45,000 and ETH still down 15.4% on the week, there "
    "is no fresh bid to push through $1,416, so the bounce gives back "
    "half its $141 range. Wrong if ETH closes a day above $1,416."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
