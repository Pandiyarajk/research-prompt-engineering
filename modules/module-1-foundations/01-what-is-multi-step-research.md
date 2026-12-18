# Module 1: Foundations

## Lesson 1: What Is Multi-Step Research?

---

## 🎯 Lesson Overview

**Time Required:** 35 minutes
**Difficulty:** Beginner
**Prerequisites:** None

Most people ask an AI one big question and accept one big answer. That works for simple facts. It fails for real research, where the answer depends on scope, sources and checking. This lesson shows the difference between a single prompt and a research chain, and why the chain gives you answers you can trust and defend.

---

## 📚 Single Prompt vs Research Chain

A **single prompt** asks the AI to do everything at once: understand the question, decide what matters, find facts, judge them and write a conclusion. You see only the final text. You cannot tell which part went wrong when the answer is weak.

A **research chain** is a sequence of prompts where each step's output feeds the next. Each step does one job. You can read, fix and approve each output before it moves on.

```
┌──────────────────────────────────────────────────────────────────┐
│  SINGLE PROMPT                                                   │
│                                                                  │
│   "Tell me everything about X"  ─────────►  One long answer      │
│                                             (no sources shown,   │
│                                              no way to check     │
│                                              which step failed)  │
│                                                                  │
├──────────────────────────────────────────────────────────────────┤
│  RESEARCH CHAIN                                                  │
│                                                                  │
│   Scope ─► Decompose ─► Plan ─► Gather ─► Extract ─► Verify      │
│     │          │          │        │          │          │       │
│   [you]      [you]      [you]    [you]      [you]      [you]     │
│   check      check      check    check      check      check     │
│                                                          │       │
│                                   Review ◄─ Synthesise ◄─┘       │
└──────────────────────────────────────────────────────────────────┘
```

The chain this course uses has eight steps:

```
Scope -> Decompose -> Plan -> Gather -> Extract (evidence log) -> Verify -> Synthesise -> Review
 M2       M2          M3      M4         M4                       M5        M6            M6
```

You do not need to master every step today. This module explains why the chain exists. Later modules teach each step.

### Why One Prompt Is Not Enough

There are four reasons a single prompt struggles with research.

1. **Hidden assumptions.** "Best" for whom? "Recent" since when? The AI fills the gaps silently, and you may not agree with its choices.
2. **Mixed tasks.** Finding facts and judging facts are different jobs. When one prompt does both, weak facts get carried into confident conclusions.
3. **No checkpoints.** You cannot catch a wrong turn early. You only see the end result, and by then the error is baked in.
4. **No trail.** A good research answer shows where each claim came from. A single answer often blends sources, memory and guesses into one smooth paragraph.

### What a Chain Gives You

| Property | Single prompt | Research chain |
|---|---|---|
| Assumptions | Hidden | Written down in the scoped question |
| Sources | Often missing or mixed | Recorded in an evidence log |
| Errors | Found at the end, if at all | Found at the step where they happen |
| Reuse | Start again every time | Re-run one step with new input |
| Trust | "The AI said so" | "Here is the claim, the quote and the source" |

### The Handoff Format

Each step ends with a **handoff format**: a structured output the next step takes as input. For example, the Decompose step hands off a numbered list of sub-questions. The Extract step hands off an evidence log table. Agreeing the handoff format up front is what makes the chain work. If the output of step 3 is a loose essay, step 4 cannot use it reliably.

```
┌─────────────────────┐   handoff: numbered    ┌─────────────────────┐
│  Step: Decompose    │   list of sub-         │  Step: Plan         │
│  Input: scoped      │ ─────questions───────► │  Input: sub-        │
│  question           │                        │  questions          │
└─────────────────────┘                        └─────────────────────┘
```

### When a Single Prompt Is Fine

Not everything needs a chain. Use one prompt when:

- The answer is a stable, well-known fact ("What does HTTP status 404 mean?").
- You only need a draft or ideas, not a defensible conclusion.
- The cost of being wrong is small and you will check it anyway.

Use a chain when:

- The decision matters (money, safety, health, a team's time).
- The facts change over time (prices, versions, laws, policies).
- You need to show your sources to someone else.
- The question has several parts or several viewpoints.

---

## 🔑 Key Points

| Idea | What it means for you |
|---|---|
| Research chain | A sequence of prompts, each step's output feeds the next |
| One job per step | Easier to check, easier to fix |
| Handoff format | Agree the output shape before you run the step |
| Checkpoints | You read and approve each output before moving on |
| Evidence first | Claims come with a quote and a source, not just fluent text |
| Right size | Simple facts: one prompt. Decisions and changing facts: a chain |

---

## ❌ Weak Prompt vs ✅ Strong Prompt

### ❌ Weak: everything at once

```
What is the best end-to-end testing framework? Give me a recommendation.
```

**What goes wrong:**

- "Best" is undefined. Fast? Easy to learn? Good for mobile?
- No team context: language, browsers, CI, budget.
- The AI may answer from training data that is out of date.
- No sources, so you cannot check any claim.
- You get one opinion presented as a fact.

### ✅ Strong: the first step of a chain

```
I am starting a short research task. Do not answer the question yet.

Question: Which end-to-end web testing framework should a small team adopt?

Step 1 only. Help me scope this question. Ask me up to 6 questions about
audience, purpose, constraints and boundaries (time, region, depth) that
would change the answer. Then propose a one-paragraph scoped question with
placeholders for anything I have not told you.

Output format:
1. Questions (numbered)
2. Draft scoped question
```

**Why it works:**

- It tells the AI this is a chain and limits it to step 1.
- It asks for the missing context instead of guessing.
- It defines a handoff format (questions, then a draft scoped question) that feeds the next step.
- You stay in control of the assumptions.

---

## 🛠️ Worked Example 1 (technical): Choosing a Test Report Format

**Situation:** A QA engineer at a fictional company, Northwind Logistics, wants to know which test report format their CI pipeline should produce so results can be read by several tools.

### Single-prompt attempt

```
What test report format should we use?
```

**Sample output (abridged):**

```
You should use JUnit XML. It is the industry standard and supported
by all CI tools.
```

The answer may be partly right, but "all CI tools" is an unchecked claim, nothing is sourced, and it ignores what the team actually needs.

### Chain attempt

**Step 1: Scope**

```
Do not answer yet. Help me scope this question:
"Which test report format should our CI pipeline produce?"
Ask me up to 5 questions that would change the answer.
```

Sample output:

```
1. Which CI system and which test runners do you use?
2. Who reads the reports: developers, managers, a test management tool?
3. Do you need history and trends, or only the latest run?
4. Must the format carry attachments such as screenshots?
5. Any limit on file size or storage?
```

The engineer answers: two test runners, one CI system, results must also go to a test management tool, screenshots needed, trends nice to have.

**Step 2: Decompose**

```
Here is my scoped question:
"Which report format(s) should our CI pipeline produce so that
(a) the CI system shows pass/fail, (b) our test management tool can import
results, and (c) screenshots are attached? Trends are optional.
Scope: formats supported in current official documentation."

Break this into 4-6 sub-questions that can each be answered on their own.
Output a numbered list only.
```

Sample output:

```
1. Which report formats does each of our two test runners produce natively?
2. Which formats does our CI system read for pass/fail display?
3. Which formats does our test management tool import?
4. Which of those formats can carry attachments?
5. Is there a format that satisfies 1-4 at once, or do we need two outputs?
```

**Step 3 onward (preview):** In later modules you will plan sources for each sub-question (official docs first), gather and log evidence, verify it, and write a short decision memo. For now, notice what changed:

- The hidden assumption ("all CI tools") became a sub-question you can check.
- Each sub-question points at a specific source: the official documentation of each tool.
- The final answer will be traceable.

---

## 🛠️ Worked Example 2 (general): Choosing an Evening Course

**Situation:** A learner wants to pick a part-time evening course in data analysis.

### Single-prompt attempt

```
What is the best data analysis course?
```

**Sample output (abridged):**

```
The best course is one that covers spreadsheets, SQL and a programming
language. Popular options include several well-known online platforms...
```

Generic, unsourced and not tied to the learner's budget or schedule.

### Chain attempt

**Step 1: Scope**

```
Do not recommend anything yet. I want to choose a part-time course in data
analysis. Ask me up to 5 questions that would change the recommendation.
```

Sample output:

```
1. What is your budget?
2. How many hours per week can you study, and on which days?
3. Do you need a certificate an employer will recognise?
4. Online, in person, or either?
5. What do you already know (spreadsheets, SQL, programming)?
```

The learner answers: budget is limited (illustrative figure: up to 300 in local currency), 6 hours a week, online, knows spreadsheets, wants a certificate.

**Step 2: Decompose**

```
Scoped question: "Which online, part-time data analysis course that fits
6 hours a week and a budget of up to 300 offers a recognised certificate
and starts beyond spreadsheet level?"

Break this into 4-5 sub-questions. Numbered list only.
```

Sample output:

```
1. Which online courses at this level fit 6 hours a week?
2. What do they cost, including exam or certificate fees?
3. Which certificates are recognised by employers in my region?
4. What do recent learners report about workload and support?
5. Which options meet all of 1-4?
```

**What the chain gave the learner:** a clear checklist, a reason for each later search, and a final choice they can explain. The single prompt gave a generic paragraph.

---

## 🌍 Real-World Scenario: A Café Owner Chooses a Card Payment Provider

**Role:** small business owner

**Context:** The owner of a fictional café, the Contoso Corner Café, takes about 120 card payments a day (illustrative). The current card reader contract ends in six weeks. The owner has one evening to decide whether to renew or switch, and has never researched payment providers before.

### First try: one big prompt

```
Which card payment provider is cheapest for a small café?
```

Sample output (abridged):

```
For most small cafés, a flat-rate provider is cheapest. Flat-rate
providers charge around 1.5% per transaction with no monthly fee, while
traditional merchant accounts charge monthly fees plus lower rates...
```

**What went wrong:**

- The rates came from training data with no date. Card fees change often.
- "Cheapest" ignored the café's own numbers: the average sale is small (illustrative: 4.50), so a fixed fee per transaction matters more than the percentage.
- The answer named no source, so the owner could not check the 1.5% figure at all.
- It never mentioned the exit fee on the current contract, which turned out to be the biggest single cost.

### The fix: a short chain

**Step 1: Scope**

```
Do not recommend anything yet. I run a small café and want to choose a
card payment provider. Ask me up to 6 questions that would change the
answer. Then draft a one-paragraph scoped question with placeholders for
anything I have not told you.
```

Sample output:

```
1. How many card payments a month, and what is the average sale?
2. What share are contactless or mobile payments?
3. Do you need the reader to connect to a till system?
4. What does your current contract say about ending it (notice, fees)?
5. Do you need next-day payouts?
6. Which country do you trade in?

Draft: "Which card payment option gives the lowest total monthly cost
for a café taking [N] payments a month at an average of [X], including
hardware, fixed fees, percentage fees and any exit fee, with payouts
within [Y] days?"
```

The owner fills in: about 3,600 payments a month, average sale 4.50, till integration needed, next-day payouts, and checks the current contract (exit fee: illustrative, 150).

**Step 2: Decompose**

```
Break the scoped question into 4 to 5 sub-questions that can each be
answered from a document I can find (a price page, my contract, my
statement). Numbered list only.
```

Sample output:

```
1. What did I pay last month in total, from my current statement?
2. What does it cost to leave my current contract early?
3. What are the published fees (per transaction, monthly, hardware) of
   2 to 3 alternative providers that integrate with my till?
4. What would each have cost for last month's 3,600 payments?
5. Which option is cheapest over 12 months, including switching costs?
```

**Step 3 onward:** the owner downloads each provider's published price page (dated), and works out sub-question 4 in a spreadsheet, not in the AI's head.

**Outcome (illustrative numbers):** one alternative was cheaper per payment, but after the exit fee and new hardware it only saved money after month 9. The owner used the comparison to negotiate a lower rate with the current provider instead, and kept a one-page note with each price page and its access date for the next renewal.

**Lesson:** the one-prompt answer was fluent and plausible. The chain turned "which is cheapest?" into five questions that each pointed at a document the owner could check.

---

## ⚠️ Common Mistakes

| Mistake | Symptom | Fix |
|---|---|---|
| Asking for the answer in step 1 | The AI skips scoping and recommends straight away | Say "Do not answer yet" and limit the prompt to one step |
| No handoff format | Next step gets an essay and loses detail | Specify the output shape: numbered list, table, fields |
| Not reading each output | Errors flow through every step | Read and correct each handoff before you continue |
| Using a chain for a trivial fact | Slow, tiring, no benefit | Use one prompt for stable, low-stakes facts |
| Mixing steps again later | "Find and judge and summarise" in one prompt | Keep gather, verify and synthesise separate |
| Trusting fluent text | Confident tone hides a missing source | Ask for claims with quotes and sources (Module 4) |

---

## 📝 Exercises

### Exercise 1: Spot the hidden assumptions

Take this prompt: "What is the cheapest cloud database?"

List at least four hidden assumptions the AI would have to make.

**Expected outcome:** Examples include workload size, region, pricing model (on-demand or reserved), required features, managed or self-hosted, and the date the prices apply to.

### Exercise 2: Turn one prompt into step 1 of a chain

Rewrite this prompt as a scoping step: "Which laptop should I buy for programming?"

**Expected outcome:** A prompt that says not to answer yet, asks the AI for up to 5 to 6 clarifying questions, and requests a draft scoped question as the handoff format.

### Exercise 3: Chain or single prompt?

For each task, say "single" or "chain" and give one reason.

1. Convert 10 miles to kilometres.
2. Decide whether your team should upgrade a major library version.
3. Explain what a unit test is.
4. Compare three insurance plans for your family.

**Expected outcome:** 1 single (stable fact). 2 chain (changing facts, team impact). 3 single (stable concept). 4 chain (money, several options, details change).

---

## ✅ Key Takeaways

- A single prompt hides assumptions, mixes tasks and leaves no trail.
- A research chain is a sequence of prompts where each step's output feeds the next.
- Each step has one job and a defined handoff format.
- You check each step's output before it moves on, so errors are caught early.
- Use a single prompt for simple, stable facts; use a chain when the answer matters or changes.

---
**Next:** [Tool Types by Capability](02-tool-types-by-capability.md)
