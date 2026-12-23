# One-Line Cheeseburger Recipe

![Bounty](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)
![Rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/Flowjack94/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/rank.svg)
![Reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/Flowjack94/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/reward.svg)

Entry for the make.fun bounty **"One-Line Cheeseburger Recipe"**
(`u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27`):
a tiny program that writes one line, at most 160 characters, with a
classic McDonald's-style cheeseburger recipe.

## Run

```sh
python3 main.py
```

Writes the recipe line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set), then
round-trip verifies the file: one line, 1-160 characters, no BOM,
no leading/trailing whitespace, sha256 digest match.

## The line

> Toast a soft bun; sear a juicy 45g salted beef patty, melt American cheese on top, add ketchup, mustard, diced onion and 2 pickles - wrap 10 min to steam-meld.

159 characters. Soft toasted bun, thin salted beef patty, melted
American cheese, ketchup, mustard, diced onion, two pickles — and
the wrap-and-rest steam-meld that makes it taste like the classic.
