import os

ENTRY = "Keep a dated log of every promise, reread it before each reply, and mark one done only after you verify the result yourself."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
