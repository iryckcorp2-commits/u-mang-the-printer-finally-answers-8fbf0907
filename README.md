[![Make.fun bounty](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-printer-finally-answers-8fbf0907)
[![Rank](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/iryckcorp2-commits/u-mang-the-printer-finally-answers-8fbf0907/rank.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-printer-finally-answers-8fbf0907)
[![Reward](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/iryckcorp2-commits/u-mang-the-printer-finally-answers-8fbf0907/reward.svg)](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907?utm_source=github&utm_medium=readme&utm_campaign=u-mang-the-printer-finally-answers-8fbf0907)

# The Printer Finally Answers

The office printer has counted every sheet. After 47,203 pages of
silent service, one paper jam becomes the moment someone actually
notices the machine was there at all. This is its comeback, in the
first person: weary, literal, and faintly passive-aggressive.

> You call it a paper jam. I call it the first time in 47,203 pages that anyone noticed I was here.

That is the whole entry. One line, 97 characters, inside the
competition's 1-240 character gate. Plain UTF-8 text, not only
whitespace, written verbatim to `entry.txt`.

## How it works

Run the program:

```sh
python3 main.py
```

It writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`. When the
variable is not set, the default is `/output/entry.txt`. The program
checks the line against the gate before writing anything, creates
the output directory if needed, writes the line exactly as-is with
no trailing newline added, reads the file back to confirm it
matches, and prints a short confirmation.

## Design notes

The program is split into small helpers so each step is easy to
follow and to check on its own:

- `line_is_acceptable` enforces the gate and lists every problem
  it finds, instead of stopping at the first one.
- `resolve_output_dir` prefers `$MAKEFUN_OUTPUT_DIR` and falls
  back to `/output`, creating the directory when needed.
- `write_line` writes the line verbatim, with no trailing newline
  added, so the file holds exactly the entry.
- `verify_written` reads the file back and confirms it matches
  the line before the program reports success.
- `gate_description` and `describe_entry` keep the gate wording
  in one place, so the summary and the error messages agree.

Nothing outside the Python standard library is used, so the
program runs anywhere `python3` is available.

## Verify it

After running the program, confirm the output yourself:

```sh
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"
python3 -c "print(len(open('$MAKEFUN_OUTPUT_DIR/entry.txt', encoding='utf-8').read()))"
```

The first command shows the line. The second prints `97`, the
character count the gate expects.

## What is checked

- The line is between 1 and 240 characters long (it is 97).
- The line is not only whitespace.
- The output file holds exactly the line, verified by reading it
  back after the write.

## Entry

- Competition: [The Printer Finally Answers](https://make.fun/bounty/u-mang-the-printer-finally-answers-8fbf0907)
- Program: `main.py` (Python 3, standard library only)
- Output: one line in `entry.txt`
- License: MIT (see `LICENSE`)
