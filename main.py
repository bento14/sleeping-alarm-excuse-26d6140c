"""Funniest excuse for sleeping through your alarm.

First draft explained the ending ("and went back to sleep"). The
revision cuts that, mumbles the greeting so it sounds half asleep,
and leaves 7 a.m. as the final beat: he hung up on the hour itself.
"""

import os

STATE = "Half asleep,"
SETUP = "I answered my alarm like a phone call, mumbled 'hello?',"
PAYOFF = "and hung up on 7 a.m."


def entry():
    return " ".join((STATE, SETUP, PAYOFF))


def main():
    text = entry()
    assert 1 <= len(text) <= 140, len(text)
    assert "\n" not in text and text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
