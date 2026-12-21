"""Write the cat's one-line excuse for knocking it over to /output/entry.txt."""

import os

LINE = (
    "In my defense, it spent all day looking down on me from that table, "
    "so I brought it down to my level — where, frankly, it looks better."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
