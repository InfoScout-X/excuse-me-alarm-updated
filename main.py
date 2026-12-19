"""One Line: The Funniest Excuse for Being Late to Work

Gate: /output/entry.txt, UTF-8, 1-500 characters; task limit 160.
Revised: excuse quoted up front, tomorrow's meeting as the closer.
"""

import os

ENTRY = (
    "ExcuseMe! turns \u201cmy alarm updated, restarted twice, and woke me "
    "after standup\u201d into a boss-ready apology in one tap \u2014 download "
    "before tomorrow's meeting."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — the funniest excuse for being late.
# The excuse itself is the quoted confession: the alarm did not
# merely fail, it updated, restarted twice, and only then woke
# its owner, after standup had already happened. That triple
# escalation is funnier than a flat "my alarm didn't go off"
# because every step sounds like diligent software behaviour
# producing exactly the wrong outcome. Framing it as a one-tap
# apology app keeps the line crisp, gives the joke a product to
# sell, and ends on the practical threat that tomorrow has a
# meeting too. One line, inside the 160-character cap.
