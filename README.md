<p align="center">
  <img src="assets/banner.svg" alt="HuntersAlgo setup, FAQ and changelog: install, configure and test on NinjaTrader 8 in four steps. Test in simulation before trading live." width="100%">
</p>

<p align="center">
  <a href="https://huntersalgo.com/">huntersalgo.com</a> ·
  <a href="https://github.com/HuntersAlgo/huntersalgo-results">Published test files</a> ·
  <a href="https://github.com/HuntersAlgo/risk-calculators">Risk calculators</a> ·
  <a href="https://github.com/HuntersAlgo/hunterstrike-playbook">HunterStrike playbook</a> ·
  <a href="https://huntersalgo.com/discord">Discord</a>
</p>

# HuntersAlgo documentation

This repo is a plain-text mirror of the public documentation for HuntersAlgo. It holds the setup guide, the FAQ and the changelog, so you can read them on GitHub without opening the site.

HuntersAlgo is a suite of automated futures trading strategies for NinjaTrader 8, with TradingView versions of selected strategies. Most strategies are built for NQ, ES, GC or SI, and several run on any liquid futures contract. The subscription also includes HunterStrike, an intraday levels indicator for NinjaTrader 8.

This repo is documentation only. The strategies and indicators are delivered through the subscriber download, not through GitHub.

## Start here

1. [Setup guide](docs/setup.md): the four steps from subscription to first live trade.
2. [FAQ](docs/faq.md): strategies, licensing, trading and technical questions.
3. [Changelog](CHANGELOG.md): every shipped change, dated, with the reason.

## Quick start

| Step | What to do | Read |
| --- | --- | --- |
| 1. Install | Import the add-on in NinjaTrader 8 (Tools, then Import, then NinjaScript Add-On) and enter your Whop email when the strategy asks | [Activate your licence](docs/faq.md#how-do-i-activate-my-licence) |
| 2. Backtest | Match a published trade log first, then rerun with your broker's commission and slippage | [Step 2](docs/setup.md#step-2-run-your-first-backtest) |
| 3. Configure | Pick session windows, an exit mode and a daily trade cap | [Session filters](docs/faq.md#how-do-session-filters-work) |
| 4. Paper-test | Run on Sim101 and compare fills with the backtest before going live | [Step 4](docs/setup.md#step-4-go-live-or-paper-test-first) |

## Useful links on the site

- [Pricing](https://huntersalgo.com/pricing): the plan, billing intervals and refund terms.
- [Results](https://huntersalgo.com/results): published results. They are hypothetical market replay or backtest results, not live returns. The trade logs are in [huntersalgo-results](https://github.com/HuntersAlgo/huntersalgo-results).
- [How to install a NinjaTrader 8 strategy](https://huntersalgo.com/guides/install-ninjatrader-strategy): the full install and activation walkthrough.
- [Trading tools](https://huntersalgo.com/tools): risk, position and margin calculators. The arithmetic is in [risk-calculators](https://github.com/HuntersAlgo/risk-calculators).

## Where to get help

- **Discord (fastest):** <https://huntersalgo.com/discord>. It is active during US trading hours, and subscribers and I answer most setup questions within minutes.
- **Email (slower):** <https://huntersalgo.com/contact>. Use it for licensing or billing issues that need a paper trail. Replies take 1 to 2 business days.
- **Something wrong in these docs?** [Open a docs correction](https://github.com/HuntersAlgo/huntersalgo-setup/issues/new/choose). The tracker is public, so leave out your email, licence and account details.

## Changelog and releases

Two files, two jobs:

- **[CHANGELOG.md](CHANGELOG.md)** is the product changelog: what changed in the strategies, indicators, templates and site, newest first. It is written by hand. Each entry has a heading, an italic line with the date and type (release, improvement, infra or announcement), a short paragraph on what changed and why, then links. Add an entry only once the change has shipped, with the date it shipped.
- **RELEASES.md** is this repo's own release history. [release-please](.github/workflows/release-please.yml) writes it and tags the release when its release pull request is merged. Do not edit it or [`.release-please-manifest.json`](.release-please-manifest.json) by hand.

release-please reads commit messages on `main`. A `fix:` commit proposes a patch release and a `feat:` commit a minor release; `docs:` and `chore:` commits do not start a release on their own. So a changelog entry for a shipped product change goes in with `feat:` or `fix:`, and a wording correction goes in with `docs:`.

---

Mirrored from huntersalgo.com, with later corrections. The site is the canonical version.

Futures trading involves substantial risk of loss and is not suitable for every investor. Past performance is not indicative of future results. HuntersAlgo sells software and does not provide financial advice.

<sub>NinjaTrader® is a registered trademark of NinjaTrader Group, LLC. No NinjaTrader company has any affiliation with the owner, developer, or provider of the products or services described herein, or any interest, ownership or otherwise, in any such product or service, or endorses, recommends or approves any such product or service.</sub>
