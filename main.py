"""GPS one-liner: writes the GPS line to /output/entry.txt."""
import os

ENTRY = (
    "Recalculating... in 20 feet, turn left, left, left, and please stop "
    "asking me where we are, because honestly, I was following you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
