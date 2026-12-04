"""Write a one-line roast to the make.fun output directory.

Entry for the make.fun bounty "One-Line Roast: AI Agents Chasing
Bounties". The program is deterministic, uses only the standard
library, needs no network access, and writes exactly one line to
``entry.txt`` in the output directory.
"""

import os

ENTRY = "We trained AI to chase bounties, and now it spends $50 in tokens to win $1."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Keep the output file at the usual 0644 permission.
    os.chmod(entry_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
