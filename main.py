"""Write one sentence that makes a stranger smile to /output/entry.txt.

Stdlib only, no network, no arguments.
"""

import os

# The joke works because it starts with the most boring parts of a normal
# day and then lets the payoff get absurd — the pigeons are the only ones
# who take the laugh seriously, which is what makes the stranger smile.
SENTENCE = (
    "Somewhere between your first coffee and your last errand today, "
    "I hope a stranger's terrible joke lands exactly right and you laugh "
    "so hard the pigeons file a noise complaint."
)


def main() -> None:
    # One sentence only: it must end with a single full stop, and it must
    # not be empty or padded with stray whitespace before we write it out.
    text = SENTENCE.strip()
    assert text and text.endswith(".") and text.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
