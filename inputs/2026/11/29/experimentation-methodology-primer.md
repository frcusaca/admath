<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-CAehi-Property-1.0 -->
# Experimentation Methodology Primer: How Learning Research Is Designed

*Companion to the "Statistics Primer" and the "Annotated Evidence Edition". Audience: a technically trained adult and a course-builder agent. This doc covers how the data were **generated**. The statistics primer covers how they were **summarized**.*

**Organizing idea.** Every study in the report answers one of four kinds of question, and each kind has its own design family:

| Question type | Example from the report | Design family | Sections |
|---|---|---|---|
| **Does method A cause more learning than B?** | Interleaving vs blocking | Experiments: lab RCT, classroom or cluster RCT, quasi-experiment | 1–4 |
| **For whom or when does it work?** | Coherent text helps novices; gappy text helps experts | Factorial / aptitude × treatment interaction (ATI) | 5 |
| **What do readers actually do?** | Mathematicians' vs students' eye movements on proofs | Process tracing: think-aloud, eye-tracking, observation | 6 |
| **What is in the materials?** | Share of textbook exercises solvable by copying | Content analysis | 7 |
| **What does the whole literature say?** | g = 0.55 for self-explanation | Systematic review and meta-analysis; practice guides | 8–9 |

---

## 1. Causal inference in one page

We want the effect of method A versus B on a learner. That means comparing the same learner's outcome under A, $Y(A)$, with the outcome under B, $Y(B)$. Only one of these is ever observed. This is the **fundamental problem of causal inference** (the potential-outcomes framework of Rubin and Neyman).

**Randomization** solves the problem *on average*. If a coin decides who gets A, then the groups differ only by chance on every pre-existing trait, measured or not. The difference in group means is then an unbiased estimate of the **average treatment effect (ATE)**.

The typical alternative is that students, teachers or schools *choose* method A. The difference then mixes the effect of A with whatever led people to choose it, such as motivation or stronger teachers. This is **selection bias** or **confounding**.

**Internal validity** asks whether the difference was caused by the manipulation. **External validity** asks whether the effect generalizes to other people, materials, settings and outcome measures. Lab RCTs maximize internal validity. Field studies trade some of it for external validity.

---

## 2. Experimental designs used in the report

### 2.1 Between-subjects randomized experiment (lab)

- **Design:** each participant is randomly assigned to exactly one condition. Most lab studies in the self-explanation, worked-example and signaling meta-analyses use this.
- **Typical setup:**
  - 40–150 undergraduates, often paid or receiving course credit
  - a 10–60 minute learning phase on novel material
  - a test immediately afterward, or after a short delay of a day to a week
- **Strengths:** clean causality and tight control of materials and timing.
- **Weaknesses:**
  - Short exposure, artificial materials and adult samples.
  - The outcome is usually a researcher-made test closely aligned with the material.
  - Effect sizes tend to be larger than in classroom trials.
- **Example: Hodds et al. (2014), Experiment 1.**
  - 76 math undergraduates, randomized 38/38 to a self-explanation training booklet or a control reading passage.
  - Proof comprehension test with 14 items; split-half reliability .73.
  - ANCOVA controlling for study time. Result: d = 0.95.

### 2.2 Within-subjects (repeated measures) design

- **Design:** each participant experiences all conditions. Many generation-effect studies interleave "generate" and "read" items in one list.
- **Requires counterbalancing:** different participants get different orders or item-to-condition assignments, so condition is not confounded with order, practice or fatigue.
- **Strengths:**
  - Each person serves as their own control, which removes between-person variance.
  - High statistical power with small N.
- **Weaknesses:**
  - **Carryover:** experiencing A changes how you do B. This is why a within-subject proof study can't easily "untrain" self-explanation.
  - **Mixed-list artifacts:** generated items may draw attention away from read items in the same list.
  - Effect sizes are on a different scale (see Stats §3).
- **Example: Hodds et al. (2014), Experiment 2.**
  - 28 analyzed participants read one proof, then did the training or control activity, then read a second proof.
  - Four counterbalanced groups crossed condition with proof order.
  - Analysis was an ANCOVA with the first-proof score as covariate. This is a *mixed* design: within-person pre/post and between-person condition.

### 2.3 Cluster-randomized controlled trial (field)

- **Design:** whole groups such as classes or schools are randomized, because teaching happens to groups.
  - **Blocking or stratification:** randomizing *within* teacher, school or prior-score bands balances those factors by design.
  - **Analysis:** multilevel models, or cluster-robust SEs (Stats §4).
  - **Power:** depends more on the number of clusters than the number of students.
- **Example: Rohrer et al. (2020), the gold standard in the report.**
  - **Sample:** 54 grade-7 classes taught by 15 teachers in 5 Florida schools, 787 students analyzed.
  - **Preregistered** on OSF.
  - **Randomization within teacher:** each teacher had at least one class in each condition. This separates "interleaving" from "good teacher".
  - **Same problems, different order:** both arms saw identical practice problems and only the sequence changed. Filler problems were arranged the opposite way to disguise the manipulation. This is an unusually tight control for a field study.
  - **Test:** an unannounced 16-item test about a month after the final review, with items blocked by type and none seen before. Scored blind to condition by two independent scorers; Cronbach's α = .89.
  - **Attrition:** low (8.9% vs 7.2%). WWC rated the study "Meets WWC standards without reservations".
  - **Limitations:**
    - Author-developed outcome test.
    - One district.
    - Time-on-task not measured; teachers reported that interleaved sheets took longer, which is a possible confound.
    - Per-problem-type effects were confounded with scheduling.

### 2.4 Quasi-experimental designs (no random assignment)

These are used when randomization is infeasible.

- **Nonequivalent comparison groups:** existing sections labeled "IBL" and "non-IBL" are compared after adjusting for measured covariates.
- **Statistical adjustment** (ANCOVA, regression) or **propensity scores:** the propensity score is the modeled probability of being in the treatment group given covariates. It is used for matching, weighting, stratification, or as a covariate.
- **Matching:** each treated person is paired with similar control people on key variables.
- **Key assumption: no unmeasured confounders** ("selection on observables"). This assumption is not testable.
- **WWC rule:** quasi-experiments can at most "Meet standards *with reservations*", and only if the groups were equivalent at baseline.

**Examples:**

- **Laursen et al. (2014).**
  - About 100 sections at four universities, labeled IBL or non-IBL by each campus. Labels were confirmed with 4–8 observation visits per section.
  - Outcome: **self-reported** learning gains (SALG-M survey) plus attitude surveys before and after the course.
  - Analysis: ANOVAs with IBL × gender as factors, a propensity-score covariate, and three belief covariates.
  - Effect sizes of about 0.24–0.31 for IBL. The gender gap seen in non-IBL courses (≈ 0.40–0.46) was absent in IBL courses.
  - Content tests were impossible because courses differed.
- **Kogan & Laursen (2014).**
  - **Academic records** of 3,212 students at two institutions.
  - Honors IBL calculus students were matched 2:1 on an academic index (high-school GPA plus SAT/ACT), then major, year, gender and ethnicity. Other courses used statistical controls.
  - Nonparametric tests because grades were non-normal. GLM-adjusted marginal means. Morris pre-post-control effect sizes for subgroups.
- **Hodds et al. (2014), Experiment 3.**
  - In-lecture assignment by **student ID parity** (odd vs even). This is effectively random if ID parity is unrelated to ability, but it is not a formal randomization.
  - 107 students analyzed. A 20-day delayed test.
  - Effect: d = 0.41 immediately, 0.35 at delay.

### 2.5 Factorial designs

Factorial designs cross two or more manipulated factors, for example (worked example vs problem) × (prompt vs no prompt). They allow tests of **interactions**: does the effect of one factor depend on the other? Barbieri et al.'s finding that self-explanation prompts *reduced* the worked-example benefit is the kind of question an interaction answers. In that meta-analysis it was estimated across studies, as a moderator.

---

## 3. Measurement: what "learning" means in these studies

### 3.1 Outcome types

| Outcome | What it tests | Typical size of effects |
|---|---|---|
| **Retention / recall** | Reproducing studied information (free recall, cued recall, recognition) | Larger |
| **Comprehension** | Answering questions about the meaning and structure of material | Medium |
| **Near transfer** | Solving new problems of the same type | Medium |
| **Far transfer** | Applying ideas to a different structure or context | Smaller and less reliable |
| **Standardized achievement** | Broad, independently developed tests (for example state assessments) | Smallest. This is the scale for Kraft's benchmarks. |
| **Self-reported gains or attitudes** | Perceived learning, confidence, interest | Not interchangeable with measured learning |

The same intervention can show g = 0.53 for retention but 0.33 for transfer, as in Schneider et al.'s signaling meta-analysis. Always ask which column a number comes from.

### 3.2 Timing

- **Immediate tests** favor methods that boost short-term performance.
- **Delayed tests** of days to months reveal "desirable difficulties". Spacing, interleaving and testing often look *worse* during practice and better at delay. Rohrer's month-long delay is part of why its result matters.

### 3.3 Researcher-made vs independent measures

- **Treatment-inherent or researcher-made tests** align closely with what was taught, and they reliably give larger effects (Cheung & Slavin, 2016).
- **Independent measures** generalize better but are noisier for any specific intervention.
- WWC records which kind each finding used. For example, Rohrer's main finding is on an "author developed 7th grade math test".

### 3.4 Reliability: how consistent is the measure?

- **Cronbach's α** (internal consistency): Rohrer .89.
- **Split-half reliability:** Hodds .64–.73. Modest, typical for short researcher tests.
- **Inter-rater agreement** when humans score answers:
  - percent agreement (Rohrer: 83 discrepancies in 12,592 scored items)
  - **Cohen's κ**, which corrects for chance agreement (Adesope's coding: κ = .96)

Low reliability **attenuates** effect sizes toward zero (Stats §2).

### 3.5 Validity: does it measure the intended construct?

- **Content validity** comes from expert design of items.
- **Construct validity** asks whether scores behave as theory predicts. Hodds used a principal-component analysis with a scree test to check that the comprehension test was one-dimensional.
- **Frameworks** help. Mejía-Ramos et al. (2012) define seven dimensions of proof comprehension, and Hodds built two items per dimension.

---

## 4. Threats to validity: a catalogue

| Threat | Description | Where it bites in the report | Mitigation |
|---|---|---|---|
| **Selection bias** | Groups differ before treatment | IBL studies (honors sections; instructors who volunteered) | Randomize; match; propensity scores; test baseline equivalence |
| **Attrition** | Differential dropout changes group composition | Classroom trials | Report overall and differential attrition (WWC thresholds) |
| **Time-on-task confound** | The treatment group simply spends more time | Interleaving (longer worksheets); self-explanation (Bisra: g = .72 when the SE group got more time vs .41 with equal time) | Equalize time, or measure and adjust for it |
| **Novelty / Hawthorne effects** | Being studied or doing something new improves effort | Short interventions | Active controls; longer duration |
| **Experimenter expectancy** | Researchers who designed the method run and score it | Many lab and PF studies | Blind scoring (Rohrer); independent replication |
| **Treatment-aligned measures** | The test rewards exactly what the treatment practiced | Most lab work | Add independent or standardized measures |
| **Contamination / spillover** | Control students receive part of the treatment | Within-teacher designs (teachers might change their teaching in all classes) | Fidelity monitoring; Rohrer's identical problem sets |
| **Weak control condition** | Comparison is "nothing" rather than a credible alternative | Testing vs filler (g = .93) vs restudy (g = .51) | Use active comparisons that represent business-as-usual |
| **Small-sample inflation** | Small studies that get published report inflated effects | Meta-analyses dominated by small lab studies | Preregistration; large trials; bias corrections |
| **Survivorship** | Only those who succeeded are observed | "Mathematicians learned from Rudin" | Look for studies that track everyone who started |
| **Self-report ≠ learning** | Perceived gains can diverge from measured gains | IBL survey outcomes | Pair surveys with performance measures |

---

## 5. "For whom does it work?" Aptitude × treatment interaction designs

Expertise reversal and text-coherence reversal are claims about **interactions**: method A beats B for novices and B beats A for experts. Testing this requires:

1. **A measured learner characteristic.** Prior knowledge is usually measured by a pretest and then split into high/low or used continuously.
2. **Random assignment to treatment within levels of that characteristic.**
3. **A test of the interaction term**, ideally with prior knowledge as a continuous variable. Median splits throw away information and can create spurious interactions.

**Examples:**

- **McNamara, Kintsch, Songer & Kintsch (1996).**
  - Two experiments, with junior-high students reading biology text in versions of varying coherence.
  - Experiment 1 showed advantages of globally coherent and explanatory text overall.
  - Experiment 2 crossed local and global text coherence with background knowledge and with the *level* of understanding measured: text-based recall vs inference and problem-solving questions.
  - Finding: high-knowledge readers did better on deep questions after *low*-coherence text.
  - Small samples per cell are typical of this era. Treat the finding as an influential pattern that later studies have partly qualified, for example Ozuru, Dempsey & McNamara (2009) on reading skill.
- **Kalyuga et al. (2003).** A **narrative review** synthesizing a series of interaction experiments. It is not itself an experiment or a meta-analysis.
- **Schneider et al. (2018)** tested prior knowledge as a *meta-analytic moderator*. Signaling helped both low- (g = 0.42) and high-knowledge learners (g = 0.67) on retention, which does not support expertise reversal for signaling. This is a between-study comparison, which is weaker evidence than a within-study interaction.

**Generalization rule:** an ATI found within studies (randomized, same materials) is stronger than one inferred from comparing *different* studies of novices and experts.

---

## 6. Process-tracing methods: what readers actually do

These methods describe **behavior**. They do not show that a behavior *causes* better learning, unless the behavior itself is manipulated, as in Hodds's training.

### 6.1 Think-aloud (verbal protocol) studies

- **Procedure:** participants verbalize their thoughts while reading or solving, and the recordings are transcribed and **coded** into categories, for example Ainsworth & Burcham's self-explanation categories (principle-based, goal-driven, monitoring).
- **Analysis:** counts per category compared across groups. Hodds used Mann–Whitney U tests with Bonferroni correction for multiple comparisons.
- **Reactivity:** talking aloud can change thinking. Inglis & Alcock made it optional for this reason.
- **Small-N observational versions:**
  - Shepherd, Selden & Selden (2012) observed 11 precalculus and calculus students reading their own textbooks.
  - Shepherd & van de Sande (2014) compared novices, graduate students and mathematicians and built a descriptive framework. This is qualitative research: it generates hypotheses rather than estimating effects.

### 6.2 Eye-tracking

- **Equipment:** a remote tracker records gaze positions, for example the Tobii T120 at 60 Hz used by both Loughborough studies.
- **Fixations:** algorithms classify gaze into *fixations* (pauses that take in information) and *saccades* (jumps).
- **Common measures:**
  - **Dwell time** on regions of interest, for example formulas vs words
  - **Mean fixation duration**, an index of processing effort
  - **Between-line saccades**, moves back and forth between proof lines, an index of checking logical connections
  - **Specific gaze sequences**, for example x → x−1 → x at steps that need an unstated justification
- **Inglis & Alcock (2012):**
  - 18 first-year undergraduates vs 12 mathematicians validating 6 purported proofs.
  - Analysis: t-tests and mixed ANOVAs, with Greenhouse–Geisser correction for sphericity.
  - Findings:
    - Students spent 55% of their time on formulas vs 45% for mathematicians (interaction ηp² = .24).
    - Mathematicians made more between-line saccades (78.8 vs 53.3 per proof, d = 0.80).
    - Mathematicians made more "warrant-seeking" gaze sequences at steps requiring an implicit justification.
  - Caveats: a **quasi-experimental group comparison** (expertise is not assigned), small N, and short proofs. Weber & Mejía-Ramos argued the proofs were too short to test whether experts skim first.

### 6.3 Classroom observation protocols

Trained observers record what happens in class, often in timed segments: who talks, and what activity is under way. Laursen's team made 4–8 visits per section, averaging 313 minutes, to *verify* that "IBL" sections actually differed from "non-IBL" ones. This kind of verification is called a **fidelity of implementation** check.

---

## 7. Content analysis of textbooks

- **Design:** a descriptive study of *materials*, not learners.
  1. Define a coding framework.
  2. Sample texts and exercises.
  3. Have trained coders classify each unit.
  4. Report proportions.
- **Lithner (2004)** classified 598 calculus exercises by the reasoning needed to solve them: could they be solved by copying a worked example in the text (imitative), by modifying one locally, or only by global creative reasoning?
- **Thompson, Senk & Johnson (2012)** coded the properties and exercises on exponents, logarithms and polynomials in 20 high-school textbooks. They recorded whether each property was justified, and how: with a general argument or with a specific case.
- **Quality markers:**
  - an explicit coding manual
  - **inter-rater reliability** (κ or percent agreement on a double-coded subset)
  - a clear sampling frame (which books, which chapters)
- **Interpretation limits:** content analysis shows what students are *offered*, not what they learn. The causal link from the 70% imitative exercises to rote learning comes from separate experiments (Lithner and colleagues' later creative vs algorithmic reasoning studies).

---

## 8. Systematic reviews and meta-analyses: the workflow

A meta-analysis is itself a study, with its own design decisions. The standard workflow follows PRISMA reporting guidelines:

1. **Question and protocol.** Define population, intervention, comparison and outcomes (PICO). Ideally preregister the protocol, for example on PROSPERO or OSF.
2. **Search.** Databases (ERIC, PsycINFO, Web of Science…), reference lists and contact with researchers for unpublished work. Bertsch et al. solicited "file-drawer" studies.
3. **Screening.** Title and abstract screening, then full text, against **inclusion criteria**, which define what the pooled number means. Examples:
   - Bisra required between-subjects designs and no confounding with other tactics.
   - Barbieri reported screening 8,033 abstracts down to 55 studies, including both experimental and quasi-experimental designs.
4. **Coding.** Extract effect-size data and moderators such as grade, setting, outcome type and delay. Double-code a subset and report reliability (Adesope: κ = .96 on about 30%).
5. **Effect-size computation.** Convert everything to one metric, usually g, and decide how to handle within-subject and cluster designs (Stats §3–4).
6. **Dependence.** Average, use three-level models, or use RVE (Stats §7.6).
7. **Model.** Fixed vs random effects (Stats §7.1–7.2).
   - Adesope chose **fixed effects** despite I² = 81%. Their random-effects estimate was larger: 0.70 vs 0.61.
   - Most modern education meta-analyses use random effects. Freeman et al. explicitly chose random effects to accommodate variation in implementation.
8. **Heterogeneity and moderators.** Report Q, I², ideally τ and prediction intervals. Then run subgroup analyses and meta-regression.
9. **Sensitivity and bias.** Check outliers, leave-one-out influence, and publication bias (Stats §8).
10. **Interpretation.** State certainty, for example with GRADE in medicine. Most education meta-analyses do not use formal certainty ratings.

**Meta-analysis quality varies a lot.** In the report:

| Meta-analysis | Model | Dependence | Bias methods | Notable choice |
|---|---|---|---|---|
| Bertsch 2007 | Hunter–Schmidt, bare-bones | Sensitivity check (276 averaged vs 445) | None | Glass-type d; CI-overlap moderator tests |
| Ginns 2006 | Weighted mean d (details not verified here) | — | — | 50 studies; element interactivity as moderator |
| Adesope 2017 | **Fixed effect** | Collapsed same-sample effects | Fail-safe N only | Winsorized 5 outliers |
| Bisra 2018 | Random effects (CMA) | One effect per contrast | Fail-safe N | Between-subjects only |
| Schneider 2018 | Weighted mean g+ (model not verified here) | — | — (not verified) | 103 studies; separate retention and transfer |
| Sinha & Kapur 2021 | Three-level (per methods citation) | Nested comparisons | Bias-corrected estimate (method not verified) | 81 experimental + 85 quasi-experimental comparisons |
| Barbieri 2023 | **RVE** | RVE | — (not verified) | Math only; experimental and quasi-experimental studies |
| Freeman 2014 | Random effects | — | Trim-and-fill, fail-safe N | Undergraduate STEM; exams and failure rates |

---

## 9. Practice guides and evidence ratings (IES / What Works Clearinghouse)

The **What Works Clearinghouse** reviews individual studies against design standards:

| Rating | Requires |
|---|---|
| **Meets standards without reservations** | An RCT with low overall and differential attrition |
| **Meets standards with reservations** | An RCT with high attrition, or a quasi-experiment, that shows baseline equivalence |
| **Does not meet standards** | Neither of the above |

WWC also reports an **improvement index**, the U3 percentile shift minus 50 (Stats §6).

**IES Practice Guides** bring in an expert panel that issues recommendations, each tagged with a **level of evidence**:

| Level | Meaning |
|---|---|
| **Strong** | Multiple high-quality causal studies with consistent positive effects, generalizable to the target population |
| **Moderate** | Causal evidence with some limits on generalizability or consistency, or strong correlational evidence with theory |
| **Minimal (2012+) / Low (2007 guides)** | Expert opinion, theory, or limited causal evidence. *Not* evidence of ineffectiveness. |

The 2012 problem-solving guide for grades 4–8 found only 38 of more than 3,700 screened studies met WWC standards. That gives a sense of how thin rigorous classroom evidence is at your children's ages.

---

## 10. Mapping evidence strength to decisions (for the course-builder agent)

| Strength tier | What qualifies | How to use it in course design |
|---|---|---|
| **A** | Preregistered classroom RCT at a similar age, delayed test (Rohrer); a consistent set of such trials | Default design choice; adopt directly |
| **B** | Random-effects meta-analysis of many RCTs with consistent direction; moderator subgroup matching your learners has adequate k | Adopt, but expect a smaller effect than the pooled mean; monitor |
| **C** | Lab RCTs with adults or undergraduates; single studies; quasi-experiments with good controls | Plausible principle; pilot it and watch for age mismatch |
| **D** | Process-tracing, expert–novice comparisons, content analysis, self-report surveys | Hypothesis-generating; useful for *what to look for*, not *what works* |
| **E** | Expert opinion, author testimony, survivorship anecdotes | Inspiration only |

**Mapping the report's findings:**

| Tier | Findings |
|---|---|
| A | Interleaving (Rohrer, grade 7) |
| B | Practice testing; self-explanation; worked examples (math-specific); signaling (but n.s. at primary level and in math in Schneider) |
| B/C | Productive failure for older students (quasi-experimental half; grades 2–5 reverse); generation effect (lab; within-subject inflation) |
| C | Proof self-explanation training (undergraduates); e-Proof retention deficit; coherence reversal |
| D | Eye-tracking expert–novice studies; textbook content analyses; IBL survey outcomes |
| E | "Mathematicians learned from terse books" |
