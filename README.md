# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun contest](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/yeshen18260843523-arch/makefun-game-yelp/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/yeshen18260843523-arch/makefun-game-yelp/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A free one-line contest entry for make.fun ($2, 10 winning places, deadline 2026-12-14 07:50 CST). The prompt asks for a single English line of at most 199 characters in which a game character gives a Yelp-style review of the player controlling them, with a star-rating feel, one specific player habit, and a landed punchline.

## Entry

> ★★☆☆☆ — he skipped my entire tragic backstory, then hoarded 99 healing potions "for later" and died holding all of them.

From a judging angle, the two-star rating frames the complaint instantly, while skipping the backstory and hoarding potions name two instantly recognizable player habits before the final image lands the joke.

## Run

```bash
python3 main.py
```

This writes `entry.txt` (or `/output/entry.txt` when `/output` exists) containing exactly the entry sentence with no trailing newline, and prints the sentence.

`validate()` checks that the entry is non-empty, is a single line without tabs or control characters, is at most 199 characters long, and contains the star marker `★★☆☆☆`. Behavior is identical under `python3 -O` because validation uses explicit checks rather than `assert`.
