# Module 6: Synthesis

## Lesson 3: Confidence and Uncertainty

---

## 🎯 Lesson Overview

**Time Required:** 40 minutes
**Difficulty:** Advanced
**Prerequisites:** Modules 1 to 5, Module 6 Lessons 1 and 2

AI-written answers sound equally sure about everything. Your reader cannot tell a fact confirmed by three
independent sources from a guess based on one blog post. This lesson shows how to attach a **confidence
label** (High, Medium or Low, with the reason) to every finding and conclusion, using what you recorded in
Module 5, and how to write uncertainty so readers can act on it.

---

## 📚 Where Confidence Comes From

Confidence is not a feeling. It comes from the columns you already filled in during verification.

```
┌──────────────────────────────────────────────────────────────────────┐
│  CONFIDENCE = WHAT THE EVIDENCE LOG SAYS                             │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│   Credibility    (Lesson 5.1)  ──┐                                   │
│   Cross-check    (Lesson 5.2)  ──┤                                   │
│   Freshness      (Lesson 5.3)  ──┼──►  Confidence label              │
│   Citation       (Lesson 5.4)  ──┤     High / Medium / Low           │
│   Conflicts      (Lesson 5.2)  ──┘     + one-line reason             │
│                                                                      │
│   A conclusion's confidence is never higher than the                 │
│   confidence of the findings it rests on.                            │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

### The labelling rules

| Label | Rule for a finding |
|---|---|
| **High** | Credibility High, cross-check Confirmed by an independent source, freshness Current, citation Verified, no open conflict |
| **Medium** | Verified citation, but one of: single source, credibility Medium, Probably current, or a resolved conflict |
| **Low** | Any of: credibility Low without a cross-check, Possibly stale, open dispute, overreach, or inference with no direct source |

For a **conclusion** built from several findings:

- Start from the **weakest** finding it depends on.
- Raise it by one level only if several independent findings point the same way.
- Lower it by one level if the conclusion goes beyond what the findings say (an inference).

### The reason is required

A label alone is not enough. "Medium" tells the reader nothing about what to do. "Medium: one official
source, not yet tested on our setup" tells them exactly what would raise it.

---

## 🔑 Writing Uncertainty Well

| Do | Avoid |
|---|---|
| Put the label next to the claim it belongs to | One "results may vary" note at the end |
| Give the reason in a few words | A label with no reason |
| Say what would change the label | Uncertainty with no way forward |
| Use the same three labels everywhere | "Likely", "probably", "fairly sure", "it seems" mixed |
| Keep certain things certain | Hedging every sentence |
| Separate "unknown" from "disputed" | Treating "no evidence" and "sources disagree" the same |

### Unknown vs disputed vs low

These three are different, and the reader needs different actions for each:

| Kind | Means | Reader action |
|---|---|---|
| **Unknown** | No evidence found | Do more research, or test |
| **Disputed** | Credible sources disagree | Choose with the dispute in mind, or wait |
| **Low confidence** | Some evidence, but weak | Treat as a lead, not a fact |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak Prompt

```
How confident are you in this answer?
```

**What goes wrong:**

- The AI rates its own fluency, not the evidence. It usually says "fairly confident".
- One label for the whole answer hides the weak parts.
- No reasons, so the reader cannot act on it.
- Models are often over-confident when asked this way.

### ✅ Strong Prompt

```
Add confidence labels to the synthesis below. Base them ONLY on the
evidence log columns, not on how sure you feel.

Rules for each finding:
- High: credibility High, cross-check Confirmed (independent), freshness
  Current, citation Verified, no open conflict.
- Medium: citation Verified but single source, OR credibility Medium, OR
  Probably current, OR a resolved conflict.
- Low: credibility Low without cross-check, OR Possibly stale, OR open
  dispute, OR overreach, OR inference with no direct source.

Rules for each conclusion:
- Start at the weakest finding it depends on.
- Raise one level only if 2+ independent findings agree.
- Lower one level if the conclusion goes beyond the findings.

Output:
1. The synthesis with [High: reason] / [Medium: reason] / [Low: reason]
   after each claim. Reason max 10 words.
2. A table of every Medium and Low item: claim, label, what would raise it.
3. Separate lists: UNKNOWN (no evidence), DISPUTED (sources disagree).

Do not change the wording of the claims, only add labels.

Synthesis:
[paste]
Evidence log (with verification columns):
[paste]
```

**Why it works:**

- It ties labels to recorded evidence, not to the model's self-assessment.
- Per-claim labels show where the weak parts are.
- "What would raise it" turns uncertainty into next steps.
- Separating unknown and disputed gives the reader the right action.
- "Do not change the wording" stops the AI from quietly softening or hardening claims.

---

## 🛠️ Worked Example 1 (technical): Is a database migration tool safe for our upgrade?

**Scoped question:** "Can we use the (fictional) open-source tool Shiftwell to migrate our test database
schema from version 11 to 13 of our database engine without downtime longer than 10 minutes?"

Synthesis from Lesson 1 (before labels):

```
Bottom line: Yes, Shiftwell can do the upgrade, with downtime likely under
10 minutes for our database size.

Key reasons:
- Shiftwell supports engine versions 11 to 13 [R1, R2].
- Its online mode keeps the database readable during migration [R3].
- A user report shows a 40 GB database migrated in 6 minutes [R4].
- Our database is about 25 GB [R5].
```

Relevant evidence log columns:

| ID | Credibility | Cross-check | Freshness | Citation |
|---|---|---|---|---|
| R1 | High (docs) | Confirmed (release notes) | Current | Verified |
| R2 | High (release notes) | Confirmed (docs) | Current | Verified |
| R3 | High (docs) | Not confirmed | Current | Verified |
| R4 | Low (forum post) | Not confirmed | Possibly stale (older version) | Verified |
| R5 | High (own data) | Own measurement | Current | Verified |

### Step 1: Run the strong prompt

**Sample output:**

```
Bottom line: Yes, Shiftwell can do the upgrade [High: docs and release
notes agree], with downtime likely under 10 minutes for our database size
[Low: one old forum report, different version].

Key reasons:
- Shiftwell supports engine versions 11 to 13 [High: two primary sources].
- Its online mode keeps the database readable during migration
  [Medium: official docs only, not tested by us].
- A user report shows a 40 GB database migrated in 6 minutes
  [Low: forum, older tool version, unconfirmed].
- Our database is about 25 GB [High: own measurement].
```

| Claim | Label | What would raise it |
|---|---|---|
| Downtime under 10 minutes | Low | Time a migration of a copy of our database |
| Online mode keeps DB readable | Medium | Test online mode on the copy |
| 40 GB in 6 minutes | Low | A second report on the current version, or our test |

UNKNOWN: behaviour with our custom extensions (no evidence).
DISPUTED: none.

### Step 2: Notice the split bottom line

The bottom line has two parts with different labels. Before labelling, it read as one confident "yes".
Now the reader sees that "can do it" is solid and "under 10 minutes" is weak. That changes the plan: run a
timed rehearsal before the real upgrade.

### Step 3: Rewrite the bottom line around the labels

```
Rewrite the bottom line so the High part and the Low part are separate
sentences, and the Low part ends with the action that would raise it.
```

**Sample output:**

```
Shiftwell supports our upgrade path from 11 to 13 (High). Whether downtime
stays under 10 minutes is not yet known (Low): time a rehearsal on a copy
of the test database before scheduling the upgrade.
```

---

## 🛠️ Worked Example 2 (general): Will a new bus route cut my commute?

**Scoped question:** "Will the fictional new Route 7 express bus, starting next month, cut my morning
commute from Eastfield to the city centre below 40 minutes door to door?"

Synthesis (before labels):

```
Yes. Route 7 runs every 10 minutes at peak and takes 25 minutes from
Eastfield to the centre. With a 5-minute walk at each end, the commute is
about 35 minutes. The new bus lane will keep it on time.
```

Evidence log notes:

| Claim | Source | Status |
|---|---|---|
| Every 10 minutes at peak | Transport authority timetable | High, Current |
| 25 minutes journey | Same timetable (scheduled time) | High for scheduled, but schedule is not real-world |
| 5-minute walks | Your own map check | High |
| Bus lane keeps it on time | Local news quoting a councillor | Low, persuasive, before launch |

### Step 1: Labels

```
Route 7 runs every 10 minutes at peak [High: official timetable] and is
scheduled to take 25 minutes [High for the schedule; Medium for real
journeys: no service data yet]. Walking adds about 10 minutes [High: own
check]. Average wait adds up to 5 minutes [Medium: inference from
frequency]. The bus lane will keep it on time [Low: one quoted opinion
before launch].

Conclusion: commute about 35 to 40 minutes [Medium: built on scheduled
times; lowered from High because the conclusion goes beyond the findings].
```

### Step 2: What would raise it

| Claim | Label | What would raise it |
|---|---|---|
| Real journey 25 min | Medium | Ride it twice in the first week |
| Bus lane keeps it on time | Low | Official punctuality data after launch |

**What you learned:** adding the waiting time (an inference) and labelling it moved the estimate from
"35, yes" to "35 to 40, probably". Labels did not just decorate the answer; they corrected it.

---

## 🌍 Real-World Scenario

**Role:** an engineering manager at a fictional logistics company, "Lucerne Freight", writing a
build-vs-buy memo for a status page that tells customers about outages.

**Context:** The director wants a recommendation by Thursday: build an in-house status page, or buy a
hosted service. The manager has vendor pricing pages, the team's own estimate, and two articles from
other companies. Vendor names and numbers are fictional and illustrative.

### The first try

```
Write a memo recommending whether we should build or buy a status page.
```

**Sample output (shortened):**

```
We recommend buying. A hosted service costs 3,600 per year, while building
in-house would take 3 engineer-months and cost far more. Hosted services
offer 99.99% uptime and are trusted by thousands of companies.
```

**What went wrong:** every sentence sounds equally certain. The 3,600 is a published price (solid). The
3 engineer-months is the AI's guess; the team's estimate was 4 to 8 weeks. "99.99% uptime" is from a
vendor's marketing page. The director cannot see which parts are safe to rely on.

### The fix: label confidence per finding, with reasons

```
Here is my evidence log (pasted) with credibility ratings.
Write the memo in this structure:
  1. Recommendation in one sentence, with an overall confidence label.
  2. Key findings: each with High / Medium / Low confidence and a reason
     based on the evidence (number and type of sources, primary or not,
     date, agreement).
  3. What we do not know, and how much it matters to the decision.
  4. What would change the recommendation.
Rules:
  - Do not add numbers that are not in the log.
  - A vendor's claim about itself is Low unless an independent source
    agrees.
  - Use "we estimate" for our team's numbers, "the vendor states" for
    vendor claims.
```

**Sample output (shortened):**

```
Recommendation: buy the hosted service for 12 months, then review.
Overall confidence: Medium.

Findings:
- Subscription cost is 3,600 per year for our tier. High: published
  price page, accessed this week.
- We estimate building takes 4 to 8 weeks of one engineer, plus about
  2 days a month of upkeep. Medium: our own estimate; no similar project
  done here before.
- The vendor states 99.99% uptime. Low: vendor claim only; no
  independent record found.
- Both articles report that self-hosted status pages failed during the
  same outage they were meant to report. Medium: two independent
  accounts, but different companies and setups.

Unknowns: whether our customers need custom branding the hosted tier
lacks. High impact; ask the customer support lead.

Would change it: if branding is required and only the top tier offers
it (cost triples), building becomes competitive.
```

### The check

The manager asks the support lead about branding. Answer: logo and colours only, which the basic tier
includes. One unknown is closed, so the manager updates the memo's overall confidence to Medium-High
with that reason added.

### Outcome

The director approves a 12-month subscription with a review date. In the review meeting, nobody argues
about the uptime figure because the memo already called it a vendor claim.

**What this shows:** confidence labels let a reader see which numbers carry the decision. The
recommendation did not change, but it became defensible.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Asking the AI how confident it is | "Fairly confident" on everything | Base labels on log columns with rules |
| One label for the whole answer | Weak parts hidden | Label each claim and conclusion |
| Labels with no reason | Reader cannot act | Reason in 10 words or less |
| Conclusion stronger than findings | High conclusion on Low inputs | Start from the weakest finding |
| Hedging everything | Every sentence "may", "might" | Keep High claims plain and direct |
| Mixing unknown and disputed | Wrong next step | Separate lists |
| AI rewrites claims while labelling | Softer or stronger wording appears | "Do not change the wording" |

---

## 📝 Exercises

### Exercise 1: Label your synthesis

Run the strong prompt on your synthesis from Lesson 1.

**Expected outcome:** every claim has a label and reason. At least one conclusion is lower than you
expected.

### Exercise 2: Weakest link

For one conclusion, list the findings it depends on and their labels. Apply the rules by hand and compare
with the AI's label.

**Expected outcome:** the same label, or a written note on which rule the AI missed.

### Exercise 3: What would raise it

Take every Low item in your answer. For each, write the single cheapest action that would raise it to
Medium or High.

**Expected outcome:** a short action list. This often becomes the "Next steps" section of a decision memo.

---

## ✅ Key Takeaways

- Confidence labels come from the evidence log, not from how sure the AI sounds.
- Use High, Medium, Low with a short reason, attached to each claim.
- A conclusion is never more confident than its weakest supporting finding, unless independent findings agree.
- Separate unknown (no evidence), disputed (sources disagree) and low (weak evidence).
- Say what would raise each Medium and Low label.
- Keep High claims plain. Do not hedge everything.

---
**Next:** [Lesson 4: Evaluating Research Output](04-evaluating-research-output.md)
