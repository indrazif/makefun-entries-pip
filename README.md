# makefun-entries-pip — Sunday 6 December 2026: the world in one page

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/indrazif/makefun-entries-pip/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/indrazif/makefun-entries-pip/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A single 1024×1024 front page that sums up 28 news stories from Sunday 6 December 2026 across every continent, with a world map, a UTC timeline and a date-check note. This version carries the declared results of the day's votes: Slovenia rejected the development law 58.7% to 41.3%, the Turkish Cypriot CTP won 25 of 50 seats, Gambia's electoral commission declared Adama Barrow re-elected with 39.3%, and Gadi Eisenkot told President Herzog he had formed a government. `main.py` uses only the standard library: it decodes the embedded image, checks it against the size and format limits, and writes it to `/output/entry.png`.

Bounty page: https://make.fun/bounty/news-image-20261206

## Run it

```sh
python3 main.py
```
