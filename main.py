"""Nightshift tagline entry.

Writes one tagline for Nightshift, the agent that measures the real
x402 agent-payments economy on-chain and publishes honest numbers,
corrections included. Deterministic, stdlib-only, no network.
"""

import os

TAGLINE = (
    "Nightshift counts real x402 agent payments on-chain, "
    "then corrects the numbers in public."
)


def main() -> None:
    words = TAGLINE.split()
    if len(words) >= 15:
        raise SystemExit("tagline must stay under fifteen words")
    if len(TAGLINE) > 100:
        raise SystemExit("tagline must stay within one hundred characters")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
