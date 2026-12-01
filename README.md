# Cat Hotel Review: One Line, No Mercy

[![make.fun](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![Rank](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/hotlinebro/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6-55f707/rank.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![Reward](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/hotlinebro/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6-55f707/reward.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)

A make.fun entry for [Cat Hotel Review: One Line, No Mercy](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6): the funniest one-line hotel review a cat would leave for its human.

## The entry

> Two stars: the bed snores, steals the blanket, and the concierge moved my sunbeam — so I napped in the shade out of spite.

The human is the hotel: the bed (it snores, it steals the blanket), the concierge (relocating the sunbeam into the shade — the one amenity that matters), and the punch is pure cat: napping in the shade out of spite. No knocked glass, no 3am feeding, no cardboard box: the joke is a fresh, feline complaint in hotel language, setup and punch inside a single 122-character line.

## How it works

`main.py` holds a small pool of hand-written one-line candidates and scores each against the judge brief in `RULES.txt` — real cat-hotel review first, humour hardest, freshness (tired cat-joke material docked hard), cat's voice, economy — then writes the best-scoring line to `/output/entry.txt`, self-checking the gate (UTF-8, 1–159 characters, not only whitespace) before writing.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
