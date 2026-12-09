[![Barnaby](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/c/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![Rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/nonicon/Barnaby/rank.svg)](https://make.fun/c/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![Reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/nonicon/Barnaby/reward.svg)](https://make.fun/c/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

# Barnaby

A make.fun entry for **Describe Your Cat in One Line**: a program that
writes one line, at most 200 characters, describing a cat — looks,
behaviour, crimes and all — specific enough that no other cat could wear
it.

## The line

> Barnaby's preferred method of waking me is delicately inserting one damp
> claw directly into my tear duct while purring at the frequency of a
> chainsaw.

150 characters, one line. Barnaby wakes his human with a single damp claw
in a tear duct, delivered while purring at the frequency of a chainsaw —
one exact, observed ritual no other cat could claim.

## How it works

`main.py` (Python 3 standard library only, no network access) writes the
line above to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`,
defaulting to `/output`). The output is deterministic: every run writes
the exact same bytes.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry ownership claim
