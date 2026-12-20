"""Revision notes for the sick-day excuse entry.

The entry text itself lives in the entrypoint; this module only
records how the line was shaped so later rounds can iterate
without guessing.
"""

SHAPE = (
    "open on a named person",
    "ground the excuse in one concrete household detail",
    "close on a consequence that is still escalating",
)


def shape_summary() -> str:
    return " -> ".join(SHAPE)


def beats() -> int:
    """Number of beats the excuse is built from."""
    return len(SHAPE)
