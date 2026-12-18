# Multi-Step Research Prompts

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Level](https://img.shields.io/badge/level-beginner--to--advanced-orange.svg)

A hands-on course on using AI for research that needs more than one prompt. You learn to scope a question,
break it into sub-questions, plan searches, gather evidence, verify it and write a cited answer you can trust.

## Who this course is for

Anyone who researches with AI: QA engineers, developers, managers, analysts, students and general knowledge
workers. Every lesson has two worked examples, one technical and one general, so both audiences see the method
applied to work they recognise.

## The research chain

```
Scope -> Decompose -> Plan -> Gather -> Extract (evidence log) -> Verify -> Synthesise -> Review
 M2       M2          M3      M4         M4                       M5        M6            M6
```

Each step produces a structured handoff that the next step takes as input.

## Course structure

| Module | Lessons | Level |
|---|---|---|
| [1 Foundations](modules/module-1-foundations/README.md) | What multi-step research is, tool types by capability, what never goes into a prompt | Beginner |
| [2 Question Framing](modules/module-2-question-framing/README.md) | Scoping, decomposing into sub-questions, success criteria and stop conditions | Beginner |
| [3 Research Planning](modules/module-3-research-planning/README.md) | Plan-first prompts, search query design, source strategy | Intermediate |
| [4 Gathering](modules/module-4-gathering/README.md) | Iterative search loops, extraction and the evidence log, long documents | Intermediate |
| [5 Verification](modules/module-5-verification/README.md) | Source credibility, cross-checking, recency and dates, hallucination and citation checks | Intermediate |
| [6 Synthesis](modules/module-6-synthesis/README.md) | Summarise vs synthesise, comparison matrices and decision memos, confidence, evaluating output | Advanced |

20 lessons, about 14 hours of study, plus about 4 hours of tests and practice.

## Practice and assessment

- [MCQs](mcq/): 125 questions across six modules, plus [30 selected questions](mcq/selected-30-mcqs.md)
- [Practice prompts](exercises/practice-prompts.md): 19 short tasks across the chain
- [Evaluation tests](exercises/evaluation-areas/README.md): 4 tests with fixed source packs, answer keys and a scoring rubric
- [Prompt templates](templates/research-prompt-templates.md): a copyable template for each step of the chain

## Getting started

See [QUICK_START.md](QUICK_START.md). You need an AI chat assistant; one with web search helps but is not
required, because the tests ship their own source packs. No code or install is needed.

## Planned for v2

Prompt chaining patterns and research agents, an ethics module (bias, attribution) and a capstone module with
four projects. See [CHANGE_LOG.md](CHANGE_LOG.md).

## Checks

`scripts/check_course.py` checks every Markdown file for broken relative links, em and en dashes, private IP
addresses and real-looking email addresses. Run it before every commit:

```bash
python scripts/check_course.py
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the content rules and the pull request checklist.

## License

MIT, see [LICENSE](LICENSE).
