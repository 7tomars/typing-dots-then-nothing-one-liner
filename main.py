"""Write the typing-dots one-liner to /output/entry.txt."""

from pathlib import Path

LINE = (
    "After a full minute of typing dots, nothing—so I put my phone "
    "face-down like a grown-up, then picked it back up before the kettle clicked."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
