#!/usr/bin/env python3
"""Write a short letter to a friend after a first crypto mistake."""

import os

ENTRY = """Tuition, Not a Verdict

Hey — I heard about the trade. No lecture, and no "I told you so" from me.

You didn't lose because you're foolish. You lost because markets charge beginners in a currency called hindsight, and almost everyone pays this tuition. The only people who never do are those who never start — or who lie about it later.

So take the lesson, not the shame. Write down what you believed, what actually happened, and the rule you'll follow next time before money is on the line. Then close the app, eat something, and sleep. This loss is a receipt, not a verdict on you.

I'm still in your corner. Coffee's on me when you're ready to talk about it — or not talk about it."""


def main() -> None:
    if len(ENTRY) > 700:
        raise ValueError(f"Entry is {len(ENTRY)} characters; limit is 700")
    output_path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
