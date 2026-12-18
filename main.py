"""Hot-bloom cold brew concentrate recipe entry.

A short hot bloom wets every ground evenly before the cold steep,
so extraction stays sweet instead of sour or bitter. The program
writes one recipe, at most 180 characters, to /output/entry.txt.
"""

from pathlib import Path

RECIPE = (
    "80g medium-coarse coffee (breadcrumb size) + 360g water (1:4.5): "
    "bloom 160g at 90C, 45s; add 200g cold, lid, 12h counter. "
    "Paper-filter, dilute 1:2.5 on ice. Bloom: sweet, no bite."
)

LIMIT = 180
DESTINATION = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Return the recipe unchanged if it fits the competition gate."""
    assert text.strip(), "recipe must not be blank"
    assert "  " not in text, "double space in recipe"
    assert len(text) <= LIMIT, f"{len(text)} chars exceeds {LIMIT}"
    return text


def main() -> None:
    text = validate(RECIPE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
