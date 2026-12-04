# NOTES — news-image-20261203 (draft)

Entry: a newspaper front page, "THE WORLD TODAY — Thursday, 3 December 2026".
Bounty: `news-image-20261203` — "Sum up 3 December's world news in one image".
Prize: $100 total (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20).
Opens 2026-12-03 00:00 UTC, ends 2026-12-05 00:00 UTC. Free entry, no fee.

## Status: REFRESHED DRAFT — ready for Huy's final review

Built ~00:25–00:45 UTC on 3 December 2026, about half an hour after the
bounty opened. Refreshed 04:00–08:00 VN on 4 December 2026 (~01:00 UTC)
with the full day's news of 3 Dec (see "Refresh" below). The early-day
draft is kept as `entry-early-20261203-0045utc.png`. Do NOT submit from
this session: submission (repo + bundle + submit) happens from the main
session after Huy approves the refreshed image.

## Stories on the image (with sources)

1. **TANKERS HIT BY MINES IN STRAIT OF HORMUZ** — "IRGC claims
   another tanker hit a mine; Brent nears $96 as shipping fears grow."
   - IRNA / Mehr / Al Arabiya / Straits Times (Dec 3): IRGC Navy said
     on Thursday that another tanker exploded and caught fire after
     hitting a naval mine while leaving via what Iran calls an
     unauthorised southern route; the vessel was not named and no
     casualties were reported.
   - Reuters via Euronext / Business Times (Dec 3): oil rose for a
     third day; Brent Feb futures ~$95.5–95.9, near $96, up 5%+ over
     two sessions. (Brent eased later in the day, so the caption says
     "nears $96", not "tops $96".)
   - The US disputes the claims (ABC via mappr.co: "no ships have
     been struck in the last 24 hours", UKMTO issued no alerts;
     CENTCOM: main shipping lanes clear of mines). The image says
     "IRGC claims", which is the reported claim, not a verified fact
     — the wording is deliberate.

2. **KIM HEADS HOME** — "Kim ends first state visit to China; Xi and
   Kim hail ties at a 'new higher stage'."
   - Yonhap / Korea JoongAng Daily / Reuters via WTbx (Dec 3–4): Kim
     left Beijing by special train on Wednesday afternoon, toured
     Tianjin (port, urban planning hall, Ancient Culture Street),
     and boarded his train home late Wednesday; Chinese Foreign
     Ministry spokeswoman Mao Ning confirmed on Dec 3 that the visit
     had concluded; KCNA said he crossed into North Korea at dawn
     Friday and called the trip a step to a "new higher stage".
   - The handshake illustration (Great Hall of the People) is kept:
     the summit itself was the story's centre.

3. **INDIA PASSES PARLIAMENT EXPANSION** — "Rajya Sabha clears 850
   seats and 33% women's quota, 177–65."
   - The Hindu / The Tribune / The Week / Telegraph India (Dec 3):
     Rajya Sabha passed the Constitution (132nd Amendment) Bill with
     177 ayes to 65 noes (242 voted, no abstentions), clearing the
     two-thirds mark after a 16-hour debate; two companion bills also
     passed. Lok Sabha had passed the package 363–166 on Dec 1. The
     package now goes to state legislatures for ratification before
     the Lok Sabha ceiling rises to 850 and the 33% women's quota
     applies from the 2029 election.

4. **SENATE SENDS EPSTEIN FILES BILL TO TRUMP** — "House votes 419–4,
   Senate unanimous; Trump has 10 days to sign or veto."
   - AP via Japan Times / Malay Mail / Jiji (Dec 3): Senate passed
     the Epstein Files Transparency Act II by unanimous consent on
     Dec 2 (11:47 a.m. ET), a day after the House voted 419–4. No
     Trump decision as of Dec 3: the White House did not say whether
     he will sign; he has 10 days (excluding Sundays) to sign or
     veto, after which it becomes law without him.

5. **224 DEAD AS MIGRANT BOAT SINKS** — "Senegal boat capsizes off
   Mauritania; 171 of 395 aboard survive." (unchanged)
   - BBC / DPA via Qatar Tribune / SAMAA (Dec 3): the 224 figure was
     confirmed on Dec 3 by Babacar Seck (Bargny mayor's office):
     395 aboard, 171 survived. Neither the Senegalese nor the
     Mauritanian government has published its own toll; the boat left
     Bargny on 19/21 Nov and sank 1 Dec near Nouadhibou.
   - Wikipedia: "2026 Mauritania migrant boat disaster", 1 Dec 2026.

Ticker strip — **"State of emergency in California after deadly
floods"** (Gov. Newsom proclaimed a state of emergency for Los Angeles
and Ventura counties after the Dec 1–2 El Niño storm: 2 dead, 200+
rescued, record rain — Thousand Oaks 10+ inches; onpattison.com /
traveltourister.com, Dec 3) and **"Tributes pour in for Warren
Buffett, 96"** (unchanged; Bloomberg / Dawn, Dec 3: tributes from
Obama, Gates, Dimon, Cook and others; Berkshire confirmed Buffett
died 1 Dec, aged 96).

Other Dec 3 stories checked and NOT used (kept to 5 main + 2 ticker):
Russian strike on a Kyiv shopping mall killed 4 (AP/Reuters via Level
Headlines daily brief) — smaller scale than the 224-dead boat sinking
it would displace; Nepal declaring 3,915 missing from August floods
dead — a declaration about August, not a Dec 3 event; Gaza
stabilisation force "up to 500 troops within 60 days" — a plan, not
an event; Nvidia CEO Jensen Huang's Senate hearing — US business
story, below the five kept stories.

## Image description

1024×1024 newspaper front page, flat editorial illustration, off-white
newsprint. Masthead "THE WORLD TODAY", date line "Thursday, 3 December
2026". Lead story (top, wide): oil tanker with smoke in the Strait of
Hormuz. Four panels in a 2×2 grid: Kim–Xi handshake at the Great Hall of
the People; Indian Parliament building; US Capitol; overcrowded migrant
boat on night waves. Dark-blue ticker strip at the bottom with the two
brief items. All headlines and captions are short, spelled out in full,
and legible at small size.

One fix applied after generation: the generator added an unverified
dateline under the lead story ("STRAIT OF HORMUZ • 19:42 LOCAL • 3 DEC
2026"). The time was invented, so that line was painted out with the
paper colour before the image was resized — no invented detail remains.

## Refresh (run 2026-12-04 ~01:00 UTC, 08:00 VN)

The Dec 3 news was re-checked against live sources (see stories above).
Four of the five stories had a same-day development, so their text was
updated; the boat panel and the Buffett ticker item are unchanged except
that the 224 toll was confirmed on Dec 3.

Method: `refresh_text.py` (PIL, deterministic) painted out the old text
blocks with the sampled paper colour and redrew the new wording in
matching fonts (Noto Serif Condensed Bold headlines, Noto Sans
captions/ticker). Layout, illustrations, masthead and date line are
untouched. An image-model edit was tried first and discarded: it
re-laid out the page and garbled the lead text ("Xim Xim ends hail
ties…"), so the refreshed image is the PIL edit of the original
`entry.png`, not a regeneration. The first PIL pass left three defects
(old glyph slivers at the lead caption's left edge, a stray ";" at the
Epstein caption's right edge, "EXPANSION" half-erased by the caption
paint); all three were found by zoomed visual inspection and fixed in
the second pass (loose pixel detection + paint-before-draw ordering).
The early-day draft is kept as `entry-early-20261203-0045utc.png`.

New text on the refreshed image (verified by eye at full size and at
2× zoom on every changed block):
- Lead caption: "IRGC claims another tanker hit a mine; Brent nears $96
  as shipping fears grow."
- Kim: "KIM HEADS HOME" / "Kim ends first state visit to China; Xi and
  Kim hail ties at a 'new higher stage'."
- India: "INDIA PASSES PARLIAMENT EXPANSION" / "Rajya Sabha clears 850
  seats and 33% women's quota, 177–65."
- Epstein caption: "House votes 419–4, Senate unanimous; Trump has 10
  days to sign or veto."
- Ticker: "ALSO: State of emergency in California after deadly floods •
  Tributes pour in for Warren Buffett, 96"

## Verification (run 2026-12-04 ~01:00 UTC)

- `entry.png`: PNG, 1024×1024 px, 764,376 bytes (cap 1,048,576) — PASS.
- PNG chunk integrity: every chunk's CRC verified with Python
  (`struct`/`zlib` walk of IHDR…IEND) — PASS.
- `main.ts` run twice into `out1/` and `out2/`:
  `MAKEFUN_OUTPUT_DIR=out1 node main.ts` and `... out2 ...` —
  both outputs byte-identical, sha256
  `f84b1b5654ceafe6ea57a9f46a51589d9cb4fca6d356e745dcad72a33f8efed4`
  (identical to the bundled entry.png) — PASS. (Node printed only the
  harmless MODULE_TYPELESS_PACKAGE_JSON warning, no gate warnings.)
- main.ts produced no gate warnings on stderr — PASS.
- Image read back visually: masthead, date, all 5 headlines, all 5
  captions and the ticker strip legible; text matches the stories in
  this file; no garbled or misspelled words — PASS (checked at full
  size and at 2× zoom on the lead caption, Kim/India/Epstein blocks).
- LICENSE: byte-identical to the kit starter LICENSE (sha256
  c31b3812c449f571742f26f51db65810331e15ca53b9ee492f739288da6c6d36) — PASS.
- README: three distinct live badges (bounty, MIT licence, Node 22),
  each linking to a different target — PASS (unchanged from Dec 3).

## What remains before the Dec 5 deadline

- Huy's final look at the refreshed image, then submit once from the
  main session (repo + bundle + submit) before 00:00 UTC 05/12
  (07:00 VN 05/12).
- Do NOT submit from this refresh session.
