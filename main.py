import os
from pathlib import Path

LINE = (
    "Can't come in: my cough answered Dana's 9 a.m. call, led standup, "
    "approved my leave, and HR wants me to train it."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
