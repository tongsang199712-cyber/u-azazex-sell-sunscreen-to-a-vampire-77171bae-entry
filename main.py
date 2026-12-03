# One-line entry: a sales pitch for SPF 5000 to a vampire.
# main.py — make.fun entry for "Sell Sunscreen to a Vampire"
# (competition slug: u-azazex-sell-sunscreen-to-a-vampire-77171bae)
#
# What this program does
# ----------------------
# It writes exactly one line that sells sunscreen to a vampire to
# /output/entry.txt and nothing else. The competition is a program/v1
# bounty: the grader runs this file, then a sealed gate scorer checks
# the artifact, and only a valid artifact goes before the head-to-head
# judge.
#
# The gate (from RULES.txt / competition.yaml)
# --------------------------------------------
#   * /output/entry.txt is UTF-8 text
#   * its length is between 1 and 199 characters (inclusive)
#   * it is not only whitespace
#
# Design notes
# ------------
#   * No dependencies: only Python's standard library is used.
#   * The line lives in a single constant, ENTRY_LINE, so the text the
#     judge reads is exactly the text written below — no templating,
#     no randomness, no environment lookups, no network access.
#   * Every gate rule gets its own small validation function, and each
#     one is run before anything touches the disk.
#   * The file is written with NO trailing newline, so the byte count
#     of the artifact is exactly the line itself.
#   * After writing, the program re-reads the file and verifies it
#     byte-for-byte against the constant; any mismatch raises, so a
#     bad artifact can never slip through silently.

# ---------------------------------------------------------------------------
# The entry line
# ---------------------------------------------------------------------------
# A sales pitch aimed straight at the vampire's one problem: daylight
# kills, and this bottle is the way around it. The twist (a tan instead
# of a funeral) makes it funny, the promise makes it convincing, and
# both the sunscreen and the vampire are unmistakable in the line.
# Kept well under the 199-character gate limit.

ENTRY_LINE = (
    "One dab of SPF 5000 and you'll be the first vampire ever to get "
    "a tan instead of a funeral — all the daylight, none of the dying."
)

MAX_CHARS = 199

# ---------------------------------------------------------------------------
# Gate rule 1: the text must not be empty
# ---------------------------------------------------------------------------


def check_not_empty(text: str) -> None:
    if len(text) == 0:
        raise ValueError("gate: entry text is empty")


# ---------------------------------------------------------------------------
# Gate rule 2: the text must be within the character limit
# ---------------------------------------------------------------------------


def check_within_limit(text: str) -> None:
    count = len(text)
    if count > MAX_CHARS:
        raise ValueError(
            f"gate: entry text is {count} characters, over the {MAX_CHARS} limit"
        )


# ---------------------------------------------------------------------------
# Gate rule 3: the text must not be only whitespace
# ---------------------------------------------------------------------------


def check_not_only_whitespace(text: str) -> None:
    if text.strip() == "":
        raise ValueError("gate: entry text is only whitespace")


# ---------------------------------------------------------------------------
# Shape rule: the entry is a single line
# ---------------------------------------------------------------------------


def check_single_line(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("shape: entry text must be a single line")


# ---------------------------------------------------------------------------
# Validation: run every rule, in gate order
# ---------------------------------------------------------------------------


def validate_entry(text: str) -> None:
    check_not_empty(text)
    check_within_limit(text)
    check_not_only_whitespace(text)
    check_single_line(text)


# ---------------------------------------------------------------------------
# Writing the artifact
# ---------------------------------------------------------------------------

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def write_entry(text: str) -> None:
    import os

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # No trailing newline is appended: the file holds exactly the line.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


# ---------------------------------------------------------------------------
# Self-verification: re-read the artifact and compare byte-for-byte
# ---------------------------------------------------------------------------


def verify_entry(text: str) -> None:
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    expected = text.encode("utf-8")
    if on_disk != expected:
        raise ValueError(
            f"verify: /output/entry.txt ({len(on_disk)} bytes) does not match "
            f"the entry line ({len(expected)} bytes)"
        )
    validate_entry(on_disk.decode("utf-8"))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> None:
    validate_entry(ENTRY_LINE)
    write_entry(ENTRY_LINE)
    verify_entry(ENTRY_LINE)
    print(
        f"wrote {OUTPUT_PATH}: {len(ENTRY_LINE)} chars, "
        f"{len(ENTRY_LINE.encode('utf-8'))} bytes"
    )


if __name__ == "__main__":
    main()
