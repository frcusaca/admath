<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-CAehi-Property-1.0 -->
# Terse "Classical" Math Texts and How Children Learn — Annotated Evidence Edition

*This edition updates the original research report (Nov 27, 2026). Every quantitative claim now carries a **method note** giving the study design, the effect-size metric, the analysis or meta-analytic model, and how that study departs from the standard methods. The notes cross-reference two companion docs:*

- ***Statistics Primer*** *(cited as **[S§n]**)*
- ***Experimentation Methodology Primer*** *(cited as **[M§n]**)*

*Corrections to the original are marked **⚠ Correction**. Derived numbers, such as U3 percentiles and cluster-adjusted CIs, are my calculations from published figures. They are labeled as such and reproduced in Statistics Primer Appendix A.*

**Method-note legend.** Each note follows the pattern

> ▸ **Design** · **Metric** · **Model / inference** · **Variations from standard** · **Evidence tier** (A–E, see [M§10])

---

## Part 1. Study ledger (lookup table)

U3 is the percentile of the control group reached by the average treated learner, assuming normal distributions ([S§6]).

| # | Claim in report | Source | Design | N / k | Metric | Model / analysis | Key variations & caveats | U3 | Tier |
|---|---|---|---|---|---|---|---|---|---|
| L1 | Interleaving: 61% vs 38%, **d = 0.83** [0.68, 0.97] | Rohrer, Dedrick, Hartwig & Cheung 2020, *J Educ Psych* | **Cluster RCT**, preregistered; 54 classes randomized *within* 15 teachers; grade 7 | 787 students | Cohen's d, student-level pooled SD | 2-level HLM (REML) with teacher fixed effects; effect 22.17 pts (SE 2.47) | CI ignores clustering; my cluster-adjusted ≈ [0.64, 1.01]. Author-made test, ~1-month delay; time-on-task unmeasured. | 80% | A |
| L2 | Generation effect **0.40 SD** | Bertsch, Pesta, Wiscott & McDaniel 2007, *Mem & Cog* | Meta-analysis of lab studies, mostly word lists, adults | 86 studies, 445 effects, 17,711 people | Glass-type d (divided by control SD) | **Hunter–Schmidt bare-bones**, n-weighted; 95% CI .38–.42 | Within-subj d = .50 vs between .28; sampling error explains only 11% of variance; no publication-bias analysis; no credibility interval | 66% | B/C |
| L3 | Practice testing **g = 0.61** | Adesope, Trevisan & Sundararajan 2017, *RER* | Meta-analysis, lab + classroom, all ages | 118 articles, 272 effects, 15,427 people | Hedges' g | **Fixed-effect** (CMA); CI [.58, .65] | I² = 81%; random-effects g = 0.70. vs **restudy g = 0.51**; vs filler/none 0.93. Fail-safe N only; 5 outliers winsorized. | 73% (vs restudy 70%) | B |
| L4 | Self-explanation prompts **g = 0.55** | Bisra, Liu, Nesbit, Salimi & Winne 2018, *Ed Psych Rev* | Meta-analysis; **between-subjects only** | 64 reports, 69 effects, 5,917 people | Hedges' g | Random effects (CMA); CI [.45, .65]; I² = 65% | vs instructional explanation g = .35; math g = .44 (k = 16); elementary .48 (k = 10); fail-safe N only | 71% | B |
| L5 | Split attention / contiguity **d = 0.85** | Ginns 2006, *Learning & Instruction* | Meta-analysis, multimedia lab studies | 50 studies | Weighted mean d | CI 0.68–1.02 (as cited by Beege et al. 2019) | Element-interactivity split (0.78 vs 0.28) **not verified** against the paper; bias analysis not checked | 80% | B/C |
| L6 | Signaling **g+ = 0.53** retention, **0.33** transfer | Schneider, Beege, Nebel & Rey 2018, *Ed Research Review* | Meta-analysis, mostly lab; ~14% secondary-school participants | 103 studies, 12,201 people; 139 retention + 70 transfer comparisons | Weighted mean g ("+" = pooled) | Model details not verified here | ⚠ Prior knowledge: both groups benefit, *high*-knowledge numerically more (ret .67 vs .42). Primary school n.s. (.19/.21). Math n.s. | 70% / 63% | B |
| L7 | Coherence reversal (gappy text helps experts) | McNamara, Kintsch, Songer & Kintsch 1996, *Cognition & Instruction* | 2 experiments; **aptitude × treatment** (coherence × background knowledge); junior-high students, biology text | Small per cell (not verified) | Mostly ANOVA interactions | — | Domain is biology, not math; median-split-era methods; later partly qualified | — | C |
| L8 | Expertise reversal | Kalyuga, Ayres, Chandler & Sweller 2003, *Ed Psychologist* | **Narrative review** of interaction experiments | — | — | — | Not a meta-analysis; no pooled estimate | — | B/C |
| L9 | Productive failure (PS-I > I-PS) **g = 0.36** [0.20, 0.51] | Sinha & Kapur 2021, *RER* | Meta-analysis; **81 experimental + 85 quasi-experimental** comparisons | 53 studies, 166 comparisons | Hedges' g | Three-level random effects (per methods citation) | ⚠ 0.36 is for **conceptual knowledge & transfer** outcomes. High-fidelity PF 0.37–0.58. **Grades 2–5 g = −0.09.** Bias-"corrected" 0.87 rests on strong assumptions. | 64% | B/C |
| L10 | Worked examples in math **g = 0.48** | Barbieri, Miller-Cotto, Clerjuste & Chawla 2023, *Ed Psych Rev* | Meta-analysis, elementary → adult, math only; experimental & quasi-experimental | 43 articles, 55 studies, 181 effects | Hedges' g | **Robust variance estimation (RVE)**; p = .01 | Adding self-explanation prompts *reduced* the benefit; correct-only examples best; poster version reported I² ≈ 94% | 68% | B |
| L11 | Self-explanation training improves proof comprehension | Hodds, Alcock & Inglis 2014, *JRME* | Exp 1: lab RCT (n = 76); Exp 2: mixed within/between (n = 28) + eye-tracking; Exp 3: in-lecture, ID-parity assignment (n = 107), 20-day delay | 211 total | d (formula not stated); ηp² | ANCOVA; mixed ANOVA | Exp 1 d = 0.95 (raw means give 0.975); Exp 3 d = 0.41 immediate, 0.35 delayed. Short researcher tests (split-half .64–.73). Undergraduates. | 83% / 66% | C |
| L12 | e-Proofs: similar immediately, worse at 2 weeks | Roy, Alcock & Inglis (2017 study cited) | Lab experiment, immediate + delayed tests, eye-tracking | Not verified | — | — | Undergraduates; one proof topic | — | C |
| L13 | Experts attend to implicit warrants | Inglis & Alcock 2012, *JRME* | **Expert–novice comparison** (quasi-experimental), eye-tracking | 18 undergraduates, 12 mathematicians; 6 proofs | t, ANOVA, ηp², d | Mixed ANOVA, Greenhouse–Geisser | Students 55% vs 45% time on formulas; saccades d = 0.80. Expertise not assigned; short proofs. | — | D |
| L14 | Mathematics Reading Framework | Shepherd & van de Sande 2014; Shepherd, Selden & Selden 2012 | Qualitative think-aloud / observation | 11 students (2012) | — | Coding | Hypothesis-generating | — | D |
| L15 | ~70% of calculus exercises solvable by imitating examples | Lithner 2004, *J Math Behavior* | **Content analysis** of one textbook | 598 exercises | Proportions | Coding framework | Describes materials, not learning; one book | — | D |
| L16 | ~50% of properties justified; < 6% of exercises proof-related | Thompson, Senk & Johnson 2012, *JRME* | Content analysis | 20 high-school textbooks | Proportions | Coding | Three topics (exponents, logs, polynomials) | — | D |
| L17 | IBL removes gender gap in self-reported gains | Laursen, Hassi, Kogan & Weston 2014, *JRME* | **Quasi-experiment**; sections self-labeled, observation-verified | 4 universities, ~100 sections; N = 573–902 surveyed | SMD from unadjusted means, total SD | 2-way ANOVA + propensity covariate | Outcomes **self-reported** (SALG-M); IBL ES 0.24–0.31; non-IBL gender gap 0.40–0.46 | — | C/D |
| L18 | IBL helps low achievers' later grades | Kogan & Laursen 2014, *Innov High Ed* | Quasi-experiment on academic records; 2:1 matching (honors calculus) or statistical controls | 3,212 students, 2 institutions | Morris pre-post-control d; marginal means | GLM; nonparametric tests | ⚠ Low achievers in intro-to-proof course: subsequent required-course GPA 2.41 vs 1.95 (≈ 0.46 points). The "0.3–0.4" figure is the Colorado team's summary. | — | C |
| L19 | Active learning: failure 21.8% vs 33.8%, OR 1.95; exams +0.47 SD | Freeman et al. 2014, *PNAS* | Meta-analysis, undergraduate STEM courses | 225 studies (158 exam, 67 failure) | Weighted SMD; log odds ratio | **Random effects**; trim-and-fill; fail-safe N | OR 1.95 ≈ d 0.37; risk ratio 1.55. Pooled OR ≠ OR of pooled rates (1.83). | 68% | B |
| L20 | IES practice guide recommendations ("strong", "moderate", "low/minimal") | Pashler et al. 2007; Woodward et al. 2012; Star et al. 2015 | Expert-panel synthesis with WWC evidence ratings | 2012 guide: 38 of 3,700+ studies met standards | Levels of evidence | [M§9] | "Minimal/low" ≠ "doesn't work" | — | varies |

---

## Part 2. Corrections and clarifications to the original report

1. **Practice testing (L3).** The original reported g = 0.61 without context.
   - It is a **fixed-effect** estimate even though heterogeneity was large (I² = 81%). The random-effects estimate is 0.70.
   - For a parent choosing *test yourself* versus *reread*, the relevant number is **g = 0.51 vs restudy**.
   - The only publication-bias check was fail-safe N, which is weak [S§8].
2. **Signaling (L6).** ⚠ The original said prior knowledge "did *not* moderate" the effect.
   - More precisely, signaling was significant for both low- and high-prior-knowledge learners, and *numerically larger* for high-knowledge learners. That is evidence against expertise reversal *for signaling*.
   - Also omitted before: effects at **primary-school level were not significant** (g ≈ 0.2), and the effect in **mathematics** was not significant. The authors attribute this to text-light, abstract math materials.
   - So the case for boxed, signposted definitions rests more on *contiguity and retrieval* logic than on signaling meta-analytic data for young math learners.
3. **Productive failure (L9).** ⚠ g = 0.36 refers to **conceptual-knowledge and transfer outcomes**, not all outcomes.
   - About half the comparisons were quasi-experimental.
   - The grades 2–5 estimate (g = −0.09) was reported without a CI in the source I checked.
   - The bias-"corrected" g = 0.87 is *larger* than the uncorrected estimate, which is unusual. The correction method was not verified.
4. **Generation effect (L2).**
   - The 0.40 pools within-subject (0.50) and between-subject (0.28) designs. The between-subject number is closer to "one child does A, another does B" [S§3].
   - The analysis applied no publication-bias correction.
   - A newer, separate multilevel meta-analysis of generation with *texts* (Schindler & Richter, 2023) found g = 0.41, which falls to 0.28 after trim-and-fill.
5. **Interleaving (L1).** The reported CI treats students as independent [S§4].
   - My cluster adjustment from the published variance components gives roughly [0.64, 1.01]. The conclusion is unchanged.
   - The outcome was an **author-developed test**. Expect smaller effects on standardized tests [S§10].
6. **Split attention (L5).** d = 0.85 (CI 0.68–1.02) is confirmed via a secondary citation. The element-interactivity subgroup values (0.78 vs 0.28) could not be verified and should be treated as unconfirmed.
7. **Worked examples (L10).** Barbieri et al. included **quasi-experimental** studies according to their abstract, and used RVE. The surprising negative effect of prompts is a *between-study moderator* result, not a within-study experiment [M§5].
8. **IBL grades (L18).** The paper's own numbers for low achievers are 2.41 vs 1.95 grade points in later required courses. The "0.3–0.4" quoted originally comes from a research-team summary.
9. **Self-explanation training (L11).** "Gains lasted" refers to a **20-day** delayed test in Experiment 3, where d fell from 0.41 to 0.35. Assignment in that experiment was by student-ID parity, not formal randomization.

---

## Part 3. The report, annotated

### TL;DR

The research supports half of the classical style and argues against the other half.

- **Supported:** the effortful parts. Making students generate steps, retrieve facts from memory, explain gaps to themselves, and mix up their practice.
- **Not supported for novices:** hidden definitions, unsignposted gaps and unguided struggle. These mostly add extraneous load and reward readers who already know enough to fill the holes.

No study has tested "the classical terse textbook" as a whole. The verdict combines lab-tested cognitive principles with a smaller body of mathematics-education research, mostly with undergraduates and mathematicians.

> ▸ **Evidence base overall:** the principles rest on Tier B meta-analyses (mostly lab, mostly adults) plus one Tier A classroom RCT (interleaving, grade 7). The math-reading findings are Tier C–D [M§10]. The synthesis "classical style = filter, not teacher" is an **inference**, not a tested hypothesis.

### Key findings

**1. No study has tested the package, but its parts have been studied.** The relevant evidence comes from cognitive load theory, memory research, and mathematics-education studies of reading textbooks and proofs.

**2. Effortful processing is well supported.**

- Generation effect: 0.40 SD, from 445 effect sizes in 86 studies.
  > ▸ L2: Hunter–Schmidt bare-bones meta-analysis, Glass-type d, mostly adult word-list lab studies; no bias analysis. **Tier B/C.** Use the between-subjects 0.28 as the classroom-relevant figure.
- Practice testing: g = 0.61.
  > ▸ L3: **fixed-effect** meta-analysis despite I² = 81% (random-effects 0.70). vs restudy 0.51. Illustrative prediction interval ≈ −0.4 to 1.8 [S§7.3]: robust on average, highly variable across implementations. **Tier B.**
- Self-explanation prompts: g = 0.55 across 69 effect sizes.
  > ▸ L4: random effects, between-subjects only; I² = 65%; math subset g = .44, elementary .48. vs being *given* an explanation .35. **Tier B.**
- Interleaved math practice: 61% vs 38%, d = 0.83, in a 54-class randomized trial.
  > ▸ L1: **preregistered cluster RCT**, randomized within teacher, blind double scoring, low attrition, WWC "meets standards without reservations". d from student-level pooled SD; reported CI ignores clustering. Author-made test. **Tier A**, the strongest single study in the report.

**3. Hidden or scattered information is not supported.**

- Integrating related information reduces split attention: d = 0.85 across 50 studies (Ginns, 2006).
- Signaling structure helps retention (g+ = 0.53) and transfer (g+ = 0.33) (Schneider et al., 2018).

> ▸ L5 and L6: lab-dominated multimedia meta-analyses. ⚠ Signaling was **not significant for primary-school learners or for math materials** in Schneider et al. The "make definitions findable" recommendation is therefore best justified by contiguity and search-cost logic plus retrieval-practice evidence. It is not well justified by signaling effect sizes for 10-year-olds. **Tier B for adults, C for this use case.**

**4. Gaps help experts and hurt novices.**

- High-knowledge readers learn more from low-coherence text; low-knowledge readers learn more from coherent text (McNamara et al., 1996).
- Worked examples beat problem solving for novices, and the advantage shrinks or reverses with expertise (Kalyuga et al., 2003).

> ▸ L7: two **aptitude × treatment experiments** with junior-high students reading *biology* text; small cells [M§5]. L8: narrative review, no pooled estimate. These are the most direct evidence for the "filter" hypothesis, and both are **Tier C** for math texts.

**5. Struggle before instruction works best for older students who are given a well-designed problem.**

- Problem-solving-then-instruction beats instruction-first on average: g = 0.36 (Sinha & Kapur, 2021).
- In grades 2–5 the effect was slightly negative: g = −0.09.
- Worked examples in mathematics have a medium effect: g = 0.48 (Barbieri et al., 2023).

> ▸ L9: three-level meta-analysis; **half the comparisons quasi-experimental**; ⚠ 0.36 is for conceptual and transfer outcomes. The grades 2–5 subgroup is a between-study moderator, confounded with topic and design [S§7.5]. L10: RVE meta-analysis, math only. **Both Tier B/C.** Note the tension: PS-I beats I-PS, *and* worked examples beat problem solving. They answer different questions. PF studies compare *orders* of problem solving and instruction. Worked-example studies compare *studying solutions* vs *solving unaided* during practice.

**6. Proof and textbook reading are learnable skills, and short training helps.**

- Brief self-explanation training improved undergraduates' proof comprehension, and the gains lasted (Hodds et al., 2014).
- Several redesigns of the proof format did not beat a plain proof plus the reader's own effort: structured proofs, e-Proofs and generic proofs. e-Proofs gave worse retention after two weeks.

> ▸ L11: three experiments of increasing ecological validity:
> - **Exp 1:** lab RCT, d ≈ 0.95.
> - **Exp 2:** within/between design with eye-tracking. Trained readers moved attention between proof lines more, with no change in reading time.
> - **Exp 3:** in-lecture, ID-parity assignment. d = 0.41, then 0.35 after 20 days.
>
> The drop from 0.95 to about 0.4 as the setting becomes more realistic is typical [S§10]. Plan around **≈ 0.4**. L12: single lab study with a delayed test. **Tier C** (undergraduates).

**7. Mainstream textbooks have the opposite problem: they make things too easy.**

- Lithner (2004): in about 70% of exercises in one widely used calculus text, a solution could be based on searching the solved examples.
- Thompson et al. (2012): about 50% of properties in 20 high-school texts were justified, and fewer than 6% of exercises involved proof-related reasoning.

> ▸ L15 and L16: **content analyses** of materials [M§7]. They describe what is offered, not what students learn. The link to learning comes from Lithner and colleagues' later creative vs algorithmic reasoning experiments. **Tier D** as learning evidence, solid as description.

### Details

#### 1(a) Definitions that are hard to find: an undesirable difficulty

**No research found tests "definitions without an index" directly.** The mechanisms are inferred from split-attention, signaling and retrieval research.

- **Split attention.** Ginns: d = 0.85 across 50 studies, stronger for material high in element interactivity.
  > ▸ L5; the subgroup split is unverified.
- **Signaling.** Schneider et al.: g+ = 0.53 retention, 0.33 transfer.
  > ▸ L6. ⚠ Correction: both prior-knowledge levels benefited (high numerically more). The effect was n.s. at primary level and for math content.
- **"Hunting builds memory"?** The memory benefit comes from **retrieval**, producing information from memory, not from searching a book. This rests on the generation and testing-effect evidence (L2, L3).
  > ▸ This is a **theoretical inference** across literatures. No study compares "searching the book" with "retrieving from memory" for definitions.
- **Math readers.** Shepherd, Selden and Selden (2012) observed 11 good general readers who still struggled with straightforward tasks from their own textbooks. Shepherd and van de Sande (2014) organized the differences between novices and experts into a Mathematics Reading Framework.
  > ▸ L14: qualitative, **Tier D**.

**Bottom line (unchanged):** make definitions easy to *find* and hard to *forget*.

#### 1(b) "It is easy to see," "left to the reader," "clearly": partly desirable

- **Generation effect:** about 0.40 SD.
  > ▸ L2. Within-subject 0.50 vs between-subject 0.28 [S§3].
- **Desirable difficulties (Bjork).** These are theoretical constructs supported by the spacing, testing and interleaving literatures. The key qualifier is that the learner must be able to respond successfully.
- **Self-explanation:** g = 0.55, and it even beat receiving an instructional explanation (g ≈ 0.35).
  > ▸ L4. The 0.35 is the subgroup where the control got an explanation (k = 6, a small subgroup).
- **Worked examples and expertise reversal:** g = 0.48 for worked examples; prompts reduced the benefit.
  > ▸ L10, L8.
- **Text-coherence reversal.**
  > ▸ L7, an ATI design [M§5].
- **Productive failure:** g = 0.36 [0.20, 0.51]; high-fidelity PF 0.37–0.58; bias-corrected 0.87 (treat cautiously); grades 2–5 g = −0.09.
  > ▸ L9. Conceptual and transfer outcomes; about half quasi-experimental.

**Bottom line (unchanged):** gaps help when (i) the reader has the prerequisites, (ii) the gap is signposted as a task, and (iii) the answer is eventually confirmed.

#### 1(c) Durable memory and schemas, and for whom

- **Small facts.** Practice testing g = 0.61. The IES 2007 guide rates quizzing **strong** and spacing **moderate**.
  > ▸ L3 and L20. For the realistic alternative (rereading), use g = 0.51.
- **Schemas and strategy choice.** Rohrer RCT: 61% vs 38%, d = 0.83. Textbooks rarely interleave (Rohrer, Dedrick & Hartwig, 2020, a content analysis).
  > ▸ L1 (Tier A). The textbook-scarcity claim is a **content analysis** (Tier D as learning evidence).
- **Who benefits.** Prior knowledge is the strongest moderator; motivation and self-regulation matter; survivorship confounds anecdotes.
  > ▸ Prior knowledge is supported by ATI experiments (L7, L8) and meta-analytic moderators. Motivation is mostly inferred from the qualitative reading studies (L14). Survivorship is a validity threat [M§4], not a finding.

### 2. Reading mathematical texts and proofs (annotated)

- **Eye-tracking: experts vs novices.** Students spend proportionately more time on surface features; mathematicians shift attention between lines and look for implicit warrants. Weber & Mejía-Ramos debated the interpretation, and Panse et al. (2018) extended the work.
  > ▸ L13: 18 vs 12 participants, six short proofs; group comparison, not an experiment. **Tier D** (describes behavior, does not establish what causes learning).
- **Self-explanation training works.**
  > ▸ L11. Plan for d ≈ 0.4 in realistic settings.
- **Changing proof formats has not clearly helped.** Structured proofs (Fuller, Weber, Mejía-Ramos et al.), e-Proofs (Roy, Alcock & Inglis) and generic proofs (Lew et al., 2020).
  > ▸ L12 plus small lab experiments. **Tier C**, with consistent direction across three different format redesigns.
- **Comprehension assessment model** (Mejía-Ramos et al., 2012). A conceptual framework, later used to build tests (Hodds Exp 1 used two items per dimension).
- **Lithner; Thompson et al.**
  > ▸ L15, L16: content analyses. Lithner's later experiments on creative vs algorithmic practice are separate lab studies (Tier C).
- **DTP critiques** (Thurston, Lamport, Leron) and **Tall & Vinner's** concept image. Essays and theory: **Tier E** as evidence, valuable as framing. Tall & Vinner (1981) is a theoretical paper with illustrative student data.
- **Moore method and IBL.**
  > ▸ L17 (self-report, quasi-experimental, propensity-adjusted) and L18 (records, matched or controlled). **Tier C/D.** The honors-section selection concern applies especially to calculus course G1, which is why matching was used there.
- **Active learning.** Freeman et al.: failure 21.8% vs 33.8%; exam scores +0.47 SD.
  > ▸ L19: random-effects meta-analysis of 225 undergraduate STEM studies. **Tier B.** OR 1.95 ≈ d 0.37; "1.5 times more likely to fail" is the risk ratio (1.55).

### 3. Modern recommendations by level (annotation summary)

The guidance documents are a different *kind* of evidence from studies:

| Document | What it is | How to weight it |
|---|---|---|
| Standards for Mathematical Practice, NCTM *Principles to Actions*, California Mathematics Framework | Standards and expert-consensus documents | Not empirical evidence; Tier E as research, binding or relevant as context |
| IES practice guides | Expert panels grading evidence with WWC standards | **Strong / moderate / minimal (or low)** ratings carry real information [M§9]. The 2007 "strong" items are quizzing and deep questions. In the 2012 guide, monitoring and reflection and visual representations are "strong". |
| Kirschner, Sweller & Clark (2006) | A review / position paper | Argument from cognitive-load evidence; not a meta-analysis |
| AoPS, Beast Academy, Gelfand | Curricula | **No outcome studies found**; design-principle arguments only (Tier E) |
| Halmos, Knuth, Serre, Tao | Expert advice on writing | Tier E; useful for writing materials |

The CMF controversy section reports policy events and disputes and makes no effect-size claims. Sources are official (CDE), professional (AMS Notices) and news.

### 4. Synthesis table, with evidence tiers added

| Feature of classical texts | Verdict | Mechanism (evidence) | Tier | Who it helps |
|---|---|---|---|---|
| Must generate missing steps | Keep, if the gaps are closable | Generation (L2); self-explanation (L4) | B/C | Readers with prerequisites |
| Must recall earlier results | Keep; make it deliberate | Testing (L3); spacing (IES) | B | Everyone |
| Mixed, unlabeled problems | Keep | Interleaving (L1) | **A** | Everyone, including 7th graders |
| Problem before explanation | Keep for older students; always follow with instruction | Productive failure (L9) | B/C | Grades 6+; reversed for grades 2–5 |
| Definitions hidden or scattered | Drop | Split attention (L5); signaling (L6; n.s. for primary and math) | B/C | Nobody; mainly a search cost |
| Unsignposted "clearly" gaps | Convert to explicit prompts | Coherence reversal (L7); expertise reversal (L8); SE training (L11) | C | Only high-knowledge readers |
| No worked examples | Drop for novices; fade later | Worked examples (L10) | B | Experts only |

### 5. Recommendations for the summer project (unchanged in substance, with evidence tags)

**For both children:**

1. **Definitions notebook plus spaced retrieval** (Anki or cards; front: the term; back: definition + one example + one non-example).
   > ▸ Testing effect L3 (B) and spacing (IES moderate). The example/non-example pairing comes from Tall & Vinner theory (E).
2. **"Clearly" becomes a written prompt** answered with the Hodds/Alcock routine: what is the key idea of this line, and what justifies it?
   > ▸ L4 (B), L11 (C). Caution from L10: prompts attached to *worked examples* hurt in Barbieri. So use prompts on **text claims and proofs**, and keep worked examples clean at first.
3. **Worked example, then fading.**
   > ▸ L10 (B), L8; IES 2007 rec. 2 (moderate).
4. **Problem-first only with a foothold**: more for the 8th grader, sparingly for the 10-year-old.
   > ▸ L9 grade-level moderator (B/C; between-study).
5. **Interleave** after the first week of a topic.
   > ▸ L1 (A). Like Rohrer's design, mix only problem types that have **already been taught individually**.
6. **Comprehension questions modeled on Mejía-Ramos et al.**
   > ▸ An assessment framework, used as an instructional prompt set (E/C).

**The 10-year-old** (Beast Academy → AoPS Prealgebra; area-counting, accumulating sums and rate-time spreadsheets; a "hard problem of the week") and **the 8th grader** (AoPS Intermediate Algebra or Precalculus, or Gelfand; Pólya; the modeling → numerics → calculus → write-up project; light proof work with Velleman or Hammack):

> ▸ Curriculum choices are **design-principle matches** (Tier E). No controlled outcome data exist for these books. The numerics-then-calculus sequence is a PS-I design (L9), so for the 8th grader make sure the instruction phase explicitly builds on the attempts.

**Materials checklist** (definitions boxed; fading examples; gaps marked as tasks; interleaved and spaced sets; answer checking; some non-routine problems):

> ▸ Each item maps to L5/L6, L10/L8, L4/L11, L1/L3, L9 (feedback is required in PF designs) and L15 respectively.

### 6. Caveats (expanded)

- **Population mismatch.** Most evidence comes from undergraduates or adults in labs. The only same-age, field-tested finding is interleaving (grade 7). The elementary-level subgroups that exist point the *other way* (productive failure) or toward **non-significance** (signaling).
- **Effect-size inflation.** Lab, short-delay, researcher-test effects of 0.4–0.6 should be discounted for home use. A realistic expectation for a well-run family implementation, measured on independent tests, is probably **0.1–0.3 SD per strategy**. This is my judgment based on Kraft (2020) and Cheung & Slavin (2016), not a measured figure [S§10].
- **Heterogeneity.** High I² in the testing (81%) and self-explanation (65%) meta-analyses means *how* you implement matters as much as *whether* [S§7.3].
- **Weak publication-bias handling.** Bertsch had none; Adesope and Bisra used fail-safe N only [S§8].
- **No direct test of classical vs expository texts.** Unchanged.
- **Survivorship bias; no curriculum outcome studies; the CMF controversy is ongoing.** Unchanged.

---

## Sources checked for this edition

Primary papers or official records: Rohrer et al. 2020 (full text; IES award page; WWC review); Adesope et al. 2017 (full text); Bisra et al. 2018 (full text); Bertsch et al. 2007 (full text); Hodds et al. 2014 (author manuscript); Inglis & Alcock 2012 (author manuscript); Laursen et al. 2014 (author manuscript); Kogan & Laursen 2014 (open access); Freeman et al. 2014 (PNAS; reply to Hora).

Secondary or abstract-level only: Barbieri et al. 2023 (abstract + conference poster); Sinha & Kapur 2021 (abstract + summaries; full text not reachable); Schneider et al. 2018 (Clearing House Unterricht review); Ginns 2006 (abstract + citation in Beege et al. 2019); McNamara et al. 1996 (abstract).

Benchmark and methods sources: Kraft 2020; Cheung & Slavin 2016; Schindler & Richter 2023; Kvarven et al. 2020 (via secondary summary).
