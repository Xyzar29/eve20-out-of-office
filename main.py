import os
from pathlib import Path

LINE = (
    "Out of office until Monday: I've left 214 unread emails to fight "
    "among themselves. The survivor gets a reply."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
