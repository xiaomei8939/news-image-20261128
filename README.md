# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/xiaomei8939/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/xiaomei8939/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One image summing up the world news of Saturday 28 November 2026: eight
stories from one day, drawn locally as a single 1024x1024 infographic —
a school blast in Kunar, Afghanistan; a record drone night in the Ukraine
war; two MSF medics killed in Gaza; Taiwan's local elections under Chinese
warplane patrols; a conservative landslide in Victoria, Australia;
Germany's record €556bn budget; a Kenyan cult leader's guilty verdict; and
a Houthi missile intercepted over Riyadh. Every story was verified against
same-day reporting (AP, Reuters, MSF, The Hindu, SCMP, Japan Times) before
it was drawn.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies the shipped `entry.png`
to the output directory. To re-render the image from scratch:

```sh
python3 tools/render.py
```

The render is deterministic: repeated runs produce byte-identical PNGs
(1024x1024, under the 1 MiB gate cap).

---

<sub>Entered on [make.fun](https://make.fun/?ref=mvta61fk&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
