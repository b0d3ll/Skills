---
name: service-business-growth-diagnostic
description: Diagnoses and improves local service businesses by finding supply or demand constraints, then prioritizing pricing, debt risk, landing-page conversion, paid ads, retargeting, reactivation email campaigns, and affiliate or local partner growth. Use when the user asks to audit a service business, grow a home-service company, improve lead flow, increase profit, fix ads or funnels, build referral partners, create reactivation campaigns, or scale from owner-led operations into a more productized service business.
license: MIT
compatibility: Works in Claude.ai, Claude Code, and API contexts. No external tools required. Optional Python script validates the skill folder structure.
metadata:
  author: generated-from-transcript
  version: 1.0.0
  category: business-growth
  tags:
    - service-business
    - local-marketing
    - conversion-rate-optimization
    - pricing
    - reactivation
    - affiliates
---

# Service Business Growth Diagnostic

## Purpose

Use this skill to analyze and improve a local service business using a practical operator-style diagnostic. The skill is based on a service-business consulting teardown where a home-service company was improved through pricing, debt reduction, funnel conversion, ad creative, retargeting, reactivation emails, and partner-led lead generation.

The goal is not to produce generic marketing advice. The goal is to identify the current business constraint, choose the highest-leverage fixes, and produce an implementation plan that protects the existing business while increasing qualified demand and profit.

## Core Mental Model

Start every engagement by answering this question:

**Is the business supply constrained or demand constrained?**

- If doubling lead flow would overwhelm crews, technicians, inventory, operations, or delivery capacity, the business is supply constrained.
- If doubling lead flow can be handled with existing or near-ready capacity, the business is demand constrained.

Do not recommend aggressive lead generation until you know the answer. Fixing demand in a supply-constrained business can make the actual problem worse.

## Primary Workflow

### Step 1: Capture the business baseline

Ask for or infer these inputs:

1. Business type and geography
2. Last 12 months revenue
3. Gross profit and net profit
4. Current debt or cash constraints
5. Average order value
6. Close rate
7. Show rate or appointment attendance rate
8. Monthly lead volume
9. Lead sources by percentage
10. Monthly ad spend by channel
11. Current ROAS or CAC if known
12. Capacity: crews, vehicles, technicians, staff, available calendar
13. Upsells, recurring services, guarantees, proof assets, customer portal, photos, reports, or before-after evidence

If information is missing, proceed with a best-effort analysis and clearly mark assumptions.

### Step 2: Identify the constraint

Classify the business as:

- **Demand constrained**: can serve more customers, but needs more qualified leads or better conversion.
- **Supply constrained**: demand exists, but operations cannot fulfill more work reliably.
- **Conversion constrained**: traffic exists, but landing page, offer, booking flow, sales process, or follow-up leaks demand.
- **Profit constrained**: revenue exists, but prices, CAC, labor, debt, or delivery model reduce cash flow.
- **Repeat-purchase constrained**: customers buy once, but no reactivation, seasonal follow-up, membership, maintenance, or recurring mechanism exists.
- **Partner constrained**: referrals exist informally, but no scalable partner offer, partner list, or owner exists.

### Step 3: Prioritize improvements

Use this order unless the user’s data clearly points elsewhere:

1. Protect the business: debt, cash risk, capacity, delivery quality
2. Pricing: test a price increase when close rate is high or perceived value is underpriced
3. Funnel conversion: remove steps, make one offer clear, build a dedicated landing page
4. Ad creative: simplify, make mobile-readable, lead with the offer, test many variants
5. Ad spend scaling: only increase spend when attribution and unit economics are clear
6. Retargeting and branded search: own warm demand and brand terms
7. Reactivation: build recurring email or SMS mini-campaigns around past customers
8. Partner and affiliate programs: systematize referrals with a compelling economic offer
9. Local outbound: HOA, community, neighborhood, property manager, or local event strategy
10. Operational capacity: hire, train, standardize, and add crews only when demand supports it

## Key Rules

### Pricing

When close rate is very high, especially above roughly 75-80%, look for room to raise prices.

A price increase can improve profit directly and can sometimes increase perceived trust when the old price makes the business look too cheap to deliver the promise.

Use a break-even close-rate calculation:

```text
new_profit = new_price * new_close_rate * gross_margin
old_profit = old_price * old_close_rate * gross_margin
```

Recommend a controlled test, not an ego-driven price jump.

### Debt and risk

Treat debt as risk. If the business is already profitable and growing, paying down debt can reduce stress and volatility. Do not automatically recommend borrowing more to grow unless the economics, attribution, and capacity are very clear.

### Landing page and funnel

Paid ads should not usually send traffic to a general homepage.

A dedicated ad landing page should:

1. Have one clear offer above the fold
2. Minimize the logo/header area on mobile
3. Remove unnecessary navigation
4. Put phone number and form high on the page
5. Use a specific offer, such as a free inspection or assessment
6. Show service area
7. Include proof, guarantees, reviews, before-after images, and FAQ
8. Send every CTA button to the conversion action
9. Avoid forcing users through multiple pages before booking

Assume each extra step can create a large drop-off. Simplify aggressively.

### Paid ads

Before scaling spend, check:

- Is attribution reliable?
- Is ROAS or CAC known?
- Is the landing page conversion-ready?
- Can operations handle the new volume?
- Are leads high quality?

If every dollar reliably returns several dollars in contribution profit and capacity exists, recommend increasing spend gradually.

For image and social ads:

1. Judge ads at phone-screen size
2. Use large readable text
3. Lead with the offer
4. Reduce tiny text, logos, and clutter
5. Use real service images, customer outcomes, technicians, equipment, before-after visuals
6. Test many variants: backgrounds, headlines, images, CTA, proof points
7. Repurpose winning organic posts by adding a short CTA to the end

### Retargeting and branded search

Warm audiences are often under-monetized.

Recommend:

- Cross-platform retargeting
- Branded search campaigns
- Campaigns for company name, founder name, common misspellings, and service + brand queries
- Retargeting visitors who clicked but did not book
- Retargeting past customers around seasonal pain points

### Reactivation

Past customers are high-leverage because trust already exists.

Build mini-campaigns, not one-off emails.

Examples:

- “I owe you a free checkup”
- “We made a mistake on your account”
- “No-cost annual safety inspection”
- Seasonal allergy/pollen angle
- Seasonal mold/smell/heating angle
- Savings angle using before-after utility bills
- Case study angle
- Home value or documentation angle
- Safety or prevention angle

A reactivation campaign can become a recurring profit engine as the customer base grows.

### Partner and affiliate growth

Do not rely only on vague “we’ll refer business to each other” agreements.

Create a partner offer that gives the partner a clear reason to act.

Possible partner models:

1. **Reciprocal referral**: both businesses refer each other, useful but limited by available referral volume.
2. **Sellable lead magnet**: partner sells or gives away a low-cost inspection/checkup; your business fulfills it and upsells the core offer.
3. **No-cost value add**: partner gives their customers a free inspection funded by your CAC budget.
4. **Community events**: HOA, property manager, neighborhood, or local organization events where the business books inspections on-site.
5. **High-ticket non-compete partners**: partner with adjacent providers whose main service is more expensive and does not compete with yours.

Always calculate:

```text
affiliate_cac = cost_to_fulfill_partner_offer / close_rate_to_core_offer
```

If that CAC is attractive, the partner offer can scale.

## Diagnostic Output Format

When responding, structure the answer like this:

1. **Direct diagnosis**
   - Current constraint
   - Biggest risk
   - Biggest opportunity

2. **Numbers that matter**
   - Revenue
   - Profit
   - Close rate
   - Lead volume
   - CAC / ROAS / ad spend if known
   - Capacity
   - Key assumptions

3. **Prioritized action plan**
   - Now: next 7-14 days
   - Next: next 30 days
   - Later: 60-90 days

4. **Expected impact**
   - Conservative estimate
   - Upside estimate
   - What must be measured

5. **Implementation assets**
   - Landing page outline
   - Ad creative tests
   - Email sequence
   - Partner offer
   - Tracking checklist

6. **What not to do yet**
   - Avoid recommendations that create operational overload, bad leads, brand damage, or unmeasured spend.

## Reference Files

Use these references when the user needs deeper help:

- `references/diagnostic-framework.md` for the full business audit workflow
- `references/pricing-and-profit.md` for price increase logic and break-even close-rate thinking
- `references/funnel-and-ads.md` for landing page and ad creative rules
- `references/reactivation-campaigns.md` for past-customer campaigns
- `references/affiliate-partner-playbook.md` for referral and partner programs
- `references/local-outbound.md` for HOA and community event growth
- `references/sample-prompts.md` for example user prompts and expected outputs

## Example Uses

### Example 1: Service business audit

User says: “Audit my cleaning business. We do $1.2M per year, 38% margin, 82% close rate, and need more leads.”

Action:
1. Identify likely demand constraint
2. Flag high close rate as pricing opportunity
3. Review funnel and ad spend
4. Recommend reactivation and partner expansion
5. Produce prioritized implementation plan

### Example 2: Landing page fix

User says: “My Google ads go to my homepage and we get calls but not enough bookings.”

Action:
1. Recommend dedicated landing page
2. Remove extra steps
3. Put offer, phone, and form above the fold
4. Make all CTAs point to conversion
5. Suggest proof, FAQ, locations, and tracking

### Example 3: Affiliate program

User says: “We get referrals from one HVAC company. How do we scale that?”

Action:
1. Identify what makes the current partner work
2. Turn it into a partner offer
3. Build partner list
4. Create outreach script
5. Calculate partner CAC
6. Assign owner and cadence

## Quality Checklist

Before finalizing an answer, verify:

- Did you identify the constraint?
- Did you avoid generic advice?
- Did you prioritize the highest-leverage actions?
- Did you separate quick wins from longer-term systems?
- Did you connect recommendations to numbers?
- Did you warn about operational overload if demand is scaled?
- Did you include tracking requirements?
- Did you include specific implementation assets where useful?
