# Evaluation Areas: Research Prompt Tests

This folder holds four **research prompt tests** with detailed answer files. Each test asks you to run a full research chain on a fixed source pack and to write the prompts for every step.

```
Scope -> Decompose -> Plan -> Gather -> Extract (evidence log) -> Verify -> Synthesise -> Review
```

## Purpose

- **Self-evaluation:** practise a complete research chain on a realistic task.
- **Course checkpoints:** use after Module 5 (Verification) or Module 6 (Synthesis).
- **Team assessments:** give everyone the same test and the same source pack, so results compare fairly.
- **Instructor use:** the answer files hold a model chain, expected findings, planted traps and a scored example.

## Structure

| File pattern | Description |
|---|---|
| `*-research-prompt-test.md` | Scenario, tasks per chain step, and a fixed **source pack** (S1..Sn) |
| `*-research-prompt-test-answers.md` | Model research chain (prompts per step), expected findings with source IDs, traps planted, a scored example |

## Tests

| Test | Test file | Answers file | Type | Scenario summary |
|---|---|---|---|---|
| Choose a test framework | [choose-a-test-framework-research-prompt-test.md](choose-a-test-framework-research-prompt-test.md) | [answers](choose-a-test-framework-research-prompt-test-answers.md) | Technical | A fictional team picks an end-to-end web test framework from three fictional candidates |
| Explain a production outage | [explain-a-production-outage-research-prompt-test.md](explain-a-production-outage-research-prompt-test.md) | [answers](explain-a-production-outage-research-prompt-test-answers.md) | Technical | Find the root cause of a fictional checkout outage from logs, tickets and chat notes |
| Summarise a regulation | [summarise-a-regulation-research-prompt-test.md](summarise-a-regulation-research-prompt-test.md) | [answers](summarise-a-regulation-research-prompt-test-answers.md) | General | Explain a public US federal rule on order shipping to a small online shop |
| Vendor shortlist | [vendor-shortlist-research-prompt-test.md](vendor-shortlist-research-prompt-test.md) | [answers](vendor-shortlist-research-prompt-test-answers.md) | General | Shortlist fictional event-catering vendors for a fictional charity |

All organisations, products and sources in the packs are fictional, except the regulation test, which paraphrases a public US regulation (16 CFR Part 435). Do not search for the fictional names online.

## How the tests work

1. **Read the scenario and the source pack.** The source pack is the only evidence. Do not use live search: the answer key depends on the pack staying fixed.
2. **Write one prompt per chain step.** Each test lists the steps and what each step must hand off to the next (the handoff format).
3. **Run the chain** in any AI tool that can read pasted text. Paste the source pack where your prompts ask for it.
4. **Keep the outputs.** You need the evidence log, the verification notes and the final answer for scoring.
5. **Score yourself** with the rubric below, then compare with the answers file.

Suggested time: 45 to 60 minutes per test. Each source pack has at least one **outdated** source and one **contradicting** source on purpose. Finding them is part of the score.

## Scoring rubric

Score each of the five criteria from 0 to 4. Maximum 20.

| Criterion | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| **Decomposition** | No scoped question; one big prompt | Question restated, no sub-questions | Sub-questions listed but overlap or miss a key part | Scoped question (audience, purpose, boundaries) and sub-questions that cover the task | As 3, plus success criteria and a stop condition stated before gathering |
| **Sources** | Uses outside knowledge or invents sources | Uses the pack but ignores some relevant sources | Uses all relevant sources, no note on type or date | Notes source type (primary or secondary) and date for each one used | As 3, plus explains which source wins for each sub-question and why |
| **Verification** | No checks | Checks a few claims, misses both planted traps | Finds one planted trap (outdated or contradicting) | Finds both traps and resolves them with a reason | As 3, plus cross-checks every key claim and gives each a confidence label with the reason |
| **Synthesis** | Copies or lists excerpts | Summary per source, no conclusion | A conclusion, but weakly linked to the evidence | Clear answer to the scoped question that combines findings | As 3, plus states trade-offs, open questions and what would change the answer |
| **Citations** | None | Some claims cite a source ID | Most key claims cite a source ID | Every key claim cites a source ID; no citation to a source that does not say it | As 3, plus quotes or exact figures match the pack word for word |

### Pass mark

- **Pass:** 14 of 20 or more, **and** no criterion at 0, **and** Verification at 2 or more, **and** Citations at 2 or more.
- **Strong:** 17 of 20 or more.
- Any invented source or invented citation (a source ID that does not exist, or a claim the cited source does not make) caps the Citations score at 1.

## Prerequisites

- Modules 1 to 4 for all tests.
- Module 5 (Verification) before you aim for a 3 or 4 on Verification.
- Module 6 (Synthesis) before you aim for a 3 or 4 on Synthesis.

## Related

- [Practice prompts](../practice-prompts.md): short tasks across the chain.
- [Research prompt templates](../../templates/research-prompt-templates.md): copyable prompts for every step.
- [Course structure](../../course-structure.md): glossary and module map.
