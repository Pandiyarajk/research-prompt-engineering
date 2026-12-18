# Case Study 4: Market Sizing With Ranges

**Role:** Business analyst
**Time:** 50 minutes
**Chain steps highlighted:** Decompose, Cross-check, Confidence and ranges
**Evidence type:** source pack of fictional public reports, plus a small survey of our own

> Everything here is fictional. "Riverton" is a made-up city region, "PedalPost" a made-up
> startup, and every report and number is illustrative. Do not quote these figures as real.

---

## The situation

Leah is a business analyst at PedalPost (fictional), which runs a cycle-courier booking app in
one city. The founders want to expand to the Riverton region and ask:

> "How big is the market in Riverton? Investors want a number."

Market sizing invites false precision. A single number ("the market is 4.2 million") hides how
uncertain each input is. This case builds the answer as **ranges** from a chain of sub-questions,
and shows how a cross-check exposed a bad input.

---

## Step 1: Scope

```
You are a research assistant helping a business analyst.
Rewrite this question as a scoped question: "How big is the market in Riverton?"

Context:
- Audience: founders and, later, investors
- Purpose: decide whether to enter Riverton next year, and support a funding pitch
- Boundaries: region = Riverton metro area; time = next 12 months; segment = same-day
  deliveries under 10 km booked by small businesses; depth = 2-page sizing note
- Out of scope: consumer food delivery, parcels over 20 kg
- Evidence: source pack (attached reports) plus our own survey; no live search
- Output must give ranges (low, mid, high), never one point estimate

Output: 1. scoped question  2. assumptions. Do not answer yet.
```

**Sample output**

```
1. What is the annual spend (low, mid, high) by small businesses in the Riverton metro area on
   same-day deliveries under 10 km over the next 12 months, and what share could a cycle courier
   realistically serve? Output: a 2-page sizing note for founders and investors.
2. Assumptions:
   - "Small business" follows the definition used in the region's business register report.
   - "Market" means total spend (TAM), then the part suited to bicycles (SAM), then a share we
     could win (SOM).
```

---

## Step 2: Decompose

A top-down estimate (one big report times a percentage) is fragile. Leah asks for a
**bottom-up** decomposition and a top-down one, so the two can cross-check each other.

```
Split this scoped question into sub-questions for TWO independent estimates:
A) bottom-up: businesses x deliveries per business x price
B) top-down: total regional courier spend x share that is same-day and under 10 km
Give IDs, the sub-question, and what a good answer looks like. Then success criteria and
a stop condition.
```

**Sample output**

| ID | Sub-question | Good answer looks like |
|----|--------------|------------------------|
| Q1 | How many small businesses are in Riverton metro? | Count from an official register, with year |
| Q2 | What share of them send same-day local deliveries? | Survey or report percentage, with sample size |
| Q3 | How many such deliveries per month per business? | Range from survey |
| Q4 | What is the typical price of a same-day local delivery? | Price range from published rate cards |
| Q5 | What is total courier spend in the region? | Figure from an industry report, with method |
| Q6 | What share of that is same-day and under 10 km? | Percentage with source |
| Q7 | What share is suited to bicycles (size, weight, distance)? | Percentage with reasoning |

- **Success criteria:** both estimates computed; they agree within a factor of 2, or the gap is explained.
- **Stop condition:** all seven answered, or the pack exhausted.

---

## Step 3: Plan

```
Create a research plan. Sub-questions: [PASTE].
Pack: R1 Riverton Business Register Annual Report 2025 (regional statistics office);
R2 "Urban Logistics Outlook 2026" (consultancy, paid report summary); R3 three courier rate
cards (public pages, saved); R4 our survey of 62 Riverton businesses (Nov 2026);
R5 news article "Riverton deliveries boom" (2026).
For each sub-question: sources, P/S, notes. Flag small samples and sources that sell services.
```

**Sample output (excerpt)**

| Sub-question | Sources | P/S | Notes |
|---|---|---|---|
| Q1 | R1 | P | Official statistics |
| Q2, Q3 | R4 | P | Our survey, n = 62: wide ranges needed |
| Q5 | R2 | S | Consultancy summary; method not fully shown |
| Q6 | R2, R5 | S | R5 is a news article: may repeat R2 |

---

## Step 4: Gather

Leah feeds R2 (a 60-page summary) section by section and keeps only the parts relevant to
Q5 and Q6. For R4 she gives the AI the raw survey table, not her own summary.

```
From the survey table (R4), compute for Q2 and Q3:
- share of businesses that sent at least one same-day local delivery last month
- deliveries per month among those: 25th percentile, median, 75th percentile
Show counts. Do not round until the final line. Say how n = 62 limits the result.
```

**Sample output**

```
Q2: 27 of 62 (44%) sent at least one. With n = 62, a rough 90% interval is about 33% to 54%.
Q3 among the 27: P25 = 4, median = 9, P75 = 20 deliveries per month.
Limit: the survey reached businesses in our existing network; it may over-represent users of
couriers.
```

---

## Step 5: Extract to the evidence log

**Evidence log (excerpt)**

| # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S |
|---|-------|-------|-------|--------|-----|------------------|-------------|-----|
| 1 | Q1 | Riverton metro has about 38,000 small businesses | "Small enterprises (1-49 staff), Riverton metro: 38,140" | R1 Business Register 2025, table 3 | example.org/riverton-stats/register-2025 | 2025-09-30 | 2026-12-01 | P |
| 2 | Q2 | 33% to 54% send same-day local deliveries | "27 of 62 respondents" | R4 PedalPost survey | pack | 2026-11-28 | 2026-12-01 | P |
| 3 | Q4 | Same-day local delivery costs 8 to 15 per job | "Same-day, up to 10 km: from 8.00" / "15.00 flat" | R3 rate cards A, C | example.com/rates-a, example.com/rates-c | 2026-10-01 | 2026-12-01 | P |
| 4 | Q5 | Regional courier spend is 310 million per year | "Riverton courier market: 310m (2025)" | R2 Urban Logistics Outlook | example.net/ulo-2026 | 2026-02-15 | 2026-12-01 | S |
| 5 | Q6 | 12% of courier spend is same-day under 10 km | "Same-day intra-city share: 12%" | R2 p.41 | example.net/ulo-2026 | 2026-02-15 | 2026-12-01 | S |
| 6 | Q6 | Same-day local share is "nearly a third" | "nearly a third of all deliveries are now same-day" | R5 news article | example.com/news/riverton-boom | 2026-06-03 | 2026-12-01 | S |
| 7 | Q7 | 61% of same-day local jobs are under 15 kg (weight only; size and distance not covered) | "61% of jobs under 15 kg" | R4 survey, Q8 | pack | 2026-11-28 | 2026-12-01 | P |
| 8 | SOM (added in review) | PedalPost reached about 5% of its home-city market after year one (illustrative) | "Year-one share, home city: 4.8% of same-day local jobs" | PedalPost internal report, n = 1 city | pack | 2026-01-10 | 2026-12-01 | P |

---

## Step 6: Verify

```
Verify this evidence log. Today is 2026-12-01.
For each row: recency, contradiction, cross-check, citation check, confidence.
For rows 5 and 6 (they disagree): compare what each one measures (spend or count, region,
same-day definition) before choosing.
Then compute the bottom-up and top-down estimates as low/mid/high and compare them.
```

**Sample output (excerpt)**

```
Rows 5 vs 6: Not the same measure. Row 5 is share of SPEND, same-day intra-city, Riverton.
Row 6 is share of DELIVERIES, "all deliveries", and the article cites a national survey, not
Riverton. Row 6 is not evidence for Q6. Keep row 5, Medium (consultancy, method not shown).

Bottom-up (annual spend, illustrative):
  low  = 38,140 x 33% x 4/month x 12 x 8   = about 4.8m
  mid  = 38,140 x 44% x 9/month x 12 x 11  = about 19.9m
  high = 38,140 x 54% x 20/month x 12 x 15 = about 74m
Top-down: 310m x 12% = about 37m
The top-down sits inside the bottom-up range, above the mid.
```

### What went wrong, and how verification caught it

The first synthesis used row 6 ("nearly a third") because it was the most recent source and gave
a much bigger market: 310m x 33% = about 102m. That number was in an early slide draft.

Verification caught it by asking what each source **measures**. The news article was about a
national count of deliveries, not Riverton spend, and its "nearly a third" quoted a different
survey that was not in the pack. Newer is not better when it measures something else
([Lesson 5.3](../modules/module-5-verification/03-recency-and-dates.md)). The slide was corrected
before it reached any investor.

A second, smaller catch: the bottom-up high case is wide because n = 62. The AI labelled it
"Low confidence for the high end", and Leah kept that label in the deliverable instead of hiding it.

---

## Step 7: Synthesise

```
Using only the verified evidence log, write the sizing note.
1. Answer: TAM, SAM (bike-suitable), SOM (share we could win in 12 months), each as
   low/mid/high with the arithmetic shown
2. Why the two methods differ, and which inputs drive the range most
3. Confidence per figure
4. What we would research next to narrow the range
Mark every number illustrative. Never give a single number without its range.
```

## Step 8: Review

```
Act as a sceptical investor. Attack this sizing note: which input would you challenge first,
what is double-counted, what is missing, and is the SOM believable for a 12-month-old entrant?
```

**Sample output**

```
First challenge: Q3 deliveries per business. The P75 of 20/month drives the high case and comes
from 27 people. Second: SOM of 10% in year one; what is it based on? Missing: competitors.
```

Leah added a competitor note ("three courier firms named in rate cards; share unknown") and
lowered the SOM to 3% to 8%, citing PedalPost's own share in its home city after year one (row 8,
one city only, so Low confidence).

---

## Final deliverable

> **Sizing note: same-day small-business deliveries, Riverton (illustrative figures)**
>
> | Level | Low | Mid | High | Confidence |
> |---|---|---|---|---|
> | TAM, annual spend | 5m | 20m to 37m | 74m | Medium (top-down is 1.9x the bottom-up mid, inside the factor-2 criterion) |
> | SAM, bike-suitable (about 60% [7], weight only) | 3m | 12m to 22m | 44m | Medium |
> | SOM, year one (3% to 8% of SAM [8]) | 0.1m | 0.4m to 1.8m | 3.5m | Low |
>
> **How we got here.** Bottom-up: businesses [1] x share sending [2] x deliveries per month [R4]
> x price [3]. Top-down: regional courier spend [4] x same-day local share [5]. The top-down
> figure (37m) is 1.9 times the bottom-up mid (20m), inside our factor-2 success criterion. Low and
> High multiply all the low or all the high inputs, so they are extremes, not likely values.
>
> **Biggest uncertainty.** Deliveries per business, from a 62-person survey. A 200-person survey
> would narrow the range most. The survey reached our own network, so it may over-represent
> businesses that already use couriers, which would push the bottom-up figure up.
>
> **Not used.** A news figure of "nearly a third" [6]: national, counts deliveries, not spend.
>
> **What would change it:** competitor shares, or an independent courier spend figure.

---

## Lessons from this case

| Moment | Lesson |
|--------|--------|
| Two independent estimates | Decompose so methods can check each other ([2.2](../modules/module-2-question-framing/02-decomposing-into-sub-questions.md)) |
| News vs consultancy share | Compare what sources measure before picking ([5.2](../modules/module-5-verification/02-cross-checking-and-contradictions.md)) |
| n = 62 | Ranges and confidence labels per figure ([6.3](../modules/module-6-synthesis/03-confidence-and-uncertainty.md)) |
| Raw survey table, not a summary | Primary evidence beats your own paraphrase |
| Investor review | Review from the sceptical reader ([6.4](../modules/module-6-synthesis/04-evaluating-research-output.md)) |

---

## Try it yourself

**Variant:** size a market you know (for example tutoring sessions in your town, or a SaaS tool
for clinics). Keep two methods and ranges.

**Expected outcome:**
- Two estimates whose ranges overlap, or a written explanation of why not.
- At least one source rejected because it measures something different.
- A table with a confidence label per figure and the single input that would narrow the range most.

---
**Previous case:** [Build vs buy memo](03-manager-build-vs-buy.md) | **Next case:** [Literature review](05-student-literature-review.md)
