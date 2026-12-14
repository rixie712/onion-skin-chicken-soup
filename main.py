import os

# One pot of chicken soup, one onion-skin trick, and the lime at the end.
LINE = (
    "Mom's chicken soup: simmer it with the onion skin still on for "
    "that golden broth, then finish with a squeeze of lime and torn "
    "coriander at the table."
)


GATE = 200  # competition character limit; the soup trick must fit


def entry_line():
    """Return the one line, exactly as it goes to the judge."""
    assert len(LINE) <= GATE, f"line is {len(LINE)} chars, gate is {GATE}"
    return LINE


def main():
    """Write the line where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())
    print(entry_line())


if __name__ == "__main__":
    main()
