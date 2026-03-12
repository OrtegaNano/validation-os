# Playbook: Google Ads (Search) for Validation

**What you'll have when done**: A Google Search campaign targeting people actively looking for your solution.
**Time**: 2-3 hours
**Cost**: €0 setup + ad budget (minimum €200 recommended)
**Skill level**: Beginner
**Prerequisites**: Landing page live with Google Analytics installed

---

## Step 1: Create a Google Ads account (10 min)

1. Go to **ads.google.com** → "Start now"
2. When it asks to create a "Smart campaign," click "Switch to Expert Mode" (bottom of page). You want full control.
3. Choose "Create a campaign without a goal's guidance"
4. Select "Search" as campaign type
5. Enter your website URL
6. **Done when**: You're in the campaign setup wizard

## Step 2: Set up conversion tracking (20 min)

1. In Google Ads → Tools & Settings → Conversions → New conversion action
2. Choose "Website"
3. Enter your landing page URL → scan
4. Create a conversion action for your CTA (signup, purchase)
5. Install the Google tag on your landing page (same as analytics — paste in head code section)
6. Set up the conversion event for your specific action (form submit or thank-you page URL)
7. **Done when**: Conversion action shows "Recording" status (may take a few hours)

## Step 3: Keyword research (30 min)

1. In Google Ads, go to Tools → Keyword Planner → "Discover new keywords"
2. Enter 3-5 phrases people would search when looking for your solution. Examples:
   - "[problem] tool" → "trip planning tool"
   - "[problem] app" → "trip planning app"
   - "best [solution]" → "best travel itinerary maker"
   - "how to [task]" → "how to plan a trip quickly"
3. Review suggestions. Look for keywords with:
   - 100+ monthly searches (enough volume)
   - Low-medium competition (cheaper)
   - High relevance to your product
4. Select 10-20 keywords. Mix of problem-aware ("how to plan trips faster") and solution-aware ("AI trip planner").

## Step 4: Create the campaign (30 min)

### Campaign settings:
- **Budget**: €10-20/day
- **Bidding**: "Maximize clicks" (simplest for validation). Set a max CPC bid limit of €2-3 to avoid overspending on expensive keywords.
- **Networks**: Search only (uncheck "Display Network" and "Search Partners")
- **Locations**: Target relevant countries/cities
- **Language**: Match your landing page language

### Ad group:
- Add your 10-20 keywords using **phrase match** (put them in "quotes")
- This means your ad shows when someone searches a phrase containing your keyword

### Ads:
- Create 2-3 **Responsive Search Ads**:
  - Headlines (up to 15): Write variations of your value prop. Include the keyword. Examples: "AI Trip Planner", "Plan Your Trip in 60 Seconds", "Personalized Travel Itineraries"
  - Descriptions (up to 4): Problem → solution → CTA. Include price if relevant.
- **Final URL**: Your landing page with UTM: `?utm_source=google&utm_medium=paid&utm_campaign=validation`

## Step 5: Launch and monitor (15 min/day for 7-14 days)

### Day 1-2:
- Check: ads approved? Impressions showing? Clicks coming in?
- Check Search Terms report (Keywords → Search Terms) — are people clicking from relevant searches?

### Day 3-7:
- **CTR < 2%**: Ad copy not compelling. Test different headlines.
- **CPC > €5**: Keywords too competitive. Try longer-tail alternatives.
- **Clicks but 0 conversions**: Landing page problem, not ads problem.
- Add **negative keywords** for irrelevant search terms (e.g., "free", "jobs", competitor names if irrelevant)

### Day 7-14:
- Evaluate against Test Card thresholds
- Pause underperforming keywords (high spend, no conversions)

## Key numbers to record:
- Total spend: €___ | Impressions: ___ | Clicks: ___ | CTR: ___% | CPC: €___
- Conversions: ___ | Conversion rate: ___% | Cost per conversion: €___
- Top performing keywords: ___

---

## Common Mistakes

1. **Not switching to Expert Mode**. Smart campaigns give you no control. Always use Expert Mode.
2. **Broad match keywords**. Using broad match wastes budget on irrelevant searches. Use phrase match.
3. **No negative keywords**. Add negatives for "free," "jobs," "how to become," and other irrelevant intents.
4. **Display Network left on**. This drains budget on low-quality placements. Search only.
5. **Too few keywords**. 3-5 keywords isn't enough. 10-20 gives you enough data to find winners.
