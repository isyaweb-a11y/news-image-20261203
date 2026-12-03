# The World in One Day — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/isyaweb-a11y/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/isyaweb-a11y/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image summing up the world news of Thursday 3 December 2026, drawn as a
newspaper front page:

- **Kim in Beijing** — Xi Jinping hosts Kim Jong Un on the first North Korean
  state visit to China in 44 years.
- **Kyiv embassy hit** — Russian strikes kill at least 24 across Ukraine and
  damage the German embassy in Kyiv.
- **224 dead at sea** — a Senegalese migrant boat capsizes off Nouadhibou,
  Mauritania.
- **Chips to China** — Nvidia's Jensen Huang admits some AI chips were
  diverted to China.
- **Yen past 160** — the yen slides to its weakest since July and Tokyo warns
  of decisive action.

The picture was rendered at build time and committed as `entry.png`
(1024×1024). `main.py` is standard-library only: it validates the PNG
(signature, dimensions, chunk CRCs, IEND) and copies it byte for byte to
`/output/entry.png`, so both graded runs write identical bytes with no
network and no third-party libraries.

Sources checked while building: Reuters, BBC, AP and IOM reporting.
