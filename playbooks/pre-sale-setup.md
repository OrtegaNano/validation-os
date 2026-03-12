# Playbook: Pre-sale Setup

**What you'll have when done**: A payment page where people can pre-order your product before it exists.
**Time**: 1-2 hours
**Cost**: €0 upfront (platforms take a % per transaction)
**Skill level**: Beginner
**Prerequisites**: Know your product, price, and estimated delivery date

---

## Step 1: Choose a platform (5 min)

| Use Case | Platform | Fee |
|---|---|---|
| Digital product / infoproduct / course | **Gumroad** (gumroad.com) | 10% per sale. No monthly fee. |
| Any product (universal) | **Stripe Payment Links** (stripe.com) | 2.9% + €0.25 per sale. No monthly fee. |
| Digital product, EU-based (handles VAT) | **LemonSqueezy** (lemonsqueezy.com) | 5% + $0.50 per sale. No monthly fee. |
| Physical product | **Shopify** (shopify.com) 3-day free trial | From $39/month after trial. Full e-commerce. |

**Default**: Gumroad for digital products, Stripe Payment Links for everything else.

## Step 2: Create your product listing (30-60 min)

### On Gumroad:
1. Sign up → Dashboard → "New Product"
2. Fill in:
   - **Name**: Your product name
   - **Price**: Your early-bird price (30-50% below planned retail)
   - **Description**: 3-5 paragraphs covering:
     - What the product is (1 paragraph)
     - What's included (bullet list)
     - Expected delivery date (specific: "Ships by July 15, 2026")
     - Early-bird pricing note ("Launch price will be €X. Pre-order now at €Y.")
     - Refund guarantee ("Full refund if we don't deliver by [date].")
   - **Cover image**: Product mockup or visual
3. Publish → copy the product URL

### On Stripe Payment Links:
1. Sign up for Stripe → Dashboard → Payment Links → "Create payment link"
2. Add product name, price, description
3. Customize the checkout page (add your logo, product image)
4. Copy the payment link URL

## Step 3: Set up delivery/confirmation (15 min)

### After-purchase experience:
- **Gumroad**: Set up a custom "Thank you" message:
  - "Thank you for pre-ordering [Product]! You'll receive [product/access] by [date]. We'll send updates to your email. If you have any questions, reply to this email."
- **Stripe**: Set up a confirmation email via Stripe's receipts or your email tool

### Refund policy:
- State clearly on the product page AND in confirmation
- "Full refund available anytime before [delivery date]. After delivery, 30-day money-back guarantee."

## Step 4: Connect to your landing page (10 min)

1. On your landing page, change the CTA button to link to your Gumroad product URL or Stripe Payment Link
2. Button text: "Pre-order now — €X (50% off)" or "Get early access — €X"
3. Consider adding a second CTA for people not ready to pay: "Not ready to buy? Join the waitlist" with email capture

## Step 5: Test the purchase flow (10 min)

1. Click through from your landing page → payment page → complete a test purchase
   - Gumroad: Use test mode or buy with your own card and refund
   - Stripe: Use test mode (toggle in dashboard)
2. Verify: confirmation email received? Thank-you page loads? Payment shows in dashboard?

**Done when**: You can go from landing page → checkout → payment → confirmation without any friction.

---

## Pre-sale Pricing Strategy

| Approach | When to Use | Example |
|---|---|---|
| Early-bird discount (30-50% off) | Most common. Creates urgency. | "€29 pre-order (launches at €59)" |
| Founding member pricing | Ongoing discount for early adopters | "€9/month forever (will be €19/month)" |
| Tiered pre-sale | Different levels of access/commitment | "Basic €19 / Pro €49 / Lifetime €99" |
| Pay-what-you-want (with minimum) | When price validation is the goal | "Pay what it's worth (min €10)" |

## What makes pre-sale credible

- **Specific delivery date** (not "coming soon")
- **Clear refund policy** (removes risk)
- **Early-bird framing** (they're getting a deal, not taking a risk)
- **Progress updates** (send 1 update/week to pre-order customers showing progress)

---

## Common Mistakes

1. **No delivery date**. "Coming soon" isn't a pre-sale — it's a wish list. Give a specific date.
2. **No refund policy**. People won't pre-order from an unknown without a safety net.
3. **Price too similar to final price**. The discount needs to be significant enough (30%+) to justify pre-ordering.
4. **Hidden checkout friction**. Account creation, too many fields, slow load times — every friction point loses sales. Keep checkout minimal.
