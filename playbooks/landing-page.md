# Playbook: Landing Page Setup

**What you'll have when done**: A live landing page on a custom domain with analytics, ready to receive traffic.
**Time**: 3-5 hours
**Cost**: €10-30 (domain + tool)
**Skill level**: Beginner
**Prerequisites**: None

---

## Step 1: Buy a domain (30 min)

1. Go to **Namecheap.com** (or Cloudflare Registrar)
2. Search for a .com domain related to your product name
3. Buy it (€8-12/year). Don't buy extras (privacy protection on Namecheap is free, skip hosting/email/SSL upsells)
4. **Done when**: You see the domain in your Namecheap dashboard under "Domain List"

**Tips**:
- Keep it short and memorable
- .com is preferred over other extensions for credibility
- If your ideal name is taken, try [product]app.com, get[product].com, try[product].com, or use[product].com

## Step 2: Choose a landing page tool (5 min)

Pick ONE:
- **Carrd** (carrd.co) — €9-49/year. Simplest. Best for one-page validation. Start here if unsure.
- **Framer** (framer.com) — Free tier. More polished design. Slightly steeper learning curve.

Create an account on your chosen tool.

## Step 3: Connect your domain (20-30 min)

### If using Carrd:
1. In Carrd, go to your site settings → Custom Domain
2. Carrd will show you DNS records to add (usually a CNAME record)
3. Go to Namecheap → Domain List → click your domain → Advanced DNS
4. Add the records Carrd shows you
5. Wait 5-30 minutes for DNS to propagate
6. Back in Carrd, click "Verify"

### If using Framer:
1. In Framer, go to Site Settings → Custom Domain → Add Domain
2. Framer will show DNS records (usually A record + CNAME)
3. Add them in Namecheap → Advanced DNS
4. Wait for propagation, then verify in Framer

**Done when**: Your domain loads your landing page (even if it's blank/template)

## Step 4: Build the landing page (2-3 hours)

Pick a template and customize. Your page needs exactly these sections:

### Section 1: Hero (above the fold)
- **Headline**: What you do + for whom. One sentence. Example: "AI-powered trip planning for people who hate researching."
- **Subheadline**: How it works or the key benefit. One sentence.
- **CTA button**: "Join the waitlist" / "Pre-order now" / "Get early access"
- **Visual**: Product screenshot/mockup, demo GIF, or hero image

### Section 2: The problem (2-3 sentences)
- Describe the pain your audience has TODAY. Be specific. Not "planning trips is hard" but "You spend 8 hours across Google, TikTok, and travel blogs piecing together an itinerary that still feels uncertain."

### Section 3: The solution (2-3 sentences + visual)
- What your product does and how it's different. Include a screenshot, demo GIF, or mockup.

### Section 4: Trust signal (one of these)
- Your relevant credential ("Built by a 10-year travel industry veteran")
- A data point ("Based on 5,000+ reviewed travel itineraries")
- An early testimonial (if you have one)
- Social proof ("Joining 500+ travel planners on the waitlist" — only if true)

### Section 5: CTA (repeat)
- Same button as the hero. Repeating the CTA at bottom catches people who scrolled.

### Section 6: FAQ (2-3 questions)
- "When does it launch?" / "How much will it cost?" / "What makes this different from [alternative]?"

**Done when**: Page looks professional on both desktop and mobile (check mobile preview in your tool)

## Step 5: Set up the form / CTA (30 min)

### For email capture (waitlist):
- Use the built-in form in Carrd/Framer, OR
- Use **Mailerlite** (free up to 1,000 subscribers) for a form that feeds into an email list
- Minimum fields: Email only. Every extra field reduces signups.
- Add a thank-you page or message after signup: "You're on the list! We'll email you when [product] launches."

### For pre-order/payment:
- Create a **Gumroad** product or **Stripe payment link** (see Pre-sale Playbook)
- Link the CTA button to the payment page

**Done when**: You submit a test email/payment and receive it on the other end

## Step 6: Install analytics (30 min)

1. Go to **analytics.google.com** → Create account → Create property
2. Get your Measurement ID (starts with G-)
3. In Carrd: Settings → Head/Body Code → paste the GA4 snippet
   In Framer: Settings → General → Custom Code → paste in Head
4. If running ads: also install the **Meta Pixel** (see Meta Ads Playbook) and/or **Google Tag**

**Done when**: Visit your page, then check GA4 Real-Time report and see yourself as a visitor

## Step 7: Test everything (15 min)

- [ ] Page loads on custom domain (not carrd.co or framer.website)
- [ ] Page looks good on mobile (test on your phone)
- [ ] CTA button works and leads to form/payment
- [ ] Form submission works (submit a test entry)
- [ ] Thank-you page/message appears after submission
- [ ] Analytics is tracking (check real-time in GA4)
- [ ] Page loads in < 3 seconds

**Done when**: All checkboxes pass. Page is live and ready for traffic.

---

## Common Mistakes

1. **Spending too long on design**. The page needs to be professional, not perfect. 80% quality in 3 hours beats 95% quality in 20 hours for validation.
2. **Too many form fields**. Email only for waitlist. Every extra field drops conversion by 10-20%.
3. **No mobile check**. 50%+ of traffic will be mobile. If your page looks broken on mobile, you're losing half your data.
4. **Forgetting analytics**. Without analytics, you're flying blind. You need to know how many people visited and what they did.
