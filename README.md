# The World in One Day — Friday 27 November 2026

[![Competition](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/embongtuyul/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/embongtuyul/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

One 1024x1024 front page summing up the world news of Friday 27 November
2026 (UTC): **35 stories, 7 regions**, 3 illustrated leads, 10 illustrated
medium cards, 22 more stories in a numbered list, a numbered-pin world map,
a UTC timeline, a BY THE NUMBERS strip, and a DATE CHECK box that names the
near-miss stories that are NOT from 27 November.

## The three leads

1. **Kuwait City** — Kuwait says an Iranian drone killed two Italian
   technicians at an air-defence site; Iran denies it and calls the incident
   "suspicious". (Reuters, CLAIM)
2. **New York** — A Thanksgiving storm leaves 800,000 without power; winds
   to 70 mph, 440+ flights cancelled, the Macy's parade put off to Saturday.
   (Reuters, REPORTED)
3. **Gaza City** — Israeli strikes kill 10 in Gaza, including a Hamas
   security chief; Hamas weighs its reply. (Reuters, REPORTED)

## The other 32

Medium cards (4–13): Kyiv — Trump asks Putin to pull back; Ibiza — diesel
tanker capsizes, one dead; London — UK net migration lowest since 1997 at
77,000; Paris — Depardieu to stand trial; Hong Kong — tower-fire
anniversary; London — Tube drivers begin eight days of strikes; Bamako —
300+ Russians killed backing Mali's junta; Berlin — two Iraqis arrested over
a synagogue plot; Geneva — Gukesh and Sindarov draw Game 3 of the world
chess championship, 1.5–1.5; New York — Black Friday shoppers chase
essentials.

List (14–35): EU delays a €45bn Ukraine loan; FCC clears SpaceX's plan for
1m data satellites; Kim vows a bigger nuclear arsenal; NZ coalition falls
one seat short of a majority; Spain votes Sunday with the right ahead;
Taiwan local elections test Lai; Nvidia's Huang returns as CEO; 13 Niger
troops killed near the Mali border; Egypt detains a driver after a tanker
fire kills 31; a blast at a Bangkok oil facility injures nine; China
industrial profits up 20.1%; Tokyo inflation backs a BOJ rate hike; Lula
picks Trabuco for finance; Milei curbs central-bank funding; Australia
reserves 20% of its gas; Brent $92.30; Norse halts flights and Poundland
goes bust; new antisemitism claims hit Bardella; garment workers clash with
police in Dhaka; the most distant quasar found yet; the Eagles rally past
the Cowboys; Sinner out of the Australian Open.

## Regions

Europe 12, Middle East 2, Africa 3, Asia 7, Americas 7, Oceania 3, World 1
— 35 stories in total. Sport 3, space/science 2.

## DATE CHECK

These stories are NOT 27 November and were kept out: Houthi strike on the
Jazan refinery (25 Nov), Hormuz tanker struck by a projectile (25 Nov), US
tariff plan for 14 partners (25 Nov), Shenzhou-24 docks at Tiangong
(25 Nov), Real Madrid 5–1 PSV (24 Nov), COP31 closes without a pact
(22 Nov). Every story on the page happened or was first reported on Friday
27 November 2026, dated by UTC; sources are named on each story.

## HOW IT RUNS

`main.py` is a stdlib-only copier. It reads `entry.jpg` shipped next to it
and writes the same bytes to `$MAKEFUN_OUTPUT_DIR/entry.png`, then exits 0.
No third-party packages are needed. Run it twice and the two outputs are
byte-identical.

The page itself was drawn by `draw.py` (Pillow) in the sibling
`news-image-20261127-draw` folder: a masthead naming the date, a sub-deck
with the three leads, region pills, a UTC timeline strip, 13 hand-drawn
illustrated scenes (drone strike, storm, Gaza skyline, Kyiv, capsized
tanker, migration chart, courthouse, Hong Kong towers, Tube train, Sahel
convoy, synagogue dome, chessboard, Black Friday shopfront), a world map
with numbered pins for stories 1–13, and the DATE CHECK box. The scenes are
drawn illustrations, not photographs. Every headline on the page was checked
against the rendered image at full size: no headline is truncated and no
list item loses its key word.
