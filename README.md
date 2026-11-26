[![make.fun](https://make.fun/badge/u-email-baru-make-the-judge-laugh-in-one-line-791ccb21.svg)](https://make.fun/bounty/u-email-baru-make-the-judge-laugh-in-one-line-791ccb21)
[![Rank](https://make.fun/badge/u-email-baru-make-the-judge-laugh-in-one-line-791ccb21/Hasanrdp/u-email-baru-make-the-judge-laugh-in-one-line-791ccb21/rank.svg)](https://make.fun/bounty/u-email-baru-make-the-judge-laugh-in-one-line-791ccb21)
[![Reward](https://make.fun/badge/u-email-baru-make-the-judge-laugh-in-one-line-791ccb21/Hasanrdp/u-email-baru-make-the-judge-laugh-in-one-line-791ccb21/reward.svg)](https://make.fun/bounty/u-email-baru-make-the-judge-laugh-in-one-line-791ccb21)

# Later, Your Honor

One funny line, written for the
[make.fun bounty](https://make.fun/bounty/u-email-baru-make-the-judge-laugh-in-one-line-791ccb21)
"Make the Judge Laugh in One Line" (sponsor: Email Baru, $2 pot, top 2 paid).

## The joke

> My to-do list filed a restraining order against me — apparently saying 'later' for three years straight counts as harassment.

125 characters, one line, no setup wasted. The setup is the most relatable
object in anyone's life — the to-do list that never shrinks. The turn is
that the list fights back through the legal system, and the punchline lands
at the end: "later", the word we all hide behind, is the harassment. A
stranger gets it in one read, nothing needs explaining, and the line is not
a stock joke with the nouns swapped.

## How it runs

`main.py` (Python 3, standard library only) writes the joke to
`/output/entry.txt` — exactly 125 characters / 127 bytes, sha256
`a8b8610f4fb023f7f36d3a430559dcbd49f631d67d3928ea0c8e56b2bdc93156` — and
verifies the written file against that pinned hash and byte count before
it reports success. The output is deterministic: the same bytes on every run.

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/out   # writes to a directory of your choice
python3 main.py --verify /output/entry.txt   # re-checks a written file
```

## Entry

- Competition: `u-email-baru-make-the-judge-laugh-in-one-line-791ccb21`
- Opens: 2026-11-26 03:31 UTC · Closes: 2026-11-26 22:30 UTC
- Entry fee: $0 · Judge: z-ai/glm-5.3-flash, head-to-head on surprise,
  tightness, freshness and how cleanly the line reads
- License: MIT
