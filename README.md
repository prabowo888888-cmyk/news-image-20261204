[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/prabowo888888-cmyk/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/prabowo888888-cmyk/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# One Day, One Image — Friday 4 December 2026

This entry packs a whole Friday of world news into a single square poster. The date sits at the top in letters too big to miss, because a picture that sums up a day should say which day it is before anything else. Under it, three stories get the widest cards: the Indian parliament passing its women's reservation bills, the United Nations asking for $2.8 billion to fight famine in the Horn of Africa, and a reported AI-assisted proof of the Riemann Hypothesis.

Below those, forty more stories fill a tidy five-by-eight grid, one card each. Every card carries a small hand-drawn pictogram, a short factual label, and a region tag, so a reader can scan the planet at a glance: earthquakes in Turkey, Alaska and Mexico; the war in Ukraine entering a third straight day of attacks; a major American bank being shut down; chess, football, boxing and badminton results; electric-car plans in Germany and South Korea; and quieter items like four tigers found dead in Maharashtra and Indonesia's anti-graft body marking Anti-Corruption Day. The mix runs across politics, war and diplomacy, disasters, business, science and sport, and across Asia, Europe, the Americas, Africa and the Middle East, because one country or one beat alone would not be a fair picture of a day.

Nothing here is dressed up. Each label states what happened in plain words, with no hype and no guessing about what might happen next. A source line at the foot names the outlets the day's reporting came from.

## How it works

`draw_poster.py` draws `entry.png` from scratch with Pillow: flat shapes, simple icons, DejaVu type, and nothing fetched from the internet. The finished image is 1024 by 1024 pixels.

`main.py` is deliberately boring. It uses only the Python standard library, reads the `entry.png` sitting next to it, and copies it byte-for-byte into the directory named by `MAKEFUN_OUTPUT_DIR` (or `/output` when that variable is unset). It writes nothing else, touches no network, and checks that the copy came out the same size as the original, so running it twice produces identical bytes every time.
