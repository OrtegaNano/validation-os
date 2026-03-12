# Playbook: Cold Email Setup

**What you'll have when done**: A warmed email domain, a lead list, and a running cold email sequence.
**Time**: 4-6 hours setup + 2-3 weeks warm-up before sending
**Cost**: €50-80/month (domain + email + outreach tool)
**Skill level**: Beginner-Intermediate
**Prerequisites**: Know your ICP (who you're targeting)

---

## Step 1: Buy a domain for outreach (15 min)

1. Go to **Namecheap.com**
2. Buy a domain similar to your product name but NOT your main domain. Examples: if your product is "tripwise.com," buy "trywipwise.com" or "tripwise.co" or "gettripwise.com"
3. Cost: €8-12/year
4. **Why a separate domain**: If your cold emails get spam complaints, your main domain stays safe.

**Done when**: Domain appears in your Namecheap dashboard.

## Step 2: Set up professional email (20 min)

1. Go to **workspace.google.com** → Start free trial or pay €6/month
2. Connect your new domain following Google's setup wizard
3. Create an email: firstname@yourdomain.com (e.g., david@trytripwise.com)
4. **Done when**: You can send and receive email from your new address.

## Step 3: Configure DNS authentication (30 min)

**This is non-negotiable. Without it, most emails go to spam.**

1. In Google Workspace Admin → Apps → Google Workspace → Gmail → Authenticate Email
2. **SPF**: Add a TXT record to your domain's DNS:
   - Host: `@`
   - Value: `v=spf1 include:_spf.google.com ~all`
3. **DKIM**: Google Workspace gives you a DKIM key to add as a TXT record. Follow the wizard.
4. **DMARC**: Add a TXT record:
   - Host: `_dmarc`
   - Value: `v=DMARC1; p=none; rua=mailto:your@email.com`
5. All DNS records go in Namecheap → Domain → Advanced DNS

**Done when**: Use **mail-tester.com** — send an email to the address they give you. Score should be 8+/10.

## Step 4: Start warm-up immediately (10 min)

1. Sign up for **Instantly.ai** ($37/month) — includes built-in warm-up
2. Connect your new email account to Instantly
3. Go to Email Accounts → your account → Enable Warm-up
4. Set warm-up to: 30-40 emails/day, increase gradually
5. **Let this run for 2-3 weeks before sending any real campaigns**

**Done when**: Warm-up is active. You'll see warm-up emails being exchanged in your Instantly dashboard. DO NOT skip this step.

## Step 5: Build your lead list (2-3 hours, during warm-up period)

1. Sign up for **Apollo.io** (free tier: 10K emails/month)
2. Use filters to find your ICP:
   - Job title (e.g., "Marketing Manager," "Head of Product")
   - Company size (e.g., 10-200 employees)
   - Industry (e.g., "SaaS," "E-commerce")
   - Location (if relevant)
3. Build a list of 200-500 contacts
4. Export to CSV
5. **Verify emails**: Use Apollo's built-in verification or **Hunter.io** email verifier (free: 25/month, paid from $49/month)
6. Remove unverified emails — sending to invalid addresses damages reputation

**Done when**: You have a CSV with 200-500 verified email addresses + first name + company name.

## Step 6: Write your email sequence (1-2 hours)

Create a 3-email sequence in Instantly:

### Email 1 (Day 0) — The opener
- Subject: Short, personal, curiosity-driven. E.g., "Quick question about [their role/company]"
- Body (3-5 sentences max):
  1. Personalized opener referencing something specific (their role, company, recent activity)
  2. The problem you solve (one sentence)
  3. Your solution (one sentence)
  4. Soft CTA: "Would it be worth a quick chat?" or "Want me to send you [lead magnet/demo]?"
- NO attachments, NO links in first email (hurts deliverability)

### Email 2 (Day 3) — The value add
- Reply to Email 1 (same thread)
- Share something useful: a relevant insight, a lead magnet link, or a specific observation about their business
- Reiterate the CTA more directly

### Email 3 (Day 7) — The breakup
- Short: "I know you're busy. If [problem] isn't a priority right now, no worries. But if it is, I'd love to share how [product] helps [specific result]."
- Last chance CTA

### Key rules:
- NEVER send more than 50 emails/day per account
- Personalize at least the first sentence of Email 1
- Keep emails under 100 words each
- No HTML formatting — plain text performs better for cold email
- One link maximum per email (and not in Email 1)

## Step 7: Launch the campaign (15 min)

1. In Instantly, create a new Campaign
2. Upload your lead list CSV
3. Add your 3-email sequence with the timing
4. Set sending limits: 20-30 emails/day (start conservative)
5. Set sending schedule: business hours in your recipients' timezone
6. Enable "Stop on reply" — when someone replies, remove them from sequence
7. Launch

**Done when**: Campaign is active and first batch of emails is sent.

## Step 8: Monitor and respond (15 min/day)

- Check **Instantly dashboard** daily for:
  - Open rate: Below 15%? Subject lines need work or deliverability issue.
  - Reply rate: 1-3% is normal for cold email. Below 1% after 200+ sends? Message or targeting problem.
  - Bounce rate: Above 5%? List quality issue. Stop sending, re-verify emails.
- **Reply to every response within 24 hours.** Positive, negative, or neutral.
- Track: How many replies → how many positive → how many booked calls/signups

---

## Common Mistakes

1. **Skipping warm-up**. #1 mistake. Sending 200 emails from a brand-new domain = straight to spam. 2-3 weeks warm-up is non-negotiable.
2. **Emails too long**. Nobody reads 300-word cold emails. Keep each email under 100 words.
3. **Generic subject lines**. "Partnership Opportunity" and "Quick Question" are spam signals. Be specific and human.
4. **Sending too many per day**. Stay under 50/day per email account. Scale by adding more accounts, not more volume per account.
5. **No personalization**. "Hi {first_name}" is not personalization. Reference their company, role, or a specific challenge.
