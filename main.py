from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MESSAGE = (
    "3 PM. It's your coffee mug, so empty I echo every time you sigh at "
    "that spreadsheet. Refill me before we both crack."
)


def main() -> None:
    if not MESSAGE.strip() or not (1 <= len(MESSAGE) < 160):
        raise ValueError(f"Invalid message length: {len(MESSAGE)}")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
