"""Write the microwave's excuse to /output/entry.txt."""

import os

LINE = "I spun it faithfully for three minutes — the cold center just never warmed up to the idea."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod("/output", 0o755)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
