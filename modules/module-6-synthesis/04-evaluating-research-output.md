# Module 6: Synthesis

## Lesson 4: Evaluating Research Output

---

## 🎯 Lesson Overview

**Time Required:** 45 minutes
**Difficulty:** Advanced
**Prerequisites:** Modules 1 to 5, Module 6 Lessons 1 to 3

How good was that research? "It reads well" is not an answer: fluent text is exactly what AI is best at.
This lesson gives you a **scoring rubric** with five criteria (decomposition, sources, verification,
synthesis, citations), each scored 0 to 4. You can use it on your own work, on a colleague's, or on a
report an AI produced in one go. A low score tells you which step of the research chain to go back to.

---

## 📚 Why a Rubric?

A rubric turns "is this good?" into five smaller questions with clear answers. It helps you:

- Review AI research output consistently, not by how polished it reads.
- Find the weakest step, so you fix the cause and not the symptom.
- Compare two versions of the same research (before and after a fix).
- Give feedback to others in a shared language.

```
┌──────────────────────────────────────────────────────────────────────┐
│  THE RUBRIC MAPS TO THE RESEARCH CHAIN                               │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  Scope -> Decompose -> Plan -> Gather -> Extract -> Verify -> Synth  │
│  └───────┬────────┘   └──────┬───────┘             │          │      │
│          ▼                   ▼                     ▼          ▼      │
│   1 DECOMPOSITION      2 SOURCES          3 VERIFICATION  4 SYNTHESIS│
│                                                                      │
│                     5 CITATIONS (runs through every step)            │
│                                                                      │
│   Each criterion 0-4.  Total out of 20.                              │
│   Low score ──► go back to that step, not just rewrite the text.     │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

---

## 🔑 The Rubric

Score each criterion from 0 to 4. Use the descriptions; pick the level that fits best. When between two
levels, pick the lower one.

### 1. Decomposition (Module 2)

Did the research break the question down well?

| Score | Description |
|---|---|
| 0 | No scoped question; the vague ask was researched as is |
| 1 | Question restated, but no sub-questions or boundaries |
| 2 | Some sub-questions, but gaps or overlaps; boundaries (time, region, depth) partly stated |
| 3 | Scoped question with audience, purpose and boundaries; sub-questions cover it with minor gaps |
| 4 | Scoped question complete; sub-questions cover it without overlap; success criteria and stop condition stated |

### 2. Sources (Modules 3 and 4)

Were the right sources found and recorded?

| Score | Description |
|---|---|
| 0 | No sources, or AI memory only |
| 1 | A few sources, mostly secondary or low credibility; not recorded in a log |
| 2 | Mix of sources, some primary; evidence log exists but incomplete (missing dates or URLs) |
| 3 | Primary sources for key claims; evidence log complete; most sub-questions have a source |
| 4 | Primary sources for every key claim; varied source types; every sub-question covered or marked as a gap |

### 3. Verification (Module 5)

Were the findings checked?

| Score | Description |
|---|---|
| 0 | No verification |
| 1 | Some checks, unrecorded; credibility not rated |
| 2 | Credibility rated; some cross-checks; dates or contradictions not handled |
| 3 | Credibility, cross-checks and dates recorded for key claims; contradictions triaged |
| 4 | All of 3, plus independence checked, "as of" dates on time-sensitive facts, and a caveat list |

### 4. Synthesis (Module 6)

Does the output answer the question?

| Score | Description |
|---|---|
| 0 | No answer; list of facts or source-by-source summary |
| 1 | An answer, but not supported by the findings shown, or buried |
| 2 | Answer stated and partly supported; mostly summary; no confidence labels |
| 3 | Bottom line first; reasons combine findings; conditions stated; some confidence labels |
| 4 | All of 3, plus confidence labels with reasons on every claim, unknowns and disputes separated, success criteria checked |

### 5. Citations (all steps)

Can a reader trace every claim back to a real source?

| Score | Description |
|---|---|
| 0 | No citations, or citations that do not exist |
| 1 | Some citations; at least one fake, mismatched or unsupported |
| 2 | Citations real but vague (site name only), or key claims uncited |
| 3 | Every key claim cited with source and URL; spot checks pass |
| 4 | Every claim traceable to a log row with quote; all key citations verified in four steps |

### Reading the total

| Total | Meaning |
|---|---|
| 17 to 20 | Ready to share or act on |
| 12 to 16 | Usable with care; fix the lowest criterion first |
| 7 to 11 | Draft quality; go back to the weakest step |
| 0 to 6 | Start the research chain again |

**One hard rule:** if **Citations** scores 0 or 1, the output is not ready to share, whatever the total.
One fake citation is enough to lose a reader's trust in the whole piece.

These bands are a suggested starting point, not a standard. Adjust them for your team.

The course evaluation tests use this same rubric with a stricter pass mark (14 of 20, no criterion at 0,
Verification and Citations at 2 or more). See [Evaluation tests](../../exercises/evaluation-areas/README.md).

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak Prompt

```
Rate this research report out of 10.
```

**What goes wrong:**

- No criteria, so the AI rates writing quality.
- AI raters tend to be generous, especially with text from the same kind of model.
- A single number gives no direction for fixing it.
- It cannot judge verification or citations it cannot see.

### ✅ Strong Prompt

```
You are a strict reviewer. Score the research below with this rubric.
For each criterion:
- give a score 0 to 4 using the level descriptions exactly,
- quote or point to the evidence for the score (a section, a row ID),
- if the evidence for a higher level is missing, give the lower level,
- if you cannot see the material needed (for example no evidence log),
  score it 0 and say "not provided".

[paste the rubric tables]

Rules:
- Do not score how well it is written.
- Do not assume checks happened if they are not shown.
- For Citations, check up to 5 citations against the source text I give.
  Report each as Verified / Quote mismatch / Overreach / Not found /
  Not checked.

Output:
| Criterion | Score | Evidence | Fix (one line) |
Total: N / 20
Hard rule check: Citations score is ___ (block if 0 or 1).
Top fix: the single change that would raise the total most, and which
step of the research chain it belongs to.

Research to score:
[scoped question, research plan, evidence log, synthesis or memo]
Source texts for citation spot checks:
[paste]
```

**Why it works:**

- The rubric levels replace "how good does it feel".
- "Strict reviewer" and "pick the lower level" counter the generous-rater habit.
- "Not provided = 0" rewards research that shows its work.
- Asking for evidence per score lets you disagree with specific points.
- "Top fix" points back to a step of the chain, not to a rewrite.

**Important:** the AI's score is a first pass. You confirm it, especially Citations, where it may only
check what you pasted.

---

## 🛠️ Worked Example 1 (technical): Scoring a one-shot AI report

**Scenario:** A developer on the web team of a fictional retailer, "Contoso Retail", asked an AI with web
search: "Research whether we should switch our end-to-end tests from our current browser automation
tool to a newer one, and write a report." The team has 400 UI tests, runs them in CI on every pull
request, and the suite takes 50 minutes (illustrative). The AI produced a 2-page report in one go. No
scoped question, no evidence log, 6 links at the end. The tech lead must decide whether the report is
good enough to take to planning.

### Step 1: Run the strict reviewer prompt

The tech lead pastes the report and the text of 3 of the linked pages:

```
You are a strict reviewer. Score this research report with the rubric
below: Decomposition, Sources, Verification, Synthesis, Citations, 0 to 4
each. When between two levels, pick the lower.
For each criterion give: score | evidence (quote the report) | the one fix
that would raise it most.
Then check every factual claim that cites one of the 3 pasted pages:
Verified, Overreach, Quote mismatch or Not on page.
Apply the hard rule: Citations below 2 means "do not use for a decision".
End with the single most important fix and the module it belongs to.
[rubric]
[report]
[3 pages]
```

**Sample output:**

| Criterion | Score | Evidence | Fix |
|---|---|---|---|
| Decomposition | 1 | "Tool Y is better for modern teams"; no mention of our 400 tests, CI or browsers | Scope: suite size, browsers, CI time, migration effort |
| Sources | 2 | 6 links: 2 official docs, 3 blogs, 1 vendor page; no dates | Build an evidence log with dates |
| Verification | 0 | No credibility, cross-checks or dates shown | Run Module 5 on the key claims |
| Synthesis | 2 | Recommends Y in the last paragraph; mostly feature lists | Bottom line first, labels |
| Citations | 1 | 3 checked: 1 Verified, 1 Overreach, 1 Quote mismatch (the "3x faster" figure is not on the page) | Four-step check on all |

```
Total: 6 / 20. Hard rule: Citations 1, do not use for a decision.
Top fix: Decomposition (Module 2). Without our suite size and CI time,
"faster" and "easier" cannot be judged.
```

### Step 2: Agree or disagree

Do not accept the reviewer's scores blindly. The tech lead checks the two failed citations:

```
For the claim "Tool Y runs tests 3x faster", show me the exact sentence on
page 2 that you compared it to. For the Overreach, quote the report line
and the page line side by side.
```

```
Quote mismatch: page 2 says "parallel runs finished in about a third of
the time in our sample project". It is one sample project, not a general
3x. Overreach: the report says "Tool Y supports all browsers"; page 1
lists three browser engines and says mobile browsers are experimental.
```

He opens page 2 himself and confirms. He agrees with the scores.

### Step 3: Re-run the chain, then re-score

The developer scopes the question ("for our 400 tests and 50-minute CI, would switching cut CI time by
at least 30% within one quarter's effort?"), decomposes it, builds an evidence log, runs a one-day
trial on 20 tests, verifies the claims and writes a decision memo. The tech lead re-runs the same
reviewer prompt:

| Criterion | Before | After |
|---|---|---|
| Decomposition | 1 | 4 |
| Sources | 2 | 3 |
| Verification | 0 | 3 |
| Synthesis | 2 | 3 |
| Citations | 1 | 4 |
| **Total** | **6** | **17** |

**What you learned:** the one-shot report read well and scored 6. Most of the gain came from steps
before the writing, plus one small trial on the team's own tests. The rubric showed where to go back.

---

## 🛠️ Worked Example 2 (general): Scoring a student's AI-assisted essay plan

**Scenario:** A student used an AI to research "Did the printing press cause the spread of literacy in
Europe?" for an essay. They hand in a research plan, an evidence log of 12 rows and a 1-page synthesis.

### Step 1: Score with the rubric (teacher, with AI first pass)

| Criterion | Score | Evidence | Fix |
|---|---|---|---|
| Decomposition | 3 | Scoped to 1450 to 1600, Western Europe; 4 sub-questions; no stop condition | Add a stop condition |
| Sources | 3 | Two academic histories, an encyclopedia, a museum page; log complete | Add one primary source (a period document) |
| Verification | 2 | Credibility rated; no cross-checks; one date conflict not addressed | Cross-check the key literacy claim |
| Synthesis | 3 | Clear bottom line ("helped but did not cause alone"); combines findings; few labels | Label the causal claim |
| Citations | 4 | All 12 rows have quotes; spot checks pass | (none) |

Total: 15 / 20. Hard rule: passes.
Top fix: verification (Module 5): the causal claim rests on one source.

### Step 2: Use the score as feedback

The teacher's note to the student, built from the table:

```
Strong citations and a clear answer. Your main claim, that the press helped
but did not cause the rise in literacy, rests on one history book. Find one
independent source that supports or challenges it, and resolve the date
conflict in rows 4 and 9. Then add a confidence label to the main claim.
```

**What you learned:** the rubric works outside software, and it turns a score into specific, kind,
actionable feedback.

---

## 📚 Using the Rubric in Your Workflow

| When | How |
|---|---|
| Before sharing your own research | Self-score; fix anything below 3 that the answer depends on |
| Reviewing a colleague's research | Score separately, then compare scores and talk about the gaps |
| Checking a one-shot AI report | Expect low Decomposition and Verification; use it as a starting point only |
| Improving your prompts over time | Track scores per project; see which criterion stays low |

### Self-scoring prompt (short)

```
Score my research with the attached rubric, as a strict reviewer.
For any criterion below 3, name the module and lesson of the course that
covers the fix.
```

---

## 🌍 Real-World Scenario

**Role:** a freelance designer choosing a personal health insurance plan for the coming year.

**Context:** The designer has three plans from fictional insurers (Contoso Health, Litware Care and
Proseware Mutual) and asked an AI to research "which plan is best for me". The AI returned a
confident, one-page report. Before acting on it, the designer scores it with the rubric. Plan names and
amounts are fictional and illustrative.

### The first output

The report says: "Litware Care Silver is best. It has the lowest premium, covers physiotherapy and has
a 98% claim approval rate." It ends with four links.

### Scoring it

```
You are a strict reviewer. Score this research report with the rubric
below (Decomposition, Sources, Verification, Synthesis, Citations, 0-4
each). For each criterion give: score, evidence from the report, and the
one fix that would raise it most. Apply the hard rule: if Citations is
below 2, the report must not be used for a decision.
I have also pasted the text of the 4 linked pages. Check every factual
claim in the report against them and list any claim not found.
[rubric]
[report]
[4 pages]
```

**Sample output (shortened):**

| Criterion | Score | Evidence | Fix |
|---|---|---|---|
| Decomposition | 1 | "Best" undefined; no use of my situation (physio twice a month, one regular prescription) | Scope by my expected yearly use |
| Sources | 2 | 2 insurer pages, 1 comparison site, 1 forum | Add each plan's full policy wording |
| Verification | 1 | "98% approval" not cross-checked | Find the source of that figure |
| Synthesis | 1 | Compares premiums only | Total yearly cost: premium plus out-of-pocket |
| Citations | 1 | "98%" not on any linked page; physio cover is on the page but limited to 6 sessions | Fix both claims |

Total: 6 / 20. Hard rule: Citations 1, do not use.

**What went wrong:** the lowest premium hid the real cost. The approval rate had no source at all.

### Re-running the chain

The designer scopes the question ("lowest total yearly cost for my expected use, with physiotherapy
twice a month"), pastes the three policy wordings and asks:

```
For each plan, calculate my expected yearly cost: premium + deductible
used + co-pays for 24 physiotherapy sessions + 12 prescription fills.
Quote the policy line for every number. Where a limit applies (for
example a session cap), show what I pay after the cap.
```

| Plan | Premium | Physio after limits | Other costs | Total (illustrative) |
|---|---|---|---|---|
| Contoso Health | 2,400 | 24 x 15 = 360 | 240 | 3,000 |
| Litware Care | 1,900 | 6 covered, 18 x 60 = 1,080 | 300 | 3,280 |
| Proseware Mutual | 2,700 | 24 x 10 = 240 | 120 | 3,060 |

### Re-scoring

| Criterion | Before | After |
|---|---|---|
| Decomposition | 1 | 4 |
| Sources | 2 | 4 |
| Verification | 1 | 3 |
| Synthesis | 1 | 3 |
| Citations | 1 | 4 |
| **Total** | **6** | **18** |

### Outcome

The designer picks Contoso Health, not the cheapest premium. The difference to Proseware is small, so
the memo notes: "re-check if physio drops below monthly". The 98% figure was dropped; it could not be
traced.

**What this shows:** a fluent report can score 6 out of 20. Scoring before acting caught a
missing scope and an untraceable number that would have cost money.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Scoring the writing | Polished reports score high | Score only the five criteria |
| Accepting the AI's score as final | Generous scores, unchecked citations | Confirm the scores, especially Citations |
| Giving credit for unseen work | "They probably verified it" | Not shown = 0 |
| Fixing the text, not the step | Rewrites do not raise Verification | Go back to the chain step the fix belongs to |
| Ignoring the hard rule | 15/20 shared with a fake citation | Citations 0 or 1 blocks sharing |
| Averaging between levels | Lots of 2.5 scores | Pick the lower level |

---

## 📝 Exercises

### Exercise 1: Score a one-shot report

Ask an AI with web search to research a question you know well, in one prompt. Score the result with the
strict reviewer prompt, then check its Citations score yourself.

**Expected outcome:** a scored table. Most one-shot reports score low on Decomposition and Verification.

### Exercise 2: Score your own course project

Score the research you built through this course (scoped question, plan, evidence log, verified log,
synthesis or memo).

**Expected outcome:** a total out of 20 and one top fix linked to a module.

### Exercise 3: Calibrate with a partner

Score the same piece of research separately with a colleague. Compare.

**Expected outcome:** scores within 1 point on most criteria. Where you differ by 2 or more, agree on
what the level description means and write it down for your team.

---

## ✅ Key Takeaways

- Score research on five criteria, 0 to 4 each: decomposition, sources, verification, synthesis, citations.
- Each criterion maps to a step of the research chain; a low score sends you back to that step.
- If Citations is 0 or 1, do not share, whatever the total.
- Use a strict-reviewer prompt with the level descriptions; not shown means 0.
- Confirm the AI's scores yourself, especially citations.
- Use the rubric for self-review, peer review and feedback, in any field.

---
**Next:** [Module 7: Chaining Patterns](../module-7-chaining-patterns/README.md)

This completes the core research chain. Test yourself with the [Module 6 MCQ](../../mcq/module6.md) and the
[evaluation tests](../../exercises/evaluation-areas/README.md) before moving on.
