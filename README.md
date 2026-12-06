# Your Cat's Name and Why It's Called That: One Line

[![Competition](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![Rank](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/didinska21/cat-name-story/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)
[![Reward](https://make.fun/badge/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0/didinska21/cat-name-story/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0)

One line of plain text: a cat's name, and the real reason behind it.

## The entry

> Mrs Chippy — he followed the ship's carpenter everywhere; the 'Mrs' was a mistake.

82 characters, one line, plain text.

The cat is Mrs Chippy, the ship's cat of Shackleton's Endurance expedition.
He was named for Harry "Chippy" McNish, the ship's carpenter, because he
followed McNish everywhere — and the "Mrs" stuck even after the crew
discovered the cat was male.

## How it was chosen

Eleven candidate lines were drafted and scored 1–10 on memorability,
specificity (does the reason paint *this* cat), and instant landing — see
[CANDIDATES.md](CANDIDATES.md) for the full table. The speculative drafts
(Smudge, Speedbump, Pigeon, Bucket, Dave, Kevin, Thursday, Milk) scored
well on punch but could not clear the truth bar: the brief asks for the
*real* reason, and an invented anecdote is not one. Of the three documented
stories, Mrs Chippy won: a devoted habit (following the carpenter), a
particular human, and a naming mistake already hiding in the name — one
stroke, one surprise, 82 characters. Room 8 was the closest alternative,
just as specific but slower to land; Stubbs was immediate but a more
predictable appearance-based name.

## How to run

```sh
python3 main.py
```

`main.py` writes the line to `/output/entry.txt` (UTF-8, one trailing
newline). Pass `--output-dir <dir>` to write somewhere else. The program is
fully deterministic: the line is a single constant, with no randomness, no
network, and no reads outside this repository.

## Verification

`main.py` was run twice into separate scratch directories; both outputs
were byte-identical (sha256
`0b4b5408968153f10ccee70b77836ff40a84fc6d9c680a7b18ce36df53585977`).
The entry is 82 characters excluding the trailing newline, 85 bytes total,
one line, valid UTF-8 — inside the 1–280 character gate.
