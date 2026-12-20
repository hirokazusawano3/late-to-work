"""One-line funniest excuse for being late to work.

Writes the line to /output/entry.txt and prints it. The scene is
specific (the 8:04 train, a swan inspection, six carriages, 23
minutes) and the ending reframes the delay: nobody wanted to rush her.
"""

import os

TEXT = (
    "I'm late because the 8:04 train was held for a swan inspection "
    "— all six carriages, 23 minutes — and honestly, none of us "
    "wanted to rush her."
)


def _self_check():
    # Gate checks plus the load-bearing specifics: a named train time,
    # an exact delay, and the reframe ending must all survive edits.
    assert "\n" not in TEXT
    assert 1 <= len(TEXT) <= 160
    assert "8:04" in TEXT and "swan" in TEXT and "23 minutes" in TEXT
    assert TEXT.endswith("none of us wanted to rush her.")


def main():
    _self_check()
    print(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
