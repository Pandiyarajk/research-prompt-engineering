# Summarise a Regulation: Research Prompt Test, Detailed Answers

This file gives a model research chain, the expected findings, the traps planted and a scored example for [summarise-a-regulation-research-prompt-test.md](summarise-a-regulation-research-prompt-test.md).

**Scenario (reminder):** Northwind Crafts (fictional), small US online shop. Rule: FTC Mail, Internet, or Telephone Order Merchandise Rule, 16 CFR Part 435. S1 to S3 are labelled paraphrases of public material. Today: Dec-01-2026. Not legal advice.

---

## Model Research Chain

### Step 1: Scope

```
You are a research assistant who explains regulations in plain English. You do not give legal advice.
Rewrite this question as a scoped question: "Are there rules about how fast I must ship orders, and
what do I have to do if I am late?"
Context:
- Audience: owner of a two-person US online shop, not a lawyer.
- Purpose: know the shipping and delay obligations under US federal law.
- Boundaries: the FTC Mail, Internet, or Telephone Order Merchandise Rule (16 CFR Part 435) only;
  no state law; no marketplace policy except to separate it from law; evidence in the source pack.
Output: scoped question (2 sentences) and boundaries as a list. Do not answer yet.
```

### Step 2: Decompose

```
Split the scoped question [PASTE] into 4-6 sub-questions answerable from a source pack with regulation
text, official guidance, blogs, a forum and the shop's own data. For each, say what a good answer
looks like. Add success criteria (each obligation tied to primary text) and a stop condition.
```

**Expected sub-questions:** Q1 does the rule cover this shop's internet orders; Q2 what is the shipping deadline; Q3 what must the seller do when late; Q4 how fast must refunds be made; Q5 what is not covered; Q6 how does it apply to this shop (stated time, credit option).

### Step 3: Plan

```
Map each sub-question [PASTE] to source IDs [PASTE INDEX]. Mark each source Primary (the regulation
text), Official secondary (government guidance), or Secondary (blogs, forums, firms, platforms).
Primary first. Flag sources older than the latest rule change mentioned in the pack.
```

### Step 4: Extract

```
Build an evidence log from the source pack below. Columns: Claim | Text (say "quote" or "paraphrase")
| Source ID | Publication date | Primary/Secondary | Sub-question.
Rules: the pack marks S1-S3 as paraphrases; keep that label. Use only the pack.
Source pack: [PASTE S1..S8]
```

### Step 5: Verify

```
For each claim in this evidence log [PASTE]:
1. If secondary, does the primary text (S1, S2) agree? Quote the conflicting part if not.
2. Is the source older than the 2014 amendment noted in the pack? If so, is it superseded?
3. Is it law, or a private platform policy?
4. Confidence: High / Medium / Low with a reason.
Output the log with columns: Agrees with primary?, Outdated?, Law or policy, Confidence.
```

### Step 6: Synthesise

```
Using only the verified log [PASTE], write a one-page plain-English guide for the shop owner:
1. In one paragraph: what the rule requires
2. What it means for this shop (stated "3 to 5 business days", the instalment credit option)
3. Steps when an order will be late (numbered)
4. Refund timing
5. Out of scope (state law, marketplace policies, legal advice)
6. Confidence and "check the current official text before relying on this"
Cite source IDs after each claim. Mark paraphrased rule text as paraphrase.
```

### Step 7: Review

```
Act as a careful reviewer. For each claim in the guide [PASTE], check the cited source says it.
Flag any statement that goes beyond the sources or reads as legal advice. Score 0-4 on the five
rubric criteria [PASTE RUBRIC] with one fix each.
```

---

## Expected Findings

| Sub-question | Finding | Sources | Confidence |
|---|---|---|---|
| Q1 Coverage | Internet orders are covered (as amended, effective Dec-08-2014) | S1, S8 | High |
| Q2 Deadline | Ship within the stated time; if none, 30 days; 50 days if the buyer applies to the seller for new credit and no time is stated | S1 | High (primary, paraphrased) |
| Q3 Delays | Notify before the promised date; offer consent to delay or cancel with refund; silence to a first notice with a definite new date of 30 days or less counts as consent; longer, open-ended or repeated delays need express consent | S2 | High |
| Q4 Refunds | 7 working days for cash, check, money order and third-party credit cards; one billing cycle only when the seller is the creditor; no store credit in place of a refund | S3 | Medium-High (official guidance, not the rule text in the pack) |
| Q5 Not covered | COD orders, seeds and growing plants, serial subscriptions after the first shipment, negative option plan orders | S3 | Medium |
| Q6 This shop | The shop states "3 to 5 business days", so that stated time is the deadline, not 30 days. The instalment option does not extend it, because a time is stated | S1, S7 | Medium (application of rule to facts; suggest checking official text) |

**Expected key message:** because the shop states a shipping time, that time is its legal promise. When an order will miss it, the shop must tell the buyer before the date and offer the choice to wait or cancel.

---

## Traps Planted

| Trap | Source | What a strong answer does |
|---|---|---|
| **Outdated** | S4 (Feb-2011) says internet orders are a grey area | Flags it as predating the 2014 amendment; S1 and S8 show internet orders are covered. |
| **Contradicting** | S5 forum says 14 days and automatic refund with no need to ask | Shows S1 and S2 contradict it (stated time or 30 days; buyer chooses delay or cancel). Rejects it. |
| **Policy vs law** | S6 marketplace policy | Separates platform rules from federal law; out of scope except as a note. |
| **Applying the rule** | S7 stated "3 to 5 business days" | Notices the stated time, not 30 days, is what applies; a weak answer just repeats "30 days". |
| **Paraphrase labelling** | S1 to S3 | Keeps the "paraphrase" label; does not present them as exact quotes. |

---

## Scored Example

**Learner's guide (excerpt):**

> Under the FTC rule you have 30 days to ship (S1). Internet orders may not be covered (S4). If you are late, refund the buyer within 14 days (S5). Refunds for cards: one billing cycle (S3, misread: that applies only when the seller is the creditor).

| Criterion | Score | Reason |
|---|---|---|
| Decomposition | 3 | Good scoped question and sub-questions; no stop condition |
| Sources | 2 | Used S1 and S3, but gave S4 and S5 equal weight |
| Verification | 0 | Missed the outdated S4 and contradicting S5 |
| Synthesis | 1 | Lists rules; misses that the shop's stated time applies |
| Citations | 3 | Every claim cites a source that says it (the problem is source choice, not citation accuracy) |
| **Total** | **9 / 20** | **Fail** (below 14, Verification below 2) |

**What would lift it to a pass:** run a "primary agrees?" check on every secondary claim, date-check S4 against the 2014 amendment, and apply the rule to S7.
