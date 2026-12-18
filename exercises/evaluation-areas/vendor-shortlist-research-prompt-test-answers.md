# Vendor Shortlist: Research Prompt Test, Detailed Answers

This file gives a model research chain, the expected findings, the traps planted and a scored example for [vendor-shortlist-research-prompt-test.md](vendor-shortlist-research-prompt-test.md).

**Scenario (reminder):** Riverbend Food Bank (fictional), dinner for 120 on Mar-21-2027, budget 40 per guest (illustrative), 15 vegetarian and 6 gluten-free, delivery, valid food safety certificate. Today: Dec-01-2026.

---

## Model Research Chain

### Step 1: Scope

```
You are a research assistant for a volunteer event organiser at a small charity.
Rewrite "Which caterers should we shortlist?" as a scoped question.
Context:
- Audience: the organiser and the charity board.
- Purpose: shortlist 2 caterers to contact for quotes.
- Event: Mar-21-2027, 120 guests, seated dinner, delivered to the venue.
- Must-haves: total cost (food plus delivery) at most 40 per guest; at least 15 vegetarian and
  6 gluten-free meals; food safety certificate valid on Mar-21-2027; can serve 120.
- Nice-to-have: good independent reviews.
- Candidates: Harbour Table, Green Fork Kitchen, Maple and Thyme, Quickbite Events. Evidence: source pack only.
Output: scoped question and the criteria list. Do not answer yet.
```

### Step 2: Decompose

```
Turn the scoped question [PASTE] into one sub-question per criterion and per vendor where needed.
Mark each criterion Must-have or Nice-to-have. Success criteria: every vendor has pass, fail or
unknown for every must-have. Stop condition: all cells filled from the pack or marked unknown.
```

### Step 3: Plan

```
For each criterion [PASTE], list the source IDs to use [PASTE INDEX]. Mark each source
Vendor-stated, Independent (register, review site) or Internal (board notes). Flag price sources
older than 12 months and anything whose validity date ends before Mar-21-2027.
```

### Step 4: Extract

```
Build an evidence log from the source pack [PASTE S1..S8].
Columns: Vendor | Criterion | Claim | Quote | Source ID | Date | Vendor-stated/Independent/Internal.
Quote exactly. One claim per row. If a vendor has no evidence for a criterion, add a row "Not in pack".
Compute total per-guest cost where a flat fee applies (fee / 120 guests), and show the sum.
```

### Step 5: Verify

```
For this evidence log [PASTE]:
1. Is each price current (dated within 12 months, or valid on the event date)? If two prices conflict, which wins and why?
2. Is each certificate valid on Mar-21-2027? Prefer the independent register over vendor claims.
3. Mark any unverified rumour as such.
4. Confidence per vendor and criterion with a reason.
Output: the log with columns Current?, Conflict, Winner, Confidence.
```

### Step 6: Synthesise

```
Using only the verified log [PASTE], write:
1. A matrix: rows = vendors, columns = must-haves and reviews; cells Pass / Fail / Unknown with source IDs.
2. Shortlist of 2 with a 2-sentence reason each.
3. Vendors excluded, with the failing criterion.
4. Questions to ask each shortlisted vendor (to close unknowns).
5. Overall confidence.
Never turn an Unknown into a Pass.
```

### Step 7: Review

```
Check this shortlist [PASTE] against the evidence log [PASTE]. Flag any Pass without a source,
any Unknown turned into Pass, any outdated price used. Score 0-4 on the five rubric criteria
[PASTE RUBRIC] with one fix each.
```

---

## Expected Findings

| Vendor | Cost per guest | Dietary | Certificate on Mar-21-2027 | Capacity 120 | Reviews | Verdict |
|---|---|---|---|---|---|---|
| Harbour Table | 38, delivery included: Pass (S1) | On request, numbers not confirmed: Unknown (S1) | Valid to Sep-2028: Pass (S7; S1 agrees) | 100 to 150: Pass (S1) | 4.6 (S5) | **Shortlist** |
| Maple and Thyme | 36 + 150/120 = 37.25: Pass (S4) | 15 veg, 8 GF: Pass (S4) | Valid to Apr-2027: Pass (S7) | Up to 200: Pass (S4) | 4.4 (S5) | **Shortlist** |
| Green Fork Kitchen | Not in pack: Unknown | Fully vegetarian, GF on request (S2) | Valid to Feb-2027: **Fail**, expires before the event (S2, S7) | Up to 80: **Fail** (S2) | Not in pack | Exclude |
| Quickbite Events | "from 25", delivery and staff extra: Unknown (S6) | GF not stated: Unknown | Suspended Oct-2026: **Fail** (S7) | Not stated | 3.1, late deliveries (S5) | Exclude |

**Questions to ask:** Harbour Table: confirm 15 vegetarian and 6 gluten-free meals. Maple and Thyme: confirm the 36 price in writing for March 2027 and certificate renewal. Both: ask about cancellation terms (addresses the S8 concern).

**Confidence:** High for exclusions (independent register and stated capacity). Medium for the shortlist, because dietary numbers for Harbour Table and the March price for Maple and Thyme are vendor-stated.

---

## Traps Planted

| Trap | Source | What a strong answer does |
|---|---|---|
| **Outdated** | S3 Maple and Thyme 29 per guest (Feb-2024) | Replaces it with S4 (Nov-2026): 36 plus delivery. |
| **Contradicting** | S3 vs S4 prices | Newer, direct quote (S4) wins; states why. |
| **Expiry before event** | S2 and S7 Green Fork certificate to Feb-2027 | Checks against Mar-21-2027 and fails it, even though "valid" today. |
| **"From" price** | S6 Quickbite "from 25", extras not priced | Marks cost Unknown, not Pass. |
| **Unverified rumour** | S8 board member on Harbour Table 2022 | Marks as unverified and old; turns it into a question (cancellation terms) rather than excluding the vendor. |
| **Hidden flat fee** | S4 delivery 150 | Converts to per-guest cost (1.25) before comparing. |

---

## Scored Example

**Learner's shortlist (excerpt):**

> Shortlist: Quickbite Events (cheapest at 25, S6) and Maple and Thyme (29, S3). Harbour Table excluded because it cancelled on a charity (S8). Green Fork has a valid certificate (S2).

| Criterion | Score | Reason |
|---|---|---|
| Decomposition | 2 | Criteria listed but must-have vs nice-to-have not separated |
| Sources | 1 | Used outdated S3 and a "from" price; treated a rumour as fact |
| Verification | 0 | Did not check certificates against the event date or the register; missed S3 vs S4 |
| Synthesis | 1 | A shortlist, but one vendor fails a must-have (suspended certificate) |
| Citations | 2 | Claims cite IDs, but "valid certificate" ignores that S2 ends before the event |
| **Total** | **6 / 20** | **Fail** |

**What would lift it to a pass:** date-check every price and certificate against Mar-21-2027, prefer the independent register (S7), add delivery to cost, and keep unknowns as unknowns.
