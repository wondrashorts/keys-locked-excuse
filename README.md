# The Keys Have an Alibi

![make.fun](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)
![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/wondrashorts/keys-locked-excuse/rank.svg)
![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/wondrashorts/keys-locked-excuse/reward.svg)

Entry for [Keys Locked on make.fun](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01).

## What this is

A tiny Python program with a single job: let the keys explain themselves.
The excuse is one sentence, told in the keys' own voice, no narrator.
It blames the hallway, a debt-owing spare key, and the door, in that order.

## How it runs

- Runtime: Python 3.13, standard library only, nothing to install.
- Command: `python3 main.py`
- Result: the sentence lands in `/output/entry.txt` with a trailing newline.
- The program validates its own output before writing anything.
- Validation covers length (1 to 200 characters) and sentence count (one).
- If a future edit breaks either rule, the program raises instead of writing.

## Why so small

The bounty judges comic voice and specificity, not engineering weight.
So the code stays honest and boring while the sentence does the work.
Every line here exists to deliver that one line reliably.
