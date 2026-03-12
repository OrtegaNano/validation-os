# Validation Template: Digital Tool (Plugin / Extension / Connector / Micro-SaaS)

## Default MCAs

| Asset | Purpose | Tool | Hours | Reusable |
|---|---|---|---|---|
| Landing page with demo GIF/video | Show the tool working. A 15-30s GIF of the tool in action is worth more than 500 words of copy. | Framer or Carrd + screen recording | 4-8h | Yes |
| Demo GIF or short video (15-30s) | Capture the core interaction. Install → use → result in one loop. | Screen recorder + GIF converter (Gifox, CloudApp) or Loom | 2-4h | Yes |
| Beta signup or marketplace listing draft | If marketplace-distributed: draft listing copy and screenshots. If standalone: beta signup form. | Marketplace-specific or Typeform | 2-4h | Yes |
| Working prototype (if possible) | Plugins/extensions can often be prototyped quickly. A rough working version beats any mockup. | Depends on platform | Variable | Yes |

## Best Validation Channels

1. **Marketplace listing (if applicable)** — Chrome Web Store, Figma Community, Shopify App Store. The marketplace IS the channel. Optimize listing = validation.
2. **Community seeding** — Users of the parent platform hang out in specific communities. Figma → Figma Community + Twitter design circles. Shopify → r/shopify + Shopify forums.
3. **Paid ads (Google Search)** — "Best [platform] plugin for [task]" type queries. High intent.
4. **Product Hunt** — Good for initial burst. Digital tools do well on PH.

## What Counts as Demand

| Signal Tier | What It Is | Strength |
|---|---|---|
| Tier 1 | Paid installs or upgrade to paid tier | Revenue |
| Tier 2 | Free installs + active usage (retention) | Product-market fit signal |
| Tier 3 | Beta signup or waitlist | Interest |
| Tier 4 | Marketplace impressions → listing views | Discovery only |

**Key insight**: For marketplace-distributed tools, install count matters but conversion to paid matters more. 2,000 free installs with 0 paid users ≠ validation.

## Kill Criteria

- < 1% of marketplace listing views convert to install → listing copy/screenshots failing
- < 0.5% of installs convert to paid after 1,000+ installs → value doesn't justify price
- Parent platform announces they're building this feature natively → existential risk
- Price < $5/month → very low LTV. Consider usage-based or one-time purchase instead.
- No marketplace distribution + no audience → cold start with no organic discovery

## Pre-sale Setup

- **Early access pricing**: "Get lifetime access for $29 (one-time) during beta. Price goes to $X/month after launch."
- **Platform**: Gumroad (for standalone), Stripe (for any), or marketplace's own payment system
- **For marketplace tools**: Consider launching a free version first to validate installs, then add paid tier

## Red Flags

- Building a feature that the parent platform could add natively → high risk
- Free tool trying to monetize later → users acquired for free resist paying
- Developer tools with subscription → developers resist subscriptions. Consider one-time or usage-based.
- Plugin for a declining platform → shrinking market
- No marketplace = you drive all traffic = much harder distribution

## Benchmarks (Validation-Adjusted)

| Metric | Established | Validation Adjusted | Source |
|---|---|---|---|
| Marketplace listing view → install | 3-15% (varies by platform) | 3-15% (same — marketplace context provides credibility) | digital-tool.md |
| Install → paid (freemium) | 1-3% | 0.5-2% | Slightly lower for unknown tools |
| Landing → beta signup (standalone) | 5-8% | 2.5-5% | Adjusted × 0.5-0.7 |
| Product Hunt launch (top 5) | 1,000-5,000 signups | 500-3,000 | Conservative estimate |
