---
name: quick-brief
description: Sub-60-second pre-open read for the ES/NQ board - regime, stacked ES/NQ AMT range (ON/GLX, typical daily swing, leader), macro strip, upcoming ET clock + weekly ES/NQ earnings, economic prints, compact sectors, index-weighted movers, and non-overlapping macro news. Saved to C:\Users\Trevo\gamma-levels\briefs\<date>-quick.md, synced to Invictus /plan & /stats, and printed in the terminal. Not posted to Discord.
---

# Quick brief

The short, sub-60-second version of `/brief` for an ES/NQ intraday futures trader (readable on both terminal and phone): plain-English regime, ES/NQ overnight range, who leads, what is on the clock today and rest of the week, economic prints, compact sectors, which names lead the index, and 1-2 macro news items.
Keep numbers minimal and plain-English - no bond-desk jargon (`bps`, `1σ`, `vol-adj`, `ZQ` contracts, or `VXN` clutter). Target **1,800-2,400 characters (~220-300 words)** total so Trevor absorbs it in 30-45 seconds without overwhelm.
The numbers come from Schwab and ForexFactory and are authoritative; the news comes from the web and explains them.
Never let the news override a number.

## 1. Pull the numbers

From `C:\Users\Trevo\gamma-levels`, run these three in parallel:

```
node scripts/morning-quotes.mjs
node scripts/sector-movers.mjs
node scripts/ff-calendar.mjs
```

- `morning-quotes` is the macro tape (ES/NQ/YM/RTY, VIX/VXN/VIX9D/VIX1D, 10Y `$TNX` + 23h `/ZN`, oil, gold, euro/dollar proxy, fed funds) plus the `## Overnight/Globex range & RS (ES/NQ)` block (`ON` during 18:00-09:30 ET or `GLX` during 09:30-18:00 ET, point gap, range position, ES `1σ` from `VIX/16`, NQ `1σ` from `VXN/16`, `%` of `1σ` already used, and raw + vol-adjusted `RS`). If `$TNX` is marked `(stale)`, read `/ZN` for live overnight rates instead of calling 10Y flat.
- `sector-movers` filters out zero-volume unprinted funds, flags thin pre-market prints (`< 1,000` shares), tags index movers `[ES+NQ]` or `[ES]`, reports `up / flat / down` breadth (excluding non-SPX names like TSM/ARM), and prints a `## Compact sectors (quick-brief)` block.
- `ff-calendar` is the only source for release times and tags today's events `[printed]` vs `[upcoming]`, plus prints the next High-impact USD releases later in the week even when today is empty.

If `morning-quotes` fails on `Schwab refresh 4xx`, the seven-day token has expired: tell Trevor to click Reconnect on the dashboard (or `npm run reauth` then `node scripts/push-token.mjs`) and stop.

No Vol section: Trevor dropped it on 2026-12-10 in favour of fuller news and economic prints (keep only VIX/VXN on the Macro line, in typical swing sizing, and in the regime check).
Do not run `npm run context` or `profile-sync`.

## 2. Research the news and the prints

Run 4-6 web searches:

- `stock futures today <Month Day Year>` for the overnight story (CNBC, Reuters, Yahoo Finance live blogs).
- One search per High or Medium release tagged `[printed]` today or that printed since yesterday's close (CPI, PPI, payrolls, claims, retail sales, GDP, PCE, ISM, FOMC): `<release> <month> <year> actual` for the actual number, forecast, prior, and key components (core vs headline, shelter/energy in CPI, wages/unemployment in payrolls, control group in retail sales).
  ForexFactory has forecast and prior but no actual, so the actual must come from the web (BLS, BEA, CNBC, Reuters).
  If no source gives the actual, say "actual not found" and do not infer it from the futures move.
- `earnings after close yesterday <Month Day Year>`, `earnings today <Month Day Year>`, and `major earnings this week <Month Day Year>`, keeping only major ES/NQ index movers (mega-cap tech, semis, software, and top SPX bellwethers like JPM/WMT/XOM - no mid/small-cap noise).
- One search per name in the top index movers or 3%+ outliers whose move is not explained by its sector. Combine names in one query where you can.

Drop any result not dated today or yesterday.
A move with no story found is "no news found, moving with <sector>" - never invent a reason.

## 3. Pick the bias

One line, using the regimes in priority order (`macro-event` > `vol` > `rates` > `quiet` when multiple trigger):
- `macro-event`: a scheduled High release today or a macro shock is the whole story.
- `vol`: VIX >= 22 (elevated absolute vol), OR VIX up 2+ points, OR VIX9D up 15%+. Never label a 22+ VIX tape `quiet`.
- `rates`: 10Y moved 6+ bps (or `/ZN` moved 0.35%+ when `$TNX` is stale) or fed funds strip moved 5+ bps with NQ lagging ES.
- `quiet`: only when none of the above apply.

## 4. Write it

Save to `C:\Users\Trevo\gamma-levels\briefs\YYYY-MM-DD-quick.md` (Eastern-time date), then print the same content as your final reply.
The terminal/phone is where Trevor reads it, so the reply is the brief itself as rendered Markdown: not inside a code fence, no preamble before the heading, no summary after the Sources line.

Format:

```markdown
# Quick brief - Wed Oct 7, 2026 (09:20 ET)

**Regime: rates.** Yields jumped overnight, pulling tech and NQ down faster than ES.

- **ES:** 6012 (-25 pts / -0.4%) - ON 5995-6028 (mid)
- **NQ:** 21450 (-155 pts / -0.7%) - ON 21410-21640 (near ONL)
- **Leader:** ES stronger than NQ | **Macro:** 10Y 4.42% (+0.07%), VIX 17.8 (typical swing ~±67 ES / ~±299 NQ)

## Today (ET)
- 10:30 Crude inventories (Med)
- 14:00 FOMC minutes **High** - hawkish tone lifts yields and hits NQ hardest; dovish tone fuels a relief bounce.
- **Today earnings:** ORCL [ES] AMC (cloud database & OpenAI data-center builder; investors watching heavy debt/capex for AI buildout).
- **Rest of week (ES/NQ):** Thu AMC MU [ES+NQ] (AI memory chips), NKE [ES] (consumer/retail), ACN [ES] (enterprise IT).

## Prints
- **Core CPI m/m 0.4% vs 0.2% f (0.3% p)**, y/y 3.1% vs 2.9%. Hotter than forecast for the second month; shelter +0.5% and services ex-housing drove it, energy fell.

  **What it means:** inflation is re-accelerating in the sticky parts, which keeps the Fed hawkish and pushes yields up; tech/NQ and small caps take it hardest, banks and energy hold up best.

## Sectors
- **Leading:** XLE (Energy) +0.9% [XOM +1.1%], XLF (Financials) +0.2% [JPM +0.6%], XLU (Utilities) +0.1% [NEE +0.4%]
- **Lagging:** XLK (Technology) -0.9% [NVDA -1.4%], XLY (Discretionary) -0.7% [TSLA -1.8%], XLC (Communication) -0.5% [META -0.9%]
- **Clusters:** SMH (Semis) -1.4% | IGV (Software) -0.9% | IWM (Small caps) -0.6% | KRE (Regional banks) +0.2%
- **Breadth:** 18 up, 79 down (of 101 large caps).

## Names to watch
- **NVDA** [ES+NQ] (AI GPUs) -1.4%: why it moves, linked. What it does to NQ if it extends.
- Three to four names, taken from index movers first, then any liquid outlier with real news. One line each, including a 2-5 word plain-English role tag if the company/catalyst needs context.

## News
1. **Headline in a few words.** One or two sentences: what happened, the key number, and which sectors/index it hits. [Source](url)
2. Up to two items on normal/quiet days (max three on heavy macro days), biggest macro/policy/geopolitics impact first.

Sources: [CNBC](url), [ForexFactory](https://www.forexfactory.com/calendar)
```

Rules (strict ownership - no cross-section duplication):

- Keep the `##` headings and order exactly as above (**Tape/Macro -> Today (ET) -> Prints -> Sectors -> Names to watch -> News**) so the AMT tape, event clock, and 08:30 prints are scanned first on both desktop and phone.
- **Plain English, no jargon:** Never write `bps`, `1σ`, `vol-adj`, `ZQ` contract codes, or `VXN` in the brief. Express 10Y yield changes as plain `%` (e.g. `+0.07%` instead of `+7.0 bps`), call the `VIX/16` and `VXN/16` numbers from `morning-quotes` `typical swing ~±X ES / ~±Y NQ`, and state the index leader plainly (`NQ stronger than ES`, `ES stronger than NQ`, or `ES/NQ inline`).
- **Tape & Macro:** Use `ES` and `NQ` price, rounded pts, 1-decimal `%`, and `ON` (or `GLX` after 09:30 ET) high-low + zone (`near ONH`, `mid`, `near ONL`). On `Macro`, keep just `10Y` (or note `/ZN` direction in plain words if `$TNX` is stale), `VIX`, and the typical swing; only add `Oil` (`CL`) if moving >= 1.5% or driving the day.
- **Today (ET)** owns **strictly upcoming** High and Medium releases, Treasury auctions, oil inventories, today's major SPX/NDX earnings, and a single-line **Rest of week (ES/NQ):** earnings snapshot (strictly days *after* today, never repeating today's or yesterday's earnings; omit if none remain). For every earnings name, include its index tag (`[ES+NQ]` or `[ES]`) and a concise 2-6 word plain-English note on what the company is known for and why it matters (e.g. `ORCL [ES] (cloud & OpenAI data-center builder)`). If no High/Med USD releases are upcoming today, write `"No upcoming High/Med USD releases today."` Skip Low-impact filler (including routine Low-impact Fed speakers). Never list a release that already printed.
- **Prints** owns **strictly releases that printed since yesterday's close** (anything tagged `[printed]` today or since yesterday's 16:00 ET close): actual vs forecast (and prior) in bold, the key component, then a blank line and an indented **What it means:** paragraph on growth, inflation, the Fed path, yields, and sectors. Never contradict the live futures/10Y numbers; if the tape moved the other way, say so. When nothing printed since yesterday's close, write strictly one line: `"No data since yesterday's close; next High release is <release> on <day> at <time> ET."` (or `"No data since yesterday's close; no High releases left this week."` on Friday).
- **Sectors** uses the compact heat strip from `sector-movers` with **every sector/cluster ETF name spelled out in parentheses** (e.g. `XLY (Discretionary)`, `SMH (Semis)`, `IGV (Software)`, `IWM (Small caps)`, `KRE (Regional banks)`). Never paste the full 13-row table into the quick brief.
- **Names to watch** owns **single-stock moves** (3-4 names ranked by dollar move, tagged `[ES+NQ]` or `[ES]` with a brief plain-English business/catalyst context so any headline makes immediate sense; skip dollar-cap billions clutter and skip low-weight `"no news found"` filler).
- **News** owns **macro, geopolitics, rates, oil, and policy only** (up to 2 bullets on normal days, max 3 on heavy macro days). Do not repeat single-stock items already in **Names to watch** or data already covered in **Prints**.
- Target **1,800-2,400 characters** total (clean, uncluttered, ~30-45 second read).
- No em dashes. Plain dash only. No hedging filler; "unclear" is fine.
- If today's quick brief already exists, overwrite it.

## 5. Sync to Invictus & do not post to Discord

After saving `C:\Users\Trevo\gamma-levels\briefs\YYYY-MM-DD-quick.md`, push today's plain-English brief and weekly calendar to Invictus `/plan` and `/stats` from `C:\Users\Trevo\gamma-levels`:

```
node scripts/push-invictus-plan.mjs --regime <regime> --headline '<the one-sentence driver>'
```

If Invictus credentials are missing, the script exits cleanly without failing the brief.

The quick brief is terminal only (Trevor, 2026-10-21).
Never run `scripts/post-brief.mjs` on it, even if `DISCORD_BRIEF_WEBHOOK` is set; the full `/brief` still posts.
