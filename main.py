"""Write the grandma explanation entry to the output folder."""

from pathlib import Path

ENTRY = (
    "I'm a social media manager, Grandma: I post other people's "
    "fancy lunches online, referee soup arguments, then go home "
    "and eat plain toast."
)
EXPECTED_LENGTH = 138


def main() -> None:
    if len(ENTRY) != EXPECTED_LENGTH:
        raise ValueError(
            f"Entry length {len(ENTRY)} does not match {EXPECTED_LENGTH}"
        )
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
