# Validation OS — Architecture Document v2

**Version**: 0.2
**Date**: March 12, 2026
**Status**: For review — no code yet

---

## What This Is

A system that turns Claude into a structured idea validation strategist. Given a product idea (at any stage from napkin sketch to early prototype), the system produces a validation plan: what to build, how to test demand, and how to interpret results — with pre-defined kill/go criteria at every gate.

**This is NOT the Marketing OS.** The Marketing OS answers "I have a product, help me sell it." The Validation OS answers "I have an idea, help me find out if it's worth building." If validation passes, the Validation OS hands off to the Marketing OS with real data instead of assumptions.

---

## Who This Is For

Solo founders, small teams (1-3 people), side-project builders. Key constraint: these people likely haven't built the product yet. They're deciding whether to invest weeks or months into something. The system helps them answer that question for €200-1,000 and 2-6 weeks.

**Critical assumption about user skill level**: The target user may have zero marketing knowledge. They might be a developer, designer, or domain expert who has never set up a Meta ad campaign, never bought a domain for email outreach, never used a landing page builder. Every recommendation the agent makes must be actionable by someone with no marketing background — which means the agent must recommend specific tools, link to specific playbooks, and provide step-by-step guidance, not just strategy.

---

## Core Philosophy

### 1. Every test builds foundations

The domain you buy, the email you warm up, the landing page you build, the audience you capture — all of it must be reusable if the idea passes validation. The validation phase is not throwaway work. It's Phase 0 of the real business. Every recommendation the agent makes should pass this test: "If the idea works, is this asset still useful?"

### 2. Speed of signal over quality of channel

The Marketing OS picks channels for long-term scalability. The Validation OS picks channels for how fast they give you a reliable demand signal. SEO is a great marketing channel but a terrible validation channel (takes months). Paid ads to a landing page are mediocre for long-term growth but excellent for validation (signal in days).

### 3. Minimum Credible Test, not minimum viable product

We're not building an MVP. We're running a smoke test. But the test must be credible enough that results mean something. A landing page with no copy, no design, and a broken form tells you nothing. A landing page with a clear value prop, decent design, one piece of social proof (even manufactured), and a working CTA — that tells you something.

### 4. Kill criteria before launch, not after

Before spending a single euro on a test, the agent defines exactly what "success" and "failure" look like in numbers. These numbers are set using benchmarks adjusted for validation context.

### 5. Identity protection by default

The default posture is: low-identity-exposure channels. The distinction is not "fake vs real" but "low-commitment-identity vs high-commitment-identity." A Meta ad from a brand page is low exposure. A cold email from a new domain is low exposure. A LinkedIn post from your personal profile is high exposure. The agent categorizes channels by this axis and defaults to low unless the person explicitly opts for high.

### 6. Pre-sale is the gold standard signal

The strongest validation signal is someone giving you money before the product exists. Wherever the product type supports it (infoproducts, physical products, SaaS with a clear deliverable, tools with one-time payment), the agent should design the test to pursue actual pre-sale or deposit — not just signups or waitlists. Email capture is a signal. Payment is proof.

---

## System Structure: 3 Phases with Gates

```
PHASE 1: DIAGNOSIS           →  Gate 1: Kill / Go to Phase 2
  "Is this idea worth testing?"

PHASE 2: TEST DESIGN & RUN   →  Gate 2: Kill / Pivot / Loop / Go to Phase 3
  "How do we test demand, and what did we learn?"

PHASE 3: DECISION             →  Kill / Pivot / Build (→ handoff to Marketing OS)
  "What do the numbers say?"
```

### Why 3 phases instead of 6 steps

The Marketing OS steps are analytical layers — all run before anything happens in the real world. The Validation OS is different: Phase 1 is analysis, Phase 2 is action in the real world, Phase 3 is interpretation. The agent can't design Phase 3 fully until Phase 2 has produced real data.

### Phase 2 can loop

If the first test produces ambiguous results, Phase 2 can loop: redesign test with adjusted hypothesis → run again → evaluate at Gate 2 again. The agent decides case by case whether to loop or escalate to Phase 3 with a PIVOT verdict, based on: remaining budget, clarity of the signal, and whether there's a testable pivot hypothesis.

---

## PHASE 1: DIAGNOSIS

**Purpose**: Assess the idea honestly before spending any time or money. Kill bad ideas here. For ideas that pass, define the core hypothesis and the Minimum Credible Assets needed.

**Inputs** (collected via intake wizard — see Intake section below).

**Internal process** (reuses Marketing OS knowledge files):

- `01-positioning.md`: Competitive alternatives. Name real competitors. Assess differentiation.
- `04-customer-intel.md`: Pain severity, purchasing power, market accessibility. "Hair on fire" or "nice to have"?
- `06-pricing.md`: Is the price hypothesis viable? What do competitors charge?
- `08-tooling.md`: What tools exist that make the test feasible at this budget?
- Matching template: Red flags. Category-specific risks.

**Phase 1 Output — 4 sections**:

### 1.1 Honest Assessment

3-5 paragraph brutal assessment. Covers: Is the problem real? Is the market accessible? Is the pricing plausible? Is the differentiation real? Base rate of success for this category. Named competitors and why they're a threat.

Verdict:
- **KILL**: Fundamental problem. Save the person weeks.
- **CONDITIONAL**: Has potential but a specific issue that the test must address.
- **PROCEED**: Passes the smell test. Worth testing.

### 1.2 The Core Hypothesis

One sentence:

> "[Target audience] will [action: pay / sign up / pre-order] for [product/offer] at [price] because [reason — the differentiation that matters]."

Everything in Phase 2 is designed to prove or disprove this sentence.

### 1.3 Minimum Credible Assets (MCAs)

The specific list of things needed before running any test. MCAs are NOT a generic checklist — they are derived from frameworks in the knowledge files.

**How MCAs are designed** (internal reasoning):

1. **Start from the Value Equation** (`04-customer-intel.md`, Hormozi): The test must communicate dream outcome, perceived likelihood of success, time to result, and low effort/sacrifice. Each MCA maps to at least one of these variables.

2. **Apply positioning** (`01-positioning.md`, Dunford): The landing page and any collateral must clearly communicate the competitive alternative, the unique attribute, and the value it enables for the target customer. This isn't "write a landing page" — it's "write a landing page that positions the offer against the specific alternatives the ICP is currently using."

3. **Use the Lead Magnet framework** (`02-growth-strategy.md` / Hormozi 100M Leads): If a lead magnet is needed, it must solve a narrow, concrete problem for the ICP immediately — demonstrating capability to solve the bigger problem. "Give away the what, sell the how." The agent must specify what the lead magnet actually IS for this specific idea, not just say "create a lead magnet."

4. **Signal credibility** (`05-content-strategy.md`): At least one trust signal. For validation context, this can be: founder's relevant credential, a case study (even a personal one), a relevant data point, or a "as seen in" style credential if applicable. The agent specifies what trust signal is available given the person's background.

**MCA output format** (for each asset):

```
ASSET: [Specific name — e.g., "Landing page: AI Travel Planner pre-launch"]
PURPOSE: [What role it plays in the test — maps to Value Equation / positioning]
QUALITY BAR: [Minimum quality for test validity]
TOOL: [Specific tool recommendation from 08-tooling.md, with cost]
ESTIMATED HOURS: [Realistic for one person with no marketing background]
REUSABLE: [Yes/No — is this asset usable as-is after validation?]
DEPENDENCIES: [What blocks this — e.g., "Needs domain purchased first"]
```

**Typical MCA patterns by product type** (the agent adapts per case):

| Product Type | Typical MCAs |
|---|---|
| Infoproduct / course | Landing page + lead magnet (specific to the ICP's #1 pain) + email capture + 1 credibility piece (blog post, thread, or mini-guide showing expertise) |
| SaaS / web app | Landing page + demo video or interactive prototype (Figma clickthrough / Loom walkthrough) + waitlist with qualification question |
| Mobile app | Landing page + app preview video (screen recording of prototype or motion mockup) + waitlist or pre-order |
| Physical product | Landing page + product photos (prototypes/renders/mockups) + pre-order form with payment capture |
| Digital tool / plugin | Landing page + demo GIF/video showing the tool in action + beta signup |
| Consulting / services | Landing page + methodology description or case study + booking form |

### 1.4 Estimated Validation Budget

```
MCA creation:     X hours (breakdown per asset)
Test execution:   Y hours over Z weeks
Ad spend / tools: €N (itemized)
Total:            X+Y hours + €N over Z weeks
```

---

## GATE 1: Kill / Proceed to Phase 2

**Kill criteria** (any one is enough):
- Diagnosis reveals a fundamental market, pricing, or differentiation problem
- Person can't afford the minimum viable test
- Core hypothesis can't be tested without building the full product

**Proceed criteria**:
- Diagnosis passes with PROCEED or CONDITIONAL
- Core hypothesis is testable with MCAs
- Person has resources for the test

---

## PHASE 2: TEST DESIGN & EXECUTION

**Purpose**: Design a specific, time-boxed test that generates a demand signal. Provide step-by-step execution guides so someone with no marketing background can run it.

### 2.1 Channel Selection for Validation

Channels are selected by validation-specific criteria, NOT by long-term marketing potential. There is no fixed "allowed" or "excluded" list — the agent evaluates every channel against the case-specific context and selects the best 1-2.

**Selection criteria** (the agent scores each candidate channel against these):

| Criterion | Weight | What It Means |
|---|---|---|
| Time to signal | Critical | Days/weeks until enough data to decide. Strong preference for < 4 weeks active test. |
| Cost of test | High | Total cost for statistically meaningful test. Must fit within allocated budget. |
| Signal reliability | High | Does positive signal = demand? (A "like" ≠ willingness to pay. Payment capture = strong signal.) |
| Identity exposure | Medium | How much personal identity attached? Default to low, unless user opted for high. |
| Foundation value | Medium | Does channel/asset remain useful after validation? |
| Setup complexity | Medium | Can someone with no marketing experience set this up with a playbook? |

**Channel Catalog** — The agent evaluates from this full catalog per case. No channel is pre-excluded; the agent applies the 6 criteria to the specific idea, budget, timeline, and identity preference to select the best options.

| Channel | Time to Signal | Cost | Signal Quality | Identity Exposure | Setup Complexity | Foundation Value |
|---|---|---|---|---|---|---|
| **Paid ads (Meta) → landing** | 3-7 days | €200-500 | Medium-high | Low (brand page) | Medium | Medium (pixel data, landing page) |
| **Paid ads (Google Search) → landing** | 3-7 days | €200-500 | High (search intent) | Low | Medium | Medium (keyword data) |
| **LinkedIn Ads → landing** | 5-10 days | €300-800 | High (precise B2B targeting by role/company) | Low (company page) | Medium | Medium (audience data, landing page) |
| **LinkedIn automated outreach (DMs)** | 1-3 weeks | €100-200 (tool cost) | High (direct reply = strong signal) | Low-Medium (new/brand profile) | Medium-High (tool setup + safety limits) | High (connections, warmed profile, list) |
| **LinkedIn Sales Navigator → cold email** | 2-4 weeks (incl. email warm-up) | €100-250 (SN + email tools) | High (targeted list + reply rate) | Low (email from new domain) | High | High (verified list, warmed domain) |
| **Cold email (direct)** | 2-4 weeks (incl. warm-up) | €100-200 | High (reply + conversion) | Low (new domain) | High (setup steps) | High (warmed domain, email infra, list) |
| **Niche communities (Reddit, Discord, forums)** | 1-2 weeks | Free | Medium | Low-Medium (brand/throwaway account) | Low | Low (one-time signal) |
| **Pre-sale / crowdfunding page** | 2-4 weeks | €100-300 | Very high (actual payment) | Medium (product brand) | Medium | High (customers, revenue, social proof) |
| **Waitlist with deposit or qualification** | 1-3 weeks | €200-500 (ads to drive traffic) | High | Low-Medium | Medium | High (qualified lead list) |
| **Manual outreach (DMs, warm intros)** | 1-2 weeks | Free | Medium-high (direct conversation) | Medium-High (personal network) | Low | Medium (relationships, insights) |
| **Fake door test (ad → "coming soon")** | 3-7 days | €200-500 | Medium (interest, not commitment) | Low | Medium | Medium (email list, landing page) |
| **Paid ads (TikTok) → landing** | 3-7 days | €150-400 | Medium (lower intent than search) | Low | Medium | Low-Medium (younger audience data) |
| **SEO / content marketing** | 3-6+ months | Low (time cost) | Medium-high (long-term) | Medium | Medium | High (organic asset) |
| **LinkedIn organic (personal profile)** | 2-4 weeks | Free | Low-Medium (likes ≠ purchase intent) | High (personal brand) | Low | Medium (audience, credibility) |
| **Conference / events / speaking** | 1-3+ months lead time | Variable | Medium | High | High | Medium (network) |
| **Podcast guesting** | 1-3+ months lead time | Free | Low (low attribution) | High | Medium | Low-Medium |
| **Influencer partnerships** | 2-6 weeks | €200-2000+ | Medium | Low-Medium | High (relationship) | Low (one-time) |
| **Referral programs** | N/A (requires users) | Low | High | Low | Medium | High |

**How the agent uses this catalog**:

1. Filter by hard constraints: eliminate channels that exceed the budget, exceed the timeline, or violate the user's identity exposure preference.
2. Score remaining channels on the 6 criteria for this specific case (product type, ICP, budget, existing assets).
3. Select the top 1-2 channels that maximize signal quality within the constraints.
4. For each selected channel, check if a playbook exists in `playbooks/`. If yes, reference it. If not, the agent generates inline instructions.

**Channels that almost never pass the filter for validation** (but the agent checks case-by-case rather than pre-excluding):

- SEO / content marketing — fails the "time to signal" criterion in virtually all validation scenarios (months, not weeks). Exception: user already has a blog/site with traffic → can use existing audience as a channel.
- Conference speaking / events — fails time to signal + high identity exposure. Exception: user already has a speaking slot booked → can use it to test messaging.
- Podcast guesting — fails time to signal + low attribution.
- Referral programs — requires existing user base that doesn't exist yet.

The point: the agent evaluates, not a static list. A channel that's bad for one case might be perfect for another.

### 2.2 Test Design — Test Card

For each selected channel, the agent produces:

```
TEST CARD

HYPOTHESIS: [Core hypothesis from Phase 1]
CHANNEL: [Selected channel]
AUDIENCE: [Specific targeting]
OFFER: [What we present — landing page + CTA type]
  - If pre-sale possible: Price + payment capture (Stripe, Gumroad, etc.)
  - If not: Email capture with qualifying question
BUDGET: €[amount] over [days/weeks]
MINIMUM SAMPLE: [Minimum traffic/contacts for statistical relevance]

SUCCESS METRIC: [Primary — e.g., landing page conversion rate, pre-orders]
SUCCESS THRESHOLD: [Number that means "proceed"]
FAILURE THRESHOLD: [Number that means "kill or pivot"]
AMBIGUOUS ZONE: [Range between — what to do if we land here]

SETUP REQUIREMENTS:
  - [Asset 1]: [tool, cost, hours, playbook reference]
  - [Asset 2]: [tool, cost, hours, playbook reference]
  - [Channel setup]: [tool, cost, hours, lead time, playbook reference]

TIMELINE:
  - Prep: [days for MCA creation + channel setup]
  - Warm-up (if applicable): [e.g., email domain 2-3 weeks]
  - Live test: [days running]
  - Total: [X days/weeks from start to decision]
```

### 2.3 Validation Benchmarks (Adjusted)

Marketing OS benchmarks assume an established product with brand, reviews, social proof. Validation tests have none of that. The agent uses adjusted benchmarks.

| Metric | Established Benchmark | Validation Adjustment | Adjusted Range | Why |
|---|---|---|---|---|
| Landing → signup (free) | 5-8% | ×0.5-0.7 | 2.5-5.5% | No brand, no social proof |
| Landing → pre-order (paid) | 2-4% | ×0.3-0.5 | 0.6-2% | High friction without trust |
| Landing → waitlist | 8-15% | ×0.6-0.8 | 5-12% | Low commitment but still lower |
| Cold email open rate | 20-25% (warm) | Use cold benchmarks | 15-25% open, 1-3% reply | Cold outreach, own benchmarks |
| Ad CTR (Meta) | 1-2% | ×0.8-1.2 | 0.8-2.4% | Novelty vs. no brand |
| Ad CTR (Google Search) | 3-6% | ×0.9-1.0 | 2.7-6% | Intent doesn't depend on brand |

**SOURCE NOTE**: Adjustment factors are estimates based on the principle that lack of brand/social proof reduces conversion. NOT from validated datasets. Agent MUST state this when using them.

**Minimum sample sizes**:

| Test Type | Minimum | Why |
|---|---|---|
| Landing page conversion | 300-500 unique visitors | 300+ for meaningful rate at 2-5% |
| Cold email campaign | 200-500 emails sent | Account for deliverability variance |
| Ad campaign | 5,000-10,000 impressions (300-500 clicks) | Enough clicks to measure conversion |
| Community posts | 3-5 posts across communities | Single post too noisy |

### 2.4 Credibility Engineering

The test is only valid if credible enough that results reflect real demand.

**Landing page credibility checklist**:
- Clear value proposition (what, for whom, why) — built from positioning analysis
- At least one trust signal (founder credential, data point, early testimonial, social proof)
- Professional design (doesn't need to be beautiful, can't look scammy)
- Real domain (not a free subdomain — €10-15, reusable)
- Working CTA that captures data (email minimum, payment for strongest signal)
- Mobile-responsive (50%+ traffic will be mobile)

**Cold email credibility checklist**:
- Custom domain (not gmail — buy a domain, set up professional email)
- SPF, DKIM, DMARC configured
- Warm-up: 2-3 weeks minimum before volume
- Personalization (not mass-blast template)
- Real reply-to address you monitor

**Ad credibility checklist**:
- Professional creative (not stock photos with text overlay — use AI tools to generate)
- Consistent messaging between ad and landing page
- Clear offer

### 2.5 Step-by-Step Playbooks

This is where the Validation OS differs most from Marketing OS. Every recommended action comes with a playbook reference that a person with no marketing knowledge can follow.

**Playbooks are hybrid**: base playbooks are static files in the project (the knowledge that doesn't change — how to configure DNS records, how to set up Meta Business Manager). The agent adapts and personalizes for each case (what campaign objective to choose, what copy to use, what audience to target).

**Playbook structure**:

```
PLAYBOOK: [Name]

WHAT THIS DOES: [One sentence — what you'll have when you finish]
TIME REQUIRED: [Hours]
COST: [€]
SKILL LEVEL: [Beginner / Intermediate]
PREREQUISITES: [What you need before starting]

STEPS:
1. [Specific action] — [tool to use] — [expected result]
2. [Specific action] — [tool to use] — [expected result]
...

DONE WHEN: [Specific verification — "you can see X in Y dashboard"]
COMMON MISTAKES: [Top 2-3 mistakes and how to avoid them]
```

**Core playbooks** (stored as project files):

| Playbook | Covers |
|---|---|
| `playbooks/landing-page.md` | Domain purchase → DNS → landing page build → form → analytics → publish |
| `playbooks/meta-ads.md` | Business Manager → Page → Pixel → Campaign → Ad Set → Creative → Launch → Monitor |
| `playbooks/google-ads.md` | Account → Billing → Campaign (Search) → Keywords → Ad copy → Launch → Monitor |
| `playbooks/cold-email-setup.md` | Domain → Email provider → DNS records (SPF/DKIM/DMARC) → Warm-up tool → List building → Sequence → Launch |
| `playbooks/pre-sale-setup.md` | Payment platform (Gumroad/Stripe) → Product page → Checkout flow → Confirmation → Tracking |
| `playbooks/community-seeding.md` | Reddit/Discord account → Subreddit/server research → Post strategy → CTA → Tracking |
| `playbooks/linkedin-outreach.md` | Tool selection → Account setup → List building → Sequence design → Safety limits → Tracking |
| `playbooks/ad-creative.md` | AI creative tools → Image generation → Video generation → Ad copy → Formats by platform |

---

## GATE 2: Kill / Pivot / Loop / Proceed to Phase 3

Fires after test has run for planned duration with enough data.

**Kill**: Primary metric below failure threshold AND no qualitative signal suggesting pivot. Zero conversions after minimum sample.

**Pivot**: Metric in ambiguous zone. Qualitative feedback suggests different audience/price/positioning. One channel worked, another didn't.

**Loop** (Phase 2 repeats with adjusted hypothesis): Ambiguous result BUT clear hypothesis for what to test differently. Remaining budget supports another test. Agent designs adjusted test card and re-enters Phase 2.

**Proceed**: Primary metric at or above success threshold. Sample size met. No red flags (e.g., all signups from friends/family).

---

## PHASE 3: DECISION & HANDOFF

### 3.1 Results Analysis

- **What happened**: Raw numbers
- **What it means**: Interpretation against validation benchmarks
- **Signal strength**: Sample size, source quality, conversion quality
- **What we don't know**: Retention, referral, long-term economics — name the unknowns

### 3.2 Verdict

**KILL**: Data says no. Agent explains why. €300 and 3 weeks vs. 6 months building something nobody wants. System working as designed.

**PIVOT**: "Not exactly, but maybe..." Agent identifies pivot direction and recommends second sprint.

**BUILD**: Data supports hypothesis. Summary of what was validated and what wasn't.

### 3.3 Handoff to Marketing OS (if BUILD)

```
VALIDATED DATA (use instead of benchmarks):
  - Landing page conversion: X% (from Y visitors, [channel])
  - Cost per lead/signup: €Z
  - Price point tested: €N (validated / partially / not validated)
  - Audience that responded: [description from data]
  - Channel that worked: [channel + metrics]
  - Assets created: [list of MCAs, reusability status]
  - Pre-sale revenue (if any): €N from M customers

STILL HYPOTHETICAL (Marketing OS must flag):
  - Retention / repeat purchase
  - Organic discovery / SEO
  - Word-of-mouth / referral
  - Long-term unit economics

FOUNDATIONS BUILT:
  - Domain: [domain name, warmed? email configured?]
  - Email list: [size, source, quality]
  - Ad account: [platform, pixel installed?, data collected?]
  - Landing page: [URL, tool, reusable?]
  - Content: [any content created, where published]
```

---

## Intake Wizard (Validation OS)

2 rounds, not 3. The product doesn't exist yet.

### Round 1 — The Idea

1. **What's the idea?** What do you want to build/sell? What problem does it solve?
2. **Who needs this?** Who has this problem? What situation are they in?
3. **What do they do today?** How do they currently solve (or not solve) this?
4. **How would you charge?** Subscription, one-time, freemium, per-use? Price range? Has anyone expressed willingness to pay?

→ Agent identifies product type, loads matching template.

### Round 2 — The Constraints

5. **Validation budget?** Hours/week available AND total € for the test.
6. **What do you already have?** Domain, email list, following, content, prototype, design/copy skills.
7. **Identity exposure?** Okay being publicly linked to this idea? (Agent explains tradeoff)
8. **Timeline?** How quickly do you need to know?

→ Agent confirms context, flags gaps, proceeds to Phase 1.

---

## Knowledge Layer

### Shared with Marketing OS (inherited, not modified)

| File | Used In Validation OS? | How |
|---|---|---|
| `01-positioning.md` | Yes — Phase 1 | Competitive analysis, differentiation |
| `02-growth-strategy.md` | Partially — Phase 2 | Channel-model alignment (validation lens) |
| `03-funnel-math.md` | Yes — Phase 2, 3 | Benchmarks (with validation adjustments) |
| `04-customer-intel.md` | Yes — Phase 1 | Pain assessment, Value Equation, market viability |
| `05-content-strategy.md` | Partially — Phase 1 | Credibility/trust signal design |
| `06-pricing.md` | Yes — Phase 1 | Pricing hypothesis validation |
| `07-outbound-email.md` | Partially — Phase 2 | When cold email is selected channel |

### New — Validation OS Specific

| File | Content |
|---|---|
| `08-tooling.md` | Tools curated by validation use case. See Tooling section below. |
| `playbooks/*.md` | Step-by-step execution guides. See Playbooks section above. |
| `templates/validate-*.md` | Validation-specific overlays per product type. |

---

## 08-tooling.md — Structure

This is the most frequently updated knowledge file. Tools change fast. The knowledge updater will process this file more often than any other.

### Organization: By Use Case, Not By Tool

```
## Landing Pages & Domains

### Domain Registration
[Providers, pricing, what to look for]

### Landing Page Builders (ordered by validation fit)
[Tool, price, learning curve, key feature for validation, when to use]

### Payment/Pre-sale Platforms
[Tool, price, setup time, what types of payment they support]

---

## Cold Email Infrastructure

### Email Providers (professional email on custom domain)
[Tool, price, setup time]

### Warm-up Tools
[Tool, price, warm-up duration, how it works]

### Cold Outreach Platforms (sending + sequences)
[Tool, price, key differentiator, learning curve]

### Lead Database / Enrichment
[Tool, price, data quality, best for]

---

## Paid Advertising

### Meta Ads (Facebook/Instagram)
[Setup requirements, minimum budget, key settings for validation]

### Google Ads (Search)
[Setup requirements, minimum budget, key settings for validation]

### AI Creative Generation
[Tools for creating ad images/video without a designer]

---

## LinkedIn Outreach (Low-Identity)

### Automation Tools (cloud-based, safer)
[Tool, price, safety features, daily limits]

### Data Extraction (building lists from LinkedIn)
[Tool, price, what it exports]

### Open Source / Self-Hosted Options
[Repos, setup complexity, pros/cons]

---

## Analytics & Tracking

### Landing Page Analytics
[What to install, how to track conversions]

### UTM & Attribution
[How to set up tracking for validation tests]

---

## AI Assistants for Content Creation

### Copy Generation
[Tools for landing page copy, email sequences, ad copy]

### Image/Video Generation
[Tools for product mockups, ad creative, demo videos]
```

### Tool Selection Criteria for Validation OS

Every tool in `08-tooling.md` must pass these filters:

1. **Beginner-friendly**: Someone with no marketing background can set it up with a playbook
2. **Fast to deploy**: Can be operational in hours or days, not weeks
3. **Low cost**: Free tier or <€50/month for the validation use case
4. **Foundation value**: Ideally reusable after validation
5. **Current**: Actively maintained, not deprecated

### Initial Tool Inventory (from research, March 2026)

**Landing Pages**:
- **Carrd** — €9-49/year. Single-page builder, extremely simple, custom domain, perfect for validation landing pages. Beginner-friendly. Limited to one-page sites.
- **Framer** — Free tier available. Modern design, more polished than Carrd, slightly steeper learning curve. Good for SaaS/tech validation.
- **Landingi** — Free plan for 5 pages. More features (A/B testing, forms, pop-ups). Good middle ground.
- **Unbounce** — From $74/month. Smart Traffic AI, strong A/B testing. Only if budget allows — overkill for most validation.

**Payment / Pre-sale**:
- **Gumroad** — 10% fee, no monthly cost. Ideal for infoproduct and digital product pre-sales.
- **Stripe + payment link** — 2.9% + €0.25 per transaction. Works for any product type. Requires minimal setup.
- **Lemonsqueezy** — Similar to Gumroad, optimized for digital products. Handles VAT.

**Cold Email — Outreach Platforms**:
- **Instantly.ai** — From $37/month. Unlimited email accounts, built-in warm-up, clean UI. Best for validation: simple, fast setup, good deliverability.
- **Saleshandy** — From $25/month. Similar to Instantly, slightly cheaper entry. Good for high volume.
- **Lemlist** — From $59/month. Adds LinkedIn touchpoints and image personalization. More complex, better for multi-channel.
- **Apollo.io** — Free tier (10K emails/month). All-in-one: database + outreach. Good starting point for B2B validation.

**Cold Email — Warm-up**:
- Built into Instantly, Saleshandy, and Lemlist.
- **TrulyInbox** — Dedicated warm-up tool if using a platform without built-in warm-up.

**Lead Database / Enrichment**:
- **Apollo.io** — 270M+ contacts, free tier available. Best starting point for B2B lead lists.
- **Hunter.io** — Free plan (25 searches/month). Email finder + verification.
- **Evaboot** — LinkedIn Sales Navigator scraper. Exports clean CSVs with verified emails.
- **Clay** — From $149/month. 150+ data sources, AI enrichment. Powerful but expensive and technical — for advanced users only.

**LinkedIn Outreach**:
- **Expandi** — From $99/month. Cloud-based, safer than extensions. LinkedIn + email sequences.
- **HeyReach** — Multi-sender LinkedIn automation. Good for scaling across accounts.
- **Dripify** — Cloud-based, safer. Simpler than Expandi.
- **OpenOutreach** (GitHub) — Open source, self-hosted LinkedIn automation. Free but requires technical setup (Docker). AI-powered lead qualification with Bayesian ML. Best for technical founders.
- **PhantomBuster** — Multi-platform automation. Versatile but requires technical mindset.
- **Safety note**: LinkedIn limits in 2026 are ~100 connection requests/week, 30-50 DMs/day for warmed accounts. The agent must always include these limits in playbooks.

**Paid Ads — Meta**:
- **Meta Ads Manager** (native) — Free to use, pay for ads. Advantage+ simplifies campaign setup significantly.
- **AdCreative.ai** — From $29/month. AI-generated ad creatives. Good for founders without design skills.
- **Predis.ai** — Affordable AI ad creative generation for social platforms.
- **Canva** — Free tier. Not AI-specific but sufficient for basic ad creative.

**Paid Ads — Google**:
- **Google Ads** (native) — Free to use, pay for ads. Performance Max for simplicity, Search campaigns for high-intent.

**AI Content Creation**:
- **Claude / ChatGPT** — Landing page copy, email sequences, ad copy, value proposition. Already available.
- **Loom** — Free tier. Record product walkthroughs/demos quickly.
- **Figma** — Free tier. Create clickable prototypes for demo videos.
- **Canva** — Product mockups, social media graphics, basic video editing.

**Analytics**:
- **Google Analytics 4** — Free. Install on landing page.
- **Plausible** — From €9/month. Privacy-friendly alternative, simpler dashboard.
- **Meta Pixel / Google Tag** — Free. Install for ad conversion tracking. Essential for paid validation.

---

## Knowledge Updater Integration

The Knowledge Updater (Agent 8) carries over from Marketing OS unchanged. Its domain map expands to include:

| Domain | Knowledge File |
|---|---|
| (existing 7 domains) | (unchanged) |
| Tools, platforms, software for marketing execution | `08-tooling.md` |
| Step-by-step execution guides, platform UI changes | `playbooks/*.md` |

**08-tooling.md update frequency**: This file will need updates more frequently than framework files. Tools change pricing, get acquired, launch new features, or die. The agent should flag tools it recommends as "last verified: [date]" and the knowledge updater should prioritize `08-tooling.md` for freshness.

**Playbook update triggers**: When a platform changes its UI or workflow significantly (e.g., Meta Ads Manager redesign), the corresponding playbook needs updating. This can be detected during tool research or flagged by users who encounter outdated steps.

The triage rules (`sources/triage-rules.md`) gain one new criterion for tooling sources:

- **For tool recommendations**: Tool must be actively maintained, have documented pricing, and be usable by a non-technical person. Niche tools for technical users are noted as such. Tools that have been acquired, deprecated, or significantly changed pricing within 6 months should be flagged for REVIEW.

---

## Templates (Validation-Specific)

Each validation template is a separate file that overlays the Marketing OS template for the same product type. It adds:

1. **Default MCAs** for this product type (derived from frameworks)
2. **Best validation channel(s)** for this product type
3. **Category-specific validation signals** (what counts as "demand")
4. **Category-specific kill criteria**
5. **Pre-sale feasibility** (can this product type support pre-sale? how?)

Example structure:

```
# Validation Template: Infoproduct / Course

## Default MCAs
- Landing page with Value Equation positioning
- Lead magnet: [framework-derived specification]
- 1 credibility piece showing expertise
- Pre-sale page (Gumroad/Stripe) with early-bird pricing

## Best Validation Channels
1. Paid ads (Meta) to landing page — fastest signal
2. Cold email to professionals in the ICP — if B2B-adjacent topic
3. Community seeding (Reddit, specific forums) — if strong niche community exists

## What Counts as Demand
- Tier 1 (strongest): Pre-sale purchases
- Tier 2: Email signup + response to follow-up survey indicating purchase intent
- Tier 3: Waitlist signup (weakest — low commitment)

## Kill Criteria
- < 0.5% landing page conversion after 500 visitors
- 0 pre-sales after 200+ landing page visitors
- < 5% email open rate on cold outreach (deliverability problem before demand problem)

## Pre-sale Setup
- Platform: Gumroad (simplest) or Stripe payment link
- Offer: Early-bird discount (30-50% off planned price)
- Delivery promise: Specific date, 4-8 weeks out
- Refund policy: Full refund if product doesn't ship by [date]
```

---

## Existing Knowledge Files — Assessment

The frameworks in the current knowledge files (Dunford, Hormozi, Weinberg, JTBD, etc.) remain valid and are the theoretical backbone of the Validation OS. **No framework changes needed.**

**What may need updating** (via knowledge updater, not as part of this fork):
- `03-funnel-math.md`: Contains Lean Analytics 2013 data as baseline. New template data (RevenueCat 2025, First Page Sage 2025, Varos 2025) is more recent. The knowledge updater should evaluate whether to absorb template benchmark data into the core file.
- Paid advertising benchmarks across files: Should reference 2025-2026 data. The templates have newer data than some knowledge file sections.

**Recommendation**: Don't modify knowledge files as part of the Validation OS fork. If updates are needed, do them via the knowledge updater so both systems benefit.

---

## File Structure

```
validation-os/
├── CLAUDE.md                              ← Global context (validation-specific)
├── ARCHITECTURE.md                        ← This document
├── skills/
│   └── validation-planner/
│       └── SKILL.md                       ← Agent 0 instructions (validation version)
├── knowledge/                             ← Shared with Marketing OS
│   ├── 01-positioning.md
│   ├── 02-growth-strategy.md
│   ├── 03-funnel-math.md
│   ├── 04-customer-intel.md
│   ├── 05-content-strategy.md
│   ├── 06-pricing.md
│   ├── 07-outbound-email.md
│   └── 08-tooling.md                     ← NEW — tools by use case
├── templates/
│   ├── validate-infoproduct.md
│   ├── validate-saas.md
│   ├── validate-webapp.md
│   ├── validate-mobile-app.md
│   ├── validate-physical-product.md
│   ├── validate-digital-tool.md
│   ├── validate-consulting.md
│   └── validate-agency.md
├── playbooks/
│   ├── landing-page.md
│   ├── meta-ads.md
│   ├── google-ads.md
│   ├── cold-email-setup.md
│   ├── pre-sale-setup.md
│   ├── community-seeding.md
│   ├── linkedin-outreach.md
│   └── ad-creative.md
├── sources/                               ← Knowledge update pipeline (inherited)
│   ├── inbox/
│   ├── archive/
│   ├── review/
│   └── triage-rules.md                   ← Updated domain map
└── marketing_os.py                        ← Launcher (adapted for validation files)
```

---

## Relationship to Marketing OS

```
┌─────────────────────────┐         ┌─────────────────────────┐
│    VALIDATION OS         │         │    MARKETING OS          │
│                          │         │                          │
│ Phase 1: Diagnosis       │         │ Step 1: Positioning      │
│ Phase 2: Test & Execute  │ ──────→ │ Step 2: Growth Model     │
│ Phase 3: Decision        │ handoff │ Step 3: Channels         │
│                          │ (real   │ Step 4: Funnel Math      │
│ + Playbooks (step by     │  data)  │ Step 5: Execution        │
│   step execution)        │         │ Step 6: KPIs             │
│ + Tooling knowledge      │         │                          │
│                          │         │                          │
└──────────────────────────┘         └──────────────────────────┘

Shared: knowledge files 01-07, templates (as benchmark reference),
        honesty rules, gate system, knowledge updater
New:    08-tooling.md, playbooks/, validation templates,
        validation benchmarks, MCA framework
```

---

## Next Steps (Build Order)

1. **CLAUDE.md** — Global context for Validation OS
2. **SKILL.md** — Agent 0 instructions (validation planner)
3. **08-tooling.md** — Tools knowledge file (from research above)
4. **2-3 validation templates** — Start with infoproduct, webapp, mobile app
5. **2-3 playbooks** — Start with landing-page, meta-ads, cold-email-setup
6. **Updated triage-rules.md** — Expanded domain map
7. **marketing_os.py adaptation** — Point to validation files
8. **Test** — Run the 5 test cases from HANDOFF.md adapted for validation context
