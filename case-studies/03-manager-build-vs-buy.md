# Case Study 3: Build vs Buy Decision Memo

**Role:** Engineering manager
**Time:** 45 minutes
**Chain steps highlighted:** Scope, Synthesise (decision memo), Review
**Evidence type:** source pack (vendor quotes, internal estimates, contract terms) plus live search for public docs

> Everything here is fictional. "Acme Clinic", "FlagHarbor" and "ToggleWorks" are made up.
> Prices, estimates and URLs are illustrative.

---

## The situation

Dana manages a team of eight engineers at Acme Clinic (fictional), which runs a patient
booking web app. The team wants **feature flags**: turn features on for some users, roll back
without a deploy. Two vendors have sent quotes, and one senior engineer says "we can build it in
two weeks". The director asks:

> "Should we build or buy feature flags? I need a memo for next Tuesday's budget meeting."

The hard part is not finding facts. It is framing the decision so the memo answers what the
director actually needs, and keeping estimates honest.

---

## Step 1: Scope

The weak first attempt:

```
Should we build or buy feature flags?
```

The AI returned a generic essay on build vs buy, with no numbers and no decision. Dana rewrote it.

```
You are a research assistant helping an engineering manager.
Rewrite this question as a scoped question: "Should we build or buy feature flags?"

Context:
- Audience: engineering director and finance partner (not engineers)
- Purpose: approve or reject a budget line at Tuesday's meeting
- Boundaries: time horizon = 3 years; options = build in-house, FlagHarbor, ToggleWorks;
  depth = 2-page decision memo
- Constraints: patient data must not leave our region; team capacity is tight next quarter
- Out of scope: open-source self-hosted tools (separate review later)
- Evidence: source pack (quotes, contract terms, our estimates) plus vendors' public docs

Output: 1. scoped question  2. assumptions. Do not answer yet.
```

**Sample output**

```
1. Over a 3-year horizon, which option (build in-house, FlagHarbor, ToggleWorks) gives Acme
   Clinic reliable feature flags at the lowest total cost and risk, given that patient data must
   stay in-region and engineering capacity is tight next quarter? Output: a 2-page memo for a
   budget decision.
2. Assumptions:
   - Flag evaluation may involve user identifiers, so data residency applies.
   - "Total cost" includes engineer time to build and maintain, not only licence fees.
   - The director needs a recommendation, not a neutral survey.
```

Assumption 1 turns a cost question into a compliance question too. Dana adds a sub-question for it.

---

## Step 2: Decompose

| ID | Sub-question | Good answer looks like |
|----|--------------|------------------------|
| Q1 | What do we actually need (must-haves vs nice-to-haves)? | A list agreed with two team leads |
| Q2 | What does each option cost over 3 years? | Range per option, with what is included |
| Q3 | Can each option keep flag data in our region? | Contract or doc wording |
| Q4 | How long until each option is usable, and whose time does it take? | Weeks and people, with the source of the estimate |
| Q5 | What are the risks of each (outage, lock-in, maintenance)? | Named risks with evidence |

- **Success criteria:** a cost range and a residency answer for every option.
- **Stop condition:** all cells filled, or Friday 17:00 (memo must be reviewed Monday).

---

## Step 3: Plan

```
Create a research plan. Sub-questions: [PASTE].
Pack: P1 FlagHarbor quote (PDF), P2 ToggleWorks quote (PDF), P3 FlagHarbor data processing
terms, P4 internal build estimate (spreadsheet by our senior engineer), P5 our incident log
for the last year, P6 our analytics note on monthly flag evaluations. Live search allowed for vendor public docs and status history.
For each sub-question: sources, P/S, order. Flag vendor self-claims and internal estimates
that have not been reviewed.
```

**Sample output (excerpt)**

| Sub-question | Sources | P/S | Notes |
|---|---|---|---|
| Q2 | P1, P2, P4 | P | P4 is one engineer's estimate, not reviewed: flag |
| Q3 | P3, ToggleWorks public docs | P | ToggleWorks has no terms in pack: request them |
| Q5 | Vendor status pages (public), P5 | P, S | Status pages are self-reported |

---

## Step 4: Gather

Most evidence is in the pack. Live search is used for two things: each vendor's public data
residency page and its public status history. Dana also asks two team leads for the Q1 list and
records their answer as an internal source.

```
From the attached internal build estimate (P4), list every task with its estimate, and list
tasks that a production feature-flag service usually needs but P4 does not include. Mark the
second list as "suggested, not from the pack".
```

**Sample output**

```
In P4: flag storage (3d), evaluation SDK (4d), admin UI (3d). Total 10 working days.
Suggested, not from the pack: audit log of who changed a flag; percentage rollouts;
SDK for the mobile app; access control for the admin UI; monitoring and on-call.
```

The second list is the AI's general knowledge, not evidence. Dana takes it back to the senior
engineer, who revises P4 (now P4b).

---

## Step 5: Extract to the evidence log

**Evidence log (excerpt)**

| # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S |
|---|-------|-------|-------|--------|-----|------------------|-------------|-----|
| 1 | Q2 | FlagHarbor costs 1,200 per month for our seat count (illustrative) | "Team plan, 10 seats: 1,200/month, billed annually" | P1 FlagHarbor quote | pack | 2026-11-12 | 2026-11-20 | P |
| 2 | Q2 | ToggleWorks costs 700 per month, plus usage above 5M evaluations | "700/month includes 5M evaluations; 0.10 per extra 1,000" | P2 ToggleWorks quote | pack | 2026-11-14 | 2026-11-20 | P |
| 3 | Q3 | FlagHarbor stores data in a chosen region | "Customer data is stored in the region selected at sign-up." | P3 FlagHarbor terms s.4 | pack | 2026-07-01 | 2026-11-20 | P |
| 4 | Q3 | ToggleWorks residency not confirmed | "No evidence found" | | | | 2026-11-20 | |
| 5 | Q4 | Build estimate revised from 10 to 28 working days | "Revised total: 28d (adds audit, rollouts, mobile SDK, access control)" | P4b internal estimate | pack | 2026-11-19 | 2026-11-20 | P |
| 6 | Q1 | Team leads require audit log and percentage rollouts | "Audit log is a must for us. Percentage rollout too." | Team lead notes | pack | 2026-11-18 | 2026-11-20 | P |
| 7 | Q5 | FlagHarbor reported 2 incidents over 1 hour in 12 months | "Degraded flag delivery, 74 min" and "API outage, 63 min" | FlagHarbor status page | status.flagharbor.example.com | 2026-11-20 | 2026-11-20 | S |
| 8 | Q2 | Our traffic is about 40M flag evaluations per month (illustrative) | "Average 40.3M evaluations/month, last 6 months" | P6 analytics note | pack | 2026-11-15 | 2026-11-20 | P |
| 9 | Q4 | Build cost basis: day rate 900, maintenance 1 to 2 days per month (illustrative) | "Loaded day rate 900. Expect 1-2 maintenance days/month." | P4b internal estimate | pack | 2026-11-19 | 2026-11-20 | P |

---

## Step 6: Verify

```
Verify this evidence log. Today is 2026-11-20.
For each row: recency, contradiction, cross-check, citation check, confidence.
Then check every cost figure: is it per month or per year, with or without tax, and does it
cover our real usage? Show the arithmetic for a 3-year total.
```

**Sample output (excerpt)**

```
Row 2: Usage clause matters. Our traffic (row 8, P6 analytics note) is about 40M evaluations per
month (illustrative). 35M extra x 0.10 per 1,000 = 3,500/month. Real cost is about 4,200/month,
not 700. Confidence: High (arithmetic from the quote's own terms).
Row 4: Missing. ToggleWorks cannot be recommended until residency is confirmed.
Row 7: Self-reported by the vendor; cross-check not possible. Medium.
```

### What went wrong, and how verification caught it

The first draft of the memo said "ToggleWorks is the cheapest option at 8,400 per year". That
number came straight from the headline price. The Verify prompt forced the arithmetic and showed
the usage clause: at our traffic, ToggleWorks is the **most expensive** vendor, roughly 150,000
over three years against FlagHarbor's 43,200 (illustrative). A second problem surfaced too: the
build option's "two weeks" came from an unreviewed estimate that left out the must-haves the team
leads listed (rows 5, 6). After verification ToggleWorks moved from cheapest to most expensive, and the build option grew from
two weeks to about six weeks of work.

---

## Step 7: Synthesise

```
Using only the verified evidence log, write a 2-page decision memo for a director and a finance
partner. Structure:
1. Recommendation (one sentence) and the decision we need from them
2. Options compared: a matrix, rows = options, columns = 3-year cost range, time to usable,
   residency, main risk; every cell with row IDs
3. Why the recommended option wins, and what we give up
4. Risks and how we reduce them
5. Confidence and what would change the decision
Use cost ranges, not single numbers. Mark all numbers as illustrative estimates from quotes.
Plain language: no jargon without a one-line explanation.
```

## Step 8: Review

Dana runs the review **as the reader**, not as a writer
([Lesson 6.4](../modules/module-6-synthesis/04-evaluating-research-output.md)).

```
Act as a finance partner who has never heard of feature flags. Read this memo and list:
- every term you do not understand
- every number whose origin is unclear
- the question you would ask first in the meeting
Then score it 1-5 on: clear decision, evidence shown, risks honest, length.
```

**Sample output**

```
Unclear: "evaluations", "SDK". Unclear number: build cost assumes an engineer day rate
that is not stated. First question: "What happens if we buy and the vendor raises prices?"
Scores: decision 5, evidence 4, risks 3, length 4.
```

Dana adds a one-line glossary, states the day rate used (illustrative), and adds a price-rise
risk with the quote's 12-month price lock as mitigation.

---

## Final deliverable

> **Decision memo: feature flags (build vs buy)**
>
> **Recommendation.** Buy FlagHarbor, Team plan, on a 12-month contract. We ask for approval of
> 14,400 per year (illustrative).
>
> | Option | 3-year cost (range, illustrative) | Usable in | Data in our region | Main risk |
> |---|---|---|---|---|
> | Build | 58,000 to 90,000 incl. maintenance [5, 9] | 6 to 8 weeks (28 days of work [5], plus review and rollout, assumption) | Yes | Takes capacity we do not have next quarter |
> | FlagHarbor | 43,200 to 48,000 [1] | 1 week (assumption) | Yes, by contract [3] | Vendor outage [7] |
> | ToggleWorks | 140,000 to 160,000 at our traffic [2, 8] | 1 week (assumption) | Not confirmed [4] | Usage-based cost growth |
>
> *Feature flag:* a switch that turns a feature on or off for chosen users without releasing code.
>
> **Why.** FlagHarbor is the cheapest option at our usage, meets the residency rule in writing, and
> needs no build time. Building needs 28 days of work [5], not two weeks, plus ongoing upkeep.
>
> **Risks.** Outages (2 in 12 months, self-reported [7]): our code falls back to safe defaults.
> Price rises: locked for 12 months; we review before renewal.
>
> **Confidence:** Medium-High. Costs come from written quotes; build cost depends on an estimate.
> **Would change the decision:** ToggleWorks confirming residency and offering a flat price.

---

## Lessons from this case

| Moment | Lesson |
|--------|--------|
| Generic essay from a bare question | Scope the audience and the decision ([2.1](../modules/module-2-question-framing/01-scoping-the-question.md)) |
| Headline price vs usage clause | Verify asks for the arithmetic ([5.2](../modules/module-5-verification/02-cross-checking-and-contradictions.md)) |
| AI's "usually needed" task list | General knowledge is a prompt for questions, not evidence |
| Missing residency evidence | "No evidence found" is a finding ([4.2](../modules/module-4-gathering/02-extraction-and-evidence-log.md)) |
| Finance partner review | Review as the reader ([6.2](../modules/module-6-synthesis/02-comparison-matrices-and-decision-memos.md)) |

---

## Try it yourself

**Variant:** the same decision, but the audience is the **engineering team**, and the purpose is
to agree on a technical evaluation plan for a 2-week trial of the chosen vendor.

**Expected outcome:**
- Sub-questions shift to SDK support, latency and migration of existing config switches.
- The deliverable is a trial plan with pass/fail criteria, not a budget memo.
- Costs move to an appendix.

---
**Previous case:** [Choosing a library](02-developer-library-choice.md) | **Next case:** [Market sizing](04-analyst-market-sizing.md)
