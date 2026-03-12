# Knowledge File: Growth Strategy & Channel Selection
## Frameworks: Balfour Four Fits + Weinberg Bullseye
### Sources: Brian Balfour (Reforge/essays), Traction (Weinberg & Mares)

---

## PART A: THE FOUR FITS (Balfour)

### Core Insight

Product-Market Fit alone is not enough. Companies that grow easily ("smooth sailers") have alignment across FOUR fits. Companies that struggle ("tugboats") are misaligned on one or more. You need all four to build a $100M+ business.

### The Four Fits

```
Market ←→ Product ←→ Channel ←→ Model
  ↑                                    ↑
  └────────────────────────────────────┘
         (Model-Market Fit)
```

**1. Market-Product Fit** (think Market FIRST, then Product)
- Define the market: category, buyer, problem severity, existing alternatives
- Define the product hypotheses: core value prop, hook, time to value, stickiness
- Signals of fit: qualitative (users love it), quantitative (retention curves flatten), intuitive (pull > push)

**Market definition elements**:
- Category: What market do you compete in?
- Who: Who within that market has the problem?
- Problems: What specific problems do they have?
- Motivations: What underlying motivations drive those problems?

**Product hypotheses elements**:
- Core Value Prop: What's the main value? How does it tie to the core problem?
- Hook: How can the value prop be expressed in simplest terms?
- Time To Value: How quickly can users experience the value?
- Stickiness: What natural retention mechanisms exist?

**2. Product-Channel Fit**
- Products are built to fit channels. Channels do NOT mold to products.
- You can't think about product and channels in silos
- Each channel has specific requirements for the products that flow through it

**Channel requirements mapping**:

| Channel Type | Requires from Product | Examples |
|---|---|---|
| Virality/WOM | Broad appeal, quick time-to-value, network effects, free tier | Slack, Dropbox, Calendly |
| Content/SEO | Large content surface area, UGC, or topic authority | TripAdvisor, HubSpot, Pinterest |
| Paid acquisition | Fast conversion, clear ROI, measurable funnel | Most e-commerce, lead-gen SaaS |
| Outbound sales | High ACV, clear buyer persona, quantifiable value | Salesforce, enterprise SaaS |
| Partnerships | Integration points, complementary value, channel economics | Shopify apps, HubSpot ecosystem |

**3. Channel-Model Fit**
- Your business model determines which channels are viable
- Low ARPU → needs low-CAC channels (virality, SEO, community)
- High ARPU → can afford high-CAC channels (outbound sales, enterprise marketing)

**Channel-Model matrix**:

| ARPU/ACV | Viable Channels | Non-viable Channels |
|---|---|---|
| < €50/mo | Virality, SEO, content, community, PLG | Outbound sales, field sales |
| €50-500/mo | Content + inbound sales, paid ads, partnerships | Field sales, enterprise events |
| €500-5K/mo | Inbound + outbound sales, paid, content, partnerships | Pure virality (too narrow) |
| > €5K/mo | Outbound sales, account-based, field sales, partnerships | Mass market virality |

**4. Model-Market Fit**
- Your model must fit the market's willingness/ability to pay
- ARPU × number of potential customers = must exceed $100M for venture-scale
- Low ARPU needs massive market. High ARPU works with smaller market.

**Validation check**:
```
Target customers × ARPU × 12 months = Addressable revenue
If addressable revenue < 10× your revenue goal → market is too small or ARPU too low
```

### Evidence: Same Core Product, Different Fits

In email marketing, three $1B+ companies exist with essentially the same core product:
- **Enterprise** (e.g., Marketo): product differentiated on customization/security → outbound sales channel → high ACV → thousands of enterprise customers
- **Mid-market** (e.g., HubSpot): product differentiated on "all-in-one" → inbound sales + content → medium ACV → hundreds of thousands of customers
- **SMB** (e.g., Mailchimp): product differentiated on simplicity → virality via free tier → low ACV → millions of customers

Each has all four fits aligned differently. None could easily switch to another's model.

### Four Fits Diagnostic for the Planner

```
For any product brief, evaluate:

1. MARKET-PRODUCT FIT
   - Is there evidence of demand? (existing alternatives, audience pain level)
   - What's the hook? Can value be explained in one sentence?
   - How fast can someone experience value? (minutes, hours, days, weeks)
   
2. PRODUCT-CHANNEL FIT
   - Given the product's characteristics, which channels naturally fit?
   - Does the product have viral mechanics? Content surface area? High enough ACV for sales?
   - WARNING: Flag when brief suggests channels that don't match product type
   
3. CHANNEL-MODEL FIT
   - Given the ARPU/price point, which channels are economically viable?
   - Can CAC be recovered within acceptable payback period? (see funnel-math.md)
   - WARNING: Flag when price point is too low for proposed channel
   
4. MODEL-MARKET FIT
   - Is the addressable market large enough at this price point?
   - ARPU × reachable customers > 10× revenue target?

OUTPUT: Fit assessment with warnings for misalignment
```

---

## PART B: THE BULLSEYE FRAMEWORK (Weinberg)

### Core Insight

There are 19 traction channels. At any stage, ONE channel dominates. The Bullseye process helps you find that channel systematically instead of guessing.

### The 19 Traction Channels

1. Targeting Blogs / Influencer Marketing
2. Publicity / PR
3. Unconventional PR / Stunts
4. Search Engine Marketing (SEM/PPC)
5. Social and Display Ads
6. Offline Ads
7. Search Engine Optimization (SEO)
8. Content Marketing
9. Email Marketing
10. Viral Marketing / Referrals
11. Engineering as Marketing (free tools)
12. Business Development / Partnerships
13. Sales (direct)
14. Affiliate Programs
15. Existing Platforms (marketplaces, app stores)
16. Trade Shows / Events
17. Offline Events / Meetups
18. Speaking Engagements
19. Community Building

### Bullseye 3-Step Process

**OUTER RING — What's Possible**
- Brainstorm at least one viable strategy for every single channel
- Force yourself past biases — most founders ignore 14+ channels
- For each: "If this were our only channel, what would the strategy look like?"

**MIDDLE RING — What's Probable (test 3-5 channels)**
- Promote top 3-5 ideas from the outer ring
- Design cheap tests for each: ≤ $1,000 budget, ≤ 1 month
- Each test must answer:
  1. What will it cost to acquire customers through this channel?
  2. How many customers are available through this channel?
  3. Are these the *right* customers (quality, not just quantity)?

**INNER RING — What's Working (focus on 1)**
- Focus ALL traction efforts on the winning channel
- Optimize relentlessly — find additional strategies within that channel
- Other channels only exist to *support* the core channel
- When the core channel saturates, restart Bullseye

### Channel Selection Heuristics (for the planner)

Given the Four Fits analysis and product brief, apply these rules:

**For infoproducts / courses (€50-2000)**:
- Primary: Content marketing + email → paid ads for scale
- Secondary: Community building, speaking, partnerships
- Unlikely: Outbound sales, trade shows, offline ads

**For SaaS (low-touch, <€100/mo)**:
- Primary: SEO/content, PLG/viral, community
- Secondary: Paid acquisition (if unit economics work), partnerships
- Unlikely: Outbound sales (CAC too high for ARPU)

**For SaaS (mid-market, €100-1000/mo)**:
- Primary: Content + inbound sales, paid acquisition
- Secondary: Partnerships, outbound (targeted), community
- Unlikely: Pure virality (too narrow), offline

**For consulting / high-ticket services (€2K+)**:
- Primary: Speaking + content authority, outbound/warm referrals
- Secondary: Partnerships, targeted paid, community
- Unlikely: Mass advertising, SEO (long cycle), viral

**For custom development / agencies**:
- Primary: Referrals, partnerships, outbound, case study content
- Secondary: Speaking, community, niche SEO
- Unlikely: Paid ads (hard to scale), viral

### Anti-Patterns to Flag

1. **Trying all channels simultaneously** → spreading too thin. Bullseye says test 3-5, then focus on 1.
2. **Only using "comfortable" channels** → if your whole industry does paid ads, the underutilized channels may be your advantage
3. **Scaling before validating** → spend $1K to test, not $10K to "try"
4. **Ignoring channel saturation** → when a channel stops moving the needle, restart Bullseye, don't double down forever

---

## PART C: CORE FOUR LEAD GENERATION (Hormozi — $100M Leads)

### Core Insight

All lead generation falls into four methods. These four are the only ways to let people know about your offer. Everything else is a variation or combination. The two axes: **warm vs. cold** audience, and **1-to-1 vs. 1-to-many** delivery.

### The Core Four (2×2 Matrix)

```
                    WARM AUDIENCE           COLD AUDIENCE
                    (knows you)             (strangers)

1-to-1             Warm Outreach           Cold Outreach
(personal)         DMs, calls, emails      Cold email, cold DM,
                   to your network         cold calls, LinkedIn

1-to-many          Free Content            Paid Ads
(broadcast)        Posts, videos, pods,    Meta, Google, LinkedIn,
                   newsletters             YouTube ads
```

**Warm Outreach**: Reaching out personally to people who already know you. Fastest path to first customers. Zero cost. Start here.

**Free Content**: Creating valuable content that attracts your audience. Slower to build but compounds over time. Zero cost beyond time.

**Cold Outreach**: Reaching out personally to strangers. Scalable with volume. Low cost, high effort.

**Paid Ads**: Paying to put your message in front of strangers. Fastest to scale but requires budget and working funnel.

### Lead Getters: Scaling Beyond Personal Effort

Once one Core Four method works, scale it by getting OTHER people to do it for you. Four types of "Lead Getters":

1. **Customer Referrals** — Your customers refer new customers through word-of-mouth. Lowest cost, highest trust. Design referral mechanics into the product/service.

2. **Employees** — Hire people to execute your Core Four methods. Train them on what works. Linear scaling (more people = more leads).

3. **Agencies** — Outsource Core Four execution to specialists (ad agencies, content agencies, SDR firms). Faster than hiring but less control.

4. **Affiliates / Partners** — Other businesses promote you to their audience in exchange for commissions or reciprocal promotion. Leverages existing trust and reach.

Each Lead Getter uses the Core Four on your behalf: an affiliate might create free content about you, an employee does cold outreach, an agency runs paid ads.

### The Advertising Roadmap: "Do One, Until One"

A sequencing framework for scaling lead generation over time:

```
Phase 1: DO ONE CORE FOUR METHOD
  → Pick one (usually warm outreach first)
  → Master it until it reliably generates leads
  → Don't add another until this one works

Phase 2: ADD ONE LEAD GETTER TYPE
  → Once a Core Four method works, get others to do it for you
  → E.g., if content works → hire a content person or find affiliates who create content

Phase 3: ADD ANOTHER CORE FOUR METHOD
  → Only now add a second lead generation method
  → Repeat: master it, then scale it with Lead Getters

PROGRESSION:
  1 method → 1 method + Lead Getters → 2 methods + Lead Getters → ...
```

**Key principle**: Most businesses fail by trying all four simultaneously. Sequential mastery beats simultaneous experimentation. This complements Weinberg's Bullseye (test 3-5, focus on 1) with a long-term scaling sequence.

### How Core Four Relates to Bullseye and Four Fits

- **Bullseye** helps you find WHICH specific channel to start with (from 19 options)
- **Core Four** categorizes those channels into four archetypes and provides a scaling roadmap
- **Four Fits** validates that your chosen channel matches your product and model
- Use all three together: Four Fits to filter viable channels → Bullseye to test and pick one → Core Four to scale it and add Lead Getters

---

## COMBINED DECISION FLOW (for the planner)

```
1. FOUR FITS ANALYSIS
   → Evaluate Market-Product, Product-Channel, Channel-Model, Model-Market
   → Flag any misalignment

2. CHANNEL SHORTLIST (from Four Fits)
   → Based on ARPU, product type, and audience: identify viable channels

3. BULLSEYE PRIORITIZATION
   → From viable channels, rank by:
     a) Likelihood of working for this specific product/audience
     b) Speed to validate (faster = better for testing)
     c) Competitive landscape (underutilized = advantage)
   → Select top 3 for middle-ring testing plan

4. CORE FOUR CLASSIFICATION
   → Map selected channels to Hormozi's Core Four categories
   → Recommend starting method (usually warm outreach → content → cold/paid)
   → Plan Lead Getter scaling for each method

5. TEST DESIGN
   → For each channel: budget, timeline, success metric, kill criteria

OUTPUT: Prioritized channel strategy with testing plan and scaling roadmap
```

---

## SOURCES & VALIDATION STATUS

| Element | Source | Status |
|---------|--------|--------|
| Four Fits framework (4 components) | Brian Balfour essays + Reforge blog | ✅ Validated from original source |
| Channel-Model matrix (ARPU → channels) | Balfour Channel-Model Fit essay | ✅ Validated + benchmarks updated |
| Email marketing evidence (Marketo/HubSpot/Mailchimp) | Balfour "Putting Four Fits Together" | ✅ Validated |
| AI Era updates (Chegg, PMF fragility) | Balfour "Four Fits for AI Era" (2025) | ✅ Validated from 2025 essay |
| 19 Traction Channels | Traction (Weinberg & Mares) | ✅ Validated from book |
| Bullseye 3-step process | Traction Ch. 3-4 | ✅ Validated from book |
| Middle ring test criteria (3 questions) | Traction Ch. 4 | ✅ Validated from book |
| Channel heuristics by product type | Synthesized from Balfour + Weinberg + practice | ⚠️ Derived — strong pattern match |
| Core Four lead gen model (2×2 matrix) | $100M Leads (Hormozi) | ✅ Validated from book |
| Lead Getters framework (4 scaling types) | $100M Leads (Hormozi) | ✅ Validated from book |
| Advertising roadmap ("Do One, Until One") | $100M Leads (Hormozi) | ✅ Validated from book |
