# Case Study 6: Electric or Hybrid? A Household Decision

**Role:** Household (two adults, one child)
**Time:** 40 minutes
**Chain steps highlighted:** Scope, Comparison matrix, Stop conditions
**Evidence type:** live search with citations, dealer quotes, and the household's own data

> Everything here is fictional. The models "Volta E5" (electric) and "Corsa H2" (hybrid), the
> dealer, the tariffs and every price are made up. Numbers are illustrative. Incentives, taxes
> and energy prices differ by country and change often: check your own.

---

## The situation

Mei and Arjun need to replace their 12-year-old car this spring. They have narrowed it to two
models of similar size: the **Volta E5** (fully electric) and the **Corsa H2** (petrol hybrid).
Arjun asks:

> "Electric or hybrid, which is cheaper and less hassle for us?"

Personal decisions are easy to research forever. This case shows how a scope and a **stop
condition** keep the work to two evenings, and how a matrix makes the trade-off visible.

Before starting, they keep private data out of the prompt
([Lesson 1.3](../modules/module-1-foundations/03-what-never-goes-into-a-prompt.md)): no home
address, no registration number, no bank details. "We live about 30 km from work" is enough.

---

## Step 1: Scope

```
You are a research assistant helping a household make a purchase decision.
Rewrite this question as a scoped question: "Electric or hybrid, which is cheaper and less
hassle for us?"

Context:
- Audience: the two of us, deciding together
- Purpose: choose between Volta E5 and Corsa H2 before ordering next month
- Our use: about 14,000 km per year, mostly a 60 km round-trip commute; two long trips per
  year of about 600 km each; driveway parking, so home charging is possible
- Boundaries: horizon = 5 years of ownership; our country only; prices from the last 3 months;
  depth = one page with a table
- "Hassle" means: charging or refuelling time, long trips, servicing
- Out of scope: other models, leasing
- Evidence: live search, dealer quotes we will paste, our own energy bill

Output: 1. scoped question  2. assumptions. Do not answer yet.
```

**Sample output**

```
1. Over 5 years and about 70,000 km, which of the Volta E5 and Corsa H2 costs less in total
   (purchase, energy, servicing, insurance, resale) and fits the household's driving (daily
   commute plus two 600 km trips a year) with less hassle, using prices from the last 3 months?
2. Assumptions:
   - A home charger would be installed for the electric car, and its cost counts.
   - Current incentives still apply at the purchase date.
   - Resale value after 5 years is uncertain and should be a range.
```

Assumption 2 is risky: incentives change. It becomes its own sub-question with a date check.

---

## Step 2: Decompose, with a stop condition

| ID | Sub-question | Good answer looks like |
|----|--------------|------------------------|
| Q1 | What is the purchase price after incentives, for each? | Dealer quote plus official incentive page, dated |
| Q2 | What does energy cost per year for our driving? | kWh or litres per 100 km x our tariff or fuel price |
| Q3 | What do servicing and insurance cost per year? | Quotes or manufacturer service plans |
| Q4 | What will each be worth after 5 years? | Range from resale data for similar cars |
| Q5 | How do our long trips work with each? | Range in our climate, charging stops, time |
| Q6 | Is home charger installation possible and what does it cost? | Installer quote |

- **Success criteria:** a 5-year cost range for each car and a yes/no on long trips.
- **Stop condition:** all six answered **or** two evenings used. If the cost ranges overlap by
  more than half, stop researching cost and decide on hassle and preference.

The last clause is the useful one: it tells them when more digging will not change the answer.

---

## Step 3: Plan

```
Create a research plan. Sub-questions: [PASTE].
Tool: web search with citations. We will paste dealer and installer quotes.
Primary = official incentive page, manufacturer spec sheet, our own bills and quotes.
Secondary = reviews, forums, owner reports.
Flag sources older than 3 months for prices and incentives. Flag dealer marketing.
```

**Sample output (excerpt)**

| Sub-question | Sources | P/S | Notes |
|---|---|---|---|
| Q1 | Dealer quotes, government incentive page | P | Check the incentive page date |
| Q2 | Spec sheets, our electricity bill, fuel price survey | P | Spec range is a test cycle; real use is lower |
| Q4 | Used-car listings for 5-year-old similar models | S | Range only |
| Q5 | Owner reports of winter range | S | Look for cold-weather figures |

---

## Step 4: Gather

They run the searches and paste the two dealer quotes and their energy bill (with the account
number removed). For Q2 they ask for the arithmetic explicitly.

```
Using only these inputs, compute annual energy cost for 14,000 km:
- Volta E5: real-world use from owner reports [paste], our home tariff [paste], assume 85% of
  charging at home and 15% on public chargers at the public price [paste]
- Corsa H2: real-world fuel use from owner reports [paste], fuel price [paste]
Show each step. Give a low and high value using the spread in the owner reports.
```

**Sample output (illustrative)**

```
Volta E5: 16 to 20 kWh/100 km. Home 0.25/kWh, public 0.60/kWh. Blended 0.30/kWh.
  14,000 km -> 2,240 to 2,800 kWh -> about 670 to 840 per year.
Corsa H2: 4.8 to 5.6 L/100 km, fuel 1.70/L.
  14,000 km -> 672 to 784 L -> about 1,140 to 1,330 per year.
```

---

## Step 5: Extract to the evidence log

**Evidence log (excerpt)**

| # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S |
|---|-------|-------|-------|--------|-----|------------------|-------------|-----|
| 1 | Q1 | Volta E5 quote is 38,500 before incentive | "On-the-road price: 38,500" | Dealer quote, Volta | pack | 2026-11-20 | 2026-11-24 | P |
| 2 | Q1 | Corsa H2 quote is 31,900 | "On-the-road price: 31,900" | Dealer quote, Corsa | pack | 2026-11-21 | 2026-11-24 | P |
| 3 | Q1 | Electric purchase incentive is 3,000 | "A grant of 3,000 applies to eligible new electric cars" | Motoring blog "EV grants explained" | example.com/blog/ev-grants | 2025-08-10 | 2026-11-24 | S |
| 4 | Q2 | Volta E5 uses 16 to 20 kWh/100 km in real use | "most owners see 16-20 kWh/100 km" | Owner survey, EV club | example.org/club/volta-e5-survey | 2026-09-01 | 2026-11-24 | S |
| 5 | Q5 | Winter range about 280 km | "winter motorway range around 280 km" | Owner reports thread | example.org/forum/volta-winter | 2026-02-14 | 2026-11-24 | S |
| 6 | Q6 | Home charger installed for 1,100 | "Supply and install, 7 kW: 1,100" | Installer quote | pack | 2026-11-22 | 2026-11-24 | P |
| 7 | Q4 | 5-year-old similar EVs resell at 35% to 45% of new | (listing survey, 40 cars) | Used listings sample | example.com/used-search | 2026-11-23 | 2026-11-24 | S |

---

## Step 6: Verify

```
Verify this evidence log. Today is 2026-11-24.
For each row: recency (prices and incentives must be from the last 3 months), contradiction,
cross-check, citation check, confidence. For incentives, find the official government page and
quote its current wording and date.
```

**Sample output (excerpt)**

```
Row 3: Outdated and secondary. Blog dated 2025-08. Official incentive page (row 8 below),
updated 2026-07-01, says the grant was reduced and now has a price cap. Replace row 3.
Row 5: Forum reports, one winter. Medium. Cross-check with the spec sheet's cold-weather note.
Row 7: Range from a sample of 40 listings, not a valuation. Low to Medium. Keep as a range.
```

| # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S |
|---|-------|-------|-------|--------|-----|------------------|-------------|-----|
| 8 | Q1 | Grant is now 1,500, only for cars priced under 40,000 | "From 1 July 2026 the grant is 1,500 for new electric cars with a list price below 40,000." | Government incentive page (fictional) | gov.example.com/ev-grant | 2026-07-01 | 2026-11-24 | P |

### What went wrong, and how verification caught it

The first quick comparison used the blog's grant of 3,000 and showed the Volta E5 as clearly
cheaper over 5 years. The blog was well written and ranked first in search, but it was 15 months
old. The Verify step's rule (incentives from the last 3 months, from the official page) caught
it: the grant had been halved in July. The Volta's list price of 38,500 is under the 40,000 cap,
so it still qualifies, but at 1,500.

A second check caught a smaller issue: the dealer quote for the Volta included "free home charger"
in the marketing text, but the line items did not. They asked the dealer in writing; the answer
was a discount voucher worth 300, not a free install. Dealer marketing is a claim, not a quote.

---

## Step 7: Synthesise (comparison matrix)

```
Using only the verified evidence log, build a 5-year comparison for our household.
Rows: Volta E5, Corsa H2. Columns: purchase after incentives, home charger, energy (5 yrs),
servicing and insurance (5 yrs), resale (range), total cost of ownership (range),
long-trip impact, daily hassle. Each cell with row IDs. Then:
- the answer in 2 sentences
- what would flip the answer
- confidence
Mark all numbers illustrative. Apply our stop condition: if the cost ranges overlap by more than
half, say so and decide on hassle.
```

**Sample matrix (illustrative)**

| | Volta E5 (electric) | Corsa H2 (hybrid) |
|---|---|---|
| Purchase after incentive | 37,000 [1, 8] | 31,900 [2] |
| Home charger | 800 after voucher [6] | 0 |
| Energy, 5 years | 3,350 to 4,200 [4] | 5,700 to 6,650 |
| Servicing and insurance, 5 years | 4,500 [quotes] | 6,800 [quotes] |
| Resale after 5 years | minus 13,000 to 16,700 [7] | minus 12,800 to 15,900 [listings] |
| **5-year cost (range)** | **29,000 to 33,500** | **28,500 to 32,500** |
| Long trips (600 km) | One 30 to 40 min charging stop each way [5] | No stop needed |
| Daily hassle | Charge at home overnight | Refuel about every 2 weeks |

## Step 8: Review

```
Act as a careful friend who owns neither car. Look at our matrix and say: which number would you
double-check, what have we forgotten, and does our conclusion follow from the table?
```

**Sample output**

```
Double-check: resale ranges; both rest on small listing samples.
Forgotten: tyre wear (heavier EVs often wear tyres faster) and a tariff change risk.
Conclusion: the ranges are almost identical, so cost does not decide this. Your stop condition
says decide on hassle. Say so plainly.
```

---

## Final deliverable

> **Our car decision (spring, illustrative numbers)**
>
> **Answer.** Over 5 years the electric car costs 29,000 to 33,500 and the hybrid 28,500 to 32,500.
> The ranges overlap by more than half, so cost does not decide it (stop condition met). We choose the **Volta E5**: daily
> charging at home is less hassle than refuelling for our commute, and our two long trips a year add one 30 to 40 minute
> stop each way [5].
>
> **What changed during research.** A blog said the grant was 3,000. The official page says
> 1,500 since July [8]. The dealer's "free charger" was a 300 voucher.
>
> **What would flip it:** an electricity tariff rise of more than about a third, or the long trips
> becoming monthly.
>
> **Confidence:** Medium. Purchase and energy figures are solid; resale is a wide range.
>
> **Before ordering:** reconfirm the grant on the official page the week we sign.

---

## Lessons from this case

| Moment | Lesson |
|--------|--------|
| "Hassle" defined in scope | Vague words become criteria ([2.1](../modules/module-2-question-framing/01-scoping-the-question.md)) |
| Overlap rule | A stop condition can end the research early ([2.3](../modules/module-2-question-framing/03-success-criteria-and-stop-conditions.md)) |
| Old blog grant | Incentives need the official, current page ([5.3](../modules/module-5-verification/03-recency-and-dates.md)) |
| "Free charger" | Marketing text vs line items ([5.1](../modules/module-5-verification/01-source-credibility.md)) |
| Matrix with row IDs | Make trade-offs visible ([6.2](../modules/module-6-synthesis/02-comparison-matrices-and-decision-memos.md)) |

---

## Try it yourself

**Variant:** change one fact about the household: **no driveway**, so all charging is public.
Re-run from Step 1.

**Expected outcome:**
- Q6 disappears and a new sub-question appears: "Where are the nearest public chargers and how
  reliable are they?"
- Energy cost for the electric car rises sharply, and the ranges may no longer overlap.
- The stop condition may now push the decision to cost instead of hassle.

You can also run it on a different big purchase: a laptop for study, a heat pump vs a boiler, or
a used vs new bicycle. Keep the 5-part structure: scope with "hassle" defined, a stop condition,
an official source for every incentive, a matrix, and a review.

---
**Previous case:** [Literature review](05-student-literature-review.md) | **Back to:** [Case studies index](README.md)
