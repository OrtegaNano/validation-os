# Playbook: Meta Ads (Facebook/Instagram) for Validation

**What you'll have when done**: A live Meta ad campaign driving traffic to your landing page, with conversion tracking.
**Time**: 3-4 hours
**Cost**: €0 setup + your ad budget (minimum €200 recommended)
**Skill level**: Beginner
**Prerequisites**: Landing page live (see Landing Page Playbook)

---

## Step 1: Create a Meta Business Account (15 min)

1. Go to **business.facebook.com**
2. Click "Create Account"
3. Use your personal Facebook login (required) — but the business account is separate from your personal profile
4. Name it after your product/brand (not your personal name)
5. **Done when**: You see the Meta Business Suite dashboard

## Step 2: Create a Facebook Page (10 min)

1. In Business Suite → Pages → Create New Page
2. Name = your product name. Category = closest match.
3. Add a profile picture (product logo or icon) and cover photo
4. You don't need to post anything. The page exists to run ads.
5. **Done when**: Page is created and visible in your Business Suite

## Step 3: Set up the Meta Pixel (20 min)

1. Go to **Events Manager** (business.facebook.com/events_manager)
2. Click "Connect Data Sources" → "Web" → "Meta Pixel"
3. Name it after your product
4. Choose "Install code manually"
5. Copy the pixel base code
6. Paste it in your landing page's head section:
   - Carrd: Settings → Head Code
   - Framer: Site Settings → Custom Code → Head
7. Set up a **standard event** for your conversion:
   - For signups: Add `fbq('track', 'Lead');` after the form submission
   - For purchases: Add `fbq('track', 'Purchase', {value: X, currency: 'EUR'});`
   - If using Gumroad/Stripe, you may need to add the event on the thank-you page
8. **Done when**: Visit your page, then check Events Manager → Test Events → see "PageView" firing

## Step 4: Create your ad campaign (45 min)

1. Go to **Ads Manager** (adsmanager.facebook.com)
2. Click "Create" campaign

### Campaign level:
- **Objective**: Choose "Traffic" (if just driving visits) or "Leads" (if optimizing for form fills). For validation, "Traffic" is fine to start.
- **Campaign name**: "[Product] - Validation Test - [Date]"
- Turn ON **Advantage Campaign Budget**
- Set daily budget: €5-15/day (start at €5, increase if results are promising)

### Ad Set level:
- **Audience**: 
  - Location: Countries/cities relevant to your ICP
  - Age: Range matching your ICP
  - Interests: 3-5 interests related to your product's domain
  - Keep audience broad enough for 1M+ potential reach. Meta's algorithm works better with larger audiences.
- **Placements**: Automatic (Advantage+ placements). Let Meta optimize.
- **Schedule**: Run for 7-14 days

### Ad level:
- **Format**: Single image or single video (simplest)
- **Creative**: 
  - Image: Product screenshot/mockup or AI-generated visual (see Ad Creative Playbook)
  - Video: 15-30s demo or problem→solution
- **Primary text**: 2-3 sentences. Problem → solution → CTA. Example: "Tired of spending hours planning trips? [Product] creates personalized itineraries in seconds. Join the waitlist for early access."
- **Headline**: Short benefit statement. "Plan your next trip in 60 seconds"
- **CTA button**: "Learn More" or "Sign Up"
- **URL**: Your landing page URL with UTM parameters:
  `https://yoursite.com?utm_source=meta&utm_medium=paid&utm_campaign=validation`
- Create 2-3 ad variations (different images or headlines) for testing

5. **Done when**: Campaign is submitted for review (takes 1-24 hours to approve)

## Step 5: Monitor and optimize (ongoing, 15 min/day)

### Day 1-2: Check delivery
- Is the campaign spending? If not: ad might be rejected (check notifications), audience too narrow, or bid too low
- Are impressions showing? Check "Delivery" column.

### Day 3-5: Check early metrics
- **CTR** (click-through rate): Below 0.8%? Creative isn't grabbing attention. Try different image/headline.
- **CPC** (cost per click): Above €2? Audience or creative issue. Broad audience or try different interests.
- **Landing page views**: Compare to clicks. Big gap = page loads too slowly.

### Day 7+: Check conversion
- How many people clicked → landed → converted (signup/purchase)?
- Calculate conversion rate: conversions ÷ landing page views
- Compare against your success/failure thresholds from the Test Card

### When to stop:
- You've reached minimum sample size (300-500 landing page visitors), OR
- Budget is exhausted, OR
- 14 days have passed

## Step 6: Read your results

Export data from Ads Manager: Campaigns → select your campaign → Columns → Customize → add: Link Clicks, Landing Page Views, Cost per Result, CTR, CPC.

Key numbers to record:
- Total spend: €___
- Impressions: ___
- Clicks / Landing page views: ___
- CPC: €___
- Conversions (signups/purchases): ___
- Conversion rate: ___%
- Cost per conversion: €___

---

## Common Mistakes

1. **Budget too low per day**. €2/day doesn't give Meta enough data to optimize. Minimum €5/day.
2. **Audience too narrow**. Under 100K potential reach makes optimization hard. Broaden interests or geo.
3. **Only one ad variation**. Always test 2-3 creatives. One may perform 3x better.
4. **No pixel installed**. Without the pixel, you can't track conversions and Meta can't optimize.
5. **Changing the campaign every day**. Meta needs 3-5 days of stable data to optimize. Don't touch settings in the first 3 days unless the ad is clearly broken.
