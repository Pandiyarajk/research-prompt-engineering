# Contributing

Thanks for helping improve the course. Open an issue for errors or ideas, or a pull request for changes.

## Content rules

- Follow the lesson template, glossary and evidence log columns in [course-structure.md](course-structure.md).
- Every lesson has one technical and one general worked example.
- Tool-neutral: describe tools by capability. Named tools go only in the dated appendix of lesson 1.2.
- Use fictional organisations (for example Northwind Logistics, Acme Clinic) or clearly public facts.
  Mark example numbers as illustrative. Never present invented statistics as real.
- No personal data, real email addresses, internal hostnames or private IP addresses. Use `example.com`
  addresses and documentation IPs such as `192.0.2.x`.
- Plain English and short paragraphs. No em or en dashes.
- Evaluation tests ship a fixed source pack, so their answer keys do not depend on live search.

## Before you open a pull request

Run the checks (Python 3.9 or later, no packages needed):

```bash
python scripts/check_course.py
```

It reports broken relative links, em and en dashes, private IP addresses and email addresses outside the
example domains, and exits non-zero when it finds any. Fix everything it reports.

If you add or remove lessons, MCQs or tests, update the counts in README.md, COURSE_SUMMARY.md and INDEX.md,
and add a line to CHANGE_LOG.md.
