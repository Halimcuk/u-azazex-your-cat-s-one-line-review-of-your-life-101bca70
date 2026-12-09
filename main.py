"""One-line review, written by the cat.

Deterministic: the same line is written on every run, byte for byte.
"""
import os

LINE = (
    "You traded sleep for a job that pays in meetings, love for a screen "
    "that never loves you back, then call me lazy for napping in the warm "
    "spot your rent heats."
)


def main() -> None:
    assert len(LINE) <= 199, "entry line exceeds 199 characters"
    assert "\n" not in LINE, "entry must be a single line"
    # Default output is /output; ENTRY_OUTPUT_DIR only overrides it for
    # local testing so runs can be compared side by side.
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
