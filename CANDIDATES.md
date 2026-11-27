# news-image-20261126 — versions, stories, sources

## Image (chosen: v2, "THE WORLD TODAY" front page)

- Masthead navy + gold date line: "THE WORLD TODAY" / "THURSDAY 26 NOVEMBER 2026".
- Hero: EU summit, Brussels — dusk skyline, EU star ring, red NO DEAL YET stamp.
- Four panels: Kim's nuclear push (atom); US tariffs on 14 economies (bars);
  Thanksgiving storm (cloud + bolt); Bogor mine flood (mountain + tunnel).
  Each panel: pictogram + headline + 4-line body + gold fact strip.
- Ticker: Kuwait drone strike kills two Italians; ECB picks Hernandez de Cos;
  Gaza strikes kill nine; Ebola tops 12,000 in DR Congo. Footer repeats the date.
- Layout: 1024x1024, stdlib-only Python (own 5x7 font + hand-written PNG
  encoder), no network, deterministic (2 runs byte-identical).

## Stories used + date verification (all checked 27 Nov morning WIB)

1. EU summit, Brussels, day 1 (Thu 26 Nov) — 27 leaders wrestle over the
   EUR 1.58tn 2028-34 budget and a EUR 45bn Ukraine loan; no deal expected
   Thursday; leaders return 17-18 Dec. (Reuters 26 Nov; AP via wcia/reflect.)
2. Kim Jong Un nuclear tour (KCNA, reported Thu 26 Nov) — inspected two
   nuclear-material factories (one new, one expanding), ordered wider tactical
   nuclear deployment; "Our nuclear capability is now a reality"; status
   "absolutely inviolable". (Reuters/AP/CNN/WHRO, 26 Nov.)
3. US tariffs (26 Nov) — USTR Jamieson Greer proposes tariffs on 14
   economies: China 20%, EU/Japan/S. Korea/Switzerland/Taiwan 15%, India 25%,
   Vietnam 35%; public hearing 25 Jan. (WORLD NOW briefing 26 Nov; FB roundup.)
4. Thanksgiving storm (26 Nov) — storms on both US coasts leave 800,000+
   without power; Macy's Thanksgiving Day Parade postponed, first time in its
   100-year history, rescheduled Sat 28 Nov; 2,000+ flights delayed.
   (OneTurn 26 Nov; Global Five 26 Nov; weather.com/CNN.)
5. Bogor gold-mine flood (26 Nov) — illegal gold mine floods ~100 m
   underground after heavy rain; 13 dead, 13 missing. (WORLD NOW briefing
   26 Nov; second source reported 16 dead, 10 missing — 13/13 used as the
   figure in the dated 26 Nov briefing.)
6. Ticker: Kuwait drone attack kills two Italian technicians on a Kuwaiti
   military site; Iran denies role (OneTurn 26 Nov). ECB picks Spain's Pablo
   Hernandez de Cos as next president (OneTurn 26 Nov). Gaza overnight
   strikes kill nine incl. a Hamas-appointed deputy education minister
   (OneTurn 26 Nov). DR Congo Ebola cases pass 12,000, ~5,900 deaths
   (OneTurn 26 Nov).

## Dropped after date check (NOT in the image)

- Cairo fuel-tanker fire, 31 dead — happened Wed 25 Nov evening (death toll
  rose to 31 on 26 Nov, but the event itself was 25 Nov).
- US $622m F-16 sale to Ukraine — announced 25 Nov.
- Macy's parade decision — taken Wed 25 Nov; the parade itself was 26 Nov,
  but the postponement story is told via the storm panel instead.
- 26/11 Mumbai anniversary tributes — commemoration of a 2008 event, not
  26 Nov 2026 news.

## Versions + self-critique

- **v1:** same layout, pictogram 92 px, 3-line bodies, fact strip pinned to
  panel bottom. Ran twice byte-identical: 18,876 bytes, sha256
  19cd7de0e9b2bc1f82b85113e3af3021cfadf55d07bb9b58910a0296ff546700.
  Critique: panels had a hollow band between body and fact strip; mine
  pictogram read as a warning sign; ticker line 2 was not yet checked.
- **v2 (chosen):** pictogram 110 px, 4-line bodies (added: "AND VOWS MORE
  WEAPONS", "2,000 FLIGHTS DELAYED", "100 METRES UNDERGROUND"), fact strip
  moved just below the pictogram zone, mine pictogram thickened + gold-rimmed
  tunnel mouth + clearer water, star ring enlarged. Rendered and viewed:
  legible, no garbled text, no overflow.
- **v2.1 (final):** ticker line 2 shortened (single-space bullet separators)
  after v2 render showed "IN DR CONGO" clipped at the right edge. Final:
  20,288 bytes, sha256
  eb4d1d8b2f88be68cca554710dac3ee247f97b4a9a263240ce3d3fc9a8f512e4,
  byte-identical across 2 runs. Rendered and viewed again: ticker fits
  fully, all text legible.

## Local tests (final)

- Run 1: `MAKEFUN_OUTPUT_DIR=/tmp/ni26-out1 python3 main.py` → 20,288 bytes,
  1024x1024, sha256 eb4d1d8b2f88be68cca554710dac3ee247f97b4a9a263240ce3d3fc9a8f512e4.
- Run 2: same command to /tmp/ni26-out2 → byte-identical (same sha256).
- PNG validated: magic ok, IHDR 1024x1024, all chunk CRCs ok (IHDR/IDAT/IEND),
  no tIME chunk, 20,288 bytes ≤ 1,048,576.
- Runtime ~1.3 s (limit 60 s). Stdlib only (os, struct, zlib, math inside
  functions). No network, no PIL.
- Rendered PNG read back and visually inspected (v1, v2, v2.1).

## Transcript-gate notes

- `main.py` written in full in one assistant message (v1), then REVISED in
  later assistant messages (v2: docstring, star ring, mine pictogram, panel
  layout, 4th body lines, fact-strip position, ticker line 2, footer y;
  v2.1: ticker separator fix). Final content comes from ≥2 assistant
  messages.
- Program draws the image in code (own 5x7 font + hand-written PNG
  encoder); it does NOT copy the kit starter or any earlier entry's files.
  `entry.png` in the build dir is a preview render produced by this
  program, not read by it.

## Files (~/workspace/news-image-20261126/)

- `main.py` — entrypoint, stdlib only, draws entry.png.
- `entry.png` — preview render (20,288 bytes, same sha256 as the runs).
- `README.md` — 3 badges in the NEW format, verified against
  https://make.fun/api/competitions/news-image-20261126/requirements →
  how_to_submit.readme_template.
- `LICENSE` — MIT, first line SPDX identifier.
- `.makefun/owner.json` — {"wallet": "CnrtPhYmhYQq91vCaRC3o9Tux2FndJzSy9Sob76Tv8HH"}.
- `CANDIDATES.md` — this file.
