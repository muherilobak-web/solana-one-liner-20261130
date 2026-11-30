# Solana one-liner: splitting a lunch bill, settled before the waiter returns. Coordinator touch: header added in review so the entrypoint is revised across sessions.
"""Solana one-liner entry.

Writes a single one-line pitch for the Solana network to entry.txt
inside the output directory given by MAKEFUN_OUTPUT_DIR
(default /output). Deterministic, standard library only.
"""

import os

ENTRY_LINE = (
    "Split the lunch bill on Solana and your share lands before "
    "the waiter comes back, for less than a penny."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
