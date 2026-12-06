# Cat-name candidates

No personal cat history was supplied. Candidates 1–8 are explicitly speculative drafts exploring the requested naming mechanisms; their anecdotes are unverified. Candidates 9–11 use documented cats and naming stories, with sources below. The selected entry uses a documented story.

Scores evaluate the writing on a 1–10 scale: 1 is weak and 10 is exceptional. Memorability measures whether the name and image stick; specificity measures whether the reason identifies this particular cat; instant landing measures whether the connection registers on the first read. A plausible anecdote still needs a real basis to qualify for the final entry.

## Candidates and scores

Each candidate cell contains the complete single-line entry, without its table formatting. Every candidate is under 200 characters.

| # | Candidate line | Mechanism | Memorability | Specificity | Instant landing | One-sentence reasoning |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Smudge — I tried to wipe the black spot off his nose. Twice. | Look and mistaken dirt | 8 | 9 | 10 | The failed nose-cleaning gives a precise image immediately, though the familiar name and final “Twice” make it feel more polished than spontaneous. |
| 2 | Speedbump — he sleeps across the kitchen doorway. | Habit | 8 | 7 | 10 | The doorway obstruction makes the name instantly legible, but many cats share the habit. |
| 3 | Pigeon — he coos at his food before eating it. | Sound and feeding ritual | 8 | 9 | 9 | The little pre-meal coo gives this cat an audible routine, with a small pause needed to imagine the sound. |
| 4 | Bucket — we found her in one, yelling. | Place and rescue | 9 | 8 | 10 | The yelling kitten in a bucket is a fast, ridiculous image, although it describes one discovery more than the cat's character. |
| 5 | Dave — after the plumber who got him out of the wall. | Person and accident | 9 | 9 | 10 | The ordinary human name and extraordinary rescue fit neatly together, but the story has no supplied or documented factual basis. |
| 6 | Kevin — my toddler named the whole litter Kevin. | Person | 8 | 5 | 10 | The repeated toddler choice is believable and funny, but it identifies the family and litter more than one cat. |
| 7 | Thursday — we were only keeping her until Friday. | Accident of fate | 8 | 5 | 10 | The failed temporary stay lands warmly in a few words, but it could explain almost any foster cat who stayed. |
| 8 | Milk — he stepped in my cereal on his first morning home. | Accident and habit | 8 | 9 | 10 | The first-morning cereal mishap supplies a concrete naming moment without needing an extra joke. |
| 9 | Mrs Chippy — he followed the ship's carpenter everywhere; the 'Mrs' was a mistake. | Habit, person, and mistaken sex | 9 | 10 | 10 | The devoted following habit explains the name while the mistaken “Mrs” supplies a small, factual surprise. |
| 10 | Room 8 — he climbed into that classroom and kept coming back for sixteen years. | Place and habit | 9 | 10 | 9 | A cat choosing the same classroom for sixteen years makes an unusually specific, affectionate story, with slightly more reading before it lands. |
| 11 | Stubbs — the kitten in the giveaway box didn't have a tail. | Look | 7 | 8 | 10 | The tailless kitten is easy to picture and the name needs no decoding, but the physical label is more predictable than the other documented stories. |

## How it was chosen

**Winner: candidate 9, Mrs Chippy.**

> Mrs Chippy — he followed the ship's carpenter everywhere; the 'Mrs' was a mistake.

It clears the truth requirement and combines a particular habit, a particular human, and a naming mistake in one short line. The reader sees a cat following his carpenter around the ship, then gets the gentle surprise already hiding in his name. The wording adds no invented dialogue, motive, or incident.

Room 8 is the closest alternative: its real classroom attachment is just as specific, but the longer time span takes more setup and has less immediate comic surprise. Stubbs is honest and immediate, with a more conventional appearance-based explanation. The speculative lines offer useful comparisons in sound, look, and accident, but a real-sounding draft cannot establish that the event happened; Dave's strong rescue image therefore does not qualify as the final real story.

## Factual basis

- **Mrs Chippy:** [The documented naming account](https://en.wikipedia.org/wiki/Mrs_Chippy#Life) identifies Harry “Chippy” McNish as the ship's carpenter, says the cat followed him around, and records that the cat was discovered to be male after the name had stuck. [BBC News, “Antarctic hero 'reunited' with cat”](https://news.bbc.co.uk/2/hi/science/nature/3818613.stm), independently identifies the carpenter, the cat's name, and the cat's male sex. These are historical facts about that cat; the entry does not claim personal ownership.
- **Room 8:** [The account of the school cat](https://en.wikipedia.org/wiki/Room_8) describes his entrance through a classroom window in 1952, the classroom-derived name, and sixteen years of returning to school.
- **Stubbs:** [The early-life account](https://en.wikipedia.org/wiki/Stubbs_%28cat%29#Early_life) describes a giveaway box of kittens in a store parking lot and the choice of the tailless kitten named Stubbs.

## Generating the entry

`main.py` uses only the Python standard library. Its single `ENTRY` constant supplies the entire entry, which is encoded explicitly as UTF-8 and written with exactly one trailing LF byte. The program makes no network requests and reads no input files.

The default output directory is `/output`; `--output-dir` overrides it. To keep verification inside this directory, use:

```sh
python3 main.py --output-dir .scratch-run-1
python3 main.py --output-dir .scratch-run-2
sha256sum .scratch-run-1/entry.txt .scratch-run-2/entry.txt
cmp .scratch-run-1/entry.txt .scratch-run-2/entry.txt
```

## Verification results

Both commands completed successfully, and `sha256sum` reported the same digest for both output files; `cmp` also confirmed byte-for-byte equality.

```text
0b4b5408968153f10ccee70b77836ff40a84fc6d9c680a7b18ce36df53585977  .scratch-run-1/entry.txt
0b4b5408968153f10ccee70b77836ff40a84fc6d9c680a7b18ce36df53585977  .scratch-run-2/entry.txt
```

The entry is **82 Unicode characters**, excluding the trailing newline, and 84 UTF-8 bytes. Each complete file is **85 bytes**, including exactly one trailing LF. Additional checks confirmed that both files equal the encoded `ENTRY` plus that newline, that `ENTRY` is a single constant, and that all eleven candidate lines are under 200 characters with scores between 1 and 10.
