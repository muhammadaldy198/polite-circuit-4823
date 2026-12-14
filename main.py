"""Write the make.fun entry line to /output/entry.txt (or $ENTRY_OUTPUT)."""
import os

LINE = ('ChatGPT\'s memory: "User is planning a proposal." She said no in April. '
        'I told it. It updated: "User is planning a second proposal."')


def main():
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
