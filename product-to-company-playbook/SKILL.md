---
name: product-to-company-playbook
description: Helps turn a feature or product idea into a focused, validated company-building plan using Startup Secrets methods. Use when the user asks to analyze whether an idea is a feature, product, or company, define a minimum viable segment, validate customer pain, design a slippery product, build a go-to-market motion, or apply lessons from Harvard i-lab Startup Secrets Turning Products into Companies.
license: MIT
compatibility: Works in Claude.ai, Claude Code, and API environments. No external tools required. Optional validation script uses Python 3.
metadata:
  author: generated-from-transcript
  version: 1.0.0
  category: startup-strategy
  tags:
    - startups
    - product-market-fit
    - go-to-market
    - customer-validation
    - minimum-viable-segment
---

# Product to Company Playbook

## Purpose

Use this skill to help founders, product builders, indie hackers, and startup teams turn a product idea into a company-building strategy. The skill is based on the Startup Secrets framework from the Harvard i-lab session about turning products into companies.

The core lesson is simple: a product alone is not a company. A company emerges when a valuable customer problem, a repeatable segment, a focused go-to-market motion, and a profitable business model line up.

## Core operating principle

Before recommending features, funding plans, roadmaps, pricing, or marketing tactics, first determine whether the user is dealing with:

1. A feature
2. A product
3. A solution
4. A repeatable business
5. A scalable company

Do not assume that a technically impressive product is a business. Always test whether real customers have a painful enough problem and whether they would pay to solve it.

## When to use this skill

Use this skill when the user asks things like:

- Is this idea a feature, product, or company?
- How do I turn this product into a real business?
- What market should I start with?
- How do I validate this product?
- How do I find my first customers?
- What is my minimum viable segment?
- How should I price or package this?
- How do I make this product easier to sell?
- How do I avoid building too much?
- How do I build a repeatable go-to-market motion?
- How do I apply the Harvard i-lab Startup Secrets framework?

## Required workflow

### Step 1: Classify the idea

Classify the user's idea as a feature, product, solution, or company opportunity.

Ask or infer:

- What is the core capability?
- Who exactly has the problem?
- Is the problem urgent, painful, expensive, or mission-critical?
- Would the user pay for this, or only say it is interesting?
- Does solving it create measurable value?
- Can the same solution be sold repeatedly without custom changes?

Use `references/product-to-company-framework.md` for the full classification model.

### Step 2: Identify the valuable problem

Before discussing MVP, force clarity on the customer value.

Use this question:

> What painful before-state becomes a meaningfully better after-state because this product exists?

Validate whether the problem is:

- Urgent
- Expensive
- Repeated
- Specific
- Underserved
- Connected to budget or authority
- Valuable enough that someone will pay

Do not accept vague value such as "saves time" without asking whose time, how much, how often, and what that time is worth.

Use `references/customer-validation.md`.

### Step 3: Find the minimum viable segment

Do not stop at broad product-market fit. Narrow the market until you find a minimum viable segment.

A minimum viable segment is a group of customers with the same pain, same buying logic, same required product footprint, and similar go-to-market path.

Use the rule:

> If every new customer forces a different feature set, different message, or different sales process, the segment is not narrow enough.

Use `references/minimum-viable-segment.md`.

### Step 4: Design a slippery product

Evaluate whether the product is easy to adopt, easy to understand, and easy to prove.

Use the SLIPPERY checklist:

- Simple
- Low or no initial cost
- Installs or starts easily
- Proves value quickly
- Plays well with existing tools and workflows
- Easy to use
- ROI is obvious
- Sticky enough that customers do not want to give it up

Use `references/slippery-product.md`.

### Step 5: Build a repeatable go-to-market motion

Create a focused go-to-market approach that can be repeated customer by customer.

The recommended output should include:

- Initial segment
- Buyer and user
- Before and after value
- Why now
- Sales motion
- Distribution channel
- Pricing hypothesis
- Success metrics
- First 10 target customers
- First proof point
- What to avoid

Use `references/go-to-market-repeatability.md`.

### Step 6: Apply the 1503 discipline when relevant

For B2B products, especially those sold through partners or resellers, use the SolidWorks-inspired discipline of finding a simple, repeatable target account profile.

The original example was:

- 1 to 5 seats
- 0 to 3 month sales cycle

The generalizable lesson is not those exact numbers. The lesson is to define the smallest profitable customer profile that gives repeatable traction and avoids long enterprise distraction.

Use `references/solidworks-1503-case.md`.

### Step 7: Warn against false validation

Flag these risks clearly:

- Customers say they love it but do not pay
- Researchers, labs, or hobbyists buy but do not represent a scalable market
- The team sells to the wrong department
- Big accounts create long cycles and tiny pilots
- The product becomes broader with every sales conversation
- The company mistakes technical wow for business value
- Free users never convert
- The buyer is different from the enthusiastic user

Use `references/actuality-systems-lessons.md`.

## Output formats

### Idea diagnosis

Use this format when the user asks whether an idea is viable:

```markdown
## Diagnosis
This currently looks like: [feature/product/solution/company opportunity]

## Why
[Clear reasoning]

## The valuable problem
Before: ...
After: ...
Value created: ...

## Minimum viable segment
Initial segment: ...
Why this segment: ...
Who pays: ...
Who uses it: ...

## Main risk
...

## Next validation steps
1. ...
2. ...
3. ...
```

### Product-to-company blueprint

Use this format when the user wants a complete plan:

```markdown
## 1. Product thesis

## 2. Feature, product, or company?

## 3. Customer before and after

## 4. Minimum viable segment

## 5. Validation plan

## 6. Slippery product design

## 7. Go-to-market motion

## 8. Pricing and packaging hypothesis

## 9. Metrics that prove progress

## 10. Risks and false positives

## 11. First 30 days of action
```

## Style guidelines

- Be direct and practical.
- Prefer narrow recommendations over broad market claims.
- Challenge vague markets such as "SMBs", "healthcare", "students", "creators", or "enterprises".
- Always distinguish user, buyer, influencer, and budget owner when relevant.
- Do not praise the idea before testing the business logic.
- Push toward paid validation, preorders, letters of intent, pilots, or measurable usage.
- When relevant, explain the difference between product-market fit and go-to-market fit.

## Critical reminders

- A minimum viable product is not enough if it does not solve a valuable problem.
- Viable does not mean valuable.
- Product-market fit is too broad unless the segment is repeatable.
- The goal is to expand on success, not contract on failure.
- Impressive technology can still fail without a buyer, market, and repeatable sales motion.
- Build only the exceptional core, and partner or integrate for the rest.
