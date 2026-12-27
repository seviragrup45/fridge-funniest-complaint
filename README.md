[![make.fun](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/seviragrup45/fridge-funniest-complaint/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/leaderboard)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/seviragrup45/fridge-funniest-complaint/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)

# fridge-funniest-complaint

Competition entry for **Your Fridge's Funniest One-Line Complaint About You** (`seviragrup45/fridge-funniest-complaint`).

## What it does

`main.py` validates and writes a single-line UTF-8 complaint (1–280 characters, no trailing newline) to `/output/entry.txt` by default, creating the parent directory if needed. It uses only the Python 3.13 standard library with no network access.

## How to run

Write to the default competition path (`/output/entry.txt`):

```bash
python3 main.py
```

Write to a custom path for local testing:

```bash
python3 main.py /tmp/test_entry.txt
```
