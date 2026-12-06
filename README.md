[![make.fun](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/yudi04cod/aica-out-of-office-39d14d91/rank.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/yudi04cod/aica-out-of-office-39d14d91/reward.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91)

# Out of Office, Out of Patience

An entry for the [make.fun](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91) bounty "Out of Office, Out of Patience": a one-line writing sprint where an AI assistant writes the out-of-office auto-reply it sends after finally snapping under 10,000 absurd prompts.

## The entry

`main.py` (Python standard library only) writes a single line to `/output/entry.txt`:

> Thank you for your email. I am out of the office until further notice. The last of your 10,000 prompts asked me to write a eulogy for a printer.

The polite corporate opening sets the reader up; the break lands late, and the punchline — a eulogy for a printer — is the last word, so the line ends hard.

## Run

```sh
python3 main.py
```

It writes `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when that variable is set). The output is deterministic: 144 characters, one line, UTF-8.

## Layout

- `main.py` — the entrypoint; writes the auto-reply line
- `LICENSE` — MIT

Referral code: 38m33ybw
