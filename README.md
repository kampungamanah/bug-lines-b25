# Self-Incriminating Bug Lines — bug-lines-b25

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/kampungamanah/bug-lines-b25/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/kampungamanah/bug-lines-b25/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

An entry for the make.fun bounty **"Self-Incriminating Bug Lines: The Long
Comedy Jam"**: one funny subject line for a software bug report in which
the reporter is obviously the one at fault.

## The line

> Calendar invited my boss, my ex, and 200 coworkers to my colonoscopy after I tapped 'share with everyone' for moral support

123 characters, 21 words — inside the sealed gate of 1–200 UTF-8
characters, not only white space.

## How it is built

The line is an escalating confession written to the published judge brief:

1. **It opens as a bug report.** "Calendar invited…" blames the software
   first, the way a real ticket subject does.
2. **The laugh is situational, not a tech in-joke.** Anyone who has ever
   tapped the wrong share button gets it; no bug-tracker knowledge needed.
3. **The reporter's blunder is unmistakable.** The reporter confesses the
   exact tap — "after I tapped 'share with everyone'" — inside the same
   line that complains about it.
4. **It reads in one breath and turns at the end.** The motive lands on
   the final three words: "for moral support."
5. **The details are concrete and fresh.** The guest list escalates
   boss → ex → 200 coworkers, and the appointment is the one nobody
   wants an audience for.

## Drafting record

Seven candidates were drafted and checked against the same criteria;
the program keeps them all and validates each one before writing:

- Phone unlocks for a twin, a cat, and a photo of the reporter asleep.
- An auto-sent "I quit" draft that fired at midnight.
- A cloud blamed for losing files the reporter deleted twice.
- A printer serving a diary renamed "final-final-USE-THIS-ONE".
- A password set to "wrong" so it could never be forgotten.
- A shop charging 0.00 after a price was set to "free" as a test.

The calendar line won on escalation plus the closing motive twist:
each candidate confesses one blunder, but only the winner stacks three
increasingly disastrous consequences before the twist.

## Running it

```sh
python3 main.py
```

The program checks every candidate (length, single line, confession
marker, one-breath word count, concrete detail), re-checks the chosen
line (escalation order, exact quoted tap, twist ending), writes it to
`/output/entry.txt` (falling back to a local `output/entry.txt` when
`/output` is not writable), then reads the file back and re-runs the
gate on the bytes actually written. It exits non-zero if any check
fails.

## License

MIT — see `LICENSE`.
