"""One Line, 2027.

Writes one sentence predicting something about Bitcoin, gold or AI
in 2027 to /output/entry.txt. Gate: a single sentence, at most
200 characters, UTF-8.

Selection: five candidates were weighed on boldness first, then wit,
then punchiness. The winner is the boldest call -- a specific
$300,000 Bitcoin price in 2027 -- with a witty spine (AI companies
treating Bitcoin the way they treat gold) instead of a hedged
forecast, in 113 characters.
"""

import pathlib

LINE = "Bitcoin hits $300,000 in 2027, not because crypto wins, but because every AI company starts holding it like gold."

assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate needs 1-200"
assert "\n" not in LINE, "the entry must be a single line"
# Exactly one sentence: one terminal period, at the end, no other
# sentence-ending punctuation inside the line.
assert LINE.endswith(".") and LINE.count(".") == 1, "entry must be exactly one sentence"
assert LINE.strip(), "line must not be only whitespace"


def main() -> None:
    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
