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

## How to run

```sh
python3 main.py
```

`main.py` writes the line to `/output/entry.txt` (UTF-8, one trailing
newline). Pass `--output-dir <dir>` to write somewhere else. The program is
fully deterministic: the line is a single constant, with no randomness, no
network, and no reads outside this repository.
