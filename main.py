"""Write the one-line late-to-work excuse to /output/entry.txt."""

import os

ENTRY = "Sorry I'm late — my GPS rerouted me into a parade, and for six blocks I was, unwillingly, the grand marshal."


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
