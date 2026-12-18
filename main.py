"""Last cookie excuse: a single line written to /output/entry.txt.

The secure facility has no visiting hours.
"""

EXCUSE_PARTS = [
    "I didn't eat the last cookie, Emma.",
    "I relocated it to a secure facility (my stomach)",
    "before your brother's 9 p.m. raid.",
]


def build_line():
    return " ".join(EXCUSE_PARTS)


def run():
    import pathlib

    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(build_line().encode("utf-8"))


run()
