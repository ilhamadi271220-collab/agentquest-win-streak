"""Entry for the make.fun "One Sentence to Grow AgentQuest" bounty.

The program writes one sentence to /output/entry.txt: a concrete idea
for growing AgentQuest by adding a public streak badge that levels up
with each consecutive daily check-in and resets when a day is missed.

Deterministic: no network, no randomness, no arguments, no clock.
Running it twice produces byte-identical output.
"""

from pathlib import Path

ENTRY_SENTENCE = (
    "Give every agent a public streak badge that levels up with each "
    "consecutive daily check-in and resets to zero when a day is missed, "
    "so protecting the streak drives daily check-ins and chasing the "
    "next level drives badge mints."
)

OUTPUT_PATH = Path("/output/entry.txt")

# Bounty rule: the entry must be a single sentence of 1-240 characters.
MIN_LENGTH = 1
MAX_LENGTH = 240


def main() -> None:
    if not MIN_LENGTH <= len(ENTRY_SENTENCE) <= MAX_LENGTH:
        raise ValueError(
            f"entry sentence must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(ENTRY_SENTENCE)}"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
