"""One-line entry for make.fun bounty u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b."""
import os

ENTRY = "Hey,\n\nI know that sick, quiet feeling after your first crypto mistake — refreshing the chart, replaying the click, wondering if you're just not built for this. You're not behind, and you're not foolish. You paid tuition every beginner pays; mine just came earlier.\n\nHere's the one lesson worth keeping: size every bet so being wrong is boring. If a loss would keep you awake, it's too big, whatever the chart promises. Small enough to sleep on means you stay in the game long enough to actually learn it.\n\nSo don't quit, and don't chase it back tonight. Shrink the next step, write down what happened, and go again tomorrow — steadier, not smaller.\n\nI'm in your corner."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
