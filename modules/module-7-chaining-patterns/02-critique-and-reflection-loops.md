# Module 7: Chaining Patterns

## Lesson 2: Critique and Reflection Loops

---

## 🎯 Lesson Overview

**Time Required:** 45 minutes
**Difficulty:** Advanced
**Prerequisites:** Modules 1 to 6, Module 7 Lesson 1

Asking an AI to check its own work sounds like a free improvement. Sometimes it is: a focused critique
finds uncited claims, overreaching conclusions and missing gaps. Often it is not: the "review" praises the
draft, or makes small wording changes round after round while the real fault stays. This lesson shows how
to build a critique loop that finds real faults, how a **second-reviewer prompt** helps, and how **stop
rules** end the loop before it just repeats.

---

## 📚 Three Kinds of Review

```
┌──────────────────────────────────────────────────────────────────────┐
│  CRITIQUE AND REFLECTION LOOP                                        │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│   Draft ──► Critique ──► Fix list ──► Revise ──► Draft v2            │
│     ▲          │                                     │               │
│     │          ▼                                     ▼               │
│     │    checks against:                       STOP RULE?            │
│     │    - evidence log                        - no High faults      │
│     │    - rubric                              - max rounds reached  │
│     │    - brief                               - no change in score  │
│     │                                          - fault needs new     │
│     │                                            evidence            │
│     └──────────────── no: next round ◄───────────────┘               │
│                       yes: stop, report what is left                 │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

| Kind | Who reviews | Good for | Weak at |
|---|---|---|---|
| **Self-critique** | The same session that wrote the draft | Quick checks: missing citations, format, length | Seeing its own reasoning errors; it tends to agree with itself |
| **Second reviewer** | A fresh session with a different role and only the inputs it needs | Finding claims the evidence does not support, overreach, missing gaps | Needs the evidence log; costs another run |
| **Human review** | You or a colleague | Judgement, context the AI does not have, final sign-off | Time; misses things when tired |

### Why self-critique often fails

A session that wrote a draft has the draft's reasoning in its context. Asked "is this good?", it tends to
find it good, or to make surface changes. Three things make self-critique more useful:

1. **A narrow, checkable task** instead of "improve this": "list every sentence with no source ID".
2. **The evidence, not only the draft.** A critique without the evidence log can check style, not truth.
3. **A required output shape**: a fault table with severity, not a rewritten draft.

### Why a second reviewer helps

A second-reviewer prompt runs in a **fresh session** (or a separate task) and gets only the brief, the
evidence log, the verify report and the draft. It never sees how the draft was written. Give it a
different role ("a sceptical reviewer who must find at least the unsupported claims") and a rubric. It is
not guaranteed to be right, but its faults are not the same faults as the writer's, which is the point.

### When loops help and when they just repeat

| Loops help when | Loops just repeat when |
|---|---|
| The critique checks against the evidence log | The critique has only the draft |
| Each fault has a location and a concrete fix | Faults are vague ("could be clearer") |
| The fix can be made from evidence already in the log | The fix needs new evidence (that is a gather task, not a rewrite) |
| The score or fault count goes down each round | The same faults come back, or new trivial ones appear |
| Severity is labelled, so High faults are fixed first | Every comment is treated as equally important |

### Stop rules

A **stop rule** for a loop works like the stop condition for research: it says when to stop revising.
Use at least two:

- **Done:** no High-severity faults left, and the rubric score is at or above your target.
- **Budget:** a maximum number of rounds (two or three is usually enough).
- **No progress:** the score did not improve, or the fault list did not shrink, since the last round.
- **Wrong step:** a fault needs new evidence. Stop revising and send it back to Gather or Verify.

When the loop stops for any reason except "Done", the remaining faults go into the final output as open
issues, not silently away.

---

## 🔑 Rules for Critique Loops

| Rule | Why |
|---|---|
| Critique against the evidence log and the brief, not the draft alone | Truth needs evidence |
| Ask for faults, not a rewrite | A rewrite hides what changed and why |
| Every fault has location, type, severity and a fix | Faults become actionable and countable |
| Use a second reviewer in a fresh session for anything important | It does not share the writer's blind spots |
| Set a stop rule before the first round | Loops otherwise run on politeness |
| Send evidence gaps back up the chain | Rewording cannot fix missing evidence |
| Keep a short round log | You can see whether the loop is converging |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak Prompt

```
Review your answer above and improve it.
```

**What goes wrong:**

- The AI rewrites the draft in smoother language. Nothing tells you what was wrong.
- It checks against nothing, so an unsupported claim can survive, now better worded.
- Running it again gives another rewrite. There is no point at which it says "done".

### ✅ Strong Prompt (self-critique, narrow)

```
Check the draft below against the evidence log. Do not rewrite it.

Research brief: [PASTE]
Evidence log (verified) and caveat list: [PASTE]
Draft: [PASTE]

Output a fault table: # | Location (quote 5 to 10 words) | Type | Severity | Fix
Types: UNCITED (no row ID), UNSUPPORTED (row does not say it),
OVERREACH (goes further than the rows), CAVEAT-AS-SUPPORT (a caveat row
carries a conclusion), GAP-HIDDEN (a "No evidence" sub-question is not
mentioned), OFF-BRIEF (does not answer the scoped question).
Severity: High (changes the answer or misleads), Medium, Low (wording).
If you find no faults of a type, write "none" for that type.
End with: HIGH=<n> MEDIUM=<n> LOW=<n>
```

### ✅ Strong Prompt (second reviewer, fresh session)

```
You are a sceptical second reviewer. You did not write this draft and
you have no reason to defend it.

Inputs: research brief, verified evidence log, caveat list, draft.
[PASTE ALL FOUR]

1. Score the draft 0 to 4 on: decomposition, sources, verification,
   synthesis, citations. Give one reason per score.
2. For the three most important conclusions in the draft, trace each
   to its row IDs. Quote the row. Say SUPPORTED, PARTLY or NOT.
3. List any fault the writer would be unlikely to see: assumptions not
   in the brief, alternatives not considered, a gap treated as an answer.
4. Fault table as before (Location | Type | Severity | Fix).
5. For each High fault, say: FIX IN DRAFT or NEEDS NEW EVIDENCE.
Do not rewrite the draft.
```

### ✅ Strong Prompt (revise with a stop rule)

```
Revise the draft using only the fault table below. Fix High faults
first, then Medium. Leave Low faults unless the fix is one word.
Do not add facts that are not in the evidence log.
For faults marked NEEDS NEW EVIDENCE, do not fix them: list them under
"Open issues" at the end of the draft.
After revising, add a ROUND LOG line:
ROUND <n>: fixed <ids>, open <ids>, score before <x>/20.
```

**Why they work:**

- Fixed fault types turn "review" into a checklist the AI can apply to the evidence.
- The second reviewer works from inputs, not from the writer's reasoning.
- "Do not rewrite" keeps critique and revision as separate, checkable steps.
- NEEDS NEW EVIDENCE stops the loop from polishing a gap.
- The round log makes progress (or the lack of it) visible, which is what the stop rule needs.

---

## 🛠️ Worked Example 1 (technical): Reviewing a flaky-test root-cause write-up

**Context:** A QA engineer at the fictional Contoso Payments used a research chain to answer: "What are
the likely causes of the intermittent failures in our checkout UI tests, and which should we fix first?"
The evidence log has rows from the team's own CI history summary (pasted as a source pack, no private
data) and from public documentation of the test framework the team uses.

### Round 0: the draft (shortened)

```
The failures are caused by timing issues in the payment iframe [R3].
Fixing the waits will remove the flakiness. Network retries are not a
factor [R7]. Recommend: replace fixed sleeps with explicit waits.
```

### Round 1: self-critique

**Sample output:**

| # | Location | Type | Severity | Fix |
|---|---|---|---|---|
| F1 | "Fixing the waits will remove the flakiness" | OVERREACH | High | R3 shows iframe timing in 6 of 14 failures (illustrative); say "about half" |
| F2 | "Network retries are not a factor [R7]" | UNSUPPORTED | High | R7 says retries were not logged, not that they did not happen |
| F3 | Q3 (test data collisions) | GAP-HIDDEN | Medium | Q3 has "No evidence found"; mention it |

```
HIGH=2 MEDIUM=1 LOW=0
```

The self-critique found real faults because it had the evidence log and fixed types. F2 is the subtle
one: "not logged" had become "not a factor".

### Round 1: revise

**Sample output (shortened):**

```
Iframe timing explains about half of the recorded failures (6 of 14)
[R3]. We cannot say whether network retries contribute: retries were
not logged [R7]. We found no evidence either way on test data
collisions (Q3).
Recommend: replace fixed sleeps with explicit waits for the iframe
first, and turn on retry logging for two weeks.
Open issues: none.
ROUND 1: fixed F1 F2 F3, open none, score before 12/20.
```

### Round 2: second reviewer (fresh session)

**Sample output (shortened):**

```
Scores: decomposition 3, sources 2, verification 3, synthesis 3,
citations 4. Total 15/20.
Trace: "about half" SUPPORTED by R3. "cannot say" SUPPORTED by R7.
Fault the writer may not see:
F4 High: the 14 failures are from one week only [R2]. The draft does
not say so, and one week may not be typical. NEEDS NEW EVIDENCE
(pull a longer CI history).
```

### Stop

The stop rule fires on "Wrong step": F4 needs new evidence. The engineer does not run another rewrite.
She adds F4 as an open issue and sends a task back to Gather: "summarise failures over the last eight
weeks". Two rounds, a 12 to 15 score change, one open issue with a clear next action.

---

## 🛠️ Worked Example 2 (general): Checking a household energy-plan comparison

**Context:** A person compared three fictional electricity plans for their flat, using the providers'
published price sheets as a source pack. The draft recommends Plan B.

### Round 1: self-critique

```
F1 High UNSUPPORTED: "Plan B has no exit fee." Row R6 says "no exit fee
   after 12 months". Fix: add "after 12 months".
F2 Medium GAP-HIDDEN: standing charge for Plan C is "not found" (R9).
   The comparison treats it as zero.
HIGH=1 MEDIUM=1 LOW=0
```

### Round 1: revise

The draft now says "no exit fee after 12 months" and "Plan C's standing charge was not in its price
sheet; the comparison assumes zero, which favours Plan C".

### Round 2: self-critique again

```
F3 Low: "cheaper" could say by how much per year.
F4 Low: sentence 2 is long.
HIGH=0 MEDIUM=0 LOW=2
```

### Stop

The stop rule fires on "Done": no High faults. Round 2 found only wording issues, which is a sign the loop
would now repeat. A round 3 would most likely rephrase sentences without changing the recommendation.

**What you learned:** when a round finds only Low faults, stop. The useful work of the loop is over.

---

## 🌍 Real-World Scenario

**Role:** a sixth-form history teacher at a fictional school, "Ashby Community College".

**Context:** The teacher prepares a one-page source sheet on the causes of a well-documented 19th-century
reform, for a class debate. She uses an AI chain with a source pack of extracts from two textbooks and a
set of published primary documents she already uses in class.

### What went wrong first

She asked the AI to "check and improve" the sheet three times. Each round produced a smoother sheet. After
round three, a student found a quotation attributed to a document that was not in the source pack. The
AI had added it in round two while "improving" a weak paragraph. No round had checked quotes against the
pack; each had only read the sheet.

### The fix: a critique tied to the pack, and a second reviewer

She replaced "check and improve" with a quote audit:

```
Check every quotation in the sheet against the source pack.
For each: quote | pack document ID | found exactly? (YES / CLOSE / NO)
CLOSE = wording differs; show both. NO = not in the pack.
Do not rewrite the sheet.
```

The audit found one NO (the added quote) and two CLOSE (shortened quotes without ellipses). She then ran a
second reviewer in a fresh session:

```
You are a history teacher reviewing a colleague's debate sheet.
Inputs: the pack, the sheet. Find: (1) any cause presented as settled
that the extracts present as debated; (2) any side of the debate with
no extract supporting it. Fault table with severity. Do not rewrite.
```

It found one High fault: the sheet listed economic pressure as "the main cause", while the two textbook
extracts disagreed on that point.

### Stop rule and outcome

Her rule: stop when the quote audit shows all YES and the second reviewer finds no High faults, or after
two rounds. Round 2 met it. The final sheet presented the economic argument as one side of a debate,
with an extract for each side, which made a better debate. (School and materials are fictional.)

**What this shows:** a loop without the sources can add errors as well as remove them. A critique tied to
the source pack, plus a second reviewer with a different lens, found what three polish rounds had
introduced.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| "Review and improve" | Smoother text, same faults, sometimes new ones | Ask for a fault table against the evidence; no rewrite |
| Critique without the evidence log | Only style comments | Always pass the log and caveat list |
| Same session as writer and reviewer for key output | The reviewer agrees with the draft | Run a second reviewer in a fresh session |
| No stop rule | Five rounds of rewording | Set Done, Budget, No-progress and Wrong-step rules first |
| Rewriting around a missing fact | Confident prose over a gap | Mark NEEDS NEW EVIDENCE and send it back to Gather |
| Remaining faults dropped at the end | Reader never learns what is unresolved | List them as open issues in the output |
| Treating every comment as equal | Time spent on commas while a High fault stays | Severity labels; fix High first |

---

## 📝 Exercises

### Exercise 1: Self-critique with fault types

Take a synthesis you wrote in Module 6. Run the narrow self-critique prompt with the evidence log.

**Expected outcome:** a fault table with at least one fault, and HIGH/MEDIUM/LOW counts. If it finds no
faults at all, plant one (delete a citation) and check that it is found.

### Exercise 2: Second reviewer

Run the second-reviewer prompt in a fresh session on the same draft. Compare its faults with Exercise 1.

**Expected outcome:** a list of faults found by only one of the two reviews, and a sentence on why each
was missed by the other.

### Exercise 3: Write a stop rule

Write a stop rule for a review loop at your work, with at least Done, Budget and Wrong-step conditions.
Run the loop until it stops.

**Expected outcome:** a round log of 2 or 3 lines, the rule that fired, and an open issues list (which may
be empty).

---

## ✅ Key Takeaways

- A critique is useful when it checks the draft against the evidence log and returns faults, not a rewrite.
- Self-critique is fine for narrow checks; a second reviewer in a fresh session catches what the writer
  cannot see.
- Label faults by type and severity, and fix High faults first.
- Set stop rules before the first round: Done, Budget, No progress, Wrong step.
- A fault that needs new evidence goes back up the chain. Rewording cannot fix it.
- When a round finds only Low faults, the loop is repeating. Stop.

---
**Next:** [Lesson 3: Research Agents and Orchestration (optional)](03-research-agents-and-orchestration.md)
