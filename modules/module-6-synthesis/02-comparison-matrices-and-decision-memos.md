# Module 6: Synthesis

## Lesson 2: Comparison Matrices and Decision Memos

---

## 🎯 Lesson Overview

**Time Required:** 45 minutes
**Difficulty:** Advanced
**Prerequisites:** Modules 1 to 5, Module 6 Lesson 1

Many research questions are choices: tool A or tool B, this plan or that one. For choices, the best
synthesis is often a **comparison matrix** (options against criteria) followed by a short **decision
memo**. This lesson shows how to build both from your verified evidence log, so every cell can be traced
back to a source.

---

## 📚 The Matrix and the Memo

```
┌──────────────────────────────────────────────────────────────────────┐
│  FROM EVIDENCE LOG TO DECISION                                       │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  Evidence log         Comparison matrix          Decision memo       │
│  ┌──────────┐         ┌──────┬─────┬─────┐       ┌───────────────┐   │
│  │ R1 ...   │         │      │ Opt │ Opt │       │ Decision      │   │
│  │ R2 ...   │  ────►  │ Crit │  A  │  B  │ ────► │ Why           │   │
│  │ R3 ...   │         ├──────┼─────┼─────┤       │ Trade-offs    │   │
│  │ ...      │         │ C1   │ R2  │ R5  │       │ Risks         │   │
│  └──────────┘         │ C2   │ R1  │ ??  │       │ Next steps    │   │
│                       └──────┴─────┴─────┘       └───────────────┘   │
│                       every cell has a row ID    one page            │
│                       or "no evidence"                               │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

The **matrix** makes the comparison fair and visible: same criteria for every option, gaps shown as gaps.

The **memo** makes the decision: it says what to do and why, for a reader who will not read the matrix
in detail.

### Criteria come first

Set the criteria **before** you fill the matrix, from the scoped question and success criteria (Module 2).
If you pick criteria after seeing the evidence, it is easy (for you and for the AI) to choose the ones
that favour an option you already like.

Good criteria are:

| Property | Bad example | Good example |
|---|---|---|
| Tied to the question | "Popularity" | "Supports our CI system" |
| Checkable | "Easy to use" | "Setup steps in official docs under one page" |
| Weighted | All equal by default | Must-have vs nice-to-have |
| Independent | "Cost" and "price" | "Licence cost" and "running cost" |

### Must-haves and weights

Split criteria into:

- **Must-have:** an option that fails is out, whatever its other scores.
- **Weighted:** scored and weighted, for example 1 to 3 points of weight.

---

## 🔑 Matrix Cell Rules

| Rule | Why |
|---|---|
| Every cell has a value and a row ID | Traceable to the evidence |
| "No evidence" is a valid value | A gap is information; do not guess |
| Caveat rows are marked in the cell | The reader sees weak support |
| Use the same scale in a row | Compare like with like |
| Scores, if any, come with the reason | "3: confirmed by docs and own test" |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak Prompt

```
Compare option A and option B and tell me which is better.
```

**What goes wrong:**

- The AI picks its own criteria, often generic ones (performance, community, ease of use).
- Cells are filled from memory, not the evidence log.
- Gaps are filled with plausible guesses.
- "Better" with no context gives a hedge: "it depends on your needs".

### ✅ Strong Prompt (matrix)

```
Build a comparison matrix from the evidence log only.

Options: <A, B, C>
Criteria (fixed, do not add or remove):
Must-have:
- <M1>
- <M2>
Weighted (weight 1 to 3):
- <C1> (weight 3)
- <C2> (weight 2)
- <C3> (weight 1)

For each cell:
- write the finding in up to 10 words,
- give the row ID(s),
- score 0 to 3 for weighted criteria (0 = fails, 3 = strong, confirmed),
  or PASS / FAIL / UNKNOWN for must-haves,
- if no row covers the cell, write "No evidence" and score nothing.
- if the only support is a caveat row, add "(caveat)".

Then:
1. Remove any option that FAILs a must-have and say why.
2. Compute the weighted total for the rest, showing the sum.
3. List every "No evidence" cell and whether it could change the result.

Do not recommend yet.

Evidence log:
[log]
Caveat list:
[rows]
```

### ✅ Strong Prompt (memo)

```
Write a one-page decision memo from the matrix below.

Reader: <who decides, what they care about>
Decision needed by: <date>

Structure:
1. Decision: one sentence, the recommended option.
2. Why: 3 bullets, each linked to matrix rows.
3. Trade-offs: what we give up by not choosing the runner-up.
4. Risks and unknowns: from "No evidence" cells and caveats, with
   confidence labels.
5. Next steps: 2 to 4 actions with owners (roles, not names) and dates.

Rules: no facts that are not in the matrix. Max 300 words.
If the weighted totals are within 10% of each other, say the decision is
close and name the one criterion that would decide it.

Matrix:
[paste]
```

**Why they work:**

- Fixed criteria stop the AI from choosing ones that suit a favourite.
- "No evidence" makes gaps visible instead of filled.
- Must-haves remove options before scoring, which is how real decisions work.
- Splitting matrix and memo into two steps lets you check the matrix before the memo is written.
- The "close decision" rule stops a 21 vs 20 total from being presented as a clear win.

---

## 🛠️ Worked Example 1 (technical): Choosing an API load-testing tool

**Scoped question:** "Which open-source load-testing tool should our QA team adopt for REST API tests,
given that we write tests in a general-purpose scripting language, run CI on Linux containers, and need
reports a manager can read?"

Options (fictional names): **Surge**, **Volley**, **Pulsebench**.

Criteria set before research:

| Type | Criterion | Weight |
|---|---|---|
| Must-have | Runs headless in a Linux container | |
| Must-have | Open-source licence | |
| Weighted | Tests written in a language the team knows | 3 |
| Weighted | Readable HTML or summary report | 2 |
| Weighted | Active maintenance (release in last 12 months) | 2 |
| Weighted | CI integration documented | 1 |

### Step 1: Matrix prompt

**Sample output (shortened):**

| Criterion | Surge | Volley | Pulsebench |
|---|---|---|---|
| M: Linux container | PASS [R2] | PASS [R6] | PASS [R10] |
| M: Open-source | PASS [R1] | PASS [R5] | FAIL: core open, reports paid [R11] |
| C1 Language (x3) | 3: team's language [R3] | 1: own DSL [R7] | n/a |
| C2 Report (x2) | 2: HTML report via plugin [R4] | 3: built-in HTML [R8] | n/a |
| C3 Maintenance (x2) | 3: release Oct-2026 [R1] | 2: release Feb-2026 [R5] | n/a |
| C4 CI docs (x1) | No evidence | 3: CI guide [R9] | n/a |

Removed: Pulsebench, fails "open-source" because readable reports need a paid tier [R11].

Totals: Surge = 9 + 4 + 6 + 0 = 19. Volley = 3 + 6 + 4 + 3 = 16.

No evidence: Surge CI docs. Could change result? Max +3 for Surge, cannot make Volley win.

### Step 2: Check the matrix before the memo

Open the two cells that decide the result (C1 for both tools). Confirm R3 and R7 say what the cells say.
Also check the removal: does R11 really say reports need the paid tier? This is the most consequential
cell, so it deserves a human look.

### Step 3: Memo prompt

**Sample output:**

```
DECISION: Adopt Surge for REST API load tests.

WHY
- Tests are written in the language the team already uses [C1], so there
  is no new syntax to learn.
- Actively maintained, last release Oct-2026 [C3].
- Produces an HTML report through a plugin that managers can read [C2].

TRADE-OFFS
- Volley has a better built-in report and a CI guide. We accept a plugin
  for reports and writing our own CI step.

RISKS AND UNKNOWNS
- CI integration is not documented for Surge [No evidence]. Confidence that
  it works in our pipeline: Medium (it runs in containers [R2]).
- The report plugin is third-party; if it stops being maintained, reports
  need work. Confidence: Medium.

NEXT STEPS
- QA lead: 2-day pilot in CI, by end of next sprint.
- Automation engineer: confirm the report plugin works with our version.
- Revisit if the pilot needs more than 2 days of CI setup.
```

---

## 🛠️ Worked Example 2 (general): Choosing a city for a 3-day team offsite

**Scoped question:** "For a team of 12 at the fictional Northwind Logistics, which of three cities
(Harbourton, Ashby, Lakemere) should host a 3-day offsite in May, with a budget per person and travel
under 4 hours for everyone?"

Criteria set before research:

| Type | Criterion | Weight |
|---|---|---|
| Must-have | Travel under 4 hours for all 12 | |
| Must-have | Venue for 12 available in May | |
| Weighted | Total cost per person within budget | 3 |
| Weighted | Accessibility of venue | 2 |
| Weighted | Things to do in the evening | 1 |

### Step 1: Matrix

**Sample output:**

| Criterion | Harbourton | Ashby | Lakemere |
|---|---|---|---|
| M: Travel < 4 h | PASS [R1] | PASS [R4] | FAIL: 5 h for 3 people [R7] |
| M: Venue in May | PASS [R2] | UNKNOWN: venue has not replied [no evidence] | n/a |
| Cost (x3) | 2: slightly over budget [R3] | 3: within budget [R5] | n/a |
| Access (x2) | 3: step-free, lift [R2] | No evidence | n/a |
| Evening (x1) | 3: many options [R3] | 2: few options [R6] | n/a |

### Step 2: The memo with an UNKNOWN must-have

Ashby scores well but has an UNKNOWN must-have. Ask the memo prompt to handle it:

**Sample output (shortened):**

```
DECISION: Provisionally book Harbourton. Switch to Ashby only if its
venue confirms May availability AND step-free access by Friday.

WHY
- Harbourton passes every must-have and has confirmed step-free access.
- Ashby is cheaper, but we cannot confirm the venue or accessibility yet.

TRADE-OFFS
- Harbourton costs slightly more per person [Cost].

NEXT STEPS
- Organiser: hold Harbourton venue (free cancellation) today.
- Organiser: chase Ashby venue for availability and access, by Friday.
```

**What you learned:** a matrix makes an unknown must-have obvious. The memo turns it into a dated action
instead of a guess.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Choosing criteria after the evidence | The favourite wins every row | Fix criteria from the scoped question first |
| Letting the AI pick criteria | Generic rows like "community" | Give the criteria list and forbid changes |
| Filling gaps with guesses | No "No evidence" cells at all | Make "No evidence" a required value |
| Ignoring must-haves | An option that fails a must-have still wins on points | Remove fails before scoring |
| Calling close totals a clear win | 19 vs 18 presented as decisive | Add the 10% "close decision" rule |
| Writing the memo before checking the matrix | Memo confidently built on a wrong cell | Check deciding cells by hand first |
| Long memo | Three pages nobody reads | One page, 300 words, decision first |

---

## 📝 Exercises

### Exercise 1: Criteria first

For a choice in your own work, write 2 must-haves and 3 weighted criteria before you look at any evidence.

**Expected outcome:** a criteria table with weights, each criterion checkable.

### Exercise 2: Build the matrix

Run the matrix prompt with your evidence log.

**Expected outcome:** a matrix with row IDs in every filled cell, at least one "No evidence" cell, and a
note on whether the gaps could change the result.

### Exercise 3: Write the memo

Run the memo prompt. Then give it to someone who did not do the research and ask them what the decision
is and what is risky.

**Expected outcome:** they can state the decision and at least one risk within a minute of reading.

---

## ✅ Key Takeaways

- For choices, synthesise as a comparison matrix, then a decision memo.
- Fix the criteria (must-haves and weights) before you look at the evidence.
- Every cell has a row ID or "No evidence". Never fill gaps with guesses.
- Remove options that fail a must-have before scoring.
- Check the cells that decide the result by hand before writing the memo.
- The memo is one page: decision, why, trade-offs, risks, next steps.

---
**Next:** [Lesson 3: Confidence and Uncertainty](03-confidence-and-uncertainty.md)
