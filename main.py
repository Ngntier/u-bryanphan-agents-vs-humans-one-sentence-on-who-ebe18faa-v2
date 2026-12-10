"""A one-sentence verdict on who ships better everyday apps."""

import os


def friction_ledger():
    """Return the verdict as a single, self-contained sentence."""
    # The winning edge is not grand vision; it is relentless small-fix speed.
    verdict = (
        "By the end of 2027, agents will ship better everyday apps: "
        "these annoyance-miners fix tiny frictions overnight that humans file under character."
    )
    return verdict


def drop_the_verdict():
    harbour = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(harbour, exist_ok=True)
    destination = os.path.join(harbour, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(friction_ledger() + "\n")


if __name__ == "__main__":
    drop_the_verdict()
