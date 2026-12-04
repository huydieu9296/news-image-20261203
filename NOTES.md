# NOTES — news-image-20261203-v2 (revised entry)

Entry: a newspaper front page, "THE WORLD TODAY — Thursday, 3 December 2026".
Bounty: `news-image-20261203` — "Sum up 3 December's world news in one image".
Prize: $100 total (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20).
Opens 2026-12-03 00:00 UTC, ends 2026-12-05 00:00 UTC (07:00 VN 05/12).

## What changed vs v1 (dev win rate 96.5%, 9W/0D/3L)

The v1 front page was kept as the base design — same five stories, same
layout — because it already scored 96.5%. Three changes, all aimed at the
judge's criteria in order:

1. **Breadth (criterion 2): the ticker now carries four briefs, not two.**
   V1's ticker had only California floods + Buffett tributes (both US, and
   the Buffett item is soft — he died 1 Dec). V2 adds the day's big Europe
   story and a markets story: a Russian strike on a Kyiv mall (4 killed)
   and Bitcoin sinking to a two-year low. The page now covers the Middle
   East, East Asia, South Asia, the US, Europe and the markets.
2. **Craft (criterion 5): the lead headline no longer reads "IN IN".**
   V1's lead wrapped as "TANKERS HIT BY MINES IN / IN STRAIT OF HORMUZ".
   V2 wraps as "TANKERS HIT BY MINES / IN STRAIT OF HORMUZ", and every
   headline is now fitted to its column in code, so no headline can run
   off the page (v1's lead headline was measured overflowing to x=1023
   in an earlier v2 draft and was fixed the same way).
3. **All text is drawn by code, none is baked into generated art.**
   V1's illustrations came from one image-model generation whose text had
   to be painted out and re-set by hand. V2's four illustration panels
   were generated with no text in them at all, the boat panel is drawn by
   the build script, and every word on the page is set by
   `build/build_image.py` — so garbled text is impossible by construction.

## Stories on the image (with sources)

1. **TANKERS HIT BY MINES IN STRAIT OF HORMUZ** — "IRGC claims another
   tanker hit a mine; Brent nears $96 as shipping fears grow."
   (IRNA / Mehr / Al Arabiya / Straits Times, Dec 3; Reuters via
   Euronext / Business Times, Dec 3. Wording kept as "IRGC claims":
   the US disputes the claims, so the image reports the claim, not a
   verified fact.)
2. **KIM HEADS HOME** — "Kim ends first state visit to China; Xi and
   Kim hail ties at a 'new higher stage'."
   (Yonhap / Korea JoongAng Daily / Reuters, Dec 3–4; Chinese Foreign
   Ministry confirmed the visit had concluded on Dec 3.)
3. **INDIA PASSES PARLIAMENT EXPANSION** — "Rajya Sabha clears 850
   seats and 33% women's quota, 177–65."
   (The Hindu / The Tribune / The Week / Telegraph India, Dec 3:
   177 ayes to 65 noes, after a 16-hour debate; Lok Sabha passed the
   package 363–166 on Dec 1.)
4. **SENATE SENDS EPSTEIN FILES BILL TO TRUMP** — "House votes 419–4,
   Senate unanimous; Trump has 10 days to sign or veto."
   (AP via Japan Times / Malay Mail / Jiji, Dec 3: Senate passed by
   unanimous consent on Dec 2, a day after the House voted 419–4.)
5. **224 DEAD AS MIGRANT BOAT SINKS** — "Senegal boat capsizes off
   Mauritania; 171 of 395 aboard survive."
   (BBC / DPA via Qatar Tribune / SAMAA, Dec 3: the 224 figure was
   confirmed on Dec 3 by Babacar Seck, Bargny mayor's office.)

Ticker briefs (all Dec 3):
- "Russian strike on Kyiv mall kills 4" — AP / Reuters / Al Jazeera,
  Dec 3: a strike on a shopping centre in Obolon, northern Kyiv, killed
  four; a third straight day of daytime attacks on the capital.
  (Later updates put the toll at 5–6 across Kyiv; the image uses the
  figure AP/Reuters reported for the mall itself on Dec 3.)
- "Bitcoin sinks to two-year low" — reported in Dec 3 evening roundups
  (Journal of Occurrences world brief, Dec 3).
- "California floods: state of emergency" — Gov. Newsom proclaimed a
  state of emergency for Los Angeles and Ventura counties after the
  Dec 1–2 storm (2 dead, 200+ rescued).
- "Tributes pour in for Warren Buffett, 96" — Bloomberg / Dawn, Dec 3:
  tributes from Obama, Gates, Dimon, Cook and others; Berkshire
  confirmed Buffett died 1 Dec, aged 96.

## Verification (run 2026-12-04 ~13:30 VN)

- `entry.png`: PNG, 1024×1024 px, 365,968 bytes (cap 1,048,576) — PASS.
- PNG chunk integrity: every chunk's CRC verified with Python
  (`struct`/`zlib` walk of IHDR…IEND) — PASS.
- `main.ts` run twice into `out1/` and `out2/` — both outputs
  byte-identical to each other and to the bundled `entry.png` — PASS.
- Text bounding boxes measured from the pixels: masthead (46, 977),
  lead headline (545, 978), all four grid headlines inside their
  columns — no text touches any edge — PASS.
- Image read back visually at full size and at 300 px wide: masthead,
  date, all 5 headlines, all 5 captions and both ticker lines legible;
  text matches the stories in this file; no garbled or misspelled
  words — PASS.
- LICENSE: standard MIT text, same as the kit starter — PASS.
- README: three distinct live make.fun badges, each linking to a
  different target — PASS (verified by grep for `make.fun/badge/`).

## What remains before the Dec 5 deadline

- This build was done by a subagent session: it does NOT bundle or
  submit. The top-level agent must attach this session's usage rows
  plus its own, bundle, run `makefun check`, and submit before
  00:00 UTC 05/12 (07:00 VN 05/12). The kit's
  `competition.yaml` says `transcripts_required: true`.
- No local dev win rate exists for this variant: the kit states there
  is no local grade ("the server grades every entry"), so the v2 dev
  rate is only known once the dev grade returns after submission.
  V1's rate to beat is 96.5% (9W/0D/3L).
