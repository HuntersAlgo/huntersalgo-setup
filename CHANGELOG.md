# Changelog

Every shipped change, dated, with the reason. Post-mortems get the same treatment if a release later needs one.

I post every release in the [Discord](https://huntersalgo.com/discord) as it goes out, usually once or twice a month, and answer questions about it there.

Entries are newest first. Each one is tagged as a release, an improvement, infra or an announcement. Older entries describe terms as they were at the time, including a free trial that is no longer offered; current terms are on the [pricing page](https://huntersalgo.com/pricing).

<!--
New entry, newest first. Add it once the change has shipped, with the date it shipped.
No version number unless the release itself has one (for example a template set or a strategy build).

## Short name of the change

*D Month YYYY, release | improvement | infra | announcement*

What changed and why, in plain words. What a subscriber has to do, if anything.

- [Most relevant page](https://huntersalgo.com/...)

RELEASES.md is separate: release-please writes it from commit messages. See the README.
-->

## V3.2 templates

*22 November 2026, release*

Sixteen settings templates for strategy build v4.2.0, on HunterKillShot, HunterEMA, HunterFlare, HunterICT, Hunter3BP, HunterGC and HunterBreakOut, each with a micro version that uses one tenth of the full-size dollar limits.

- HunterBreakOut on NQ 60 min is new.
- HunterGC moves from 1 min to 3 min bars, with entries from 08:30 to 12:00.
- HunterEMA YM 60 min and HunterKillShot NQ 10 min get entry windows.

The V3.1 templates stay available next to V3.2, and both sets run on v4.2.0. The published V3.2 trade logs cover 1 May to 30 Oct 2026. Those months are inside the data the settings were chosen on, and V3.2 has no holdout year, so they show the settings at their best.

- [Results](https://huntersalgo.com/results)
- [V3.2 trade logs](https://github.com/HuntersAlgo/huntersalgo-results#v32-templates-22-november-2026)

## V3.1 templates and account packs

*26 October 2026, release*

Fifteen new settings templates across HunterKillShot, HunterEMA, HunterICT, HunterFlare, Hunter3BP, HunterBreakOut and HunterGC, each in a full-size and a micro version. They were tuned on two years and then checked on a year the tuning never saw; the fifteen kept are the ones that made money in that year. Three ES templates (3BP, BreakOut, Flare) stop entering earlier in the afternoon, which cut their drawdowns.

Four account packs ($25k, $50k, $100k, $150k) bundle templates sized to stay inside a typical prop-firm trailing drawdown.

In the Discord: one thread per strategy in #v3-1-templates with the zip, the Strategy Analyzer screenshots and the trade logs, and one thread per pack in #account-packs-templates. Every strategy with results now has its own page on the website with every run, screenshot and trade log.

Hunter4PMBreak is retired from the site and the published lists; the file stays in the download for anyone still running it.

- [Results](https://huntersalgo.com/results)
- [Setup guide](https://huntersalgo.com/start)

## The Philosophers is out

*2 October 2026, release*

The Philosophers is in the subscriber download: two NinjaTrader 8 strategies for NQ and ES, Shake.Plato for the New York open and Shake.Aristotle for the afternoon session, with ten ready-made templates.

Import the zip from the Discord (Tools, then Import, then NinjaScript Add-On), restart NinjaTrader, and find them under Shake, then Philosophers. Enter your Whop email in the strategy settings. It is included in every plan. Developed by ShakeMyShaft, published by HuntersAlgo.

- [The Philosophers](https://huntersalgo.com/strategies/the-philosophers)
- [Install guide](https://huntersalgo.com/guides/install-ninjatrader-strategy)

## The Philosophers: the new flagship, coming soon

*1 October 2026, announcement*

The Philosophers is the new flagship on huntersalgo.com, in place of HunterML on the homepage. It is two NinjaTrader 8 strategies for NQ and ES: Plato for the New York open and Aristotle for the afternoon session. It was developed by ShakeMyShaft and is published by HuntersAlgo.

It is in forward testing and not in the subscriber download yet. The strategy page has the backtest summary, the setup requirements and the limitations. HunterML stays in the suite, and its published results are unchanged.

- [The Philosophers](https://huntersalgo.com/strategies/the-philosophers)
- [Results](https://huntersalgo.com/results)

## HunterStrike is out

*24 September 2026, release*

HunterStrike, the intraday levels indicator announced on 11 September, is now in the subscriber download.

Import it with the strategies (Tools, then Import, then NinjaScript Add-On), add it to a chart, and enter your Whop email when it asks. It is included in every plan at no extra charge.

- [HunterStrike](https://huntersalgo.com/indicators/hunterstrike)
- [Install guide](https://huntersalgo.com/guides/install-ninjatrader-strategy)

## Site clean-up: indicators in the footer, honest report pages, faster images

*12 September 2026, improvement*

- The footer now links every section rather than ten pages, so /indicators, /changelog, /glossary and /refer stop being reachable only through the header.
- The eleven per-strategy report pages that have no data yet are marked noindex and dropped from the sitemap. They stay readable, but Google is no longer asked to index eleven near-identical placeholders.
- Six report pages had the strategy's full SEO title in their heading. They use the short name now.
- Images under /public were revalidating on every page view and now cache for a month.
- HunterML and HunterStrike gained product schema, and the homepage FAQ is finally marked up as one.

Links:

- [Results](https://huntersalgo.com/results)
- [Indicators](https://huntersalgo.com/indicators)

## Retired the Daily Market Brief

*11 September 2026, infra*

The weekday 11:30 UTC brief is gone: the cron trigger, the digest route and the site copy that promised it.

Subscriber records were kept, so nobody has to re-subscribe if a future email ever replaces it. The free-guide landing page followed on 12 September and now redirects to the guides library.

- [Guides](https://huntersalgo.com/guides)

## HunterStrike: the day's levels, drawn before the open

*11 September 2026, release*

HunterStrike is a NinjaTrader 8 indicator that sets nine intraday levels from the New York pre-market, holds them for the session, and puts an arrow on every bar that closes through one. Wicks do not count.

It draws and marks. It places no orders.

The one decision is Normal or Flipped. The level maths is fixed so every subscriber reads the same lines, while colours and visibility are yours.

It is included in every plan on the same licence email, at no extra charge. It ships in the next package update and appears in your indicator list once you install it.

- [HunterStrike](https://huntersalgo.com/indicators/hunterstrike)
- [Playbook](https://huntersalgo.com/indicators/hunterstrike/playbook)

## Agent readiness, DNSSEC, and a faster mobile homepage

*7 September 2026, infra*

- Published the machine-readable layer a retrieval agent needs: llms.txt, an AI catalogue at /.well-known/ai-catalog.json, an OpenAPI description, Content-Signal directives in robots.txt, and Markdown representations of the blog, guides and strategy pages under content negotiation.
- Enabled DNSSEC and published the agent discovery record.
- Merged the PageSpeed work, which moved about 200 KB of inlined CSS out of every uncached HTML response into cached external stylesheets.

Links:

- [Methodology](https://huntersalgo.com/methodology)

## Aligned site copy to Whop storefront

*5 May 2026, improvement*

Synced the site to the live Whop storefront:

- The trial duration is 3 days, corrected from 5.
- A card is required at Whop signup.
- All sales after the trial are final under Whop's terms. This replaces the earlier 14-day critical-fault refund clause.
- The Whop review count shown on the site was brought up to date.
- The sale running at the time was surfaced as a countdown banner on the pricing page.

Links:

- [Pricing](https://huntersalgo.com/pricing)
- [Refund policy](https://huntersalgo.com/refund-policy)
- [Reviews](https://huntersalgo.com/reviews)

## Analytics, schema, and AI-search readiness

*26 April 2026, infra*

- Unblocked Cloudflare Insights and the GA4/GTM analytics scaffolding (a CSP fix).
- Added Product/AggregateOffer/AggregateRating, ItemList, Dataset, TechArticle, ContactPage, Blog and CollectionPage JSON-LD across priority pages.
- Rewrote robots.txt to allow AI search retrieval bots (OAI-SearchBot, Claude-SearchBot, PerplexityBot) while keeping training crawlers out.

Links:

- [Methodology](https://huntersalgo.com/methodology)
- [Results](https://huntersalgo.com/results)

## Site-wide trust and conversion overhaul

*26 April 2026, improvement*

- Surfaced the trial mechanic at the moment of the click across the homepage and pricing page.
- Added an honest backtest-status column to /results, so the five strategies still in development read as such.
- Added env-driven Discord and Whop review counters so trust stats do not drift from reality.

Links:

- [Pricing](https://huntersalgo.com/pricing)
- [Refund policy](https://huntersalgo.com/refund-policy)
- [Discord](https://huntersalgo.com/discord)

---

Mirrored from huntersalgo.com, with entries to 22 November 2026. The site is the canonical version.
