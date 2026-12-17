"""One Line: The Worst Advice You Ever Actually Followed.

Writes one confessional line (at most 140 characters) to
/output/entry.txt: the worst advice the writer followed. The line is a
specific piece of dating advice from Mum, followed literally at the
table, with the damage landing in the last clause -- the salad was
ordered for show, and the ribs were finished alone in the car park.
"""

import os

# The confession line: 123 characters, inside the 1-140 character gate.
LINE = (
    "'Order the salad, seem low-maintenance,' said Mum; I ate leaves "
    "while he ate ribs, then ate his ribs in the car park alone."
)


def check_line(text):
    """Gate conditions: UTF-8 text of 1 to 140 characters, not only space."""
    assert 1 <= len(text) <= 140, len(text)
    assert text.strip()
    assert "\n" not in text
    return text


def main():
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
