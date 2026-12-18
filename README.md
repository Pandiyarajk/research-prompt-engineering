<div align="center">

# 🔎 Multi-Step Research Prompts

**Stop asking AI one big question. Run a research chain you can trust.**

[![Check course](https://github.com/Pandiyarajk/research-prompt-engineering/actions/workflows/check-course.yml/badge.svg)](https://github.com/Pandiyarajk/research-prompt-engineering/actions/workflows/check-course.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Level](https://img.shields.io/badge/level-beginner%20to%20advanced-orange.svg)
![Lessons](https://img.shields.io/badge/lessons-27-brightgreen.svg)
![MCQs](https://img.shields.io/badge/MCQs-167-purple.svg)
![Tool neutral](https://img.shields.io/badge/works%20with-any%20AI%20assistant-lightgrey.svg)

[Start the course](modules/module-1-foundations/README.md) · [Quick start](QUICK_START.md) · [Case studies](case-studies/README.md) · [Templates](templates/research-prompt-templates.md) · [Index](INDEX.md)

</div>

---

## 💡 Why this course

A single prompt like *"Research the best test framework for us"* gets you a confident answer with no sources,
stale facts and no way to check it. Real research takes several steps, and AI is good at each step **when you
ask for one step at a time and check what comes back.**

This course teaches a repeatable chain of prompts that turns a vague question into a cited, verified answer.

<table>
<tr>
<th>❌ One-shot prompt</th>
<th>✅ Research chain</th>
</tr>
<tr>
<td>

```text
What's the best CI tool for
our team? Give me a
recommendation.
```

Generic answer, no sources, facts from an
unknown date, nothing you can defend in a meeting.

</td>
<td>

```text
Step 1  Scope:  who decides, for what, by when
Step 2  Split:  5 sub-questions with criteria
Step 3  Plan:   queries and source types first
Step 4  Gather: evidence log with quotes + dates
Step 5  Verify: cross-check, flag stale claims
Step 6  Decide: memo with confidence labels
```

A recommendation with sources, trade-offs and
known gaps that you can hand to your manager.

</td>
</tr>
</table>

---

## 🔗 The research chain

```mermaid
flowchart LR
    A[Scope] --> B[Decompose] --> C[Plan] --> D[Gather] --> E[Extract<br/>evidence log] --> F[Verify] --> G[Synthesise] --> H[Review]
    H -. gaps found .-> D
```

| Step | Module | What you get |
|---|---|---|
| Scope, Decompose | [2](modules/module-2-question-framing/README.md) | A scoped question, sub-questions, success criteria, a stop condition |
| Plan | [3](modules/module-3-research-planning/README.md) | A research plan, search queries, a source strategy |
| Gather, Extract | [4](modules/module-4-gathering/README.md) | An evidence log: claim, quote, source, URL, dates |
| Verify | [5](modules/module-5-verification/README.md) | Credibility ratings, cross-checks, freshness, citation checks |
| Synthesise, Review | [6](modules/module-6-synthesis/README.md) | A decision memo with confidence labels, scored with a rubric |

---

## 👥 Who it's for

| You are | You'll use it to |
|---|---|
| 🧪 **QA engineer** | Root-cause flaky tests, compare tools, check claims in bug reports |
| 💻 **Developer** | Choose libraries, verify security advisories, read long specs and changelogs |
| 📋 **Manager** | Write build-vs-buy and vendor memos your leadership can check |
| 📊 **Analyst** | Size markets with ranges, reconcile conflicting figures, cite every number |
| 🎓 **Student** | Plan a literature review and catch invented citations before you submit |
| 🏠 **Anyone** | Make big personal decisions (a car, a move, insurance) with evidence |

Every lesson has a **technical** and a **general** worked example, plus a real-world scenario.

---

## 📚 Course map

| # | Module | Lessons | Level | Time |
|---|---|---|---|---|
| 1 | [Foundations](modules/module-1-foundations/README.md) | Multi-step research · Tool types by capability · What never goes into a prompt | 🟢 Beginner | ~2 h |
| 2 | [Question Framing](modules/module-2-question-framing/README.md) | Scoping · Sub-questions · Success criteria and stop conditions | 🟢 Beginner | ~2 h |
| 3 | [Research Planning](modules/module-3-research-planning/README.md) | Plan-first prompts · Search query design · Primary vs secondary sources | 🟡 Intermediate | ~2 h |
| 4 | [Gathering](modules/module-4-gathering/README.md) | Iterative search loops · Evidence log · Long documents and context | 🟡 Intermediate | ~2 h |
| 5 | [Verification](modules/module-5-verification/README.md) | Credibility · Cross-checking · Recency and dates · Hallucinated citations | 🟡 Intermediate | ~3 h |
| 6 | [Synthesis](modules/module-6-synthesis/README.md) | Summarise vs synthesise · Decision memos · Confidence · Evaluating output | 🔴 Advanced | ~3 h |
| 7 | [Chaining Patterns](modules/module-7-chaining-patterns/README.md) | Handoff formats · Critique loops · Research agents (optional) · Templates as pipelines | 🔴 Advanced | ~3 h |
| 8 | [Ethics](modules/module-8-ethics/README.md) | Bias and source diversity · Copyright and attribution · Honest disclosure | 🟡 Intermediate | ~2 h |
| 9 | [Capstone](modules/module-9-capstone/README.md) | Four projects: postmortem · relocation · policy briefing · launch readiness | 🔴 Advanced | 2-4 h each |

**27 lessons · about 19 hours of study · plus tests, practice and a capstone project**

---

## 🛠️ Practice and assessment

| Resource | What's inside |
|---|---|
| 🧭 [Case studies](case-studies/README.md) | Six end-to-end research chains, from a flaky test to buying a car |
| 📝 [Prompt templates](templates/research-prompt-templates.md) | A copy-paste template for every step of the chain |
| 🏋️ [Practice prompts](exercises/practice-prompts.md) | 19 short tasks across the chain |
| 🎯 [Evaluation tests](exercises/evaluation-areas/README.md) | 4 tests with fixed source packs, answer keys and a scoring rubric |
| 🏆 [Capstone projects](modules/module-9-capstone/README.md) | 4 projects with fixed source packs, answer keys and rubric scoring |
| ✅ [MCQs](mcq/) | 167 questions across 8 modules, plus a [selected 30](mcq/selected-30-mcqs.md) for a quick check |

---

## 🚀 Get started in 5 minutes

1. Open any AI chat assistant. Web search helps but is not required.
2. Read [Lesson 1.1: What Is Multi-Step Research?](modules/module-1-foundations/01-what-is-multi-step-research.md)
3. Pick a real question you have this week and run the
   [Scope template](templates/research-prompt-templates.md) on it.

Short on time? [QUICK_START.md](QUICK_START.md) has 1-hour, 1-day and full-course paths.

> 🔒 **Before you paste anything:** lesson
> [1.3](modules/module-1-foundations/03-what-never-goes-into-a-prompt.md) covers what never goes into a prompt
> (passwords, personal data, confidential material) and how to redact it.

---

## 🗺️ Roadmap

- [x] **v1:** Modules 1-6, MCQs, evaluation tests, templates, case studies
- [x] **v2:** Module 7 chaining patterns and research agents (advanced track)
- [x] **v2:** Module 8 ethics: bias, source diversity, attribution, disclosure
- [x] **v2:** Module 9 capstone projects with source packs and worked answers
- [ ] **Next:** ideas welcome, open an issue

See [CHANGE_LOG.md](CHANGE_LOG.md).

---

## 🤝 Contributing

Corrections and new examples are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md), then run the checks before
you open a pull request:

```bash
python scripts/check_course.py   # links, dashes, private IPs, real-looking emails
```

The same check runs on every pull request and push to `main`.

## 📄 License

[MIT](LICENSE). Use it for training at work, in class or on your own.
