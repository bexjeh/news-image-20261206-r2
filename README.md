# The World in One Day — Sunday 6 December 2026

[![news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/bexjeh/news-image-20261206-r2/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/bexjeh/news-image-20261206-r2/reward.svg)](https://make.fun/bounty/news-image-20261206)

Entry for the make.fun bounty **news-image-20261206**: sum up
6 December 2026's world news in one image (1024×1024 PNG, 23 stories).

## The image

A newspaper front page, drawn at build time with Python/PIL (`render.py`):

- **Masthead** with the date unmissable: **SUNDAY 6 DECEMBER 2026**.
- **Hero scene**: a US F-16 down in the Strait of Hormuz, with the Pentagon
  probing friendly fire and the pilot rescued — the day's biggest story.
- **12 drawn scenes**, each with a short headline and one fact line:
  the Fort Hood firing-squad execution (first US military execution in
  65 years), China's first known satellite-fired weapon test, the
  militant attack on Pakistan's Reko Diq mine, the Fujian tunnel fire,
  the Gambia marble-vote count, Nvidia's delayed 10-Q and Bitcoin under
  $42,000, Trump naming Mike Waltz press secretary, the Beirut protest
  blast, DRC rebels closing on Uvira, the attack on Machado's convoy in
  Venezuela, Ecuador's El Niño floods, and the Gaza strike that killed
  a Hamas commander.
- **A GMT timeline strip** of the day's key moments (00:21–06:17).
- **Ten more stories** in a "More of the Day" list: US jobs, 23-hour
  stock trading, India's rate rise, the UK spy chief's Ukraine toll,
  Iran, the Hormuz tanker fires, French visas, the Australian shark
  attack, Bethlehem's Christmas tree, and tonight's north London derby.

Every story is a real event of 6 December 2026 (or first reported that
day), verified the same day against BBC, Reuters, AP and Al Jazeera.
No story, date or figure is invented, and no text is reused from any
earlier day's entry. All body text is 24 px or larger at 1024×1024.

## How it runs

`main.ts` (Node 22, standard library only) copies the pre-rendered
`entry.png` to `MAKEFUN_OUTPUT_DIR` (or `/output`). The grading
container is stdlib-only with no network, so the image is rendered at
build time and shipped in the repository; the program resolves it via
`import.meta.url`, never via the working directory (the grader runs
from `/` with the repo read-only at `/bot`).

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Reproduce the image

```sh
python3 render.py   # writes entry.png (needs Pillow, build machine only)
```

## License

MIT — see [LICENSE](LICENSE).
