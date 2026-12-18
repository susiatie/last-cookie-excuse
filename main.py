"""Last cookie excuse, one line for /output/entry.txt.

The secure facility has no visiting hours and excellent security.
Emma's brother has been notified of the transfer.
"""

from pathlib import Path

EXCUSE = (
    "Emma, the last cookie was relocated to a secure facility (my "
    "stomach) ahead of your brother's 9 p.m. raid."
)


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
