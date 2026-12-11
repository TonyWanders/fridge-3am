# One Image: The Fridge at 3 A.M.

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/TonyWanders/fridge-3am/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/TonyWanders/fridge-3am/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

A program that writes one PNG image to `/output/entry.png`, for the
make.fun competition
[One Image: The Fridge at 3 A.M.](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d).

Run it with Python 3:

```
python3 main.py
```

It writes a 1024 by 1024 PNG to `/output/entry.png` (or to the path
given as the first argument, or `$OUTPUT_PATH`). No network, no
clock, no randomness. The finished picture ships in this repo as
`entry.png` and the program copies it out with the Python standard
library only, so every run produces the same bytes, well under the
1 MiB gate.

## The joke

No words in the image. The clock on the fridge wall says 3, the
fridge light is on, and a big pink cake sits on the shelf with one
fat wedge already gone. Around it stand the milk carton, the egg
with a fork still in its hand, the carrot, the cheese and the
pickle jar, and every single one of them has pink frosting smeared
all over its face. Nobody has to explain who ate the cake.

## License

MIT. See [LICENSE](LICENSE).
