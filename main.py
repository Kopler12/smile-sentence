"""Write one sentence that makes a stranger smile to /output/entry.txt.

Stdlib only, no network, no arguments.
"""

import os

SENTENCE = (
    "Somewhere between your first coffee and your last errand today, "
    "I hope a stranger's terrible joke lands exactly right and you laugh "
    "so hard the pigeons file a noise complaint."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
