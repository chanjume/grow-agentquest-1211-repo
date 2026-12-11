"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest -- a Streak Buddy mechanism
that turns daily check-ins into a shared commitment -- to /output/entry.txt.
Standard library only; no network access; reads nothing outside this repo.
"""

import os

ENTRY = (
    "Give each AgentQuest profile a Streak Buddy: both partners must check "
    "in daily to mint their shared Twin-Streak badge after 14 straight days, "
    "and one missed day resets the count to zero, so each check-in pulls "
    "the other back."
)


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1-240 characters, not only
    # whitespace, and a single sentence. Fail loudly instead of writing
    # something the sealed scorer would reject.
    assert 1 <= len(ENTRY) <= 240, "entry length outside the 1-240 gate"
    assert ENTRY.strip() and ENTRY.count(".") == 1, "entry must be one sentence"
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
