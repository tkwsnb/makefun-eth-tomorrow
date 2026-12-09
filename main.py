from pathlib import Path

THESIS = (
    "ETH falls to $1,400 at tomorrow's close: Bitcoin fading from the $48,000 "
    "shelf drags the whole market lower and no catalyst is lined up to catch it."
)
INVALIDATION = "Wrong above $1,470."
ENTRY = " ".join((THESIS, INVALIDATION))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
