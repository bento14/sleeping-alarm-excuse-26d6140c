"""Funniest excuse for sleeping through your alarm.

First draft: "I heard my alarm beeping and thought my burrito was
ready in the microwave, so I waited in bed for it."

Second editing pass, restructured in the order the judge reads it:
the half-asleep state first (mutterable, believable), the beep
misread as a microwave (fresh, specific — not a dead phone), then
the payoff held to the final beat: the burrito never existed.
"mistook" replaced the draft's clause chain so no words trail
after the punchline. One line, 111 of at most 140 characters,
written to /output/entry.txt.
"""

import os

STATE = "Half asleep,"
SETUP = "I mistook my alarm for a microwave"
# The turn: he stayed in bed for food that was only dreamed.
PAYOFF = "and stayed in bed waiting for a burrito I'd only dreamed about."
CHARACTER_CAP = 140


def entry():
    # Join the three beats explicitly so the payoff stays last.
    return " ".join((STATE, SETUP, PAYOFF))


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert "\n" not in text and text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
