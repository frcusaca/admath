<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-CAehi-Property-1.0 -->
# Statistics Primer: Effect Sizes and Meta-Analysis in Education Research

*Companion to "Terse Classical Math Texts — Annotated Evidence Edition" and "Experimentation Methodology Primer". Audience: a technically trained adult (data science background) and a course-builder agent. Notation is LaTeX-style.*

**How to use this doc.** Sections 1–6 cover the effect size from a *single study*. Sections 7–9 cover how meta-analyses *pool* many studies. Section 10 covers interpretation. Each section ends with a "Where it shows up" note that points to papers in the annotated report. Appendix A has runnable Python that reproduces every derived number quoted here.

---

## 0. The one-paragraph version

Almost every number in the report (d = 0.83, g = 0.61, g+ = 0.33, …) is a **standardized mean difference (SMD)**: the difference between two group means divided by a standard deviation, so the result is in **SD units**. The letters tell you about computation, not meaning:

- **d** is Cohen's d: the difference divided by a pooled SD.
- **g** is Hedges' g: d times a small-sample bias correction. The correction is about 1% at N = 76 and negligible at N = 787.
- **g+** (also written $\bar g$ or $g_{RE}$) is a *weighted average of many studies' g values*, from a meta-analysis.

Three things make SMDs from different papers **not directly comparable**, even though they share a unit:

1. **Which SD is in the denominator.** It can be the pooled between-person SD, the control SD, the SD of *change scores* (within-subject designs), or a within-cluster SD.
2. **What the comparison condition was.** "Versus nothing" gives bigger numbers than "versus another good method".
3. **How the meta-analysis weighted and corrected the studies.**

Most of this primer explains those three things.

---

## 1. The standardized mean difference family

Notation: group means $\bar X_T, \bar X_C$, SDs $s_T, s_C$, sizes $n_T, n_C$, and $N = n_T + n_C$.

### 1.1 Cohen's d (pooled-SD version)

$$
d = \frac{\bar X_T - \bar X_C}{s_p}, \qquad
s_p = \sqrt{\frac{(n_T-1)s_T^2 + (n_C-1)s_C^2}{N-2}}
$$

- **Meaning:** how many *within-group* SDs separate the two group means.
- **Estimand:** the population parameter $\delta = (\mu_T - \mu_C)/\sigma$, assuming a common $\sigma$.

### 1.2 Glass's Δ

$$
\Delta = \frac{\bar X_T - \bar X_C}{s_C}
$$

Glass's Δ uses only the **control** SD. It is preferred when the treatment might change variability. Bertsch et al. (2007) used a Glass-style denominator, the corrected SD of the *read* (control) condition.

### 1.3 Hedges' g

$d$ is slightly biased upward in small samples. Hedges' correction multiplies by

$$
J(N) \approx 1 - \frac{3}{4N - 9} \quad(\text{the exact } J \text{ uses gamma functions}), \qquad g = J \cdot d
$$

| N | J | d = 0.80 becomes g = |
|---|---|---|
| 20 | 0.958 | 0.766 |
| 40 | 0.980 | 0.784 |
| 76 | 0.990 | 0.792 |
| 787 | 0.999 | 0.799 |

**Practical consequence:** for any study with more than about 50 people, d and g are interchangeable to two decimals. The change of letter matters far less than the other choices below.

> Terminology trap: some fields reverse the names, or call the pooled-SD version "Hedges' g" even without J. Always check the methods section. Adesope et al. (2017), for example, state $g = d(1 - 3/(4N-9))$ explicitly.

### 1.4 Sampling variance and confidence interval of d/g

The large-sample variance of an independent-groups SMD is

$$
v_d = \frac{n_T + n_C}{n_T n_C} + \frac{d^2}{2(n_T + n_C)}, \qquad SE = \sqrt{v_d}
$$

with $v_g = J^2 v_d$. The usual 95% CI is $d \pm 1.96\,SE$. An exact interval inverts the **noncentral t** distribution, because $t = d\sqrt{n_T n_C / N}$ follows a noncentral t with $N-2$ df and noncentrality $\delta\sqrt{n_T n_C/N}$. The two intervals agree closely when N > 50.

**Worked example (Rohrer et al., 2020).** Interleaved group: M = 60.7, SD = 28.6, n = 398. Blocked group: M = 37.6, SD = 27.3, n = 389.

- $s_p = 27.97$
- $d = 23.1/27.97 = 0.826$
- $SE = 0.074$
- 95% CI [0.68, 0.97]

This reproduces the paper's reported 0.83 [0.68, 0.97] exactly. **But see §4:** that CI treats 787 students as independent, and they were not.

**Where it shows up:** every row of the ledger in the annotated report.

---

## 2. Distributional assumptions behind d

The SMD is a well-defined statistic for any data. Its **interpretation** and its **standard error**, though, lean on assumptions.

| Assumption | Why it matters | What happens if violated | Common remedy |
|---|---|---|---|
| **Normality** within groups | The percentile translations in §6 (U3, CLES, overlap) assume normal curves. The t-test p-value assumes it for small n. | d remains a valid "mean shift in SD units", but "80th percentile" claims become approximate. Skew from ceiling or floor effects distorts both mean and SD. | Report medians and IQR, rank-based effect sizes (Cliff's δ, probability of superiority computed directly), and transformations |
| **Equal variances** ($\sigma_T = \sigma_C$) | Pooling the SD assumes one common σ | If the treatment changes spread, d depends on which SD you divide by | Glass's Δ, or report both SDs. Welch's t for the test. |
| **Independence** of observations | $v_d$ assumes N independent people | Students in the same class or teacher share variance. SEs are too small and CIs too narrow (§4). | Multilevel models, cluster-robust SEs, design-effect corrections |
| **Measurement reliability** | Unreliable tests inflate the observed SD with noise | Observed d is *attenuated* toward 0. True-score $d \approx d_{obs}/\sqrt{r_{yy}}$. | Hunter–Schmidt "artifact corrections" (Bertsch et al. *did not* apply these) |
| **Score scale is interval** | Means and SDs presume equal intervals | Percent-correct on a 16-item test is lumpy and bounded at 0–100% | Usually tolerated. IRT scaling in large assessments. |

**Ceiling and floor effects** deserve a special mention. If many students score 100% (or 0%), the SD shrinks and the mean shift is truncated, and d becomes unpredictable. Rohrer's test was hard (blocked mean 37.6%, SD 27–29 points), so ceiling effects were not an issue there.

**Assumption checks in the papers.** Rohrer et al. report normality and equal-variance checks with no violations. Inglis & Alcock checked normality, homogeneity and sphericity before running ANOVAs. Kogan & Laursen (2014) used nonparametric tests (Mann–Whitney, Kruskal–Wallis) because their grade data were non-normal.

---

## 3. Within-subject (repeated-measures) designs: three different "d"s

In a within-subject design, each person experiences *both* conditions. For example, in generation-effect studies each participant sees some words they generate and some they read. The difference between conditions can be standardized in several ways:

| Name | Formula | Notes |
|---|---|---|
| $d_z$ | $\bar D / s_D$, where $D$ is each person's difference score | Uses the SD of *differences*. Since $s_D = \sigma\sqrt{2(1-\rho)}$, a high correlation ρ between conditions makes $s_D$ small and $d_z$ **large**. Not comparable to between-group d. |
| $d_{rm}$ | $d_z \sqrt{2(1-\rho)}$ | Rescales back to the between-person SD scale |
| $d_{av}$ | $(\bar X_1 - \bar X_2)/\tfrac{s_1+s_2}{2}$ | Uses the average of the condition SDs. Approximately comparable to between-group d. |

**Why this matters for the report.** Bertsch et al. (2007) found the generation effect was **d ≈ 0.50 within-subjects vs d ≈ 0.28 between-subjects**. Some of that gap may be real psychology. In mixed lists, generated items may also "steal" attention from read items, which inflates the contrast. Some of it may be metric. Bertsch et al. also noted that a difference-score version of their computation **roughly doubled** the effect sizes, so they reported the separate-proportions version instead. Any pooled "d = 0.40" that mixes the two designs is an average over different estimands.

Adesope et al. (2017) pooled within-subject (g = 0.60) and between-subject designs and do not describe separate formulas for them. Bisra et al. (2018) avoided the issue by **requiring between-subjects designs**. Schindler & Richter (2023), in a separate meta-analysis of text generation, used $d_{av}$ or $d_z$ depending on what each study reported.

**Rule for the course-builder agent:** when comparing an SMD to one from a classroom RCT, find out whether it came from a within-subject lab design. If it did, expect it to overstate the effect you would see when you give one group of children method A and another group method B.

---

## 4. Clustered designs: classes, teachers, schools

Students are randomized or observed in **clusters** such as classes. Students in the same class share a teacher, a time slot and peer effects, so their outcomes are correlated.

### 4.1 ICC and design effect

The **intraclass correlation** is

$$
\rho_{ICC} = \frac{\sigma^2_{between}}{\sigma^2_{between} + \sigma^2_{within}}
$$

It is the share of outcome variance that sits *between* clusters. With average cluster size $\bar m$, the **design effect** is

$$
DEFF = 1 + (\bar m - 1)\rho_{ICC}
$$

DEFF is the factor by which the variance is understated if you pretend students are independent. $N_{eff} = N/DEFF$.

**Rohrer et al. (2020) worked example.** There were 54 classes, $\bar m = 787/54 = 14.6$, and the unconditional ICC was 0.23.

| Assumption | DEFF | SE of d | 95% CI |
|---|---|---|---|
| Students independent (as reported for d) | 1.00 | 0.074 | [0.68, 0.97] |
| Raw ICC = .23 | 4.12 | 0.151 | [0.53, 1.12] |
| Residual ICC after condition + teacher effects ≈ .042 (30.13 / (30.13 + 693.68)) | 1.57 | 0.093 | [0.64, 1.01] |

The last row is the relevant one. Rohrer randomized **within teacher** and included teacher fixed effects, which removed most of the between-class variance. *These cluster-adjusted CIs are my approximations from the published variance components, not the authors' numbers.* The authors' inferential test was a two-level HLM: fixed effect = 22.17 points, SE = 2.47, p < .001. Either way the effect is large and clearly nonzero. The point is that the reported CI is somewhat too narrow.

### 4.2 Which SD standardizes a clustered effect?

- **Total SD** ($\sqrt{\sigma^2_b + \sigma^2_w}$): comparable to individually randomized studies. This is what WWC prefers.
- **Within-cluster SD** ($\sigma_w$): a smaller denominator, so d is **larger**.
- **Cluster-mean SD**: much smaller still. It gives huge d values and should not be compared with anything else.

Rohrer computed d from student-level pooled SDs, which is close to the total SD. That makes it comparable. Hedges (2007) gives formal corrections for d and its variance in cluster designs.

### 4.3 Multilevel (hierarchical linear) models

A two-level random-intercept model looks like this:

$$
Y_{ij} = \beta_0 + \beta_1 \text{Treat}_j + \textstyle\sum_k \gamma_k \text{Teacher}_{kj} + u_j + e_{ij},\quad u_j\sim N(0,\sigma_b^2),\ e_{ij}\sim N(0,\sigma_w^2)
$$

- $i$ indexes students and $j$ indexes classes.
- Estimation is usually by **REML** (restricted maximum likelihood). REML gives less biased variance components than plain ML.
- Rohrer used HLM 7.03 with REML, a condition dummy and 14 teacher dummies, so 15 teachers in total. Dividing $\beta_1$ by the pooled SD gives 22.17/27.97 = 0.79, a teacher-adjusted SMD slightly smaller than the raw 0.83.

---

## 5. Adjusted effects, other metrics and conversions

### 5.1 Covariate-adjusted SMDs (ANCOVA)

When a pretest or covariate is included, the treatment coefficient is divided by an SD (ideally the *unadjusted* pooled SD). Covariate adjustment shrinks the SE and changes the point estimate slightly. Some authors divide by the *adjusted* (residual) SD. That **inflates d** and is a common source of non-comparability.

Hodds et al. (2014, Exp 1) report d = 0.950 from an ANCOVA with study time as covariate. The raw means (18.2 vs 14.2; SDs 4.2 and 4.0) give 0.975. The paper does not state its formula.

### 5.2 Pretest–posttest–control designs (Morris, 2008)

$$
d_{ppc} = \frac{(\bar X_{T,post}-\bar X_{T,pre}) - (\bar X_{C,post}-\bar X_{C,pre})}{s_{pre,pooled}}
$$

Kogan & Laursen (2014) used this for achievement subgroups.

### 5.3 Variance-explained metrics

**Partial eta squared** is $\eta_p^2 = SS_{effect}/(SS_{effect}+SS_{error})$, typically reported alongside ANOVAs. For a two-group comparison:

$$
f = \sqrt{\eta^2_p/(1-\eta^2_p)}, \qquad d \approx 2f
$$

For example, $\eta_p^2 = .154$ gives $d \approx 0.85$. Partial η² depends on which other factors are in the model, so the conversion is rough.

### 5.4 Binary outcomes: odds ratios and risk ratios

Freeman et al. (2014) report failure as an **odds ratio** (OR = 1.95 for lecture vs active learning). The logistic-distribution conversion (Hasselblad & Hedges; Chinn, 2000) is

$$
d \approx \ln(OR)\cdot\frac{\sqrt 3}{\pi}
$$

This gives $\ln(1.95)\times 0.551 = 0.37$.

- The **risk ratio** from the pooled failure rates is 33.8% / 21.8% = 1.55. That is why the paper says students under lecturing were "1.5 times more likely to fail".
- The OR computed from those pooled *rates* is only 1.83. The 1.95 is a random-effects average of *per-study* log-ORs, which need not equal the OR of the averaged rates.

### 5.5 Correlation r

$$
d = \frac{2r}{\sqrt{1-r^2}}
$$

This conversion is used when a study reports a correlation.

---

## 6. Translating d into intuitive quantities

All of these **assume two normal distributions with equal SD**.

| Quantity | Formula | Meaning |
|---|---|---|
| **Cohen's U3** | $\Phi(d)$ | Percent of the control group scoring below the *average* treated person. "The average treated student is at the U3-th percentile of the control group." |
| **CLES / probability of superiority** (McGraw & Wong) | $\Phi(d/\sqrt 2)$ | Chance that a randomly chosen treated person outscores a randomly chosen control person |
| **Overlap (OVL)** | $2\Phi(-\lvert d\rvert/2)$ | Shared area of the two density curves |
| **WWC improvement index** | $U3 - 50$ | Expected percentile-point gain for an average control student. WWC uses this on its study pages. |

Lookup table for the numbers in the report (computed in Appendix A):

| Source (see ledger) | d/g | U3 | CLES | Overlap |
|---|---|---|---|---|
| Productive failure, grades 2–5 | −0.09 | 46% | 47% | 96% |
| Generation, between-subjects | 0.28 | 61% | 58% | 89% |
| Signaling, transfer | 0.33 | 63% | 59% | 87% |
| Productive failure, overall (conceptual + transfer) | 0.36 | 64% | 60% | 86% |
| Active learning, failure OR → d | 0.37 | 64% | 60% | 85% |
| Generation, overall | 0.40 | 66% | 61% | 84% |
| Active learning, exam scores | 0.47 | 68% | 63% | 81% |
| Worked examples (math) | 0.48 | 68% | 63% | 81% |
| Practice testing vs restudy | 0.51 | 70% | 64% | 80% |
| Signaling, retention | 0.53 | 70% | 65% | 79% |
| Self-explanation prompts | 0.55 | 71% | 65% | 78% |
| Practice testing, all comparisons (fixed-effect) | 0.61 | 73% | 67% | 76% |
| Interleaving RCT | 0.83 | 80% | 72% | 68% |
| Split-attention / contiguity | 0.85 | 80% | 73% | 67% |
| Productive failure, bias-"corrected" | 0.87 | 81% | 73% | 66% |
| Self-explanation training for proofs, Exp 1 | 0.95 | 83% | 75% | 64% |

**Reading the table.** Even at d = 0.83, the two distributions overlap by about two thirds, and a random blocked-practice student still beats a random interleaved student about 28% of the time. A "large" effect size describes a shift in averages. It is not a guarantee for any individual child.

---

## 7. Meta-analysis: pooling many studies

A meta-analysis collects $k$ effect sizes $y_i$ (usually $g_i$) with sampling variances $v_i$, then estimates an average and the spread of effects around it.

### 7.1 Fixed-effect (common-effect) model

$$
y_i = \theta + \varepsilon_i,\quad \varepsilon_i \sim N(0, v_i)
$$

- **Assumes** every study estimates the *same* true effect θ, and that studies differ only by sampling error.
- **Estimate:** inverse-variance weighted mean $\hat\theta_{FE} = \sum w_i y_i / \sum w_i$, with $w_i = 1/v_i$, and $SE = 1/\sqrt{\sum w_i}$.
- **Consequence:** big studies dominate, and the CI reflects only sampling error. It answers "what is the average effect *in these exact studies*?"

### 7.2 Random-effects model

$$
y_i = \mu + u_i + \varepsilon_i,\quad u_i \sim N(0,\tau^2),\ \varepsilon_i\sim N(0,v_i)
$$

- **Assumes** each study has its own true effect $\theta_i = \mu + u_i$, drawn from a distribution with mean μ and between-study variance **τ²**. Different ages, materials, tests and implementations make this the realistic model in education.
- **Weights:** $w_i^* = 1/(v_i + \tau^2)$. These are more equal across studies, so small studies get relatively more say.
- **Estimators for τ²:**
  - DerSimonian–Laird (DL): a closed-form method-of-moments estimator, $\hat\tau^2 = \max\{0, (Q-(k-1))/C\}$ with $C = \sum w_i - \sum w_i^2/\sum w_i$. It is the default in older software.
  - **REML**: iterative, and generally preferred today.
  - Paule–Mandel and others.
- **Knapp–Hartung (HKSJ) adjustment:** uses a t-distribution with $k-1$ df and a rescaled SE. It gives better CI coverage when k is small.

**What g+ is.** In Hedges & Olkin notation, **g+** (or $g_+$, $\bar g_+$) is the weighted mean effect. Schneider et al. (2018) report g+ = 0.53 for retention and 0.33 for transfer. The "+" is notation for a summed or weighted average across studies. It carries no further meaning.

### 7.3 Heterogeneity statistics

| Statistic | Definition | Meaning |
|---|---|---|
| **Q** (Cochran) | $\sum w_i (y_i - \hat\theta_{FE})^2$, which is approximately $\chi^2_{k-1}$ under homogeneity | A test of "all studies share one true effect". It has low power for small k and is almost always significant for large k. |
| **I²** | $\max\{0,(Q-(k-1))/Q\}$ | The share of observed variance that is *not* sampling error. It is **relative**, not absolute: I² = 81% can mean a small τ with very precise studies, or a large τ with noisy ones. |
| **τ** | √τ² | SD of true effects, in d units. This is the **absolute** spread and the number that matters for practice. |
| **Prediction interval** | $\hat\mu \pm t_{k-2}\sqrt{\hat\tau^2 + SE(\hat\mu)^2}$ | The range in which a *new* study's true effect is expected to fall (95%). It is often far wider than the CI of the mean, and few education meta-analyses report it. |

**Illustrative calculation (not reported by the authors).** Given I², the average sample size and a typical effect, approximately $\tau^2 \approx \frac{I^2}{1-I^2}\bar v$.

| Meta-analysis | I² | Typical v | Implied τ | Approx. 95% prediction interval |
|---|---|---|---|---|
| Adesope et al. 2017, practice testing (RE mean 0.70) | 81% | 0.075 | ≈ 0.56 | ≈ [−0.4, 1.8] |
| Bisra et al. 2018, self-explanation (0.55) | 65% | 0.048 | ≈ 0.30 | ≈ [−0.04, 1.14] |

These are back-of-envelope figures that assume equal-size studies, but they make the key point. **The average effect is robustly positive, yet individual implementations vary enormously, and some can be null or negative.** That is what "it depends on how you do it" means statistically, and it is why moderator analyses matter.

### 7.4 Hunter–Schmidt ("psychometric") meta-analysis

This is an alternative tradition, used by Bertsch et al. (2007):

- **Weights:** sample-size weights $n_i$ instead of inverse variance.
- **Heterogeneity:** compares observed variance of effects to expected sampling-error variance. "Sampling error accounts for X% of variance" is its analogue of 1 − I².
- **Artifact corrections:** optionally corrects means for measurement unreliability and range restriction. A "bare-bones" analysis corrects only for sampling error.
- **Bertsch et al.:**
  - They ran a bare-bones analysis. Sampling error explained only **11%** of variance, so heterogeneity was very high.
  - They reported a CI but **no credibility interval**. A credibility interval is Hunter–Schmidt's version of a prediction interval.
  - They judged moderators by non-overlapping CIs, not by formal tests.

### 7.5 Moderator analysis

- **Subgroup analysis:** split studies by a coded feature, such as grade level or lab vs classroom, and compare subgroup means with $Q_{between}$, analogous to one-way ANOVA.
- **Meta-regression:** regress $y_i$ on study features, weighting by $1/(v_i+\hat\tau^2)$. Report the slope and $R^2$, meaning the share of τ² explained.
- **Caveats:**
  - Moderator results are **observational at the study level**. Studies of grades 2–5 may differ from studies of undergraduates in a dozen correlated ways: topic, duration, test type, research group. A moderator is evidence of association, not causation.
  - With many moderators, some will be "significant" by chance.
  - Subgroups with small k (for example k = 2) are nearly uninformative.

### 7.6 Dependent effect sizes

A single study often yields several effect sizes: multiple outcomes, time points or comparison groups. Treating them as independent overstates precision. Options:

| Method | How it works | Used by |
|---|---|---|
| **Average or select** | Collapse to one effect per study, for example by averaging outcomes or taking the last time point | Bisra et al. (combined outcomes; last measure); Adesope et al. (collapsed same-sample effects); Bertsch et al. (sensitivity check: 276 averaged vs 445 raw, d = .41 vs .40) |
| **Three-level meta-analysis** | Level 1: sampling error. Level 2: effects within studies. Level 3: between studies. Fitted in R `metafor::rma.mv`. | Sinha & Kapur (2021) (they cite Assink & Wibbelink's three-level tutorial); Schindler & Richter (2023) |
| **Robust variance estimation (RVE)** | Hedges, Tipton & Johnson (2010). Estimates the mean with "working" weights and computes sandwich (cluster-robust) SEs, valid without knowing the within-study correlations. Use the small-sample correction (Tipton, 2015) when k is modest. R: `robumeta`, `clubSandwich`. | Barbieri et al. (2023) |

### 7.7 Outlier handling

Adesope et al. **winsorized** five effects with |z| > 3.3, pulling them in to the next-largest value. Alternatives are sensitivity analyses that leave one study out at a time, and influence diagnostics.

---

## 8. Publication bias and small-study effects

Studies with significant, positive results are more likely to be published. Pooling published studies therefore overestimates the effect. Small studies need large observed effects to reach significance, so bias shows up as a **correlation between effect size and standard error**.

| Method | Idea | Strengths and weaknesses |
|---|---|---|
| **Fail-safe N** (Rosenthal; Orwin) | Number of unpublished null studies needed to make the effect non-significant (Rosenthal) or trivial (Orwin) | **Widely criticized.** It assumes the missing studies average exactly zero, ignores heterogeneity, and does not estimate the bias. A big number reassures little. Adesope (3,608) and Bisra (6,028) relied mainly on it, as did Freeman (alongside trim-and-fill). |
| **Funnel plot** | Scatter of effect vs SE. Without bias it is symmetric. | Asymmetry can come from heterogeneity, not only bias |
| **Egger's regression** | Regress $y_i/SE_i$ on $1/SE_i$. A nonzero intercept signals asymmetry. | A test, not a correction |
| **Trim-and-fill** | Impute "missing" mirror-image studies until the funnel is symmetric, then re-estimate | Often under-corrects. Schindler & Richter: 0.41 became 0.28. Freeman also used it. |
| **PET-PEESE** | Regress $y_i$ on $SE_i$ (PET) or $SE_i^2$ (PEESE). The intercept estimates the effect for a hypothetical infinitely precise study. | Can over-correct, especially with high heterogeneity |
| **Selection models** (Vevea–Hedges; 3PSM) | Explicitly model the probability that a study is published as a step function of its p-value | Principled, but needs many studies and makes distributional assumptions |
| **p-curve / p-uniform** | Examine the distribution of significant p-values | Detects evidential value. Weak with heterogeneity. |

**Calibration point.** Kvarven, Strømland and Johannesson compared meta-analyses with later preregistered multi-lab replications. The meta-analytic estimates were usually considerably larger, on average roughly three times the replication effects. Standard correction methods only partly closed the gap.

Treat any uncorrected meta-analytic mean as an *upper-leaning* estimate. A "bias-corrected" estimate that comes out **larger** than the uncorrected one deserves extra scrutiny. Sinha & Kapur's 0.87 (from 0.36) is an example, and they note that such corrections rest on statistical assumptions.

---

## 9. What the comparison condition does to the number

The same intervention produces very different SMDs depending on what it is compared with.

- **Practice testing (Adesope et al., 2017):**
  - vs filler or no activity: g = 0.93
  - vs **restudy**: g = 0.51
  - all comparisons pooled: g = 0.61
- **Self-explanation (Bisra et al., 2018):**
  - vs no extra explanation: g = 0.67
  - vs **receiving an instructional explanation**: g = 0.35
  - vs another strategy: g = 0.30

For a parent choosing between two *reasonable* ways to spend 20 minutes, the **active-comparison** number is the relevant one: restudy, or being told the explanation. The pooled headline mixes it with weaker comparisons.

---

## 10. Interpreting magnitude: benchmarks

| Benchmark | Small / Medium / Large | Basis | Caveat |
|---|---|---|---|
| **Cohen (1988)** | 0.2 / 0.5 / 0.8 | A "subjective average" from behavioral science, explicitly offered as a fallback | Not derived from education. Far too stringent for field interventions with standardized tests. |
| **Kraft (2020)** | < 0.05 / 0.05–0.19 / ≥ 0.20 | Distribution of about 750 RCTs of PreK–12 interventions with **standardized achievement** outcomes | Applies only to causal field studies with broad standardized tests. Not to lab studies or researcher-made tests. Simpson (2021) argues that any such benchmark is a misnomer. |
| **IES / WWC** | 0.25 = "substantively important" | Policy convention | Used for the WWC improvement-index framing |

**Systematic inflators**, documented by Cheung & Slavin (2016) and later work:

- **Researcher-made or treatment-aligned tests** give substantially larger effects than independent standardized tests.
- **Small samples** have roughly double the effect sizes of large ones, even after controlling for design. Publication bias and "superrealization", meaning intensive implementation in small trials, are candidate explanations.
- **Quasi-experiments** give larger effects than randomized experiments.
- **Lab studies with short delays** typically give larger effects than semester-long classroom studies.

**Putting it together.** Rohrer's d = 0.83 is huge by Kraft's field benchmark, but the outcome was an author-developed test aligned with the practiced problem types. The district's high-stakes standardized test was also collected, as WWC notes. An independent measure would likely show a smaller effect, and that is normal, not a red flag. Lab meta-analyses of g ≈ 0.4–0.6 measured on immediate, researcher-made recall tests should not be expected to transfer one-for-one to "+0.5 SD on the state math test".

---

## 11. Checklist: reading any effect size

1. **Design.** Between-subjects, within-subjects, or cluster? (§3–4)
2. **Denominator.** Pooled, control, change-score, within-cluster or adjusted SD? (§1–5)
3. **Comparison condition.** Nothing, filler, or a strong alternative? (§9)
4. **Outcome.** Researcher-made or standardized? Immediate or delayed? Retention or transfer? (§10)
5. **Sample.** Size, age, lab vs classroom.
6. **Uncertainty.** CI, and whether it accounts for clustering.
7. **If a meta-analysis:**
   - Fixed or random effects
   - k, I², τ, prediction interval
   - How dependence was handled
   - Which bias methods were used, and how much they moved the estimate
   - Whether the moderator subgroup relevant to *your* case has enough studies
8. **Translate.** Convert to U3 or CLES, and remember the overlap.

---

## Appendix A. Reproducible checks (Python)

```python
import math
from scipy.stats import norm
Phi = norm.cdf

def hedges_J(N): return 1 - 3/(4*N - 9)
def var_d(d, n1, n2): return (n1+n2)/(n1*n2) + d**2/(2*(n1+n2))
def U3(d): return Phi(d)
def CLES(d): return Phi(d/math.sqrt(2))
def OVL(d): return 2*Phi(-abs(d)/2)

# Rohrer et al. 2020
m1,s1,n1 = 60.7,28.6,398; m2,s2,n2 = 37.6,27.3,389
sp = math.sqrt(((n1-1)*s1**2 + (n2-1)*s2**2)/(n1+n2-2))
d = (m1-m2)/sp; se = math.sqrt(var_d(d,n1,n2))
print(d, d-1.96*se, d+1.96*se)               # 0.826, 0.68, 0.97
mbar = 787/54
for icc in (0.23, 30.13/(30.13+693.68)):
    deff = 1 + (mbar-1)*icc
    print(icc, deff, d-1.96*se*math.sqrt(deff), d+1.96*se*math.sqrt(deff))

# Freeman OR -> d
print(math.log(1.95)*math.sqrt(3)/math.pi)  # 0.368

# Approximate tau from I^2 (illustrative)
def tau_from_I2(I2, N_avg, g):
    v = 4/N_avg + g**2/(2*N_avg)
    return math.sqrt(I2/(1-I2)*v)
print(tau_from_I2(0.81, 15427/272, 0.70))   # ~0.56
print(tau_from_I2(0.6542, 5917/69, 0.55))   # ~0.30
```

Verified output (run 2026-11-29):

- Rohrer: d = 0.826, naive CI [0.68, 0.97]
  - ICC .23: DEFF 4.12, CI [0.53, 1.12]
  - residual ICC .042: DEFF 1.57, CI [0.64, 1.01]
- Freeman: OR → d = 0.368
- Implied τ: Adesope ≈ 0.56, Bisra ≈ 0.30

For real meta-analytic work, use R `metafor` (`escalc`, `rma`, `rma.mv`, `regtest`, `trimfill`, `selmodel`) or Python `statsmodels.stats.meta_analysis`.

## Appendix B. Key references for the methods

- Borenstein, Hedges, Higgins & Rothstein, *Introduction to Meta-Analysis* (2009; 2nd ed. 2021). The standard text.
- Hedges & Olkin, *Statistical Methods for Meta-Analysis* (1985). Origin of g and the g+ notation.
- Hunter & Schmidt, *Methods of Meta-Analysis* (1990/2004).
- Lakens (2013), "Calculating and reporting effect sizes…", *Frontiers in Psychology*. Covers $d_z$, $d_{rm}$, $d_{av}$.
- Hedges (2007), "Effect sizes in cluster-randomized designs", *JEBS*.
- Morris (2008), "Estimating effect sizes from pretest-posttest-control group designs", *ORM*.
- Hedges, Tipton & Johnson (2010), RVE, *Research Synthesis Methods*. Tipton (2015) for small-sample RVE.
- Kraft (2020), *Educational Researcher* 49(4). Cheung & Slavin (2016), *Educational Researcher* 45(5).
- Kvarven, Strømland & Johannesson (2020), *Nature Human Behaviour*. Meta-analyses vs replications.
