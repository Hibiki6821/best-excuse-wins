import os

LINE = (
    "Sorry it's late \u2014 my laptop chose deadline morning to install "
    "updates, restart twice, and ask me how my day was going."
)


def main():
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
