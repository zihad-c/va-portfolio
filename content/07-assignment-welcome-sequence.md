---
title: 3-Email Welcome Automation
slug: welcome-email-sequence
cls: 7
kind: Assignment
skill: Email marketing
tools: [Mailchimp, Zapier, Calendly]
brief: Build an email drip that runs by itself whenever someone new subscribes.
made: A three-email welcome sequence (welcome, quick tip, offer) with timing, the Mailchimp automation set-up, and a comparison of an AI draft with my rewrite.
---

**Trigger:** someone joins the *Apex Growth – Newsletter* audience (for example, after downloading the "90-Day Focus Planner").
**Goal:** turn a new subscriber into a booked strategy session within 10 days.

## The flow

| Email | Sends | Job | Main link |
|---|---|---|---|
| **1. Welcome** | Immediately | Deliver the freebie, set expectations, get a reply | Download the planner |
| **2. Quick win** | Day 3 | Give one useful tip so they trust the advice | Read the 4-day week playbook |
| **3. Offer** | Day 7 | Invite them to a free strategy session | Book a session |

**Mailchimp set-up:** Automations → Customer Journeys → starting point *Contact joins audience* → Send email 1 → Delay 3 days → Send email 2 → Delay 4 days → Condition: *has not booked* (tag `booked`) → Send email 3. Anyone who books is tagged `booked` by the Calendly–Mailchimp Zap and skips email 3.

## Email 1: Welcome (sends immediately)

> **Subject:** Your 90-Day Focus Planner is here 🎯
>
> Hi \*|FNAME|\*,
>
> Welcome! Here's your planner, as promised: **[Download the 90-Day Focus Planner]**
>
> Quick tip: print page 2 and fill in just the top box today. It takes three minutes and makes the rest easy.
>
> Over the next week I'll send you two more short emails: one simple habit that frees up time, and one way we can work on your plan together.
>
> One question before you go: **what's the one thing you most want to fix in your business this quarter?** Just hit reply. I read every answer.
>
> Sarah

## Email 2: Quick win (day 3)

> **Subject:** The calendar trick that gave Priya her Fridays back
>
> Hi \*|FNAME|\*,
>
> Priya, a wellness coach we work with, was taking client calls whenever someone asked. Her week had no shape, and she was tired all the time.
>
> We tried one change: **theme the days.** Client calls only on Tuesday and Thursday. Content on Monday. Admin on Wednesday morning. Friday protected.
>
> Clients didn't mind. They just booked the next open slot. Within a month, Priya had her Fridays back.
>
> Want the full playbook? **[Read: The 4-day work week playbook]**
>
> Sarah

## Email 3: Offer (day 7)

> **Subject:** Want a second pair of eyes on your plan?
>
> Hi \*|FNAME|\*,
>
> If you've filled in your planner, you've probably found one or two things that don't quite add up: too many priorities, or not enough hours.
>
> That's exactly what our **free 30-minute strategy session** is for. We'll look at your plan together and agree on the *one* priority that will move your business most in the next 90 days.
>
> No pitch, no pressure. If it makes sense to work together afterwards, I'll tell you how; if not, you'll still leave with a clear plan.
>
> **[Book your free session]**. There are 5 spots left this month.
>
> Sarah
>
> *P.S. Not ready yet? No problem. You'll keep getting one useful email a week.*

## AI draft vs my version (email 3)

<div class="grid-2">

<div>

**Typical AI first draft** (generic prompt: "write a sales email for a coaching consultation")

> **Subject:** Unlock Your Business Potential Today!
>
> Dear Subscriber, Are you ready to take your business to the next level? Our expert coaching services can help you achieve your goals faster. Book a free consultation now and start your journey to success!

</div>

<div>

**What I changed**

- **Subject:** removed hype words ("unlock", "potential") that sound like spam and can hurt deliverability; used a soft question instead.
- **Personal:** first name and Sarah's voice, not "Dear Subscriber".
- **Specific:** links back to the planner they downloaded and names one concrete outcome.
- **Trust:** "no pitch, no pressure", plus a P.S. for people who aren't ready.

</div>

</div>

**Why mine works better:** the AI version could be sent by any business to anyone. Mine continues a conversation the reader has already started, so it feels like the next step rather than an advert.
