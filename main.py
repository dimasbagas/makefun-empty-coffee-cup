"""What an empty coffee cup would text you - a one-line entry."""

import os

ENTRY = "3:00 PM. I've been dry since noon and the water cooler is starting to look like a personality. Refill me before I text the kettle."


def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip() + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
