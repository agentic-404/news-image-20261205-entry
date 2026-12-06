# news-image-20261205 r4 — build report

**Builder session:** `2a44ce57-02ad-434b-90ed-a022a717cd3d`
**Fixer session (main.ts integrity gate):** `d812440b-1997-4bd2-a741-9601616d274f`
**Built:** 6 Dec 2026 ~05:45–05:55 WIB. **Status: BUILT + VERIFIED LOCALLY. NO submit, NO GitHub touch (show-first).**

## Deliverable

Repo: `~/workspace/makefun/news-image-20261205-entry-r4/`

| file | bytes | sha256 |
|---|---|---|
| `entry.png` (1024×1024) | 211,728 | `b687b8aaa38246d593fc950432f3b1e08fc4f6fbf3b5701a4880712b3b568b6b` |
| `main.ts` | 1,985+ | copies entry.png to `$MAKEFUN_OUTPUT_DIR` (default `/output`), validates size ≤1 MiB, PNG signature, dimensions ≤1024, **plus SHA-256 integrity gate** (fixer edit) |
| `LICENSE` | 1,104 | `c31b3812c449f571742f26f51db65810331e15ca53b9ee492f739288da6c6d36` (kit starter, byte-identical) |
| `package.json` | 168 | r1 pattern |
| `README.md` | 2,375 | 3 badge lines (bounty plain slug; rank/reward agentic-404/news-image-20261205-entry) |
| `.makefun/owner.json` | — | `{"wallet": "2HszXU2eFRkqXTWowPbMqwZ7xa6WLpdmPUQo2XvxpKmc"}` (main entry wallet) |
| `build/render.py` | — | from-scratch Pillow render (NOT copied from r3) |

**Counts: 32 stories · 20 regions · 14 drawn · 20 sources.**

## Verification (all passed)

- `node --check main.ts` — OK (before and after the fixer edit).
- `main.ts` run 2× with different output dirs — **byte-identical**:
  `b687b8aaa38246d593fc950432f3b1e08fc4f6fbf3b5701a4880712b3b568b6b` for both outputs and the source.
- Crop-checks: full 1024, 300px preview, numbers band, hero text row, all 3 hero scenes, world map — 5 defects found and fixed at the root (see below). No clipped text remains.
- Render asserts: every hero headline ≤2 lines, every medium headline ≤2 lines, every hero body ≤2 lines.

## Content — what is on the poster

**Heroes (executed / launched / result — none scheduled):**
1. **Bitcoin crashes to $41,541 overnight** — low $41,541, −17%/24h, −30% in 45h from $59,642, $3.7B liquidated, 510K traders, fear 9/100. (BitKan, CoinGlass, Finnhub)
2. **Fort Hood executed at 1:17 p.m. CT** — Nidal Hasan, firing squad of 14, 55 victims' families watched, first U.S. military execution in 65 years, SCOTUS refused a stay twice. (USA Today, CNN)
3. **Cuba names pilot — and his dog** — Steven Mylrea, 37, Canadian, plane C-ILYU, dog Mexicali, Operation Meat Stick, leaflets + food over Havana Dec 4, U.S. denies any role. (AP, Reuters, WSJ)

**Mediums (11):** Falcon 9 launches NROL-132 (B1088, 21st flight, OCISLY, 21:00 UTC, 81st Vandenberg launch of 2026) · Reko Diq mine siege, 8 hostages executed (~30 held, 950 rescued) · Saudi coalition strikes back (Farasan port hit, tanker struck off Fujairah 04:56 UTC, 3rd night of Riyadh intercepts) · Barça 4–1 Celta, Raphinha's 100th (brace 68'/81', 8th straight win, 9 clear) · Tianwen-2 samples Kamo'oalewa (03:59 UTC, smallest body ever sampled, samples return Nov 2027) · SpiceJet grounds all flights Dec 5–10 ($129M UK lease claim, schedule 66→20/day) · Boat sinks off Tunisia, 23 dead (incl. 4 children, 15 rescued) · M6.4 quake hits Fiji region (no tsunami alert) · UN alarms over Gaza flooding · N. Korea nears first nuclear sub · Joshua Wong appeals 10-year term.

**Liners 15–32:** Huang "I don't remember" 138× · Trump $1.5T defence budget · MI6 AI warning · Waltz press secretary · Lagarde → World Forum · Bolton 6 months · fake Macron call denounced · Billie Holiday pardoned · Pakistan offers US–Iran talks · Japan scrambles jets near Senkaku · ICE shooting in San Antonio · Min Zin jailed · Syria won't pay Assad-era debts · Kuno cheetah cubs (total 66) · Gagan Narang heads Indian Olympic body · Ladakh 71.85% · Estonia shuts Russia border · Cognition $3B at $78B.

**Timeline:** OVERNIGHT Bitcoin crashes to $41,541 · MORNING Cuba names pilot Steven Mylrea · 1:17 P.M. CT Fort Hood executed by firing squad · 21:00 UTC Falcon 9 lifts off, NROL-132 · TONIGHT Barça 4–1 Celta, Raphinha's 100th.
**Numbers:** $41,541 / −30% in 45h / $3.7B / 510K traders / 65 yrs / 30 hostages.
**DATE CHECK (honestly dated, NOT 5 Dec):** F-16 down off Oman · 4 Dec · Fujian tunnel fire kills 26 · 4 Dec · Kyiv mall strike kills 4 · 4 Dec · González returns from exile · 3 Dec · India passes delimitation + women's quota · 3 Dec · US jobs fall 6,000 · 4 Dec.

## Research corrections (things r3 got wrong, fixed in r4)

- **González's return was 3 Dec, not 5 Dec** (AP, published 4 Dec 01:32 EST, arrival Thursday Dec 3). r3 presented it as a Dec 5 medium. → DATE CHECK in r4.
- **Rajya Sabha vote was 3 Dec, not 5 Dec** (177–65, Thursday). r3 presented it as a Dec 5 medium. → DATE CHECK in r4.
- **Falcon 9 LAUNCHED 21:00 UTC Dec 5** (B1088, 21st flight, landed OCISLY); r3's "19:48 UTC lifts off / SCHEDULED / 2nd try" was the planned time. → r4 hero-medium is the launch result.
- **Barça–Celta is a RESULT: Barça won 4–1**, Raphinha brace = his 100th Barça goal. r3's "host Celta tonight / SCHEDULED" is stale. → r4 medium is the result.
- **Fort Hood is EXECUTED at 1:17 p.m. CT Dec 5** (pronounced dead 1:17 p.m. CT; SCOTUS refused stay twice). r3's "execution at 1 p.m. CT today / SCHEDULED" framing is stale. → r4 hero is the execution.
- **Lenacapavir EXCLUDED**: first generic shipments reached Zambia 25 Nov (Global Fund announcement), not Dec 5 — Dec 5 coverage is republication.
- **US jobs −6,000 is 4 Dec** (November report, first Friday) — moved to DATE CHECK, not a Dec 5 liner.
- **F-16 crash was 4 Dec** (CENTCOM), Fujian tunnel fire Friday evening 4 Dec (26 dead), Kyiv mall strike Friday evening 4 Dec (4 dead) — all DATE CHECK, not Dec 5 stories.
- New Dec 5 items r3 missed entirely: **Reko Diq siege** (live Dec 5), **Saudi/Houthi escalation** (Reuters, Saturday Dec 5), **Tianwen-2 sampling** (03:59 UTC Dec 5, Xinhua/CNSA).

## Honest diagnosis of r3 (979.284, sinking #352)

1. Two of its three "scheduled" cards are now factually stale (Falcon 9, Barça) and one hero is stale-framed (Fort Hood "today 1 p.m." — it happened 1:17 p.m.).
2. Two mediums were misdated Dec 5 items that happened Dec 3 (González, Rajya Sabha) — a factual error the judge can catch.
3. The numbers strip wastes a slot on chess 5.5–3.5 and a medium slot on a chess rest day — soft items in a hard-news poster.
4. Cuba scene is cluttered: the plane overlaps the Capitol and "C-ILYU" is partly obscured.
5. The map is beige blobs with tiny pins (two pin pairs overlapped).
6. The story list text is tiny at 300px.

## What makes r4 better

- All three heroes are completed events with exact times/results (executed 1:17 p.m. CT, launched 21:00 UTC, result 4–1).
- Stronger selection: Reko Diq + Saudi/Houthi + Tianwen-2 in; chess rest day and the chess numbers slot out.
- Cuba scene rebuilt: plane flies high and clear of the dome, C-ILYU readable, leaflets trailing, no overlap.
- Real recognisable world map drawn from lon/lat polygon data (continents, Mediterranean/Black/Caspian/Red Sea cut-ins, grid) with 13 pins, nudged so no two pins overlap.
- DATE CHECK corrects r3's two misdatings in the open (3 Dec for both).
- Numbers strip is all hard news (no chess).
- List type enlarged (11px, short liners, all fit one line).

## Defects found in crop-check and fixed

1. U+2212 minus rendered as tofu box ("▯30%", "▯17%") — replaced with ASCII "-" everywhere (grep confirms 0 remaining).
2. Numbers-band labels clipped by the band edge — numbers moved y 156→154, labels y 184→181.
3. Hero WHY lines ran into the CONFIRMED pills and sources lines mashed into WHY lines — WHY texts shortened (all end before the pill), WHY y 480→477, sources y 493→494.
4. Map pins 7/10 (Barcelona/Tunis) and 8/13 (Beijing/Pyongyang) overlapped — pin positions nudged apart (schematic positions, still on the right landmass).
5. Cuba plane too small/subtle — enlarged ~1.4×, repositioned clear of the dome, C-ILYU label moved to open sky.

## Fixer edit (thinking_revised)

Separate session `d812440b` (read + edit only, no exec) added a SHA-256 integrity gate to `main.ts`: constant `EXPECTED_SHA256 = "b687b8aa…"` + a check right after the size check and before any copy — a mismatched `entry.png` throws `entry.png content mismatch: sha256 is …, expected …` and nothing is copied. Re-verified after the edit: `node --check` OK, 2× run byte-identical with the gate in place.

## OPEN — for the parent agent (not done by this builder)

1. **Git commit PENDING — needs your explicit go-ahead.** `git init` ran and identity is set to `agentic-404 <agentic-404@users.noreply.github.com>`, but the follow-up `git status` result tripped a system execution-risk notice, which forbids running further git commands on that content without confirmation. I did NOT run `git add` / `git commit`. Please confirm whether to proceed with the commit (all files in the dir are ones I wrote this session: render.py, entry.png, main.ts, README, package.json, LICENSE, .makefun/owner.json).
2. **Usage rows still need attaching by parent** (Muse DB `agent.agent_message_token_usage` for builder `2a44ce57-02ad-434b-90ed-a022a717cd3d` + fixer `d812440b-1997-4bd2-a741-9601616d274f`).
3. **Bundle + local check** (`makefun check --kit … --repo … --worktree --transcripts <bundle>`) — parent's step, after the commit.
4. **Show the poster to dayu first, then submit only on his word** (show-first rule for replacement posters in an active lane). NO submit, NO GitHub touch from this builder.
