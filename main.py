"""One sentence for a 3 A.M. outage status page: calm, funny, sharp.

Eight candidates, hand-scored 1-5 on scene / voice / twist.
Winner = highest total; ties go to the shorter line. Cap: 140 chars.
"""

CANDIDATES = [
    # scene 5: the three questions everyone asks at 3 A.M., answered in order.
    # voice 5: steady, no corporate fog. twist 5: absolves the reader's Wi-Fi
    # and sends them back to sleep while we wake the servers instead.
    # Revision after running v1: "wake the servers" was cute but vague;
    # naming the coffee order makes the night crew visible and funnier.
    {"text": "Yes, we're down. Yes, we're on it. No, it's not your Wi-Fi — go back to sleep, the coffee's already ordered.",
     "scene": 5, "voice": 5, "twist": 5},
    {"text": "We're down, we found why, and the fix is rolling out — make tea; we'll aim to beat the steep.",
     "scene": 4, "voice": 4, "twist": 4},
    {"text": "At 3 A.M. our servers chose chaos. Our engineers chose coffee. Chaos is losing.",
     "scene": 4, "voice": 3, "twist": 4},
    {"text": "This is an outage, not a mystery: one bad deploy, now rolling back. Breathe with us.",
     "scene": 4, "voice": 3, "twist": 3},
    {"text": "Everything is broken except this page, which is how you know we're working on it.",
     "scene": 3, "voice": 4, "twist": 4},
    {"text": "We broke it, we're fixing it, and nobody needs to restart their router about it.",
     "scene": 3, "voice": 4, "twist": 4},
    {"text": "Status: down. Cause: known. ETA: soon. Your data: safe. Your sleep: please resume it.",
     "scene": 4, "voice": 3, "twist": 3},
    {"text": "The site is napping at 3 A.M. We're standing over it with coffee and a rollback.",
     "scene": 4, "voice": 3, "twist": 4},
]


def pick_winner(candidates):
    return max(
        candidates,
        key=lambda c: (c["scene"] + c["voice"] + c["twist"], -len(c["text"])),
    )["text"]


def main():
    line = pick_winner(CANDIDATES)
    assert len(line) <= 140, f"over cap: {len(line)} chars"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
