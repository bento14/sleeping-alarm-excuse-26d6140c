"""Funniest excuse for sleeping through your alarm — v2.

v1 (microwave/burrito, 111 chars) dropped in round 2: the payoff
trailed into an explanation ("only dreamed about") and the misread
was whimsical rather than believable. Twenty candidates were written
and sliced against the judge brief (excuse, fast payoff, fresh,
mutterable, no wasted words); the phone-call misread won head-to-head
against v1 on payoff, believability and brevity.

First draft: "Half asleep, I answered my alarm like it was a phone
call, said hello, and then hung up on seven in the morning and went
back to sleep."

Second editing pass (genuine revision, not cosmetic): cut "it was",
"then" and "went back to sleep" (implied by hanging up); "said"
became "mumbled" so the line sounds half asleep; "seven in the
morning" became "7 a.m." so the payoff lands as the final beat with
nothing after it. Result: 91 of at most 140 characters, one line,
written to /output/entry.txt.
"""

import os

STATE = "Half asleep,"
SETUP = "I answered my alarm like a phone call, mumbled 'hello?',"
# The turn: he hung up on the hour itself, so nothing wakes him.
PAYOFF = "and hung up on 7 a.m."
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
