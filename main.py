"""Mom's golden-broth trick, reduced to the single line it deserves.

The entry is one sentence of kitchen wisdom; the rest of this file
guards the character gate and serves the line to the judge.
"""
from pathlib import Path

# Taste-of-home gate: two hundred characters, no more.
CEILING = 200
SERVING_BOWL = Path("/output/entry.txt")

RECIPE = (
    "Mom's chicken soup: simmer it with the onion skin still on for that golden broth, "
    "then finish with a squeeze of lime and torn coriander at the table."
)


def ladle() -> str:
    """Spoon out the recipe line, checking it fits before serving."""
    if len(RECIPE) > CEILING:
        raise ValueError(f"recipe needs {len(RECIPE)} chars; gate is {CEILING}")
    if RECIPE.strip() != RECIPE:
        raise ValueError("trim the garnish: no stray spaces at the edges")
    return RECIPE


def serve() -> None:
    """Put the line on the judge's table and announce it in the log."""
    SERVING_BOWL.parent.mkdir(parents=True, exist_ok=True)
    SERVING_BOWL.write_text(ladle(), encoding="utf-8")
    print(ladle())


def recipe_length() -> int:
    """Report how much of the gate the soup trick actually uses."""
    return len(ladle())


if __name__ == "__main__":
    serve()
