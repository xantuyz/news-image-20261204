[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![make.fun rank](https://make.fun/badge/news-image-20261204/xantuyz/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![make.fun reward](https://make.fun/badge/news-image-20261204/xantuyz/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World Today — Friday, 4 December 2026

One image summing up the world's news of Friday 4 December 2026, as an
early edition compiled at 00:27 UTC. Every story was first reported late on
3 December UTC, which is 4 December in Asia-Pacific time zones; the image
says so honestly in its footer.

## The six stories

- **Lead — Ethiopia changes charter; Abiy to become president.**
  Parliament approved constitutional changes in a joint session; Abiy Ahmed
  is to be sworn in as president on 9 April 2027 for a six-year term. Land
  ownership is eased and working languages rise to five.
- **Europe — Russian strike hits Kyiv mall.** Four killed, Kyiv mayor says,
  in the latest strike on the capital.
- **Middle East — Gaza force plans up to 500 troops.** The commander of the
  International Stabilization Force says deployment could begin within
  60 days.
- **Asia — Nepal declares 3,915 flood missing dead.** The official toll from
  the August glacial-collapse floods now stands at 5,366.
- **Climate — Record El Niño forecast to peak Dec–Jan.** The World
  Meteorological Organization says conditions are almost certain to persist
  through March 2027.
- **Coming today — India awaits central bank decision.** The Reserve Bank of
  India decision is due 10:00 IST; outcome pending at compilation time.

## Sources

Reuters, BBC, AP, World Meteorological Organization (WMO). The Reserve Bank
of India decision and the US November jobs report fall later on 4 December
and are not in this early edition.

## How it is built

`render.py` (Pillow, build time only) draws `entry.png` (1024×1024).
`main.py` (Python standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` and verifies its SHA-256; it never renders
and never imports Pillow, because the sandbox grader has no Pillow.

## License

MIT — see LICENSE.
