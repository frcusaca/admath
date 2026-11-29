<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# Catalogue: the Annotated Evidence Edition and its two primers (2026-11-29)

A catalogue of three research inputs the user brought on 2026-11-29, written by a
subagent (Claude Opus 5.5) on 2026-11-29 for the Problem Catalog and FOE threads
(scratch (187), (188)) and for `docs/COURSE_DESIGN.md`. Internal, like everything in
`docs/`: never link it from, copy it into or quote it in student or teacher material.

**This catalogue supersedes `docs/research/2026-11-27-terse-texts-and-how-children-learn.md`
for numbers and reliability.** The 2026-11-27 catalogue stays as the record of the
original report and of its 69 links; where the two disagree, use this one. Findings keep
the 2026-11-27 catalogue's numbers, F0 to F45, so old references still point somewhere.
The edition's study ledger is numbered L1 to L20 by the source itself (it counts from 1),
and citations of the primers keep the source's forms, [S§n] and [M§n]. Findings that are
new in the edition are N0, N1, ..., counting from 0, as everywhere in the course.

Nothing here was checked against the primary papers by the cataloguer: the numbers,
tiers and "verified" remarks are the edition's own, read and compared with the original.
Where the edition and the original disagree, or the edition disagrees with itself, the
entry says so (section 5).

## 0. Source

Three files, filed 2026-11-29 (not yet committed when this catalogue was written; another
agent commits them with their notices):

- **`inputs/2026/11/29/terse-math-texts-annotated-evidence.md`**, "Terse 'Classical' Math
  Texts and How Children Learn — Annotated Evidence Edition" (about 270 lines). It
  "updates the original research report (Nov 27, 2026)", that is
  `inputs/2026/11/27/Terse Classical Math Texts and How Children Learn_ Cognitive Research and a Summer Plan.md`.
  Three parts: (1) a **study ledger**, L1 to L20, one row per quantitative claim with its
  source, design, N or k, effect-size metric, model, caveats, U3 and an evidence tier;
  (2) **corrections and clarifications** to the original, nine numbered items, three of
  them marked **⚠ Correction**; (3) the original report again, section by section, with a
  **method note** under each claim (design, metric, model, variations from standard
  methods, tier). It ends with the list of sources it checked: full text for Rohrer et al.
  2020, Adesope et al. 2017, Bisra et al. 2018, Bertsch et al. 2007, Hodds et al. 2014,
  Inglis and Alcock 2012, Laursen et al. 2014, Kogan and Laursen 2014 and Freeman et al.
  2014; only abstracts or secondary sources for Barbieri et al. 2023, Sinha and Kapur 2021,
  Schneider et al. 2018, Ginns 2006 and McNamara et al. 1996.
- **`inputs/2026/11/29/stats-primer-effect-sizes-meta-analysis.md`**, "Statistics Primer:
  Effect Sizes and Meta-Analysis in Education Research" (about 480 lines), cited as
  **[S§n]**. For "a technically trained adult (data science background) and a
  course-builder agent". The standardized mean difference family (Cohen's d, Glass's Δ,
  Hedges' g, g+), its variance and CI; distributional assumptions; the three
  within-subject d's ($d_z$, $d_{rm}$, $d_{av}$); clustered designs (ICC, design effect,
  multilevel models, with Rohrer worked through); adjusted effects and conversions (ANCOVA,
  Morris's pre-post-control d, partial η², odds ratios, r); translations into U3, CLES,
  overlap and the WWC improvement index; fixed-effect, random-effects and Hunter–Schmidt
  meta-analysis, heterogeneity (Q, I², τ, prediction intervals), moderators, dependent
  effects (three-level models, RVE), outliers; publication bias; what the comparison
  condition does to a number; benchmarks (Cohen, Kraft, WWC); a reading checklist; and
  Python that reproduces every derived number ("Verified output (run 2026-11-29)").
- **`inputs/2026/11/29/experimentation-methodology-primer.md`**, "Experimentation
  Methodology Primer: How Learning Research Is Designed" (about 330 lines), cited as
  **[M§n]**. How the data were generated: causal inference, the designs in the report
  (lab RCT, within-subject, cluster RCT, quasi-experiments, factorial), measurement
  (outcome types, timing, researcher-made versus independent tests, reliability,
  validity), a catalogue of threats to validity, aptitude-by-treatment designs,
  process tracing (think-aloud, eye-tracking, observation), content analysis, the
  meta-analysis workflow with a table of each meta-analysis's choices, the IES and WWC
  ratings, and the **evidence tiers A to E** with how a course builder should use each.

### The evidence tiers ([M§10])

The edition tags every claim with one of these; this catalogue uses them throughout.

| Tier | What qualifies | How the course should use it |
| --- | --- | --- |
| **A** | A preregistered classroom RCT at a similar age with a delayed test (Rohrer), or a consistent set of such trials | Default design choice; adopt directly |
| **B** | A random-effects meta-analysis of many RCTs with a consistent direction, whose subgroup matching our learners has enough studies | Adopt, but expect a smaller effect than the pooled mean; monitor |
| **C** | Lab RCTs with adults or undergraduates; single studies; quasi-experiments with good controls | A plausible principle; pilot it, watch for the age mismatch |
| **D** | Process tracing, expert–novice comparisons, content analyses, self-report surveys | Hypothesis-generating: what to look for, not what works |
| **E** | Expert opinion, author testimony, survivorship anecdotes | Inspiration only |

Mixed tags (B/C, C/D) mean the edition puts a claim between two tiers.

## 1. The 2026-11-27 findings, updated

Status, one word per finding:

- **corrected**: the edition says the original's number or claim was wrong, misleading or
  misattributed;
- **weakened**: the claim stands, but the edition rates the evidence lower than the
  original implied, or narrows what it covers;
- **strengthened**: the edition confirms it from the full text and rates it higher;
- **unchanged**: same claim, same weight (a tier or a detail may be added).

Count: **7 corrected** (F3, F8, F11, F17, F18, F23, F37), **4 weakened** (F2, F12, F15,
F24), **1 strengthened** (F21), **34 unchanged**. "Number now" is the number to use; U3 is
the percentile of the control group the average treated learner reaches, assuming normal
curves [S§6] (the edition's own calculation).

| F | The 2026-11-27 claim, short | L | Number now (95% CI) | Metric, model | Tier | Status: how |
| --- | --- | --- | --- | --- | --- | --- |
| F0 | No study tests the terse book as a package | – | – | – | inference | unchanged: "an inference, not a tested hypothesis" |
| F1 | Most evidence is not about children | – | – | – | caveat | unchanged, sharpened: the only same-age field finding is interleaving (grade 7); the elementary subgroups that exist point the other way (productive failure) or to non-significance (signaling) |
| F2 | Prior knowledge is the strongest moderator; motivation matters; survivorship | L7, L8, L14 | – | ATI experiments, a narrative review, qualitative studies | C (prior knowledge), D (motivation) | weakened: prior knowledge rests on L7 and L8 plus meta-analytic moderators; motivation is "mostly inferred" from qualitative reading studies; survivorship is a validity threat [M§4], "not a finding" |
| F3 | Practice testing, g = 0.61 | L3 | **0.51 versus restudy** (the realistic comparison); 0.61 all comparisons, fixed effect [0.58, 0.65]; 0.70 random effects; 0.93 versus filler or nothing | Hedges' g; fixed effect despite I² = 81%; fail-safe N only; 5 outliers winsorized | B | corrected: the 0.61 is a fixed-effect mean over mixed comparisons; illustrative prediction interval about [−0.4, 1.8] [S§7.3]: positive on average, highly variable by implementation. U3 73% (70% versus restudy) |
| F4 | IES 2007: quizzes to re-expose strong; the rest low | L20 | – | expert panel, WWC ratings | varies | unchanged; "minimal/low" means little evidence, not "doesn't work" [M§9] |
| F5 | Searching the book is not retrieval | – | – | – | inference | unchanged: "a theoretical inference across literatures"; no study compares searching with retrieving |
| F6 | Spaced retrieval for small facts; IES spacing moderate | L20, L3 | – | IES rating | moderate (IES) | unchanged |
| F7 | Back references are accidental spacing | – | – | – | – | unchanged (not in the edition) |
| F8 | Generation effect about 0.40 SD; within 0.50, between 0.28 (attribution unclear) | L2 | **0.28 between-subjects** (the classroom-relevant figure); 0.40 pooled [0.38, 0.42]; 0.50 within-subjects | Glass-type d (control SD); Hunter–Schmidt bare-bones, n-weighted; no bias analysis, no credibility interval; sampling error explains only 11% of variance | B/C | corrected: the within/between split is Bertsch et al. 2007's own (full text), which settles the 2026-11-27 catalogue's doubt about source [21]; the pooled 0.40 averages two estimands [S§3]. A separate meta-analysis of generation with texts (Schindler and Richter 2023) gives g = 0.41, 0.28 after trim-and-fill (N0). U3 66% (61% between) |
| F9 | Desirable difficulties, only if the learner can respond | – | – | – | theory | unchanged: theoretical constructs supported by the spacing, testing and interleaving literatures |
| F10 | Self-explanation g = 0.55 [0.45, 0.65]; beats an instructional explanation (about 0.35) | L4 | 0.55 [0.45, 0.65]; math 0.44 (k = 16); elementary 0.48 (k = 10); versus nothing extra 0.67, versus an instructional explanation 0.35 (k = 6), versus another strategy 0.30 | Hedges' g; random effects; between-subjects designs only; I² = 65%; fail-safe N only | B | unchanged, with subgroups (N1): the "beats an explanation" figure is a small subgroup; more time for the self-explaining group gave 0.72, equal time 0.41 [M§4]; illustrative prediction interval about [−0.04, 1.14]. U3 71% |
| F11 | Short self-explanation training improves proof comprehension; gains last | L11 | **plan around 0.4**: Exp 3 (in lecture) 0.41 at once, 0.35 after 20 days; Exp 1 (lab) 0.95 | d (formula not stated); ANCOVA, mixed ANOVA | C | corrected: "lasting" means a 20-day delayed test in Exp 3, where d fell from 0.41 to 0.35; Exp 3 assigned by student-ID parity, not formal randomization; short researcher tests (split-half 0.64 to 0.73); undergraduates. The drop from 0.95 to about 0.4 as the setting gets realistic is typical [S§10]. U3 83% / 66% |
| F12 | Prompts on worked examples reduced their benefit (Barbieri) | L10 | – | a moderator across studies (RVE) | B (meta-analysis), weaker as a causal claim | weakened: "a between-study moderator result, not a within-study experiment" [M§5]: an association, confounded with whatever else differs between studies. The edition still advises prompts on text claims and proofs, and clean worked examples at first |
| F13 | Worked examples in math, g = 0.48 | L10 | 0.48 (p = .01) | Hedges' g; robust variance estimation; experimental and quasi-experimental studies; a poster reported I² about 94% | B | unchanged: correct-only examples best; quasi-experiments included. U3 68% |
| F14 | Expertise reversal; fading | L8 | – | narrative review, no pooled estimate | B/C | unchanged (the original also gave no effect size) |
| F15 | Text-coherence reversal, "the most direct evidence" | L7 | – | two aptitude-by-treatment experiments, ANOVA interactions | C | weakened: junior-high students reading biology, not math; small cells, median-split-era methods; later partly qualified (Ozuru, Dempsey and McNamara 2009). Still the most direct evidence for the "filter" idea, but Tier C for math texts |
| F16 | No study tests "definitions without an index" | – | – | – | absence | unchanged |
| F17 | Split attention d = 0.85, 50 studies; 0.78 high versus 0.28 low element interactivity | L5 | 0.85 [0.68, 1.02]; the subgroup split **unconfirmed** | weighted mean d | B/C | corrected: 0.85 confirmed through a secondary citation (Beege et al. 2019); the 0.78 versus 0.28 split "could not be verified and should be treated as unconfirmed" (the 2026-11-27 catalogue had flagged it as odd). The edition does not repeat the original's 2,375 students. U3 80% |
| F18 | Signaling g = 0.53 retention, 0.33 transfer; prior knowledge did not moderate | L6 | 0.53 retention, 0.33 transfer; low prior knowledge 0.42, high 0.67 (retention); **primary school n.s.** (0.19 / 0.21); **math n.s.** | weighted mean g+; model not verified | B for adults, C for 10-year-olds and math | corrected (⚠): both prior-knowledge groups benefit, high-knowledge numerically more (evidence against expertise reversal for signaling, between studies); not significant at primary level or for math materials. So boxed, findable definitions rest on contiguity, search cost and retrieval, not on signaling data for young math learners. U3 70% / 63% |
| F19 | Concept image and concept definition; examples and non-examples | – | – | theory with illustrative data | E | unchanged: valuable framing, Tier E as evidence |
| F20 | Interleaving trains choosing the method | L1 | – | – | A (through F21) | unchanged, with a condition: as in Rohrer's design, mix only problem types already taught one at a time |
| F21 | Interleaving RCT, 61% versus 38%, d = 0.83 | L1 | 0.83, reported [0.68, 0.97]; cluster-adjusted about **[0.64, 1.01]**; teacher-adjusted 0.79 | Cohen's d, student-level pooled SD; two-level HLM (REML) with teacher fixed effects: 22.17 points, SE 2.47 | **A** | strengthened: preregistered cluster RCT, 54 classes randomized within 15 teachers, identical problems in a different order, blind double scoring (α = 0.89), low attrition, WWC "meets standards without reservations". Caveats added: the reported CI ignores clustering (the edition's adjustment widens it; the conclusion stands); an author-made test about a month later (expect smaller effects on standardized tests); time on task not measured, so the longer interleaved sheets are a possible confound, not only "a hallmark of a desirable difficulty". U3 80%; a random blocked student still beats a random interleaved one about 28% of the time [S§6] |
| F22 | Interleaving is scarce in textbooks | – | – | content analysis | D (as learning evidence) | unchanged |
| F23 | Productive failure g = 0.36 [0.20, 0.51]; high fidelity 0.37 to 0.58; bias-corrected 0.87 | L9 | 0.36 [0.20, 0.51] **for conceptual knowledge and transfer outcomes only** | Hedges' g; three-level random effects; 81 experimental and 85 quasi-experimental comparisons | B/C | corrected (⚠): the 0.36 is not for all outcomes; about half the comparisons are quasi-experimental; the "corrected" 0.87 is larger than the uncorrected estimate, which is unusual, and its method was not verified [S§8]. U3 64% |
| F24 | Grades 2 to 5: g = −0.09, instruction first wins | L9 | −0.09, no CI reported in the source checked | a between-study moderator | B/C, weak | weakened: still from abstracts and summaries (full text not reachable); a moderator confounded with topic and design [S§7.5], so weak evidence either way. The edition's own synthesis table still says "reversed for grades 2–5" (section 5). U3 46% |
| F25 | Productive failure ends with instruction built on the attempts | L9 | – | part of the design | – | unchanged: "feedback is required in PF designs" |
| F26 | The math wars reconcile | L9, L10 | – | synthesis | – | unchanged, clarified: productive-failure studies compare *orders* of problem and instruction, worked-example studies compare *studying solutions* with *solving unaided* during practice; Kirschner, Sweller and Clark 2006 is a review and position paper, not a meta-analysis |
| F27 | Good readers struggle with math textbooks (11 students) | L14 | – | qualitative think-aloud and observation | D | unchanged |
| F28 | The Mathematics Reading Framework | L14 | – | qualitative | D | unchanged |
| F29 | Experts look at the unstated warrants (eye-tracking) | L13 | students 55% versus mathematicians 45% of time on formulas; between-line saccades d = 0.80 (78.8 versus 53.3 per proof) | t, mixed ANOVA, ηp² | D | unchanged, numbers added: 18 undergraduates versus 12 mathematicians, 6 short proofs; expertise is not assigned |
| F30 | Proof redesigns did not beat a plain proof | L12 | e-Proofs: similar at once, worse at two weeks | small lab experiments | C | unchanged: "consistent direction across three different format redesigns"; L12's sample size not verified |
| F31 | Proof comprehension has several dimensions | – | – | assessment framework | E/C (as a prompt set) | unchanged |
| F32 | About 70% of calculus exercises solvable by imitation | L15 | about 70% of 598 exercises | content analysis of one textbook | D (as learning evidence) | unchanged: describes materials, not learning; "solid as description" |
| F33 | Practising creative reasoning beats algorithms | – | – | separate lab studies | C | unchanged (still no exact citation) |
| F34 | About 50% of properties justified; under 6% proof-related exercises | L16 | as before | content analysis, 20 textbooks | D | unchanged: only three topics (exponents, logarithms, polynomials) |
| F35 | Writers on exposition agree | – | – | expert advice | E | unchanged |
| F36 | Definition-theorem-proof hides how math is made | – | – | essays and theory | E | unchanged |
| F37 | IBL closes a gender gap; low achievers' grades up 0.3 to 0.4 points | L17, L18 | gender: IBL effect 0.24 to 0.31 on **self-reported** gains, non-IBL gap 0.40 to 0.46; low achievers in an intro-to-proof course: later required-course GPA **2.41 versus 1.95** (about 0.46 points) | L17: SMD from unadjusted means, ANOVA with a propensity covariate; L18: matching or controls, GLM, Morris d | C/D (L17), C (L18) | corrected (⚠): the "0.3 to 0.4" comes from the Colorado team's summary, not the paper; the paper's own numbers are 2.41 versus 1.95. The gender result rests on self-reported gains |
| F38 | Active learning: failure 21.8% versus 33.8% (OR 1.95); exams +0.47 SD | L19 | as before; OR 1.95 is about d = 0.37; risk ratio 1.55 | weighted SMD and log odds ratio; random effects, trim-and-fill, fail-safe N | B | unchanged, clarified: "1.5 times more likely to fail" is the risk ratio; the pooled OR is not the OR of the pooled rates (1.83). Undergraduate STEM. U3 68% |
| F39 | Productive struggle in the standards (SMP, NCTM) | – | – | standards | E | unchanged |
| F40 | IES 2007's seven recommendations | L20 | as before; the strong ones are quizzing and deep questions | expert panel, WWC standards | varies | unchanged |
| F41 | IES 2012, grades 4 to 8 | L20 | 38 of 3,700+ studies met standards; monitoring and reflection, visual representations strong | expert panel | varies | unchanged |
| F42 | IES algebra guide 2015 | L20 | ratings still not given | expert panel | varies | unchanged |
| F43 | Concrete to abstract (IES recommendation 4) | L20 | moderate | expert panel | moderate (IES) | unchanged |
| F44 | AoPS, Beast Academy, Gelfand fit the research by design | – | – | curricula | E | unchanged: "no outcome studies found" |
| F45 | The California Mathematics Framework controversies | – | – | policy events | – | unchanged: no effect-size claims |

## 2. New in the edition and the primers

- **N0. Generation with texts, bias-corrected.** Schindler and Richter (2023), a separate
  multilevel meta-analysis of generation with *texts*: g = 0.41, which falls to **0.28**
  after trim-and-fill. Together with Bertsch's between-subjects 0.28 (F8), about 0.3 is
  the classroom-sized figure for generating. *Tier:* not given separately (B/C with F8).
- **N1. The comparison decides the number** [S§9]. Practice testing: 0.93 versus filler or
  nothing, **0.51 versus restudy**, 0.61 pooled. Self-explanation: 0.67 versus no extra
  explanation, **0.35 versus being given the explanation**, 0.30 versus another strategy.
  "For a parent choosing between two *reasonable* ways to spend 20 minutes, the
  active-comparison number is the relevant one."
- **N2. Heterogeneity means implementation matters** [S§7.3]. Illustrative prediction
  intervals (the edition's own back-of-envelope, assuming equal-size studies): practice
  testing about [−0.4, 1.8] (τ about 0.56), self-explanation about [−0.04, 1.14] (τ about
  0.30). Some implementations can be null or negative.
- **N3. Time on task inflates.** Bisra et al.: self-explanation g = 0.72 when the
  self-explaining group got more time, 0.41 with equal time [M§4]. Rohrer did not measure
  time on task (F21).
- **N4. Expect 0.1 to 0.3 SD per strategy in realistic use.** "A realistic expectation for
  a well-run family implementation, measured on independent tests, is probably 0.1–0.3 SD
  per strategy." *Strength:* the edition's judgment from Kraft (2020) and Cheung and
  Slavin (2016), "not a measured figure".
- **N5. Benchmarks** [S§10]. Cohen's 0.2 / 0.5 / 0.8 is "far too stringent for field
  interventions with standardized tests"; Kraft (2020), from about 750 PreK–12 RCTs with
  standardized outcomes: under 0.05 small, 0.05 to 0.19 medium, 0.20 and up large (for
  causal field studies only, not lab or researcher-made tests); WWC calls 0.25
  "substantively important".
- **N6. What inflates effect sizes** (Cheung and Slavin 2016 and later): researcher-made or
  aligned tests, small samples (roughly double), quasi-experiments, lab studies with short
  delays. Kvarven, Strømland and Johannesson (2020, via a secondary summary): meta-analytic
  means were on average about three times the effects of later preregistered multi-lab
  replications, and standard bias corrections closed only part of the gap. Fail-safe N,
  the only bias check in Adesope and Bisra, "reassures little" [S§8].
- **N7. Interleave only what was taught one at a time.** Rohrer's design mixed problem
  types that had already been taught individually; the edition's plan item 5 repeats it.
- **N8. A large effect is still a shift in averages.** At d = 0.83 the two groups' curves
  overlap by about two thirds, and a random blocked-practice student beats a random
  interleaved one about 28% of the time [S§6].
- **N9. Within-subject effects are on another scale** [S§3]. $d_z$ divides by the SD of
  difference scores and grows with the correlation between conditions; mixed lists of
  generated and read items can steal attention from the read ones; Bertsch noted a
  difference-score version "roughly doubled" their effects. A within-subject lab number
  overstates what one group doing A and another doing B would show.
- **N10. The edition's synthesis table** (its section 4) now carries tiers: generate missing
  steps, keep if closable (B/C); recall earlier results deliberately (B); mixed unlabeled
  problems (**A**); problem before explanation for older students, always followed by
  instruction (B/C; "reversed for grades 2–5"); drop hidden definitions (B/C); convert
  unsignposted "clearly" into prompts (C); drop "no worked examples" for novices, fade later (B).
- **N11. Recommendations tagged.** The summer plan is "unchanged in substance": the
  definitions notebook with spaced retrieval (L3, B; spacing IES moderate; the
  example/non-example pairing from Tall and Vinner, E); "clearly" as a written prompt (L4
  B, L11 C), **with prompts on text claims and proofs, and worked examples kept clean at
  first** (from L10); worked example then fading (L10 B, L8, IES moderate); problem-first
  only with a foothold (L9, between-study); interleave after the first week (L1, A);
  comprehension questions (E/C). The curricula named are design-principle matches (E).

## 3. What the primers give the project

### For judging any effect size: is it apples to apples?

The statistics primer's checklist [S§11], which this project should run before it leans
on a number (in a lesson's design, a scratch item or FOE):

0. **Design**: between-subjects, within-subjects or cluster [S§3, S§4]. A within-subject
   lab number is on another scale (N9).
1. **Denominator**: pooled, control, change-score, within-cluster or residual SD. Dividing
   by an adjusted or within-cluster SD makes d bigger [S§4.2, S§5.1].
2. **Comparison condition**: nothing, filler, or a credible alternative (N1). The course's
   real choice is almost always between two reasonable methods, so use the
   active-comparison number.
3. **Outcome**: researcher-made or independent; immediate or delayed; retention or
   transfer [M§3]. Retention numbers run larger than transfer ones (signaling 0.53 versus
   0.33).
4. **Sample**: size, age, lab or classroom. Small samples inflate (N6).
5. **Uncertainty**: a CI, and whether it accounts for clustering.
6. **If a meta-analysis**: fixed or random effects; k, I², τ, a prediction interval; how
   dependent effects were handled (averaging, three-level models, RVE [S§7.6]); which bias
   methods ran and how far they moved the estimate (fail-safe N is weak; a "corrected"
   estimate that grows deserves scrutiny [S§8]); whether the subgroup that matches *our*
   kids has enough studies (a subgroup with small k is "nearly uninformative" [S§7.5]).
7. **Translate**: U3 ($\Phi(d)$), CLES ($\Phi(d / \sqrt{2})$) and overlap
   ($2\Phi(-\lvert d \rvert / 2)$), all assuming normal curves with equal SD [S§6]; the
   WWC improvement index is U3 minus 50. Remember the overlap: no effect size is a
   guarantee for one child.

Two more rules from the primers: **moderators are observational at the study level**
[S§7.5] (grade-level subgroups such as F24's are associations, confounded with topic,
duration and test), and **an interaction found within studies beats one inferred across
studies** [M§5] (F12, F18's prior-knowledge result and F24 are all across studies).

### Cluster designs

Kids in one class (or one family) share a teacher, a time slot and each other, so their
results are correlated. The **ICC** is the share of variance between clusters; the
**design effect** $1 + (\bar{m} - 1)\rho$ is how much the variance is understated when
kids are treated as independent, and $N / \text{DEFF}$ is the effective sample size
[S§4.1]. Worked through on Rohrer: the raw ICC of 0.23 would give DEFF 4.12 and a CI of
[0.53, 1.12]; after condition and teacher effects the residual ICC is about 0.042, DEFF
1.57, CI about [0.64, 1.01] (the edition's approximation, not the authors'). Randomizing
*within* teacher removed most of the between-class variance [M§2.3]. Power in a cluster
design depends more on the number of clusters than on the number of kids. Standardize a
clustered effect by the **total** SD to compare it with individually randomized studies
(WWC's choice); a within-cluster or cluster-mean SD makes d look bigger [S§4.2].

### For FOE's measuring, (188.5), and the catalog's calibration, (187.6)

What the primers imply for any claim that FOE "helps" (the primers do not discuss FOE;
this is the cataloguer's reading of them):

- **Measure after a delay.** Spacing, interleaving and testing often look *worse* during
  practice and better days or weeks later [M§3.2]; a session's score is the wrong outcome.
  Retention after days and weeks, as (188.5) already says, and on mixed sets.
- **Fresh items are the independent measure.** A test made of the practised items is
  "treatment-aligned" and inflates [M§3.3]; generated items of the same kind (185) are
  the course's cheap way to get a less aligned measure.
- **Short tests are unreliable.** A few items give split-half reliabilities around 0.6 to
  0.7, which attenuate effects toward 0 [S§2, M§3.4]; a skill's "won" signal should rest
  on more than one short set.
- **Each kid as their own control.** With one family or one class, a within-subject
  design (some skills on schedule A, others on B, counterbalanced) is the natural
  experiment [M§2.2]; its effect is a $d_z$ and must not be compared with classroom d's
  (N9); carryover between skills is the threat.
- **Kids are clustered.** Kids taught together are not independent; any comparison across
  kids needs the cluster view above, and with one class, N is effectively small.
- **Log time on task.** It is the confound in both Rohrer and Bisra (N3).
- **Self-report is not learning.** A kid's "I get it" is not a measured gain [M§4];
  IES rates delayed judgments of learning only low (F4, F40).
- **Track everyone who started.** Survivorship [M§4]: a record that keeps only kids who
  stayed will flatter the engine.
- **Prior knowledge as a number.** For "for whom does it work" questions (188.4), use
  prior knowledge continuously, not a median split, which "can create spurious
  interactions" [M§5].
- **Expect small effects.** By Kraft's field benchmarks, 0.2 SD on an independent test
  is large (N5); N4's 0.1 to 0.3 SD per strategy is the honest expectation.
- **Catalog tags as content analysis.** If the catalog tags its problems (Lithner's
  imitative / local / creative levels, (187)), the content-analysis quality markers
  apply: a written coding manual, a double-coded subset with inter-rater agreement (κ),
  a clear sampling frame [M§7].

### Reading evidence ratings

WWC: "meets standards without reservations" needs an RCT with low attrition; a
quasi-experiment can at best meet them "with reservations" [M§9]. IES levels: strong,
moderate, minimal (2012 on) or low (2007); minimal or low is *not* evidence of
ineffectiveness. Only 38 of more than 3,700 studies met the standards for the 2012 grades
4 to 8 guide: rigorous classroom evidence at our kids' ages is thin.

## 4. What changes for the course

### Recommendations, by strength

- **Gains: interleaving.** Now explicitly Tier A (F21), the one finding to adopt directly,
  with two conditions added: mix only kinds already taught one at a time (N7), and expect
  a smaller effect on independent tests. The 2026-11-27 resolution of the staircase
  tension, "blocked while learning, interleaved in review", is exactly that condition.
- **Holds: retrieval practice and fresh sets.** Practice testing versus rereading is
  g = 0.51 (Tier B), lower than the old headline but robust on average; high heterogeneity
  says the way it is done matters (N2).
- **Holds, with subgroups: self-explanation.** g = 0.55 (B), and the math (0.44) and
  elementary (0.48) subgroups are the nearest numbers to our kids. Prompts belong on text
  claims and proofs; worked examples stay clean at first (N11), though the evidence for
  that caution is now an association across studies (F12).
- **Loses: signaling as a reason.** Not significant at primary level or for math (F18).
  Bold definitions, hover hints, "Remember..." boxes and a visible catalog hierarchy stay
  justified, but by contiguity, search cost and retrieval, not by signaling effect sizes
  for 10-year-olds.
- **Loses: generation, in size.** About 0.3 between-subjects and after bias correction
  (F8, N0), not 0.40.
- **Loses: productive failure, in scope and in its grades 2 to 5 caution.** The 0.36 covers
  conceptual and transfer outcomes, about half from quasi-experiments (F23); the −0.09 for
  grades 2 to 5 is a confounded between-study moderator with no CI (F24). Neither "problem
  first works" nor "problem first fails for young kids" is strongly supported; the
  safe course is the edition's "problem-first only with a foothold", always followed by
  instruction that builds on the attempts (F25).
- **Loses: the coherence reversal and expertise reversal as evidence** for gappy text
  (F15 Tier C, F14 B/C), and the Hodds training as a large effect (plan around 0.4, F11).
- **Everywhere:** plan for 0.1 to 0.3 SD per strategy in realistic use (N4), and treat
  meta-analytic means as upper-leaning (N6).

### `docs/COURSE_DESIGN.md`'s principles whose support changed

`COURSE_DESIGN.md` cites no research and no numbers: its principles rest on the course
author's words, so nothing in it is rewritten. The 2026-11-27 catalogue, section 4(d),
mapped them to findings; this is how that support moves:

- **"So the order is: a problem the kids care about ..." (problems first).** The tension
  with F24 is softer (F24 weakened), and the support from F23 is narrower (corrected). Net:
  neither for nor against at a 5th grader's age; the guided slow way and the rule that
  follows keep it close to "problem-first with a foothold".
- **"Explain, then practise, a lot" and "Numbers that let those skills shine".** Support
  from F13 and F14 unchanged; from F24 weaker; from F17 the element-interactivity argument
  (hard material gains most from integration) is unconfirmed. Still supported (B, B/C).
- **"Explain, then practise, a lot" (the staircase) versus interleaving.** The tension
  (2026-11-27 catalogue, section 5, item 1) is **stronger**: F21 is now Tier A. N7's
  condition is the reconciliation.
- **"Fresh sets after tutoring".** Unchanged: F3 (0.51 versus restudy, B), F4 (strong).
- **"Silent exercises foreshadow".** All four supports moved down: F8 (about 0.3), F15
  (Tier C), F23 (narrowed), and the constraint F24 (weaker). Net: a plausible principle
  (Tier C), to pilot and watch, as before.
- **"Before the next layer".** F2 weakened in its motivation part; the prior-knowledge part
  stands (C).

### The 2026-11-27 tensions, revisited

The numbers refer to the 2026-11-27 catalogue's section 5.

- **0 (problems first versus grades 2 to 5):** softer (F24 weakened).
- **1 (the staircase is blocked practice):** stronger (F21 Tier A); N7 resolves it in
  the same way as before.
- **2 (silent exercises versus signaling):** weaker, since signaling is n.s. for primary
  and math (F18); the open question (should the later lesson point back?) now rests on
  F25, not on signaling.
- **3 (prompts can backfire):** weaker evidence (F12 is a between-study moderator); the
  edition keeps the caution anyway.
- **5 (no spacing schedule):** unchanged; the new inputs give no intervals or algorithm.
- **9 (how strong is the evidence for kids):** answered by the tiers: one A (interleaving,
  grade 7), the rest B and below; the elementary subgroups are self-explanation 0.48 (B),
  signaling n.s., productive failure −0.09 (weak).
- **10 (citation quality):** improved for the nine papers the edition checked in full;
  unchanged for Barbieri, Sinha and Kapur, Schneider, Ginns and McNamara (abstract or
  secondary only).

## 5. Contradictions and open questions

### Between the edition and the original

0. **Signaling and prior knowledge (F18).** The original: prior knowledge "did *not*
   moderate"; the edition: both groups benefit, high-knowledge learners numerically more
   (0.67 versus 0.42), and primary school and math n.s. The edition marks it ⚠.
1. **IBL grades (F37).** The original: "0.3 to 0.4 grade points"; the edition: 2.41 versus
   1.95 (about 0.46) for low achievers in one course, the 0.3 to 0.4 being a team summary.
   The corrected difference is *larger* than the original's, for a narrower group.
2. **Productive failure's 0.36 (F23)** applies to conceptual and transfer outcomes only,
   which the original did not say.
3. **Practice testing's 0.61 (F3)** is a fixed-effect estimate; the random-effects one is
   0.70 and the active-comparison one 0.51.
4. **Self-explanation training "lasting" (F11):** 20 days, d 0.41 to 0.35, and not a formal
   randomization. The original's "15-minute in-lecture version" is neither confirmed nor
   denied by the edition.
5. **Split attention's subgroups (F17)** are unconfirmed; the original stated them as fact.
6. **The generation effect's within/between split (F8)** is Bertsch 2007's own, not
   Schindler and Richter's, as the original's citation [21] suggested.
7. **Interleaved sheets took longer (F21):** the original reads it as "a hallmark of a
   desirable difficulty"; the methodology primer lists it as a possible time-on-task
   confound [M§2.3, M§4]. Both can be true; the study cannot tell them apart.

### Inside the new files

8. **Grades 2 to 5.** The edition's method notes call the −0.09 a between-study moderator,
   confounded, reported without a CI; its synthesis table still says "reversed for grades
   2–5" and "Grades 6+". The table speaks more firmly than its own notes.
9. **Split attention's subgroup.** Section 1(a) still says Ginns's effect was "stronger for
   material high in element interactivity", one line above the note that the split is
   unverified.
10. **Signaling's tier.** The ledger tags L6 as B; the annotation says "Tier B for adults,
    C for this use case"; the methodology primer's mapping lists signaling under B with a
    parenthetical caveat. Not a contradiction in substance; this catalogue uses "B for
    adults, C for our kids".
11. **Derived numbers are the edition author's.** U3 values, cluster-adjusted CIs and
    prediction intervals are calculations from published figures ("my calculations"),
    reproduced in the primer's Appendix A, not the papers' numbers. They agree with each
    other across the three files (checked by reading).

### Open questions for the user

0. Should the course adopt the tiers A to E as its own vocabulary for evidence (in scratch
   items and in `COURSE_DESIGN.md` notes), and the primers' checklist as the rule before a
   number is relied on?
1. Signaling no longer backs bold definitions and hover hints for 10-year-olds. Keep the
   conventions on the contiguity and retrieval argument (this catalogue's reading), or look
   for direct evidence?
2. With interleaving at Tier A and the condition "only kinds already taught one at a
   time", should the notebooks themselves interleave (mixed Check yourself sets at the end
   of a module, say), or is mixing FOE's job ((188.0))?
3. FOE's (188.5): is a within-kid design (skills on two schedules, counterbalanced) the
   measuring plan, and should the record log time on task from the start ((188.1))?
4. The edition still has no spacing schedule or algorithm; decision 28 needs a separate
   input on spacing (lags, Leitner, SM-2, FSRS), as the 2026-11-27 catalogue asked.

## 6. References

The edition's ledger (L1 to L20) lists the studies; the 2026-11-27 catalogue, section 3,
judged their records. New works cited by the three files, as they report them (not
re-checked here):

| Work | Where used | How the files used it |
| --- | --- | --- |
| Schindler, Richter (2023), *Educational Psychology Review* 35, text-generation meta-analysis | N0, F8 | a three-level meta-analysis; trim-and-fill 0.41 to 0.28 |
| Kraft (2020), *Educational Researcher* 49(4) | N4, N5 | benchmarks from about 750 PreK–12 RCTs |
| Cheung, Slavin (2016), *Educational Researcher* 45(5) | N4, N6 | what inflates effect sizes |
| Kvarven, Strømland, Johannesson (2020), *Nature Human Behaviour* | N6 | via a secondary summary |
| Beege et al. (2019) | F17 | the secondary citation that confirms Ginns's 0.85 and CI |
| Ozuru, Dempsey, McNamara (2009) | F15 | partly qualifies McNamara et al. 1996 |
| Hedges (2007), *JEBS*, effect sizes in cluster-randomized designs | section 3 | methods |
| Morris (2008), *ORM*, pre-post-control effect sizes | F37 | methods (Kogan and Laursen's d) |
| Hedges, Tipton, Johnson (2010), *Research Synthesis Methods*; Tipton (2015) | F13 | robust variance estimation |
| Lakens (2013), *Frontiers in Psychology* | N9 | the within-subject d's |
| Borenstein, Hedges, Higgins, Rothstein, *Introduction to Meta-Analysis* (2009; 2nd ed. 2021); Hedges, Olkin (1985); Hunter, Schmidt (1990/2004) | section 3 | standard texts |
| Chinn (2000); Hasselblad, Hedges; McGraw, Wong; Simpson (2021) | F38, section 3 | conversions, CLES, a critique of benchmarks |
| WWC review of Rohrer et al. 2020; IES award page | F21 | "meets standards without reservations"; a district standardized test was also collected (its result is not given) |
