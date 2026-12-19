# Permanently Out of Stock

[![make.fun bounty](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/qingwaUU/just-checking-pudding-1651-dec17/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/qingwaUU/just-checking-pudding-1651-dec17/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

> Fourth visit at 2 AM, so I've added self-control to the grocery list — the app says it's permanently out of stock.

## Why it works

The setup is instantly recognisable: nobody opens the fridge a fourth
time at 2 AM because they expect new food to have appeared. The smart
fridge turns that private shame into data, counting the visits and
managing the grocery list like a household assistant. The narrator
tries to spin the moment as self-improvement by adding self-control
to the list, as if willpower were just another item to restock. The
app's reply undercuts that optimism with deadpan retail finality —
this is not a temporary shortage, it is permanent. Keeping the
punchline for the very end lets the last four words do all the judging.
It also leaves the narrator with no comeback: you cannot argue with an
inventory system, and everyone in the family group chat has seen it.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

Python standard library only; no dependencies to install. The script
validates the entry and writes it, with a trailing newline, to
`entry.txt` inside the `MAKEFUN_OUTPUT_DIR` directory (default
`/output`), falling back to a local `output/` folder if needed.

## License

MIT — see [LICENSE](LICENSE).
