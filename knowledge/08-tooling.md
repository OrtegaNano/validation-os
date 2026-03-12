# 08 — Tooling for Validation

**Last verified**: March 2026
**Update priority**: HIGH — tools change pricing and features frequently. Flag any recommendation older than 6 months for re-verification via the knowledge updater.

---

## How to Use This File

This file is organized by use case, not by tool. When the planner needs a tool recommendation, find the use case section, then select the tool that best fits the user's budget, technical skill, and specific needs.

**Selection criteria for all tools**:
1. Beginner-friendly (someone with no marketing background can use it with a playbook)
2. Fast to deploy (operational in hours/days, not weeks)
3. Low cost (free tier or <€50/month for validation use case)
4. Foundation value (reusable after validation when possible)
5. Actively maintained (not deprecated or acquired-and-abandoned)

When multiple tools are listed, the first one is the default recommendation for most validation cases. Alternatives follow with notes on when to prefer them.

---

## 1. Landing Pages & Domains

### 1.1 Domain Registration

| Provider | Cost | Notes |
|---|---|---|
| Namecheap | €8-12/year (.com) | Simple, cheap, includes free DNS. Good default. |
| Cloudflare Registrar | €8-10/year (.com) | At-cost pricing. Good if already using Cloudflare. |
| Google Domains (now Squarespace) | €12-14/year | Transferred to Squarespace. Still works but slightly more expensive. |

**Validation tip**: Buy a real .com domain for every test. It costs €10, it's reusable, and a .carrd.co or .framer.website subdomain signals "not serious" and hurts conversion rates.

### 1.2 Landing Page Builders

| Tool | Cost | Learning Curve | Key Strength | When to Use |
|---|---|---|---|---|
| **Carrd** | €9-49/year | Very low | Fastest single-page builder. Templates are restrictive (good for focus). Custom domain support. | Default for most validation tests. One-page, fast, cheap. |
| **Framer** | Free tier (framer.website domain). Pro from €5/month. | Low-Medium | Modern design, animations, polished look. | When visual polish matters (SaaS, tech, design-adjacent products). |
| **Landingi** | Free (5 pages, 100 visits). Paid from $29/month. | Medium | A/B testing, forms, pop-ups, Smart Sections. | When you need A/B testing or more complex forms. |
| **Unbounce** | From $74/month | Medium | Smart Traffic AI, strong optimization tools. | Only if budget allows AND you plan to run high-volume ad tests. |
| **Webflow** | Free tier. Paid from $14/month. | High | Full website builder, CMS, great design flexibility. | Only if you have web design experience. Overkill for most validation. |

**Default recommendation**: Carrd for simplicity and speed, Framer if you want a more polished look for free/cheap. Don't overthink this — the landing page quality matters but the builder doesn't. Any of these tools produce pages good enough for validation.

### 1.3 Payment / Pre-sale Platforms

| Tool | Cost | Setup Time | Best For |
|---|---|---|---|
| **Gumroad** | 10% per transaction. No monthly fee. | 30 minutes | Infoproducts, digital products, courses. Simplest pre-sale setup. |
| **Stripe Payment Links** | 2.9% + €0.25 per transaction. No monthly fee. | 1 hour | Any product type. Generates a simple checkout link. |
| **LemonSqueezy** | 5% + $0.50 per transaction. No monthly fee. | 30 minutes | Digital products. Handles VAT/tax automatically (good for EU). |
| **Buy Me a Coffee** | 5% per transaction. | 15 minutes | Very small/simple pre-sales, tip-jar model. Lowest setup. |

**Pre-sale design**: The payment page should clearly state: (a) what you're pre-ordering, (b) expected delivery date, (c) early-bird discount (30-50% off planned price), (d) full refund guarantee if product doesn't ship by [date]. This builds trust AND gives you a real financial signal.

---

## 2. Cold Email Infrastructure

### 2.1 Email Provider (professional email on custom domain)

| Provider | Cost | Notes |
|---|---|---|
| **Google Workspace** | €6/month per user | Reliable. Best deliverability baseline. |
| **Zoho Mail** | Free (1 user, 5GB). Paid from €1/month. | Budget option. Slightly lower deliverability than Google. |

**Critical**: Buy a NEW domain for cold email outreach. Never use your primary personal/business domain. If the idea fails, spam complaints don't touch your main domain. The new domain is reusable if the idea passes.

### 2.2 DNS Authentication (SPF, DKIM, DMARC)

Not a tool — a configuration step. Non-negotiable for deliverability. The cold email playbook covers exact DNS records to add. Takes 30 minutes. Without this, most emails go to spam.

### 2.3 Warm-up Tools

| Tool | Cost | Warm-up Duration | Notes |
|---|---|---|---|
| **Built into Instantly** | Included in subscription | 2-3 weeks | Automatic. Connects to warm-up network. |
| **Built into Saleshandy** | Included in subscription | 2-3 weeks | Similar to Instantly. |
| **Built into Lemlist** | Included in subscription | 2-3 weeks | Lemwarm feature. |
| **TrulyInbox** | From $37/month | 2-3 weeks | Standalone warm-up if using a platform without built-in. |

**Critical**: Start warm-up on Day 1 of the validation sprint. It's the longest lead-time item (2-3 weeks before you can send at volume). Buy domain + set up email + start warm-up immediately, then build other assets in parallel.

### 2.4 Cold Outreach Platforms

| Tool | Cost | Key Strength | Learning Curve | When to Use |
|---|---|---|---|---|
| **Instantly.ai** | From $37/month | Unlimited email accounts, built-in warm-up, clean UI, fast setup. | Low | Default for validation. Simplest tool that does the job. Email-only. |
| **Saleshandy** | From $25/month | Cheapest entry. Unlimited accounts. Built-in CRM. | Low | Budget-conscious alternative to Instantly. |
| **Apollo.io** | Free tier (10K emails/month) | All-in-one: database (270M+ contacts) + outreach. | Low-Medium | When you also need to find contacts (B2B). Free tier is generous. |
| **Lemlist** | From $59/month | Multichannel (email + LinkedIn). Image personalization. | Medium | When you want to combine email with LinkedIn touches. More complex. |

**Validation recommendation**: For most cases, Apollo.io (free tier for prospecting) + Instantly ($37/month for sending) is the best validation stack. Apollo finds the contacts, Instantly sends the emails with good deliverability. Total: $37/month.

### 2.5 Lead Database / Enrichment

| Tool | Cost | Database Size | Best For |
|---|---|---|---|
| **Apollo.io** | Free tier available | 270M+ contacts | Default for B2B prospecting. Filter by title, company size, industry, location. |
| **Hunter.io** | Free (25 searches/month). Paid from $49/month. | Email finder + verification | Finding specific people's emails. Good for targeted outreach. |
| **Evaboot** | From $29/month | LinkedIn Sales Nav export | Exporting clean lead lists from Sales Navigator searches. |
| **Clay** | From $149/month | 150+ data providers, AI enrichment | Advanced enrichment and workflow automation. Technical users only. Expensive for validation. |

**For validation**: Apollo.io free tier is almost always sufficient. You need 200-500 contacts, not millions. Save Clay and advanced enrichment for when you're scaling.

---

## 3. Paid Advertising

### 3.1 Meta Ads (Facebook / Instagram)

**Platform**: Meta Ads Manager (free, ads.facebook.com)
**Minimum viable budget**: €200-500 for a validation test (€5-15/day over 7-14 days)
**Setup time**: 2-4 hours (with playbook)

**Key settings for validation**:
- Campaign objective: Traffic or Conversions (if pixel is installed)
- Advantage+ campaigns simplify setup significantly — recommended for beginners
- Audience: Use interest targeting + demographics. Broad works for validation.
- Placements: Automatic (let Meta optimize)
- Creative: 2-3 variations minimum

**Current benchmarks (2025-2026)**:
- CPM: €10-23 (Q4 peaks to €22-25)
- CPC: €0.50-1.50
- CTR: 1-2%

Source: Varos benchmarking 2025, 6,000+ companies.

### 3.2 Google Ads (Search)

**Platform**: Google Ads (free, ads.google.com)
**Minimum viable budget**: €200-500
**Setup time**: 2-3 hours (with playbook)

**Key settings for validation**:
- Campaign type: Search (not Performance Max for validation — you want control over keywords)
- Match type: Phrase match for core keywords
- Start with 10-20 keywords closely related to the problem your product solves
- Ad copy: Test 2-3 variations

**Current benchmarks (2025-2026)**:
- CPC: €1-5 (varies enormously by keyword competitiveness)
- CTR: 3-6%
- Conversion rate (landing page): 2-5%

### 3.3 LinkedIn Ads

**Platform**: LinkedIn Campaign Manager (free, linkedin.com/campaignmanager)
**Minimum viable budget**: €300-800 (LinkedIn ads are expensive — minimum €10/day, realistically €20+/day for meaningful data)
**Setup time**: 2-3 hours

**Key settings for validation**:
- Campaign objective: Website visits or Lead gen
- Targeting: Job title, company size, industry, seniority — LinkedIn's B2B targeting is the most precise available
- Ad format: Single image or text ad (simplest)

**Current benchmarks (2025-2026)**:
- CPC: €3-8 (much higher than Meta or Google for most audiences)
- CTR: 0.3-0.7% (lower than other platforms)
- CPM: €25-50+

**When to use**: Only for B2B validation where precise targeting by job title/company matters more than cost efficiency. The higher CPC means you get fewer clicks per euro — budget must be larger.

### 3.4 AI Creative Generation (Ad Images & Video)

| Tool | Cost | What It Does | When to Use |
|---|---|---|---|
| **AdCreative.ai** | From $29/month | AI-generated ad images + copy. Performance prediction scoring. | When you need professional-looking ad creative and have no design skills. |
| **Predis.ai** | Free tier. Paid from $29/month. | Social media + ad creative generation. Templates. | Budget alternative. Good for static social ads. |
| **Canva** | Free tier. Pro $13/month. | Design tool with templates. Not AI-first but very versatile. | When you want more control over design. Most people already know Canva. |
| **Loom** | Free tier. | Screen recording. | For demo/explainer videos as ad creative or landing page content. |

**For validation**: Canva (free) + Loom (free) handles most cases. Use AdCreative.ai only if you need volume (multiple ad variations) or have zero design sense.

---

## 4. LinkedIn Outreach

### 4.1 LinkedIn Automation (Cloud-based — Safer)

| Tool | Cost | Key Feature | Safety | When to Use |
|---|---|---|---|---|
| **Expandi** | From $99/month | LinkedIn + email sequences. Team management. | Cloud-based, dedicated IP. Safer than extensions. | Default for LinkedIn outreach at volume. Well-established. |
| **HeyReach** | From $79/month | Multi-sender (use multiple LinkedIn accounts). | Cloud-based. Designed for scaling across accounts. | When using multiple LinkedIn profiles for outreach. |
| **Dripify** | From $59/month | Cloud-based sequences. Simpler than Expandi. | Cloud-based, dedicated IP. | Budget alternative to Expandi. Less features but cheaper. |

### 4.2 LinkedIn Data Extraction

| Tool | Cost | What It Does |
|---|---|---|
| **Evaboot** | From $29/month | Exports Sales Navigator search results to CSV with verified emails. |
| **PhantomBuster** | From $56/month | Multi-platform automation. Can extract LinkedIn followers, event attendees, group members. Versatile but technical. |

### 4.3 Open Source / Self-Hosted

| Tool | Cost | Requirements | Notes |
|---|---|---|---|
| **OpenOutreach** (GitHub: eracle/OpenOutreach) | Free (self-hosted) | Docker, technical setup. | AI-powered lead qualification using Bayesian ML. Describe your product + target → it finds and contacts leads autonomously. Best for technical founders who want full control. LinkedIn ToS risk applies to all automation. |

### 4.4 LinkedIn Safety Limits (2026)

- Connection requests: ~100/week for warmed accounts
- Direct messages: 30-50/day
- Profile views: 150-250/day
- InMails: depends on subscription type

**All LinkedIn automation tools carry account restriction risk.** The agent must always mention this. Cloud-based tools (Expandi, HeyReach, Dripify) are safer than browser extensions. Using a new/secondary LinkedIn profile for validation reduces personal risk.

---

## 5. Analytics & Tracking

### 5.1 Landing Page Analytics

| Tool | Cost | Notes |
|---|---|---|
| **Google Analytics 4** | Free | Standard. Install on every landing page. The playbook covers setup. |
| **Plausible** | From €9/month | Privacy-friendly, simpler dashboard. Good for EU where GDPR matters. |

### 5.2 Conversion Tracking

| Platform | What to Install | Why |
|---|---|---|
| **Meta Pixel** | JavaScript snippet on landing page | Required for Meta Ads conversion tracking. Also builds retargeting audience. |
| **Google Tag** | JavaScript snippet on landing page | Required for Google Ads conversion tracking. |
| **UTM parameters** | Added to URLs | Track which source/medium/campaign drives each visitor. Essential for multi-channel tests. |

**For validation**: At minimum, install Google Analytics 4 + the pixel for whichever ad platform you're using. UTM parameters on all links. This takes 30 minutes and makes the difference between "I think it worked" and "I know it worked."

---

## 6. AI Assistants for Content

### 6.1 Copy & Strategy

| Tool | What For |
|---|---|
| **Claude / ChatGPT** | Landing page copy, email sequences, ad copy, value proposition drafting. Already available to the user. |

**The Validation OS agent itself generates copy recommendations.** External AI tools for copy are supplementary.

### 6.2 Visual Content

| Tool | Cost | What It Creates |
|---|---|---|
| **Canva** | Free / Pro $13/month | Product mockups, social graphics, basic video, presentations. |
| **Figma** | Free tier | Clickable prototypes for SaaS/app demo videos. |
| **Loom** | Free tier | Screen recordings for product walkthroughs/demos. |
| **Midjourney / DALL-E** | $10-30/month | AI-generated product images, lifestyle photos, ad creative. |

---

## 7. Recommended Stacks by Budget

### €0-100 (Time-rich, money-poor)

- Landing page: Carrd (€9-19/year) + purchased domain (€10)
- Analytics: Google Analytics 4 (free)
- Channel: Community seeding (Reddit, forums — free) or manual outreach
- Payment: Gumroad (free, 10% on sales)
- Total: ~€20-30

### €100-300 (Lean validation)

- Landing page: Carrd or Framer + domain
- Email (if cold outreach): New domain + Google Workspace (€6/month) + Instantly ($37/month)
- Or: Meta Ads (€200 spend)
- Analytics: GA4 + Meta Pixel
- Payment: Stripe payment links
- Total: ~€250-350

### €300-600 (Standard validation)

- Landing page: Framer or Landingi + domain
- Ad creative: Canva + AdCreative.ai ($29/month)
- Meta Ads: €300-400 spend
- Analytics: GA4 + Meta Pixel
- Cold email (parallel): Domain + Instantly + Apollo (free)
- Payment: Stripe or Gumroad
- Total: ~€400-550

### €600-1000 (Comprehensive validation)

- All of the above, plus:
- Google Ads test (€200-300)
- LinkedIn outreach: Dripify ($59/month)
- A/B testing on landing page: Landingi
- Total: ~€700-1000

---

## Sources & Validation Status

| Category | Source | Last Verified | Status |
|---|---|---|---|
| Cold email tools | Hunter.io comparison, Saleshandy blog, Brevo comparison, industry testing | March 2026 | ✅ Pricing and features verified |
| Landing page builders | Zapier comparison, EmailVendorSelection, Sellfy guide, SEJ comparison | March 2026 | ✅ Pricing verified |
| LinkedIn automation | Taplio guide, Evaboot comparison, HeyReach blog, Linkmate reviews | March 2026 | ✅ Current tools verified |
| Meta Ads benchmarks | Varos 2025, AdAmigo research | March 2026 | ✅ 2025-2026 data |
| Lead databases | Apollo, Clay, Hunter product pages | March 2026 | ✅ Pricing verified |
| AI creative tools | AdStellar comparison, Darkroom Agency guide | March 2026 | ✅ Current landscape |
| LinkedIn safety limits | Industry consensus 2026 | March 2026 | ⚠️ LinkedIn changes limits without notice |
| Validation adjustment factors | Estimated — not from validated dataset | March 2026 | ⚠️ Derived — flag when using |
