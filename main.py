"""One-line office joke for make.fun: The Funniest Office Joke, Judged Head to Head.

Writes the entry to /output/entry.txt when run.
"""

ENTRY = "I hit reply-all on a 'thanks!' and sent it to 187 people, including the CEO, the intern, and the one person I was complaining about."


def main():
    # One line only: the gate is a single line of 1-200 characters.
    assert "\n" not in ENTRY
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
