---
title: Meta Pixel, Audiences + Lead Generation Campaign Plan
slug: lead-gen-campaign
cls: 8
kind: Assignment
skill: Ads support
tools: [Meta Events Manager, Meta Ads Manager]
brief: Set up a complete lead generation campaign in Meta Ads Manager, ready to publish but left unpublished.
made: Pixel install steps, a custom audience and a lookalike audience, a full campaign draft (objective, audience, budget, placements, ad copy) and a 3-question Instant Form.
---

## 1. Meta Pixel set-up

1. **Events Manager** → Connect data sources → *Web* → name it `ApexGrowth Pixel`.
2. Choose **"Install code manually"**. On WordPress, use the free *Meta Pixel for WordPress* plugin or paste the base code into the header with a header/footer plugin.
3. Add the standard events:
   - `PageView`: every page (automatic with the base code).
   - `Lead`: thank-you page after the workshop sign-up form.
   - `Schedule`: the Calendly booking confirmation (through Calendly's Meta Pixel integration).
4. **Test it:** Events Manager → *Test events* → open the site in the browser tab it gives you → check each event fires once.
5. Install the **Meta Pixel Helper** Chrome extension to double-check on the live site.
6. Turn on **automatic advanced matching** (hashed email and phone from forms) for better match rates.

## 2. Audiences

| Audience | Type | Definition | Use |
|---|---|---|---|
| **Engaged Instagram – 90d** | Custom | Anyone who engaged with the @apexgrowthstudio profile in the last 90 days | Warm retargeting, and the seed for the lookalike |
| **LAL 1% – Engaged IG** | Lookalike | 1% lookalike of the custom audience above, in US, UK, Canada and Australia | Cold prospecting for this campaign |

**Why 1%:** the closest match to people who already like the brand, so it's the most likely to convert. Once there's results data, it can be widened to 1–3%.

## 3. Campaign draft (saved, not published)

| Level | Setting |
|---|---|
| **Campaign** | Name: `LEAD_Workshop_Jan27` · Objective: **Leads** · Special ad category: none · Advantage campaign budget: off |
| **Ad set** | Conversion location: **Instant forms** · Budget: **$15/day** · Schedule: 5–21 Jan · Audience: LAL 1% – Engaged IG, age 28–55, English · Exclude: current clients list · Placements: Advantage+ |
| **Ad** | Format: single image (workshop design) · CTA button: **Sign Up** · URL in form: the workshop page |

### Ad copy

> **Primary text:** Planning your year shouldn't take a whole weekend. Join our free 60-minute live workshop for coaches and consultants and leave with a one-page plan for your best quarter yet. 🗓️ Friday 22 January, 7 PM GMT, on Zoom.
>
> **Headline:** Plan your best quarter yet (free)
>
> **Description:** Live workshop for coaches · 60 minutes

**Budget logic:** $15/day × 17 days ≈ $255. If each sign-up costs $3–8 (my working assumption for a free event; check it against real numbers after day 3), that's roughly 30–85 sign-ups, enough for a 50-person workshop with room for no-shows. If cost per lead is above $8 by day 4, change the image or headline before adding budget.

## 4. Instant Form

**Form type:** *Higher intent*, which adds a review step so fewer people sign up by accident.

| # | Question | Type | Why I ask it |
|---|---|---|---|
| 1 | What type of business do you run? (Coaching / Consulting / Course creator / Other) | Multiple choice | Separates the target audience from the rest |
| 2 | What's your monthly revenue right now? (Under $2k / $2–5k / $5–10k / $10k+) | Multiple choice | Tells Sarah who's ready for paid coaching |
| 3 | What's the one thing you most want to fix this quarter? | Short answer | Personalises the follow-up and the workshop content |

Plus the pre-filled **name and email**.

**Why these three:** each answer changes what happens next. The business type and revenue answers sort leads into *invite to a strategy session* or *nurture by email*, and the open answer gives Sarah the exact words to use in her follow-up. Lead quality goes up without making the form so long that people give up.
