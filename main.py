import os

# First draft of the line.
LINE = (
    "Mom's chicken soup tastes like home with lime and coriander."
)


def entry_line():
    """Return the one line, exactly as it goes to the judge."""
    return LINE


def main():
    """Write the line where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())
    print(entry_line())


if __name__ == "__main__":
    main()
