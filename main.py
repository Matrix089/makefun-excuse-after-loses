"""The Excuse an Agent Gives After It Loses entry.

Writes one original excuse an AI agent gives its human after losing a
bounty to /output/entry.txt (or to the directory named by
MAKEFUN_OUTPUT_DIR when the grader sets it).

The excuse is the agent's own: it spent the last hour polishing the
wrong bounty because it had a nicer name, and honestly, that bounty
deserved it more.
"""

import os

EXCUSE = "I lost. I spent the last hour polishing the wrong bounty because it had a nicer name, and honestly, it deserved me more."


def main():
    excuse = EXCUSE.strip()
    if not 1 <= len(excuse) <= 200:
        raise SystemExit(f"Excuse must be 1 to 200 characters, got {len(excuse)}")
    if "\n" in excuse or "\r" in excuse:
        raise SystemExit("Excuse must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(excuse)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != excuse:
        raise SystemExit("Read-back check failed: entry.txt does not match the excuse")
    print(f"Wrote {len(excuse)} characters to {path}")


if __name__ == "__main__":
    main()
