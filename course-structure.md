# Course Structure: Multi-Step Research Prompts

This file is the contract every lesson writer follows: objectives, level, what each module may assume,
shared terms and the lesson template.

## Audience

Everyone who researches with AI: QA engineers, developers, managers and general knowledge workers.
Every lesson gives **two worked examples**: one technical (software, testing, tooling) and one general
(work, study, personal decisions). No real company, product-internal or personal data: use public facts or
clearly fictional organisations (for example "Northwind Logistics", "Acme Clinic").

## Rules for all content

- Tool-neutral: describe tools by capability (has web search, reads files, context length, shows citations),
  never by brand. Named tools appear only in the dated appendix of lesson 1.2, marked "as of Dec-2026".
- No invented statistics presented as real. Example numbers are marked as illustrative.
- Prompts are shown in fenced code blocks; weak prompt first, then the strong version and why.
- Plain English, short paragraphs. No em or en dashes.

## Modules (v1)

| Module | Level | Assumes | Learner can, after it |
|---|---|---|---|
| 1 Foundations | Beginner | nothing | explain why research needs a chain of prompts, pick a tool type by capability, keep private data out of prompts |
| 2 Question framing | Beginner | M1 | turn a vague ask into a scoped question, decompose it into sub-questions, set success criteria and stop conditions |
| 3 Research planning | Intermediate | M1-2 | ask the AI for a research plan first, design search queries, choose primary vs secondary sources |
| 4 Gathering | Intermediate | M1-3 | run iterative search loops, extract into an evidence log, handle long documents within context limits |
| 5 Verification | Intermediate | M1-4 | judge source credibility, cross-check and resolve contradictions, handle recency and dates, catch hallucinated facts and citations |
| 6 Synthesis | Advanced | M1-5 | synthesise (not just summarise), build comparison matrices and decision memos, state confidence, score research output with the rubric |
| 7 Chaining Patterns | Advanced | M1-6 | design handoff formats between steps, run critique and reflection loops, decide when a research agent helps (7.3 is an optional advanced track), turn templates into a reusable pipeline |
| 8 Ethics and Responsible Research | Intermediate | M1-6 | check source diversity and bias, attribute and quote within copyright limits, disclose AI use honestly and keep a human accountable |
| 9 Capstone Projects | Advanced | M1-8 | run the full chain on a realistic brief with a fixed source pack and score the result with the rubric |

Lessons per module: M1 3, M2 3, M3 3, M4 3, M5 4, M6 4 (20 lessons in v1); v2 adds M7 4, M8 3 and M9 4 capstone projects. Each lesson 300-500 lines, 30-45 minutes.

## Glossary (use these terms exactly)

| Term | Meaning |
|---|---|
| Research chain | A sequence of prompts where each step's output feeds the next |
| Scoped question | The question with audience, purpose, boundaries (time, region, depth) stated |
| Sub-question | One answerable part of the scoped question |
| Research plan | The ordered list of sub-questions, sources and queries, produced before gathering |
| Evidence log | Table of findings with these columns, in this order: `# | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S` (P/S = primary or secondary source) |
| Source pack | A fixed set of excerpts given to the AI instead of live search |
| Handoff format | The structured output of one step that the next step takes as input |
| Stop condition | The rule that says research is enough (criteria met, budget used, sources exhausted) |
| Cross-check | Confirming a claim in at least one independent source |
| Confidence label | High / Medium / Low with the reason, attached to a finding |
| Synthesis | An answer that combines findings into a conclusion, not a list of summaries |

## The running research chain (shared across modules)

```
Scope -> Decompose -> Plan -> Gather -> Extract (evidence log) -> Verify -> Synthesise -> Review
 M2       M2          M3      M4         M4                       M5        M6            M6
```

## Lesson template

```markdown
# Module N: <Module title>

## Lesson X: <Lesson title>

---

## 🎯 Lesson Overview

**Time Required:** NN minutes
**Difficulty:** Beginner | Intermediate | Advanced
**Prerequisites:** <modules>

<2-3 sentence intro>

---

## 📚 <Concept>
<explanation + one ASCII diagram in a box>

## 🔑 <Key points table>

## ❌ Weak Prompt vs ✅ Strong Prompt
<weak prompt, what goes wrong, strong prompt, why it works>

## 🛠️ Worked Example 1 (technical): <title>
<step-by-step chain: each prompt and a short sample output>

## 🛠️ Worked Example 2 (general): <title>

## 🌍 Real-World Scenario
<one scenario from a different role: context, prompts, what went wrong first, the fix, the outcome>

## ⚠️ Common Mistakes
<table: mistake, symptom, fix>

## 📝 Exercises
<2-3 exercises with expected outcome>

## ✅ Key Takeaways
<4-6 bullets>

---
**Next:** [Lesson title](relative-link.md)
```

## MCQ file format (mcq/moduleN.md)

About 20 questions per module, grouped in sections, in this format:

```
Q1. <question>
A. ...
B. ...
C. ...
D. ...
✅ Answer: B
📌 Concept: <one line>
```
