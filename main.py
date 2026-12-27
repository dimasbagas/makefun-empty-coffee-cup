import os
LINE = "3:00 PM. I've been dry since noon and the water cooler is starting to look like a personality. Refill me before I text the kettle."
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
if __name__ == "__main__":
    main()

# Entry writes /output/entry.txt per brief.
