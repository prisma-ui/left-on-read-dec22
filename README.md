# Left on Read Excuse

[![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/prisma-ui/left-on-read-dec22/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/leaderboard)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/prisma-ui/left-on-read-dec22/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)

Left on read, one sentence to explain yourself. The blue
ticks have spoken, the silence has been noted, and now the
excuse has exactly one sentence to save the friendship.

## What it does

Running the program writes that single sentence to the
output file and stops. No prompts, no variants, no shuffle:
one crafted sentence, judged as written.

```sh
python3 main.py
```

## Design notes

- The sentence has to confess and charm at the same time;
  pure apology is dull and pure deflection is obvious.
- Modern messaging guilt is the shared reference point, so
  the humour needs no setup beyond the read receipt itself.
- Keeping it to one sentence mirrors the offence: a short
  message was owed, and a short message is finally sent.
- Standard library only, deterministic every run, with the
  effort spent on wording rather than machinery.
