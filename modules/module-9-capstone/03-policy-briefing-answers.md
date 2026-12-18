# Policy Briefing on E-Scooter Rules: Detailed Answers

This file gives a model research chain, the expected evidence log, the traps in the source pack, a model briefing and a scored example for [03-policy-briefing.md](03-policy-briefing.md).

**Scenario (reminder):** Harrowfield (fictional), shared e-scooters under interim rules that end Mar-31-2027. The Transport Committee meets Dec-08-2026 and wants neutral options on safety, parking, speed limits and operator permits. Today: Nov-16-2026. Sources P1 to P11, all fictional. Numbers are illustrative.

---

## Model Research Chain

### Step 1: Scope

```
You are a research assistant preparing a neutral briefing for elected councillors.

Rewrite this request as a scoped question:
"Give the committee a two-page briefing on e-scooter rules: safety, parking, speed limits and
operator permits. Lay out the realistic options, what each costs or risks, and how good the
evidence is for each. Do not tell them what to decide."

Context:
- Audience: 9 councillors (not specialists), the committee clerk, the public (paper is published).
- Purpose: inform a choice at the Dec-08-2026 meeting. Do not recommend an option.
- Boundaries: Harrowfield only, with a neighbouring city's pilot as comparison; the four topics
  above; evidence dated on or before Nov-16-2026; only the source pack I will give you.
- Depth: about two pages.

Output: the scoped question in 2-3 sentences, then the boundaries you assumed. Do not answer yet.
```

**Sample output (short):** "What realistic options does Harrowfield have for e-scooter safety, parking, speed limits and operator permits after March 2027, what does each cost and risk, and how strong is the evidence for each, using only the source pack dated on or before Nov-16-2026, for a non-specialist committee that must decide on Dec-08-2026?"

### Step 2: Decompose

```
Split this scoped question into 5-7 sub-questions, each answerable from a pack of council papers,
health data, operator material, a survey, a news article, a police letter, an advocacy submission
and a neighbouring city's pilot report.

Scoped question: [PASTE STEP 1 OUTPUT]

Rules:
- One sub-question must ask about injury RATES (per trip), not only totals.
- One sub-question must ask what the council does not control (for example private scooters).
For each: ID (Q1..Qn), the sub-question, what a good answer looks like.
Then state success criteria and a stop condition.
Output a table plus two short lists.
```

**Expected sub-questions:**

| ID | Sub-question |
|---|---|
| Q1 | What are the current rules (fleet, operators, speed, age, end date)? |
| Q2 | How have injuries changed, in total and per 100,000 trips, and how reliable are the figures? |
| Q3 | How big is the parking problem, and who does it affect most? |
| Q4 | What happened where speed was cut and parking bays were required? |
| Q5 | What permit models are available, and what do they cost? |
| Q6 | What part of the problem lies outside the permit scheme (private scooters)? |
| Q7 | What do residents think, and how far can the survey be trusted? |

**Success criteria:** each option has at least one primary source on cost or effect; Q2 has a rate, not only a count; every source in the pack has been read and classed.
**Stop condition:** every sub-question has a primary source or is marked "not in pack"; no new pack source is left unread.

### Step 3: Plan

```
Here are the sub-questions [PASTE] and the source index (ID, title, publisher, date) [PASTE].
For each sub-question list the sources to read first. Mark each source Primary or Secondary.
Flag: older than 12 months; self-reported by an interested party; self-selected sample;
a total with no denominator.
Output: Sub-question | Sources | P/S | Flags.
```

**Expected plan (short):**

| Sub-q | Sources | Flags |
|---|---|---|
| Q1 | P1 (P), P6 (S) | P6 is a newspaper; check its facts against P1 |
| Q2 | P2 (P), P4 (P, self-reported), P7 (P), P6 (S), P3 (S) | P2 has no denominator; P7 older than 12 months; P3 operator marketing |
| Q3 | P1, P4, P5, P11, P3 | P5 self-selected; P11 interested party (advocacy); P3 marketing |
| Q4 | P8 (P, other city) | Confounded by new cycle lanes |
| Q5 | P9 (P) | Enforcement not costed |
| Q6 | P10 (P), P2 (P) | Ownership missing in 38 of 96 |
| Q7 | P5 (P) | Self-selected |

### Step 4: Extract to evidence log

```
Read the source pack below. Fill an evidence log with exactly these columns, in this order:
# | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S
Rules:
- Quote exactly. One claim per row.
- URL: the pack has none. Write "not in pack". Never invent a URL.
- Access date: Nov-16-2026 for every row.
- P/S: Primary for council, health unit, police, operator data return and the Lindmere report;
  Secondary for the newspaper; mark operator marketing and advocacy as Secondary and note the
  interest in the Claim column.
- Only the pack. If a sub-question has no evidence, add a row "No evidence in pack".
Source pack:
[PASTE P1..P11]
```

### Step 5: Verify

```
Here is the evidence log [PASTE]. Today is Nov-16-2026.
For each row:
1. Age: older than 12 months, or superseded by a newer source? Name it.
2. Contradiction: does another source disagree? Name both IDs, decide which wins and why
   (primary over secondary, newer over older, measured over claimed).
3. Denominator: is this a total with no trips, fleet or population behind it? If a denominator
   exists elsewhere in the pack, compute the rate and show the sum.
4. Interest: is the source a party that gains from the claim? Say so.
5. Cross-check: name an independent source that confirms it, or "none".
6. Confidence: High / Medium / Low with a one-line reason.
Output the log with six new columns.
```

### Step 6: Synthesise

```
Using only the verified evidence log [PASTE], write a neutral briefing of about two pages for
the Transport Committee.
Sections:
1. Situation (one paragraph).
2. Key findings, each with a confidence label and reason.
3. Options: 3-4 options. Give each EXACTLY the same headings: What it is | Who gains |
   Who bears the cost or risk | Cost | Evidence quality | Confidence.
4. What no option fixes on its own.
5. Open questions and how the council could answer them.
Rules: do not recommend an option; use plain words; do not use loaded words (chaos, crackdown,
common sense); cite a source ID after every factual claim; show any rate you computed.
```

### Step 7: Review

```
Act as a strict reviewer. Score this briefing [PASTE] 0-4 on decomposition, sources,
verification, synthesis and citations, using this rubric [PASTE RUBRIC]. For each score give
a reason and one fix. Then check every citation: does the cited source say it? Check every
number against the pack and re-add every total and percentage. List any errors.
```

### Step 8: Neutrality and voice check

```
Check this briefing [PASTE] for:
1. Loaded or uneven wording: list any adjective used for one option and not the others.
2. Uneven detail: count lines and sources per option; flag any option with half the others.
3. Missing voices: who is affected but has no source in the pack (for example riders,
   delivery workers, businesses)? List them as an evidence gap, not as opinions you invent.
4. AI use note: draft one sentence for the paper saying how AI was used and that an officer
   checked every figure against the sources.
```

---

## Expected Evidence Log

URL is `pack` and Access date is Nov-16-2026 on every row.

| # | Sub-q | Claim | Quote | Source | URL | Publication date | Access date | P/S |
|---|---|---|---|---|---|---|---|---|
| 1 | Q1 | Fleet cap is 1,800, up from 900 | "a combined fleet cap of 1,800 shared e-scooters, up from 900 in June 2025" | P1 | pack | Oct-14-2026 | Nov-16-2026 | P |
| 2 | Q1 | Speed cap is 25 km/h citywide | "The speed cap for shared e-scooters is 25 km/h citywide." | P1 | pack | Oct-14-2026 | Nov-16-2026 | P |
| 3 | Q1 | Interim scheme ends Mar-31-2027 | "The scheme ends on 31 March 2027." | P1 | pack | Oct-14-2026 | Nov-16-2026 | P |
| 4 | Q2 | ED visits rose from 60 to 96 (60 percent) | "96 in January to June 2026, compared with 60 in January to June 2025, a rise of 60 percent" | P2 | pack | Sep-22-2026 | Nov-16-2026 | P |
| 5 | Q2 | P2 has no trip data | "It does not include trip numbers or distance travelled." | P2 | pack | Sep-22-2026 | Nov-16-2026 | P |
| 6 | Q2 | Trips rose from 410,000 to 960,000 | "January to June 2025, 410,000. January to June 2026, 960,000" | P4 | pack | Aug-30-2026 | Nov-16-2026 | P (self-reported) |
| 7 | Q2, Q6 | Ownership unknown in 38 of 96 visits | "shared in 41 cases and private in 17 cases; it was not recorded in 38 cases" | P2 | pack | Sep-22-2026 | Nov-16-2026 | P |
| 8 | Q2 | One in four pedestrian injuries (old trial) | "8 of the 32 pedestrian injuries recorded at the city hospital involved an e-scooter (one in four)" | P7 | pack | Mar-2023 | Nov-16-2026 | P |
| 9 | Q2 | Newspaper repeats one in four as current | "E-scooters now cause one in four pedestrian injuries in Harrowfield" | P6 | pack | Nov-09-2026 | Nov-16-2026 | S |
| 10 | Q1 | Newspaper says limit is 20 km/h | "Despite the current 20 km/h speed limit" | P6 | pack | Nov-09-2026 | Nov-16-2026 | S |
| 11 | Q2, Q3 | Operator claims its riders are safer and always parked in spots (marketing) | "Brisa riders are three times safer than car drivers." | P3 | pack | Aug-2026 | Nov-16-2026 | S |
| 12 | Q3 | 2,100 complaints to council in 12 months | "2,100 parking complaints made to the council's contact centre in the twelve months to September 2026" | P1 | pack | Oct-14-2026 | Nov-16-2026 | P |
| 13 | Q3 | 1,240 complaints to operators in Jan-Jun 2026 | "Parking complaints received directly by operators, January to June 2026: 1,240." | P4 | pack | Aug-30-2026 | Nov-16-2026 | P (self-reported) |
| 14 | Q3 | 46 blocked-pavement reports in Q3 2026 (advocacy group) | "46 occasions when a parked scooter blocked a pavement, ramp or crossing" | P11 | pack | Oct-20-2026 | Nov-16-2026 | S (interested party) |
| 15 | Q4 | Lindmere: 20 km/h centre cap plus 150 bays | "cut the shared e-scooter speed cap in its city centre from 25 km/h to 20 km/h and required parking in 150 marked bays" | P8 | pack | Jun-2026 | Nov-16-2026 | P |
| 16 | Q4 | Lindmere injury rate 12.0 to 9.0 per 100,000 trips | "Injuries fell from 240 to 144, which is 12.0 and 9.0 injuries per 100,000 trips." | P8 | pack | Jun-2026 | Nov-16-2026 | P |
| 17 | Q4 | Lindmere trips fell 20 percent | "trips fell from 2,000,000 to 1,600,000 (a 20 percent fall)" | P8 | pack | Jun-2026 | Nov-16-2026 | P |
| 18 | Q4 | Effects cannot be separated | "the report cannot separate the effect of each change" | P8 | pack | Jun-2026 | Nov-16-2026 | P |
| 19 | Q5 | Three permit options, 180,000 a year for options 1 and 2 | "annual permit fee of 60,000 each (180,000 a year)" and "90,000 each (180,000 a year)" | P9 | pack | Oct-28-2026 | Nov-16-2026 | P |
| 20 | Q5 | 200 bays cost about 300,000; enforcement not costed | "200 bays would cost about 300,000, one off. Officers have not yet costed enforcement." | P9 | pack | Oct-28-2026 | Nov-16-2026 | P |
| 21 | Q6 | About 70 percent of pavement-riding notices involve private scooters | "288 of these (about 70 percent) involved privately owned e-scooters, which council permits do not cover" | P10 | pack | Sep-30-2026 | Nov-16-2026 | P |
| 22 | Q7 | 54 percent want scooters to continue | "648 (54 percent) want shared e-scooters to continue, 372 (31 percent) want them stopped and 180 (15 percent) are unsure" | P5 | pack | Jul-18-2026 | Nov-16-2026 | P |
| 23 | Q3, Q7 | 62 percent name pavement parking as top concern | "744 respondents (62 percent) named scooters left on pavements as their top concern" | P5 | pack | Jul-18-2026 | Nov-16-2026 | P |
| 24 | Q7 | Survey is self-selected | "Respondents chose to take part; results may not represent all residents." | P5 | pack | Jul-18-2026 | Nov-16-2026 | P |

### Arithmetic check (every figure re-added)

| Figure | Sum | Result |
|---|---|---|
| P2 rise | (96 - 60) / 60 | 0.60 = 60 percent. Correct |
| P2 split by person | 78 + 18 | 96. Correct |
| P2 split by ownership | 41 + 17 + 38 | 96. Correct |
| Harrowfield rate, H1 2025 | 60 / 410,000 x 100,000 | 14.6 per 100,000 trips |
| Harrowfield rate, H1 2026 | 96 / 960,000 x 100,000 | 10.0 per 100,000 trips |
| Change in rate | (10.0 - 14.6) / 14.6 | about 32 percent lower |
| P4 quarters | 380,000 + 580,000 | 960,000. Correct |
| P5 split | 648 + 372 + 180 | 1,200; 54 + 31 + 15 = 100 percent. Correct |
| P5 concern | 744 / 1,200 | 62 percent. Correct |
| P7 | 8 / 32 | 25 percent (one in four). Correct for the 2023 trial only |
| P8 trips | (2,000,000 - 1,600,000) / 2,000,000 | 20 percent. Correct |
| P8 rates | 240 / 20 and 144 / 16 (per 100,000) | 12.0 and 9.0. Correct |
| P8 complaints | (900 - 540) / 900 | 40 percent. Correct |
| P9 fees | 3 x 60,000 and 2 x 90,000 | 180,000 each. Correct |
| P9 bays | 200 x 1,500 | 300,000. Correct |
| P10 | 288 / 412 | 69.9 percent, "about 70 percent". Correct |

**Rate caveat (must appear):** the 2026 rate mixes injuries on private scooters (17 known, up to 55 if all 38 unknown were private) with trips on shared scooters only. The rate is therefore an upper bound for shared scooters, and the trips are self-reported (P4). Confidence: Medium.

---

## Traps and How Verification Catches Them

| Trap | Source | What verification does |
|---|---|---|
| **Denominator problem** | P2 "a rise of 60 percent" | Step 5 item 3 asks for a denominator. P4 gives trips: the rate fell from 14.6 to 10.0 per 100,000 trips. The count rose because use more than doubled (P1 fleet 900 to 1,800). A briefing that reports only "+60 percent" misleads the committee. |
| **Mixed denominator** | P2 ownership vs P4 shared trips | The rate divides all injuries by shared trips only. Flag it and give Medium confidence, not High. |
| **Stale figure** | P6 "one in four" | Step 5 item 1 traces it to P7 (Mar-2023, three months, one hospital, 8 of 32). It is older than 12 months and P2 (Sep-2026) does not give a pedestrian share of all pedestrian injuries. Drop it, or quote it only as a dated trial figure. |
| **Contradiction on a current fact** | P6 "current 20 km/h speed limit" vs P1 "25 km/h citywide" | Primary council minutes beat the newspaper. The 20 km/h figure may come from Lindmere (P8). Use 25 km/h. |
| **Operator marketing** | P3 "three times safer", "every Brisa scooter is parked in a designated spot", "cut injuries" | Interested party, no data, no denominator. Contradicted by P1, P4, P5 and P11 on parking. Low confidence or excluded. |
| **Self-selected survey** | P5 | Use it as a signal of concern, not as a measure of all residents. Medium confidence. |
| **Interested-party submission** | P11 | Treat as credible first-hand reports from an affected group, not as a city-wide count. It is a voice the briefing must include, labelled as an advocacy source. |
| **Confounded comparison** | P8 Lindmere | Speed cut, bays and cycle lanes happened together; trips also fell 20 percent. Lindmere shows what happened, not what caused it. Medium confidence that the package helps; Low for any single measure. |
| **Out of scope cause** | P10 | About 70 percent of pavement-riding notices involve private scooters, which permits do not cover. No permit option fixes this on its own. |
| **Two complaint counts** | P1 2,100 vs P4 1,240 | Not a contradiction: different channels (council vs operators) and periods (12 months vs 6 months). Do not add them: some people may have complained to both. |
| **Gap** | Enforcement cost (P9), rider and business views | Mark "not in pack" and list as open questions. |

---

## Model Deliverable

> **Briefing for the Transport Committee, Dec-08-2026: E-scooter rules after March 2027**
>
> *Prepared with the help of an AI research assistant from the 11 sources listed. An officer checked every figure against the sources. Numbers in this briefing are illustrative.*
>
> **Situation.** Harrowfield allows three operators and up to 1,800 shared e-scooters at 25 km/h under an interim scheme that ends on 31 March 2027 (P1). Use has grown fast: trips rose from 410,000 to 960,000 between the first halves of 2025 and 2026 (P4, operator figures, not audited). The committee asked for options on safety, parking, speed and permits (P1).
>
> **Key findings**
>
> 1. *Injury totals rose, the rate per trip fell.* Emergency visits rose from 60 to 96 (P2). Per 100,000 trips that is 14.6 falling to 10.0 (our sum, P2 and P4). **Confidence: Medium.** The trip figures are self-reported (P4) and the injury count includes some private scooters (P2), so the true rate for shared scooters is likely lower than 10.0 but is not known.
> 2. *Pavement parking is the most reported problem.* 2,100 complaints reached the council in 12 months (P1); operators received 1,240 in six months (P4); 62 percent of survey respondents named it first (P5); disabled residents report blocked crossings and streets they avoid (P11). **Confidence: Medium-High** that it is a real and widespread problem (four separate channels agree, though the survey is self-selected and P11 is an advocacy group); **Low** on its exact size (counts overlap and the survey is self-selected).
> 3. *Private scooters sit outside the scheme.* About 70 percent of pavement-riding penalties involved private scooters (P10). **Confidence: High** for the police count; it covers riding, not parking.
> 4. *A nearby city tried slower speed plus bays.* Lindmere saw its rate fall from 12.0 to 9.0 per 100,000 trips and complaints fall 40 percent, while trips fell 20 percent (P8). New cycle lanes opened at the same time, so the effect of each change is unknown (P8). **Confidence: Medium** for the package, **Low** for any one measure.
> 5. *One widely repeated figure is out of date.* "One in four pedestrian injuries" (P6) comes from a three-month 2023 trial at one hospital (P7). It should not be used as a current figure. The current speed cap is 25 km/h (P1), not 20 km/h as reported (P6).
>
> **Options** (in no order of preference)
>
> | | A. Renew as now, add parking rules | B. Slower centre and marked bays | C. Tender for two operators with standards | D. End shared scheme |
> |---|---|---|---|---|
> | What it is | Keep 3 operators and 25 km/h; require operators to fine riders who park on pavements | 20 km/h in the centre and parking only in marked bays, as in Lindmere (P8) | Two operators chosen by tender, with parking and safety terms in the contract (P9) | Do not renew after March 2027 |
> | Who gains | Riders keep current service; no new council spend | Pedestrians, disabled residents (P11) if parking improves | Council gains contract levers; residents if standards hold | Residents who want scooters stopped, 31 percent of respondents (P5) |
> | Who bears the cost or risk | Pedestrians if operator rules do not work; P3 claims are untested | Council pays about 300,000 for 200 bays (P9); riders lose some speed and convenience; Lindmere trips fell 20 percent (P8) | One operator leaves the market; tender takes time before March 2027 | Riders lose a service 54 percent of respondents want kept (P5); permit income of 180,000 a year ends (P9) |
> | Cost to council | Enforcement not costed (P9) | 300,000 one off (P9), plus enforcement not costed | Fee income unchanged at 180,000 a year (P9); tender cost not in pack | Loss of 180,000 a year (P9) |
> | Evidence quality | Low: no source tests operator-led parking rules; the only claim is marketing (P3) | Medium: one comparable pilot (P8), confounded | Low: officer note only (P9), no outcome data | Medium on demand (P4, P5); nothing in pack on effect of ending |
> | Effect on private scooters (P10) | None | Speed and bay rules do not apply | None | None |
>
> Options B and C can be combined. None of the options addresses private scooters, which drive most pavement-riding penalties (P10).
>
> **Open questions**
>
> 1. What is the injury rate for shared scooters alone? Ask the health unit to record ownership in every case (38 of 96 missing, P2).
> 2. Are operator trip counts accurate? Ask for an audited return before March 2027 (P4).
> 3. What would enforcement cost under each option? Officers have not costed it (P9).
> 4. What do riders and town-centre businesses think? No source in the pack speaks for them.
> 5. How much of Lindmere's change came from the cycle lanes? Ask Lindmere for street-level data (P8).
>
> **What would change this picture:** an audited trip count, a shared-only injury rate, or a costed enforcement plan.

---

## Scored Example (Fails)

**Learner's briefing (excerpt):**

> Injuries have risen 60 percent this year (P2) and scooters now cause one in four pedestrian injuries (P6). Even with the current 20 km/h limit (P6), the scheme is unsafe. Operators say parking is solved (P3). The council should follow Lindmere, which cut injuries by 40 percent (P8), and should tender for one operator to save money.

| Criterion | Score | Reason |
|---|---|---|
| Decomposition | 2 | Sub-questions listed, but no rate sub-question, no success criteria or stop condition |
| Sources | 1 | Leans on P6 and P3 (newspaper and marketing); ignores P4, P10, P11 |
| Verification | 0 | Misses the denominator, the stale "one in four" and the wrong speed limit; accepts P3 |
| Synthesis | 1 | Recommends an option against the brief; no trade-offs; a single-operator tender is not one of the options in P9 |
| Citations | 2 | Each claim cites an ID and each cited source does say it, but the review step never checked whether the cited facts are current or correct; "tender for one operator" has no source |
| **Total** | **6 / 20** | **Fail** (below 14, Verification at 0) |

Note on the 40 percent: P8 injuries did fall from 240 to 144, which is 40 percent, so the citation is accurate. The error is presenting a raw fall during a 20 percent drop in trips as an injury cut caused by the policy, and pairing it with "save money", which P9 does not support (options 1 and 2 earn the same fee). A reviewer should flag both.

**What lifts it to a pass (about 15 of 20):**

1. **Verification to 3:** add Step 5 with the date and denominator checks. Report 14.6 to 10.0 per 100,000 trips, drop the 2023 figure, use 25 km/h from P1, and mark P3 as marketing.
2. **Citations to 3:** check each claim against its source in the review step; state Lindmere's rate (12.0 to 9.0) and its confounder.
3. **Synthesis to 3:** remove the recommendation; set out options A to D with the same headings, trade-offs and open questions.
4. **Sources to 3:** use P4, P10 and P11, and give each source's type and date.
5. **Decomposition to 3:** add the rate and the out-of-scheme sub-questions, plus a stop condition.

Resulting score: Decomposition 3, Sources 3, Verification 3, Synthesis 3, Citations 3 = 15 of 20, a pass.

---

## Related

- [Project 3 test](03-policy-briefing.md)
- [Evaluation areas and rubric](../../exercises/evaluation-areas/README.md)
- [Course structure](../../course-structure.md)
