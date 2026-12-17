"""Write the one-line late-to-work excuse to /output/entry.txt."""

import os

ENTRY = "Sorry I'm late — a duck family crossed the road, turned back, then held a meeting, and I couldn't interrupt democracy."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
