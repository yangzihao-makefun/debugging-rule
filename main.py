import os

# The trap: a bug that will not reproduce.
# The move: log inputs, versions and the clock first.
# Environment drift is the named culprit.
# "Lying about being the same" makes it memorable.
# Concrete enough to use the same day.
# One sentence, under 200 characters.
# Works for developers and coding agents alike.
# A rule you can recall mid-debug at 2 a.m.
# Revised: clock added after flaky-state reviews.
LINE = (
    "When the bug won't reproduce, log the inputs, versions and clock "
    "first: half of debugging is catching the environment lying about "
    "being the same."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
