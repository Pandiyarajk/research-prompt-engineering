# Module 9: Capstone Projects

**Level:** Advanced
**Assumes:** Modules 1 to 8
**Total time:** 2 to 4 hours per project (four projects; do one or more)

---

## 🎯 Module Overview

The capstone is where you run the **whole research chain** on your own, from a vague ask to a finished
deliverable, and then score it with the same rubric used in the evaluation tests.

```
Scope -> Decompose -> Plan -> Gather -> Extract (evidence log) -> Verify -> Synthesise -> Review
 M2       M2          M3      M4         M4                       M5        M6            M6
```

Each project gives you a **brief** and a **fixed source pack** of 10 to 12 dated sources. There is no
live search: the pack is the only evidence, so your result can be compared with the answers file. All
organisations, places, people and sources in the packs are fictional. Numbers are illustrative. Do not
search for the names online.

The capstone is bigger than an evaluation test in three ways:

| | Evaluation test | Capstone project |
|---|---|---|
| Time | 45 to 60 minutes | 2 to 4 hours |
| Prompts | Written for you as tasks (A1, A2, ...) | You design the whole chain and its handoff formats |
| Traps | One outdated and one contradicting source | Three or more traps, some of them subtle |
| Output | Short answer | A full deliverable a real reader could act on |

---

## 🧭 How to Pick a Project

| If you are... | Start with |
|---|---|
| A QA engineer, developer or on-call engineer | Project 1 (incident postmortem) |
| Anyone making a personal or family decision | Project 2 (relocation decision) |
| An analyst, manager or someone who writes for decision makers | Project 3 (policy briefing) |
| A product manager, QA lead or release owner | Project 4 (launch readiness) |

Pick one technical and one general project if you want to show the chain works in both worlds. If you
only have time for one, pick the one closest to the work you do every week: you will reuse the chain.

---

## 📋 The Projects

| # | Project | Audience | Deliverable | Time | Files |
|---|---|---|---|---|---|
| 1 | Incident postmortem for a fictional e-commerce outage | Technical | Blameless postmortem: timeline, root cause, contributing factors, actions, confidence labels | 2 to 3 hours | [brief and pack](01-incident-postmortem-research.md) / [answers](01-incident-postmortem-research-answers.md) |
| 2 | Relocation decision: two fictional cities for a job move | General | Decision memo for a family: cost, schools, commute, healthcare, recommendation | 2 to 3 hours | [brief and pack](02-relocation-decision.md) / [answers](02-relocation-decision-answers.md) |
| 3 | Policy briefing for a city council on e-scooter rules (fictional city) | General | Briefing note with options, evidence and trade-offs | 3 to 4 hours | [brief and pack](03-policy-briefing.md) / [answers](03-policy-briefing-answers.md) |
| 4 | Product launch readiness review for a fictional SaaS feature | Technical | Go / no-go readiness review with risks and conditions | 3 to 4 hours | [brief and pack](04-product-launch-readiness.md) / [answers](04-product-launch-readiness-answers.md) |

Each project has a separate answers file. Do not open it until you have scored your own work.

---

## ⏱️ Suggested Time Plan (per project)

| Phase | Chain steps | Time |
|---|---|---|
| 1. Read the brief and the pack once | none | 15 to 20 min |
| 2. Scope, decompose, plan | Scope, Decompose, Plan | 25 to 40 min |
| 3. Extract into the evidence log | Gather, Extract | 30 to 45 min |
| 4. Verify | Verify | 25 to 40 min |
| 5. Synthesise the deliverable | Synthesise | 30 to 45 min |
| 6. Review and score | Review | 15 to 30 min |

Take a break between phase 3 and phase 4. Verification goes better with fresh eyes.

---

## 📦 Deliverables

Hand in (or keep for yourself) these five items for each project:

1. **Your prompts**, one per chain step, in the order you ran them, with the handoff format each step
   produces.
2. **The evidence log**, with the course columns in this order:
   `# | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S`.
   The packs are offline, so write `pack` in the URL column and the project's "today" date as the
   access date.
3. **Verification notes**: every trap you found, which source won and why, and a confidence label
   (High / Medium / Low with the reason) for each key finding.
4. **The final deliverable** named in the brief, with source IDs on every key claim.
5. **Your rubric score** with one sentence per criterion and one fix you would make next time.

Also add one line saying how you used AI (Module 8): which steps the AI did, and which you checked by hand.

---

## 🧮 Grading

Use the rubric from [exercises/evaluation-areas/README.md](../../exercises/evaluation-areas/README.md):
five criteria (Decomposition, Sources, Verification, Synthesis, Citations), each scored 0 to 4, maximum 20.

**Pass rule (same as the tests):**

- 14 of 20 or more, **and**
- no criterion at 0, **and**
- Verification at 2 or more, **and**
- Citations at 2 or more.

**Strong:** 17 of 20 or more.

Any invented source or invented citation caps Citations at 1, which means the project fails.

**How the Verification criterion reads for a capstone.** The capstone packs plant three or more traps
instead of two. Read the rubric's Verification row like this:

| Score | In a capstone |
|---|---|
| 2 | Finds at least one planted trap |
| 3 | Finds every planted trap and resolves each with a reason |
| 4 | As 3, plus cross-checks every key claim and gives each a confidence label with the reason |

Score yourself first, then compare with the answers file. If your score and the model score differ by
more than 2 points, reread the criterion where you differ most.

---

## ⚠️ Common Mistakes in Capstones

| Mistake | Symptom | Fix |
|---|---|---|
| One giant prompt | The AI writes the deliverable in one go and cites sources loosely | Keep the chain: one step per prompt, with a handoff format |
| Skipping the plan | Sources are read in pack order, not by sub-question | Map every sub-question to source IDs before extracting |
| Trusting the newest-looking source | A marketing page or a chat message wins over a primary record | Rank by source type first, then by date |
| Arithmetic done by the AI and not checked | Totals that do not add up | Re-add every total by hand or ask the AI to show each sum |
| Hiding unknowns | "Unknown" quietly becomes "probably fine" | Keep unknowns visible and list what would close them |

---

## 🔗 Related

- [Course structure](../../course-structure.md): glossary and module map
- [Evaluation tests](../../exercises/evaluation-areas/README.md): shorter practice with the same rubric
- [Case studies](../../case-studies/README.md): six worked cases (the capstones use different scenarios)
- [Module 6, Lesson 4: Evaluating research output](../module-6-synthesis/04-evaluating-research-output.md)

---
**Course complete.** Thank you for working through the research chain. Suggestions and corrections are
welcome: see [CONTRIBUTING.md](../../CONTRIBUTING.md).
