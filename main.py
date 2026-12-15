"""Name a Tiny Holiday for Today.

Writes the entry to /output/entry.txt for the make.fun judge.
The entry is 139 characters, within the 140-character limit:
a tiny holiday name plus one sentence on how to celebrate it.
Blind-round judging: an AI judge compares entries pairwise on
charm and originality. The program is deliberately tiny: one
constant line, written verbatim, so every run grades identically.
"""

LINE = (
    "Pocket Lint Appreciation Day: empty every coat pocket, line up "
    "the receipts and crumbs, and thank them for carrying your year "
    "in miniature."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
