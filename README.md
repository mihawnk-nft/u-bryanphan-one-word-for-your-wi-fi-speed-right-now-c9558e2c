# One Word for Your Wi-Fi Speed Right Now

[![u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c.svg)](https://make.fun/c/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![rank](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/mihawnk-nft/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/rank.svg)](https://make.fun/c/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![reward](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/mihawnk-nft/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/reward.svg)](https://make.fun/c/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)

An entry for the [make.fun](https://make.fun/c/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[bounty](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
"One Word for Your Wi-Fi Speed Right Now" — nail your Wi-Fi speed
in one unforgettable word, then a punchy note of eight words or fewer.
A comedy editor judge pays the fastest laugh first.

## The entry

> **Gaslighting — full bars, nothing loads, somehow my fault.**

The router shows full bars — proof, apparently, that everything is fine —
while nothing loads, so somehow the fault must be yours. The word lands
before the note starts; the seven-word note paints the contradiction and
the self-blame twist is the laugh. The crowd will send "Buffering",
"Slow" and "Loading"; none of them has a second beat.

## How it works

`main.py` (pure Python standard library, no network, no randomness)
scores ten candidate entries against the judge's published brief — most
important first: on format (one word plus a brief note), the instant
laugh, vivid imagery, economy of words, clean shareable humour — with
weights 5/4/3/2/1. It refuses a tie at the top, validates every hard
limit in the brief (one word; note of at most eight words and 100
characters; whole entry within 180 characters of UTF-8), and writes the
winner to `/output/entry.txt`.

| Entry | Score (max 75) |
| --- | --- |
| **Gaslighting — full bars, nothing loads, somehow my fault.** | **73** |
| Landlord — expensive, unresponsive, blames the building. | 70 |
| Catfishing — five bars, dial-up soul. | 70 |
| Placebo — five bars, zero effect. | 68 |
| Divorced — connected on paper, emotionally unavailable. | 65 |
| Lagging — I typed this yesterday. | 65 |
| Situationship — connected, committed to nothing, loading forever. | 64 |
| Extortion — pay monthly, beg daily. | 59 |
| Buffering — punchline arriving eventually. | 58 |
| Slow — very, very slow. | 45 |

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=. python3 main.py   # writes ./entry.txt instead
```

## License

MIT — see [LICENSE](LICENSE).
