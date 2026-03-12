# Validation Template: SaaS (B2B)

## Default MCAs

| Asset | Purpose | Tool | Hours | Reusable |
|---|---|---|---|---|
| Landing page with clear problem→solution positioning | Communicate what it does, for whom, and why it's better than alternatives. Waitlist or demo request CTA. | Framer (free) or Carrd ($19/yr) | 4-8h | Yes |
| Demo video or interactive prototype | Show the product concept without building it. Figma clickthrough or Loom walkthrough of mockups. | Figma (free) + Loom (free) | 6-12h | Partially (mockups evolve) |
| Waitlist with qualifying question | Capture leads AND qualify them. Add one question: "What tool do you currently use for [problem]?" Filters tire-kickers. | Built into landing page tool or Typeform (free) | 1-2h | Yes |
| Professional email on product domain | For outreach credibility. | Google Workspace (€6/mo) | 1h | Yes |

## Best Validation Channels

1. **Cold email → landing page** — B2B gold. Build targeted list via Apollo (by title + company size + industry). Send personalized outreach offering early access. High-signal replies.
2. **LinkedIn automated outreach** — Target decision-makers by job title. Connection request + value message. Works alongside cold email.
3. **LinkedIn Ads** — Expensive but precise. Target by exact job title and company size. Good for validating whether the right people care.
4. **Niche communities** — Slack groups, Discord servers, industry forums specific to the ICP's role.

## What Counts as Demand

| Signal Tier | What It Is | Strength |
|---|---|---|
| Tier 1 | Demo request / sales call booked from cold outreach | Direct purchase intent from stranger |
| Tier 2 | Qualified waitlist signup (answered qualifying question meaningfully) | Interest + context |
| Tier 3 | Email reply expressing interest ("tell me more", "when does it launch?") | Conversational intent |
| Tier 4 | Waitlist signup without qualification | Low commitment |

## Kill Criteria

- < 1% reply rate on cold email after 300+ sends (with good deliverability) → message or market problem
- 0 demo requests after 200+ landing page visitors → value proposition not compelling
- All interest comes from non-ICP roles → targeting problem, not demand problem
- 5+ conversations reveal they wouldn't pay the proposed price → pricing hypothesis wrong
- Dominant competitor recently launched the same feature → timing/differentiation risk

## Pre-sale Setup

B2B SaaS pre-sale is harder than B2C. Options:
- **Annual pre-payment discount**: "Pay for a year now at 50% off, get access when we launch in [date]"
- **Pilot commitment**: "Commit to a 3-month pilot at [price], start date [date]"
- **Letter of intent**: Less binding but validates budget authority
- **Platform**: Stripe payment link or direct invoice

## Red Flags

- "It's like Salesforce but simpler" → competing on simplicity against established tools rarely works unless the niche is very specific
- No domain expertise in the target industry → hard to build B2B credibility
- Price < $20/month → margins too thin for B2B sales effort. Consider higher price or self-serve model (→ use validate-webapp.md instead)
- Requires enterprise integration to show value → can't validate without building significant infrastructure
- "Every company needs this" → no, they don't. Narrow the ICP until you can name 50 specific companies.

## Benchmarks (Validation-Adjusted)

| Metric | Established | Validation Adjusted | Source |
|---|---|---|---|
| Landing → signup/waitlist | 5-8% | 2.5-5% | 03-funnel-math.md × 0.5-0.7 |
| Landing → demo request | 2-5% | 1-2.5% | Estimated × 0.5 |
| Cold email reply rate | 3-8% (warm list) | 1-3% | Cold benchmarks |
| LinkedIn connection accept | 20-40% | 15-30% | Slightly lower for unknown brand |
| Demo → expressed purchase intent | 30-50% | 15-25% | Lower trust without product |
