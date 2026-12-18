# Module 7: Chaining Patterns

**Level:** Advanced
**Assumes:** Modules 1 to 6
**Total time:** about 3 hours (4 lessons, 40 to 50 minutes each; Lesson 3 is optional)

---

## 🎯 Module Overview

In Modules 2 to 6 you ran the research chain one step at a time, by hand, pasting each output into the
next prompt. That works. It also breaks in quiet ways: a step returns free text the next step misreads, a
review just repeats the draft back, or a rerun next month gives a different answer because someone
changed a prompt and nobody noticed.

This module is about the **joins** between the steps, not the steps themselves:

```
┌────────────────────────────────────────────────────────────────────────────┐
│  THE RESEARCH CHAIN, SEEN AS A PIPELINE                                    │
├────────────────────────────────────────────────────────────────────────────┤
│                                                                            │
│  Scope ─► Decompose ─► Plan ─► Gather ─► Extract ─► Verify ─► Synthesise   │
│       │            │       │         │          │         │          │     │
│       ▼            ▼       ▼         ▼          ▼         ▼          ▼     │
│   [brief]     [sub-q   [plan    [results]  [evidence  [verify   [answer]   │
│                table]   table]               log]      report]     │     │
│                                                                      ▼     │
│                                                 Review ◄── critique loop   │
│                                                                            │
│  Lesson 1: the boxes in [brackets] (handoff formats)                       │
│  Lesson 2: the loop at the end (critique and reflection)                   │
│  Lesson 3: running some steps with agents (optional, advanced)             │
│  Lesson 4: the whole thing as a documented, versioned pipeline             │
│                                                                            │
└────────────────────────────────────────────────────────────────────────────┘
```

---

## 📋 Learning Objectives

After this module you can:

1. Design a handoff format for each step, so the next step can check its input before using it.
2. Explain why free text between steps breaks a chain, and spot the symptoms.
3. Run a critique and reflection loop with a clear stop rule, and tell a useful loop from one that only
   repeats.
4. Decide when a tool-using research agent, or several parallel sub-researchers, would help, and how to
   brief, merge and verify their output (optional Lesson 3).
5. Turn the course templates into a reusable pipeline with versioned prompts, a run log and a short
   README that a team can rerun.

---

## 📚 Lessons

| # | Lesson | Time | Output |
|---|---|---|---|
| 1 | [Handoff Formats](01-handoff-formats.md) | 45 min | A handoff format for each step, with a check the next step runs |
| 2 | [Critique and Reflection Loops](02-critique-and-reflection-loops.md) | 45 min | A critique prompt, a second-reviewer prompt and a stop rule |
| 3 | [Research Agents and Orchestration](03-research-agents-and-orchestration.md) (optional, advanced) | 50 min | An agent brief, a merge prompt and a merge check |
| 4 | [Templates as Pipelines](04-templates-as-pipelines.md) | 45 min | A versioned pipeline folder with a README and a run log |

### About Lesson 3: optional advanced track

Lesson 3 is for learners whose tools can search, read files or run several tasks at once on their own.
You can skip it and still complete Module 8 and the capstone projects in Module 9: every capstone can be
done with the manual chain. If you take it, do Lessons 1 and 2 first, because agents need handoff formats
and critique loops even more than a person working by hand.

---

## 🧭 How the Lessons Fit

```
Lesson 1: handoff formats ──► every step has a defined output and an input check
         │
         ▼
Lesson 2: critique loops ───► the review step finds real faults, then stops
         │
         ├──► Lesson 3 (optional): some steps run as agents; their outputs
         │                         use the same handoff formats and get
         │                         the same critique before merging
         ▼
Lesson 4: pipeline ─────────► templates + formats + loops + versions,
                              written down so the team can rerun it
```

---

## ⚠️ One Rule for the Whole Module

> **Every step checks what it receives before it builds on it.**

A chain fails silently when a step trusts its input. A missing column, a lost source ID or an unverified
claim passed along as fact becomes harder to find with every step it travels. In this module every
handoff format comes with a check, and every check has a "stop and report" outcome.

---

## ✅ Before You Start

You need:

- The course templates: [templates/research-prompt-templates.md](../../templates/research-prompt-templates.md).
- One completed research chain from earlier modules (yours, or a worked example), including the
  evidence log, the verify output and the synthesis.
- The five-criterion rubric from Module 6, Lesson 4.
- A tool with enough context to hold a full evidence log. For Lesson 3, a tool that can search or read
  files on its own, or run more than one task at a time (optional).

---

**Start:** [Lesson 1: Handoff Formats](01-handoff-formats.md)
