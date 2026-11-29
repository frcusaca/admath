<!-- Copyright © 2026-present CAehi.us -->
<!-- SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0 -->
# Catalogue: "Terse Classical Math Texts and How Children Learn" (2026-11-27)

A catalogue of one research input, written by a subagent (Claude Opus 5.5) on
2026-11-27 for the course's planned exercise catalog, spaced-repetition engine
and problem generators (scratch (185), package 18). Internal, like everything in
`docs/`: never link it from, copy it into or quote it in student or teacher material.

> **⚠ Superseded for numbers and reliability (2026-11-29).** The source's author sent an
> Annotated Evidence Edition of this report, with a study ledger, evidence tiers A to E
> and corrections, and two primers on statistics and study design
> (`inputs/2026/11/29/`). Use `docs/research/2026-11-29-annotated-evidence-and-primers.md`
> for every number and every judgment of how strong a finding is; it keeps the finding
> numbers F0 to F45 below. This catalogue stays as the record of the original report and
> its 69 links. Findings whose number or claim changed carry a "⚠ Updated 2026-11-29"
> line below; the old text is left as it was.

Numbering counts from 0, as everywhere in the course. Findings are F0, F1, ...;
the source's own reference numbers are written [1] to [69], as in the source.

## 0. Source

- **Path:** `inputs/2026/11/27/Terse Classical Math Texts and How Children Learn_ Cognitive Research and a Summer Plan.md` (about 49 KB).
- **Title:** "Terse 'Classical' Math Texts and How Children Learn: What Cognitive
  Research Says, and What to Do This Summer".
- **Date:** filed 2026-11-27; the document carries no date of its own. Its
  newest dated items are from 2024 (the Boaler complaint, AMS Notices June/July
  2024, a Learning Scientists post of January 2024), and one source URL is a
  thesis PDF in a "2025-07" folder.

The document is a research report written for a parent (a data engineer, it says
in passing) with two children: a 10-year-old finishing 4th grade and an 8th
grader nearly done with Algebra 2. It asks whether the terse "classical" style of
mathematics books (hidden definitions, "clearly", "left to the reader", few
worked examples, mixed unlabeled problems) helps children learn, and answers
from cognitive psychology (cognitive load, memory, desirable difficulties) and a
smaller body of mathematics-education research on reading textbooks and proofs.
Its verdict: keep the effortful parts (generating steps, retrieval, self-explanation,
spacing, interleaving), drop the scavenger hunt (scattered definitions, unmarked
gaps, unguided struggle for novices). It ends with a summer plan for both children,
a materials checklist, caveats and 69 web sources. It reads like the output of a
web-research assistant: the sources are web pages (ERIC records, Semantic Scholar,
ResearchGate, blogs), not a formatted bibliography, and a few do not match the claim
they are attached to (section 3).

## 1. Findings

Evidence strength is what the document says, in its words where it gives them
("meta-analytic", "RCT", IES ratings strong / moderate / low / minimal). Where it
says nothing about strength, the entry says so.

### The question as a whole

- **F0. No study tests the classical terse book as a package.** The verdict is an
  inference from component principles in three areas: cognitive load theory, memory
  research, and math-education research on reading texts and proofs. *Strength:*
  stated by the document as an inference; no direct test exists.
- **F1. Most of the evidence is not about children.** Proof and reading research is
  with undergraduates and mathematicians, in small samples (11 students in Shepherd
  et al. 2012; 12 mathematicians in Inglis and Alcock 2012); cognitive-load and
  generation research is mostly lab tasks with adults. The best evidence at the
  children's ages is Rohrer's grade-7 trial (F21) and the IES practice guides
  (F41, F42). *Strength:* a caveat.
- **F2. Prior knowledge is the strongest moderator** of who benefits from gaps and
  terseness; motivation and self-regulation matter too, because an unscaffolded gap
  helps only a student who persists and monitors their own understanding. Success
  stories of mathematicians who learned from terse books are survivorship evidence.
  *Strength:* the document's synthesis of F13, F15 and F29; no single study.
  ⚠ Updated 2026-11-29: weakened. Prior knowledge rests on aptitude-by-treatment
  experiments and a narrative review (L7, L8, tier C); motivation is mostly inferred from
  qualitative studies (L14, tier D); survivorship is a validity threat, not a finding.

### Retrieval practice (the testing effect)

- **F3. Practice testing beats not testing,** g = 0.61, across educational levels
  (Adesope, Trevisan and Sundararajan 2017). *Strength:* meta-analysis.
  ⚠ Updated 2026-11-29: corrected. 0.61 is a fixed-effect mean over mixed comparisons
  despite I² = 81% (random effects 0.70); the number for testing versus rereading is
  **g = 0.51**; versus filler or nothing 0.93; fail-safe N was the only bias check
  (L3, tier B).
- **F4. IES 2007 ratings on quizzing:** "use quizzes to re-expose students to
  information" is **strong**; "use pre-questions to introduce a topic" is low;
  "teach delayed judgments of learning" and "use tests and quizzes to identify
  content that needs to be learned" are low (Pashler et al. 2007). *Strength:* the
  IES ratings themselves.
- **F5. Searching the book is not retrieval.** The benefit of the testing and
  generation effects comes from *producing* the information from memory; flipping
  pages to find a definition is a search cost, not a desirable difficulty.
  *Strength:* the document's argument from F3 and F7; no study tests it directly.

### Spaced repetition

- **F6. Durable memory for small facts (definitions, lemmas) comes from spaced
  retrieval,** not from repeated encounters while searching. IES 2007 rates "space
  learning over time" **moderate**. *Strength:* moderate (IES); the document cites no
  spacing study of its own (no Cepeda, no Kang, no lag studies).
- **F7. A classical book's back references are accidental spacing.** Referring back to
  earlier results gives spaced re-encounters, "a real if accidental virtue";
  deliberate spaced quizzing "does the same job more efficiently". *Strength:* the
  author's argument; no study.

The document says nothing more about spacing: no intervals, no schedule, no
algorithm (SM-2, Leitner, FSRS), no study of spacing in mathematics. Its only
practical advice is "quiz briefly at the start of each session, then at expanding
intervals", with Anki or index cards (section 2).

### Generation and desirable difficulties

- **F8. Generation effect:** information you generate is remembered better than
  information you read, about 0.40 SD, pooling 445 effect sizes from 86 studies
  (Bertsch, Pesta, Wiscott and McDaniel 2007, *Memory & Cognition*); larger in
  within-subject designs (d about 0.50) than between-subject ones (d about 0.28).
  *Strength:* meta-analysis. (The within/between figures are attached to source
  [21], a 2023 meta-analysis of *text* generation by Schindler and Richter, so which
  paper they come from is unclear.)
  ⚠ Updated 2026-11-29: corrected. The 0.50 and 0.28 are Bertsch et al. 2007's own (full
  text), so the doubt above is settled; the pooled 0.40 mixes two designs, and the
  classroom-relevant figure is the between-subjects **0.28** (Glass-type d, Hunter–Schmidt
  bare-bones, no bias analysis). Schindler and Richter 2023 (texts): 0.41, 0.28 after
  trim-and-fill (L2, tier B/C).
- **F9. Desirable difficulties (Bjork):** spacing, interleaving, testing and
  generation slow apparent progress but improve long-term retention and transfer,
  **but only if the learner can respond to the difficulty successfully.** A gap the
  student cannot bridge gives confusion or rote copying. *Strength:* stated as an
  established framework; no year or study given.

### Self-explanation

- **F10. Self-explanation helps,** g = 0.55 (95% CI 0.45 to 0.65), 69 effect sizes,
  5,917 participants (Bisra, Liu, Nesbit, Salimi and Winne 2018); it even beat being
  given an instructional explanation (g about 0.35). Chi's physics studies found
  better learners self-explain more; Renkl extended it to worked examples in math.
  "Left to the reader" is an *unprompted* self-explanation chance; it works much
  better *prompted*. *Strength:* meta-analysis.
- **F11. A short self-explanation training improves proof comprehension, and the gain
  lasts** (Hodds, Alcock and Inglis 2014, three experiments): a booklet teaching
  students to find the key idea of each line and justify it from earlier lines; trained
  students moved their attention around the proof more without reading longer; a
  15-minute in-lecture version gave lasting gains. The document calls it "the single
  most actionable finding". *Strength:* experiments with undergraduates.
  ⚠ Updated 2026-11-29: corrected. "Lasting" is a 20-day delayed test in Experiment 3,
  where d fell from 0.41 to 0.35; that experiment assigned students by ID parity, not
  formal randomization; the lab Experiment 1 gave 0.95. Plan around **d of about 0.4**
  (L11, tier C).
- **F12. Prompts attached to worked examples can backfire.** In Barbieri et al.'s
  (2023) math meta-analysis, adding self-explanation prompts to worked examples
  *reduced* their benefit, which conflicts in detail with F10. The document's
  resolution: prompts work when learners know enough to answer them well, another
  reason to check answers. *Strength:* a moderator result inside a meta-analysis;
  the resolution is the author's.
  ⚠ Updated 2026-11-29: weakened. A between-study moderator, not a within-study
  experiment: an association across studies (L10, tier B for the meta-analysis). The
  edition still advises prompts on text claims and proofs, and clean worked examples at first.

### Worked examples, fading and expertise reversal

- **F13. Worked examples beat problem solving for novices** (Sweller); in mathematics
  g = 0.48, with correct examples working best (Barbieri, Miller-Cotto, Clerjuste and
  Chawla 2023). *Strength:* meta-analysis.
- **F14. Expertise reversal:** guidance that helps novices becomes redundant or
  harmful as expertise grows (Kalyuga, Ayres, Chandler and Sweller 2003). **Fading**
  worked steps, so the learner supplies more and more of each solution, bridges the
  two stages. *Strength:* stated as established; no effect size.
- **F15. Text-coherence reversal:** low-knowledge readers learn more from coherent
  text with the gaps filled; high-knowledge readers do better on deep, open questions
  after *low*-coherence text, because the gaps force inferences (McNamara, Kintsch,
  Songer and Kintsch 1996; McNamara and Kintsch 1996); high-knowledge readers gain
  from reading the low-coherence text first (McNamara 2001). "Gappy text is a
  high-knowledge reader's tool." The classical style is a *filter* that strong readers
  survive, not a teacher of the strategies that let them survive. *Strength:* the
  document calls it "the most direct cognitive evidence about the terse book question".
  ⚠ Updated 2026-11-29: weakened. Two aptitude-by-treatment experiments with junior-high
  students reading *biology*, small cells, later partly qualified (Ozuru, Dempsey and
  McNamara 2009): tier C for math texts (L7).

### Definitions: split attention and signaling

- **F16. No study tests "definitions without an index" directly;** the mechanisms
  below are well studied. *Strength:* stated absence of evidence.
- **F17. Integrating related information reduces split attention,** d = 0.85 across
  50 studies and 2,375 students (Ginns 2006), much stronger for material high in
  element interactivity (d = 0.78) than for simple material (d = 0.28). Mathematics
  is high in element interactivity; a definition on page 14 needed on page 61 is
  split attention across time. *Strength:* meta-analysis. (The overall 0.85 being
  larger than both subgroup figures looks internally odd; check Ginns before quoting.)
  ⚠ Updated 2026-11-29: corrected. d = 0.85 (CI 0.68 to 1.02) is confirmed through a
  secondary citation (Beege et al. 2019); the 0.78 versus 0.28 split could not be verified
  and is **unconfirmed** (L5, tier B/C).
- **F18. Signaling the structure of material helps,** g = 0.53 for retention and
  0.33 for transfer, 103 studies and 12,201 participants, and prior knowledge did
  *not* moderate it: it helps novices and experts alike (Schneider, Beege, Nebel and
  Rey 2018). Boxed definitions, glossaries and indexes are signaling. *Strength:*
  meta-analysis.
  ⚠ Updated 2026-11-29: corrected. Both prior-knowledge groups benefited, high-knowledge
  learners numerically more (retention 0.67 versus 0.42); the effect was **not significant
  at primary-school level (about 0.2) or for math materials**. So boxed, findable
  definitions rest on contiguity, search cost and retrieval, not on signaling data for
  young math learners (L6, tier B for adults, C for our use).
- **F19. Concept image versus concept definition** (Tall and Vinner 1981): students
  reason from the examples and pictures they have built up, which often conflict with
  the formal definition, so "just state the definition" fails; pair each definition
  with examples and non-examples. *Strength:* a classic framework; no effect size.

### Interleaving

- **F20. Interleaving trains choosing the method,** which blocked practice never asks
  for. Classical problem books with mixed, unlabeled problems get this benefit.
  *Strength:* the mechanism behind F21.
- **F21. Interleaved math practice, randomized trial:** 54 seventh-grade classes,
  787 students; 61% versus 38% on an unannounced test one month later, d = 0.83;
  teachers reported interleaved assignments took longer, a hallmark of a desirable
  difficulty (Rohrer, Dedrick, Hartwig and Cheung 2020). *Strength:* RCT; the
  document's best evidence at the children's ages.
  ⚠ Updated 2026-11-29: strengthened, CI widened. A preregistered cluster RCT, randomized
  within teacher, WWC "meets standards without reservations": **tier A**, the only one.
  d = 0.83 stands, but the reported CI [0.68, 0.97] ignores clustering; the edition's
  adjustment gives about [0.64, 1.01]. The test was author-made; time on task was not
  measured, so the longer interleaved sheets are also a possible confound (L1).
- **F22. Interleaved practice is scarce in math textbooks;** blocked practice
  dominates US textbooks (Rohrer, Dedrick and Hartwig 2020). *Strength:* textbook
  analysis.

### Productive failure and the "math wars"

- **F23. Problem solving before instruction beats instruction first on average,**
  g = 0.36 (95% CI 0.20 to 0.51), 53 studies, 166 comparisons; g = 0.37 to 0.58 in
  studies faithful to productive-failure design; a publication-bias-corrected g = 0.87
  "rests on strong statistical assumptions and should be treated cautiously" (Sinha
  and Kapur 2021). *Strength:* meta-analysis, with the caution stated.
  ⚠ Updated 2026-11-29: corrected. The 0.36 is for **conceptual-knowledge and transfer
  outcomes**, not all outcomes; about half the 166 comparisons are quasi-experimental; the
  "corrected" 0.87 is larger than the uncorrected estimate, which is unusual, and its
  method was not verified (L9, tier B/C).
- **F24. In grades 2 to 5 the effect is slightly negative,** g = -0.09, favoring
  instruction first; "that matters directly for a 10-year-old". *Strength:* a
  moderator in the same meta-analysis, cited through two commercial blogs ([10],
  [28]); a Chinese abstract listing found on 2026-11-27 agrees that grades 2 to 5
  favored instruction first.
  ⚠ Updated 2026-11-29: weakened. Still checked only through abstracts and summaries, and
  reported without a CI; a between-study moderator, confounded with topic and design, so
  weak evidence in either direction (L9, tier B/C).
- **F25. Productive failure always ends with instruction that builds on the
  students' attempts.** The gap is never left open. *Strength:* part of the design.
- **F26. The math wars reconcile fairly cleanly.** Kirschner, Sweller and Clark (2006)
  show minimally guided instruction is less effective for novices; productive failure
  shows a problem phase first can help older students. Together: explicit instruction
  and worked examples for *initial* acquisition by novices, especially younger
  children; a short, well-designed problem phase before instruction for older
  students, with instruction after; pure unguided discovery underperforms; retrieval,
  spacing and interleaving help regardless. *Strength:* the author's synthesis.

### Reading mathematics and proofs

- **F27. Good general readers struggle with math textbooks:** 11 precalculus and
  calculus students with high reading scores struggled with simple tasks based on new
  passages of their own textbooks (Shepherd, Selden and Selden 2012). *Strength:* small
  observational study.
- **F28. Experts compensate for terse text with strategies novices lack:** the
  "Mathematics Reading Framework" (fluency, comprehension monitoring, engagement)
  from first-year students, graduate students and mathematicians (Shepherd and van de
  Sande 2014); experts hunt down meanings, check understanding and try examples.
  *Strength:* qualitative comparison.
- **F29. Experts look at the unstated reasons.** In eye-tracking, students spent
  more time on surface features such as computations, mathematicians on the implicit
  warrants between lines; mathematicians sometimes disagreed on whether short proofs
  were valid (Inglis and Alcock 2012; reply on skimming, Weber and Mejía-Ramos 2013;
  extension to reading for comprehension, Panse, Alcock and Inglis 2018). "It is easy
  to see" points at exactly the warrants novices skip. *Strength:* small samples
  (12 mathematicians), debated in print.
- **F30. Redesigning the proof did not beat a plain proof plus the reader's effort.**
  Leron's (1983) structured proofs: somewhat better summaries, often worse elsewhere,
  "jumped around" (Fuller, Weber, Mejía-Ramos and colleagues). e-Proofs (Roy, Alcock and
  Inglis): similar at once, *worse* after two weeks, "well received but not good for
  learning", probably because they lowered the students' own effort. Generic proofs
  (Lew, Weber and Mejía-Ramos 2020): little advantage. Lesson: training the reader to
  fill gaps beats the author filling every gap; "the strongest empirical defense of a
  lean text", if the reader is trained and has the prerequisites. *Strength:*
  several small studies.
- **F31. Comprehension can be assessed on several dimensions** (Mejía-Ramos, Fuller,
  Weber, Rhoads and Samkoff 2012): local (meaning of terms, logical status,
  justification of claims) and holistic (summarizing, identifying modules,
  transferring ideas, illustrating with examples). *Strength:* a proposed model.

### What mainstream textbooks do

- **F32. Mainstream exercises are mostly imitation.** Lithner (2004) classified 598
  exercises in Adams' *Calculus: A Complete Course*: in "about 70%" a solution could be
  found by "searching only the solved examples"; his 2008 framework restates this as
  roughly 70% copy a template, 20% need a small local change, 10% need global creative
  reasoning (mostly end-of-section problems few students try), and links heavy
  imitative reasoning to rote learning. *Strength:* textbook analysis.
- **F33. Practicing creative reasoning beats practicing algorithms** on later tests,
  even though the algorithmic group had more information (Lithner, "2015/2017").
  *Strength:* experiments, cited vaguely (no exact paper).
- **F34. Justification is thin in school textbooks:** in 20 high-school texts about
  50% of properties were justified (about 30% generally, 20% on a specific case) and
  under 6% of homework exercises involved proof-related reasoning (Thompson, Senk and
  Johnson 2012); Stylianides (2009) and later studies found the same. Mainstream texts
  err the opposite way from classical ones: they over-scaffold. *Strength:* textbook
  analyses.

### How mathematicians say to write

- **F35. Writers on exposition agree: motivate, give a roadmap, define explicitly.**
  Halmos ("How to Write Mathematics", 1970: think of the reader, say what will happen,
  no unexplained "clearly", spiral exposition); Knuth, Larrabee and Roberts
  (*Mathematical Writing*, 1989) and Serre ("How to Write Mathematics Badly") on
  undefined notation and forward references; Tao's blog on motivation, examples and
  roadmaps; Bourbaki valued as a reference, rarely as a first exposure; Abbott before
  Rudin, as expertise reversal predicts. *Strength:* expert opinion; "no controlled
  comparison exists".
- **F36. Definition-theorem-proof hides how mathematics is made** (Weber 2004 and
  others): the examples, failed attempts and motivation. Thurston (1994) says
  understanding travels mainly through informal mental models that write-ups strip
  out; Lamport (1995) pushes toward more explicit, hierarchical structure. *Strength:*
  argument and opinion.

### Motivation, persistence and the social side

- **F37. Inquiry-based learning closes a gender gap and lifts low achievers.**
  Non-IBL courses at four universities showed a gender gap in self-reported gains and
  confidence; IBL courses did not (Laursen, Hassi, Kogan and Weston 2014); low achievers'
  grades rose "sizably and persistently", 0.3 to 0.4 grade points (Kogan and Laursen
  2014). IBL is "carefully sequenced problems plus intense social feedback", not terse
  text plus solitude. *Strength:* largely self-reported or quasi-experimental; some
  sections were honors sections; a 2022 review criticizes self-reported gains.
  ⚠ Updated 2026-11-29: corrected. The "0.3 to 0.4" is the Colorado team's summary; the
  paper's own numbers for low achievers in an intro-to-proof course are a later
  required-course GPA of **2.41 versus 1.95** (about 0.46 points). The gender result is
  on self-reported gains (IBL effect 0.24 to 0.31; non-IBL gap 0.40 to 0.46) (L17 tier
  C/D, L18 tier C).
- **F38. Active learning in STEM:** failure rates 21.8% versus 33.8% under lecturing
  (odds ratio 1.95), exam scores up 0.47 SD, 225 studies (Freeman et al. 2014, *PNAS*).
  *Strength:* meta-analysis.
- **F39. Productive struggle means struggle on well-chosen tasks with someone
  watching,** not abandonment: Common Core SMP1 ("make sense of problems and persevere"),
  SMP3 (arguments), SMP6 (precision and clear definitions); NCTM *Principles to Actions*
  (2014), "support productive struggle". *Strength:* standards and professional guidance.

### Official practice guides (IES)

- **F40. IES, *Organizing Instruction and Study* (Pashler et al. 2007),** seven
  recommendations: space learning over time (moderate); interleave worked examples with
  problems to solve (moderate); combine graphics with words (moderate); connect abstract
  and concrete representations (moderate); pre-questions (low) and quizzes to re-expose
  (**strong**); delayed judgments of learning (low) and quizzes to find what needs
  learning (low); deep questions to build explanations (**strong**).
- **F41. IES, *Improving Mathematical Problem Solving in Grades 4 Through 8*
  (Woodward et al. 2012):** prepare problems for whole-class use (minimal); help students
  monitor and reflect on problem solving (**strong**); teach visual representations
  (**strong**); expose students to multiple strategies, comparing them in worked examples
  (moderate); help students recognize and say concepts and notation, including "explain
  each step ... in a worked example" (moderate). Only 38 of over 3,700 studies met the
  evidence standards.
- **F42. IES algebra guide (Star et al. 2015):** solved problems to analyze reasoning,
  the structure of representations, choosing deliberately among strategies.
  *Strength:* ratings not given in the document.
- **F43. For calculus and modeling, concrete-to-abstract and connected
  representations** (IES recommendation 4): simulations, spreadsheet or Python
  experiments, graphing tools. *Strength:* moderate (IES), applied by the author.

### Materials and policy (not research findings)

- **F44. AoPS, Beast Academy and Gelfand fit the research by design** (problems before
  explanations then full solutions, boxed definitions, mixed cumulative review; Gelfand
  short and carefully sequenced, terse in prose but not in definitions). *Strength:*
  "no controlled outcome studies"; a design-principle argument.
- **F45. The California Mathematics Framework (adopted 2023-07-12) and its
  controversies** (acceleration, the dropped data-science pathway, UC's BOARS vote of
  2023-07-07, Conrad's citation audit, the Boaler complaint). For the parent: guidance,
  not law, and it does not prevent enrichment at home. *Strength:* news and advocacy
  sources; "ongoing and partly political".

## 2. Recommendations and plans in the document

### The summer plan

**For both children** (numbered 1 to 6 in the source):

0. **Definitions notebook plus spaced retrieval.** Every new term, symbol or theorem on
   an index card or in a spaced-repetition app (Anki). Front: the term. Back: the
   definition *plus one example and one non-example* (F19). "Quiz briefly at the start
   of each session, then at expanding intervals." (F3, F6)
1. **"Clearly" becomes a written prompt.** At every "clearly", "it follows", "left to
   the reader", the child writes one or two lines on *why*, with the Hodds/Alcock
   routine: what is the key idea of this line, and which earlier line or fact justifies
   it? Check the answer together. (F10, F11)
2. **Worked example, then fading.** One fully worked example together; a second with
   the last steps blank; a third with more blank; then a problem alone. Once the child
   solves that type reliably, stop giving examples. (F13, F14, F40)
3. **Problem-first only with a foothold.** For the 8th grader, open some topics with a
   juicy problem, then teach from the attempts; for the 10-year-old, mostly teach first,
   with "try it first" only for short puzzles on things she already knows. (F23 to F25)
4. **Interleave.** After the first week of a topic, every practice set mixes old and new
   problem types, unlabeled; expect it to feel slower and harder. (F20, F21)
5. **Comprehension questions after Mejía-Ramos et al.:** What does this term mean? Why
   is this step true? Say the idea in one sentence. Where else could this trick work?
   Give an example. (F31)

**The 10-year-old** (finishing 4th grade, some algebra and geometry):

- *Beast Academy* levels 4 and 5, then *AoPS Prealgebra* when it feels too easy.
- Projects toward calculus: areas under curves by counting grid squares; patterns in
  sequences and accumulating sums; "rate times time" models (filling a tank, saving
  money) in a spreadsheet, as the seed of integration and numerical methods.
- **Struggle budget:** a "hard problem of the week" she may leave unsolved for days
  (persistence, SMP1); daily skill-building stays explicit and supported.

**The 8th grader** (nearly done with Algebra 2):

- One of *AoPS Intermediate Algebra*, *AoPS Precalculus*, or Gelfand's *Functions and
  Graphs* then *Trigonometry*; Pólya's *How to Solve It* alongside.
- A calculus, optimization and numerics project: model a real system (projectile,
  cooling coffee, population); approximate it in Python (finite differences, Euler's
  method, bisection, Newton's method); optimize something (a box's volume, a fence)
  by brute force, then with derivatives; write a one-page explanation with defined terms.
  "Numerics first, then calculus explains why it works" (productive failure).
  Companions: 3Blue1Brown's *Essence of Calculus*, Strang's free MIT *Calculus*.
- Light proof preparation: one or two short proofs a week with the self-explanation
  routine; then Velleman's *How to Prove It* or Hammack's *Book of Proof*; Rudin much later.

**Checklist for choosing or designing materials:** definitions boxed, indexed and
stated before use; worked examples that fade into problems; gaps marked as tasks
("check this", "why?"); problem sets that mix types and revisit old material; a
reliable way to check answers ("struggle without feedback is not productive"); some
genuinely non-routine problems (Lithner's trap).

**The synthesis table** ("keep the struggle, drop the scavenger hunt"): keep
generating missing steps if the gaps are closable; keep recalling earlier results,
deliberately; keep mixed unlabeled problems; keep problem-before-explanation for older
students, always followed by instruction (not grades 2 to 5); drop hidden definitions;
convert unsignposted "clearly" gaps into explicit prompts; drop "no worked examples"
for novices and fade later.

### On spaced repetition

Only plan item 0 above: a card per term (term; definition, example, non-example),
quizzed at the start of each session "then at expanding intervals", in Anki or on
index cards. There is **no interval schedule, no review algorithm (SM-2, Leitner or
any other), no advice on how many items per session, on lapses, or on spacing
*problems* rather than facts.** Spacing is rated only moderate (F6), and the
document's spacing evidence is the IES rating, not a study.

### On problem catalogs and difficulty ordering

Nothing on catalogs as such. What bears on them:

- the fading ladder (plan item 2): full example, last steps blank, more blank, alone;
- the problem-type mix (plan item 4): blocked for the first week, then interleaved
  and unlabeled;
- Lithner's 70/20/10 (F32): template, local change, global creative reasoning, as a
  ready-made three-level scale of how far a problem is from its worked example;
- the checklist's "some genuinely non-routine problems", and the struggle budget's one
  hard problem a week;
- Thompson et al.'s under-6% proof-related exercises (F34), as a measure a catalog
  could report about itself.

### On scaffolding a hard problem with smaller ones

Not addressed as such. What comes closest:

- fading worked examples (F14, plan item 2): the scaffold is removed step by step,
  not replaced by smaller problems;
- desirable only if closable (F9): a gap the kid cannot bridge produces confusion or
  copying, which argues for backing off to something smaller;
- productive failure ends in instruction that builds on the kid's attempts (F25);
- "try it first" only for short puzzles that draw on what the child knows (plan item 3);
- the hard problem of the week, which may stay unsolved for days (no scaffold at all,
  on purpose).

## 3. References

The source lists 69 web links. Many are copies, summaries or blogs about a study
rather than the study. For each, the table gives what it is and whether the
underlying work is real.

- **Verified (web):** checked by a web search on 2026-11-27.
- **Verified (record):** title, authors and year match the published record as the
  cataloguer knows it; not fetched. Treat as likely, and check before quoting in public.
- **Not verified:** not checked, or a web page (blog, news, slides) whose content
  was not opened.
- **Mismatch:** the link does not appear to be the work the text cites it for.

### 3.0 The 69 listed sources

| # | Link as listed (shortened) | What it is | Status |
| --- | --- | --- | --- |
| 1 | note.com blog, "Tests Are Not Just for 'Evaluation'" | A Japanese blog post, cited for Adesope et al. 2017 | Not verified (secondary; the study is [29]) |
| 2 | Semantic Scholar, "Inducing Self-Explanation: a Meta-Analysis" | Bisra, Liu, Nesbit, Salimi, Winne (2018), *Educational Psychology Review* 30 | Verified (record) |
| 3 | ERIC EJ1237752 | Rohrer, Dedrick, Hartwig, Cheung (2020), "A randomized controlled trial of interleaved mathematics practice", *Journal of Educational Psychology* 112 | Verified (record) |
| 4 | academia.edu, "Integrating information ..." | Ginns (2006), *Learning and Instruction* 16 | Verified (record) |
| 5 | LearnTechLib, "A meta-analysis of how signaling affects learning with media" | Schneider, Beege, Nebel, Rey (2018), *Educational Research Review* 23 | Verified (record) |
| 6 | Semantic Scholar, "Are Good Texts Always Better?" | McNamara, Kintsch, Songer, Kintsch (1996), *Cognition and Instruction* 14 | Verified (record) |
| 7 | ERIC EJ538963 | McNamara, Kintsch (1996), "Learning from texts: effects of prior knowledge and text coherence", *Discourse Processes* 22 | Verified (record) |
| 8 | arXiv 2408.13364 | A 2024 preprint, "Reconciling different theories of learning with an agent-based model of procedural learning", cited for Kalyuga et al. 2003 | Not verified; mismatch (the cited work is [24]) |
| 9 | Semantic Scholar, "When Problem Solving Followed by Instruction Works" | Sinha, Kapur (2021), *Review of Educational Research* 91 | Verified (web) |
| 10 | Fermi News | A company blog summarizing Sinha and Kapur, cited for the grades 2 to 5 figure | Not verified (secondary) |
| 11 | ERIC EJ1364058 | Barbieri, Miller-Cotto, Clerjuste, Chawla (2023), *Educational Psychology Review* 35 | Verified (record) |
| 12 | ERIC EJ1028348 | Hodds, Alcock, Inglis (2014), *Journal for Research in Mathematics Education* 45 | Verified (record) |
| 13 | arXiv 1806.06892, "Mathematical Proofs 101" | A survey preprint on reading and teaching proofs, cited for several studies | Not verified (secondary) |
| 14 | Rutgers PDF, "Mathematics majors' beliefs about proof reading" | Weber, Mejía-Ramos (2014), *International Journal of Mathematical Education in Science and Technology* 45; cited for proof-format redesigns | Verified (record); weak match for the claim |
| 15 | Loughborough repository, "Evaluating novel pedagogy ... e-proofs" | A Loughborough thesis (Roy) on e-Proofs | Not verified |
| 16 | Springer, "The Scarcity of Interleaved Practice in Mathematics Textbooks" | Rohrer, Dedrick, Hartwig (2020), *Educational Psychology Review* 32 | Verified (record) |
| 17 | Semantic Scholar, "Novice Reading of a Calculus Textbook: A Case Study Comparison" | A different study (Wiesner, Weinberg and others), cited for Shepherd, Selden, Selden 2012 | Not verified; mismatch (see 3.1) |
| 18 | MAA mathcomm.org, "Reading mathematics" | A web page on reading mathematics | Not verified |
| 19 | ResearchGate, "Reading mathematics for understanding: From novice to expert" | Shepherd, van de Sande (2014), *Journal of Mathematical Behavior* 35 | Verified (record) |
| 20 | becisions.com dictionary, "Generation effect" | A glossary entry, cited for Bertsch et al. 2007 | Not verified (secondary) |
| 21 | Springer, "Text Generation Benefits Learning: a Meta-Analytic Review" | Schindler, Richter (2023), *Educational Psychology Review* 35, article 44; cited for Bertsch's within/between figures | Verified (web); unclear match |
| 22 | gwern.net PDF of Bisra et al. 2018 | A copy of [2] | Verified (record), as [2] |
| 23 | SFU Summit, "Inducing self-explanation: A meta-analysis and experiment" | A thesis by Kiran Bisra | Not verified |
| 24 | ResearchGate, "The Expertise Reversal Effect" | Kalyuga, Ayres, Chandler, Sweller (2003), *Educational Psychologist* 38 | Verified (record) |
| 25 | ResearchGate, "The expertise reversal effect and worked examples in tutored problem solving" | Salden, Aleven, Schwonke, Renkl (2010), *Instructional Science* 38 | Verified (record) |
| 26 | ASU Pure, "Reading both high-coherence and low-coherence texts" | McNamara (2001), *Canadian Journal of Experimental Psychology* 55 | Verified (record) |
| 27 | ScienceDirect, "The impact of text coherence on learning by self-explanation" | Ainsworth, Burcham (2007), *Learning and Instruction* 17 | Verified (record) |
| 28 | mindomax.com, "Productive Failure: Why Solving It Wrong First ..." | A commercial blog, cited for the grades 2 to 5 figure | Not verified (secondary) |
| 29 | ResearchGate, "Rethinking the Use of Tests: A Meta-Analysis of Practice Testing" | Adesope, Trevisan, Sundararajan (2017), *Review of Educational Research* 87 | Verified (record) |
| 30 | belmontteach.wordpress.com | A teacher's blog summary of the IES 2007 guide | Not verified (secondary) |
| 31 | ies.ed.gov PDF 20072004 | Pashler et al. (2007), *Organizing Instruction and Study to Improve Student Learning*, IES NCER 2007-2004 | Verified (record) |
| 32 | notes.andymatuschak.org | Personal research notes on Rohrer et al. 2020 | Not verified (secondary) |
| 33 | ERIC ED611830 | Labelled as an *Educational Psychology Review* 2020 paper, presumably [16]; not opened | Not verified |
| 34 | Semantic Scholar, "Expert and Novice Approaches to Reading Mathematical Proofs" | Inglis, Alcock (2012), *Journal for Research in Mathematics Education* 43 | Verified (record) |
| 35 | psychologyinrussia.com, eye movements of language learners | An unrelated study on visual semantic search in language learners | Not verified; mismatch |
| 36 | Rutgers PDF, "On Mathematicians' Proof Skimming: A Reply to Inglis and Alcock" | Weber, Mejía-Ramos (2013), *Journal for Research in Mathematics Education* 44 | Verified (record) |
| 37 | ERIC search results page | A search, not a source; cited for Panse, Alcock, Inglis 2018 | Not verified (the paper itself: see 3.1) |
| 38 | Coventry University portal, Hodds et al. 2014 | A record of [12] | Verified (record), as [12] |
| 39 | Semantic Scholar, Hodds et al. 2014 | A record of [12] | Verified (record), as [12] |
| 40 | JIEEM, "Comprehending Structured Proofs" | Fuller, Weber, Mejía-Ramos, Rhoads, Samkoff (2014), *Jornal Internacional de Estudos em Educação Matemática* 7 | Verified (record) |
| 41 | m-a.org.uk PDF, Alcock, "Electronic resources ... good intentions, poor outcomes" | Conference slides by Lara Alcock | Not verified |
| 42 | talmo.uk PDF, "Investigating and Improving Proof Comprehension" | Slides by Lara Alcock, 2022 | Not verified |
| 43 | ResearchGate, "e-Proofs: Student Experience of Online Resources ..." | An e-Proofs paper, cited for generic proofs (Lew et al. 2020) | Not verified; mismatch |
| 44 | ResearchGate, "An assessment model for proof comprehension in undergraduate mathematics" | Mejía-Ramos, Fuller, Weber, Rhoads, Samkoff (2012), *Educational Studies in Mathematics* 79 | Verified (record) |
| 45 | ResearchGate, "Mathematical reasoning in teachers' presentations" | Bergqvist, Lithner (2012), *Journal of Mathematical Behavior* 31; cited for Lithner's 2008 framework | Verified (record); weak match |
| 46 | ICME-12 PDF, "Learning mathematics by creative or imitative ..." | A conference paper from Lithner's group, cited for "Lithner 2015/2017" | Not verified |
| 47 | ERIC EJ978879 | Thompson, Senk, Johnson (2012), "Opportunities to learn reasoning and proof in high school mathematics textbooks", *JRME* 43 | Verified (record) |
| 48 | NCTM, JRME volume 43 issue 3 | The issue holding [47] | Verified (record), as [47] |
| 49 | Taylor & Francis, "Proof-related reasoning in upper secondary school: Swedish and Finnish textbooks" | An *IJMEST* article (about 2020) | Not verified |
| 50 | IUPUI PDF, Laursen lecture announcement | An event flyer | Not verified (secondary) |
| 51 | colorado.edu two-pager | A summary by the Colorado evaluation team, cited for 0.3 to 0.4 grade points | Not verified (secondary) |
| 52 | arXiv 2206.12149 | A 2022 review of inquiry-based mathematics education | Not verified |
| 53 | Springer s10755-013-9269-9 | Kogan, Laursen (2014), "Assessing long-term effects of inquiry-based learning", *Innovative Higher Education* 39 | Verified (record) |
| 54 | ERIC ED498555 | Pashler et al. (2007), as [31] | Verified (record), as [31] |
| 55 | WWC practice guide 16 | Woodward et al. (2012), *Improving Mathematical Problem Solving in Grades 4 Through 8* | Verified (record) |
| 56 | ies.ed.gov PDF MPS_PG_043012 | The same guide as [55] | Verified (record), as [55] |
| 57 | cde.ca.gov news release, 2023 | California Department of Education on adopting the framework | Verified (record) |
| 58 | EdWeek Market Brief, 2023 | News | Not verified |
| 59 | AMS Notices, June/July 2024 | A Notices article, cited for the open letter | Not verified |
| 60 | sfstandard.com, 2023-07-12 | News | Not verified |
| 61 | California magazine (Cal Alumni Association), 2024 | Magazine feature, cited for the BOARS vote | Not verified |
| 62 | stanforddaily.com, 2024-04-12 | Student newspaper | Not verified |
| 63 | chronicle.com | *Chronicle of Higher Education* article | Not verified |
| 64 | hechingerreport.org, "Proof Points" | News interview with Jo Boaler | Not verified |
| 65 | stanforddaily.com, 2024-05-07 | Student newspaper | Not verified |
| 66 | educationnext.org, Loveless | Opinion | Not verified |
| 67 | publications.csba.org, August 2023 | School-boards association news | Not verified |
| 68 | learningscientists.org blog, 2024-01-25 | Guest post on worked examples, cited for the Bisra/Barbieri conflict | Not verified (secondary) |
| 69 | pen.org | PEN America article on online harassment of a Stanford professor | Not verified |

Count: 69 listed. 34 judged real: 2 verified by web search ([9], [21]) and 32 by the
published record ([2], [3], [4], [5], [6], [7], [11], [12], [14], [16], [19], [22], [24],
[25], [26], [27], [29], [31], [34], [36], [38], [39], [40], [44], [45], [47], [48], [53],
[54], [55], [56], [57]; six of these, [22], [38], [39], [48], [54], [56], are copies of another entry). 35 not verified.
Clear mismatches: [8], [17], [35], [43]; weak or unclear matches: [14], [21], [45].

### 3.1 Works the text cites without a listed source

| Work | Status |
| --- | --- |
| Bertsch, Pesta, Wiscott, McDaniel (2007), "The generation effect: a meta-analytic review", *Memory & Cognition* 35 | Verified (record) |
| Shepherd, Selden, Selden (2012), "University students' reading of their first-year mathematics textbooks", *Mathematical Thinking and Learning* 14(3), 226 to 256 | Verified (web); the source's link [17] points elsewhere |
| Lithner (2004), "Mathematical reasoning in calculus textbook exercises", *Journal of Mathematical Behavior* 23 | Verified (record) |
| Lithner (2008), "A research framework for creative and imitative reasoning", *Educational Studies in Mathematics* 67 | Verified (record) |
| Lithner "2015/2017" experiments on creative versus algorithmic reasoning (likely Jonsson, Norqvist, Liljekvist, Lithner 2014, *JMB* 36, and follow-ups) | Not verified (no exact citation in the source) |
| Panse, Alcock, Inglis (2018), "Reading proofs for validation and comprehension: an expert-novice eye-movement study", *IJRUME* 4 | Verified (record) |
| Roy, Inglis, Alcock (2017), "Multimedia resources designed to support learning from written proofs: an eye-movement study", *ESM* 96 (the e-Proofs result) | Verified (record) |
| Lew, Weber, Mejía-Ramos (2020), generic proofs | Not verified |
| Leron (1983), "Structuring mathematical proofs", *American Mathematical Monthly* 90 | Verified (record) |
| Laursen, Hassi, Kogan, Weston (2014), "Benefits for women and men of inquiry-based learning in college mathematics", *JRME* 45 | Verified (record) |
| Freeman et al. (2014), "Active learning increases student performance in science, engineering, and mathematics", *PNAS* 111 | Verified (record) |
| Kirschner, Sweller, Clark (2006), "Why minimal guidance during instruction does not work", *Educational Psychologist* 41 | Verified (record) |
| Tall, Vinner (1981), "Concept image and concept definition ...", *ESM* 12 | Verified (record) |
| Thurston (1994), "On proof and progress in mathematics", *Bulletin of the AMS* 30 | Verified (record) |
| Lamport (1995), "How to write a proof", *American Mathematical Monthly* 102 | Verified (record) |
| Halmos (1970), "How to write mathematics", *L'Enseignement Mathématique* 16 | Verified (record) |
| Knuth, Larrabee, Roberts (1989), *Mathematical Writing*, MAA Notes 14 | Verified (record) |
| Serre, "How to write mathematics badly" (a talk) | Not verified (no year given) |
| Stylianides (2009), "Reasoning-and-proving in school mathematics textbooks", *Mathematical Thinking and Learning* 11 | Verified (record) |
| Weber (2004), on definition-theorem-proof lectures (*JMB* 23) | Verified (record) |
| Weber, Mejía-Ramos (2011), on how mathematicians read proofs (*ESM* 76) | Verified (record) |
| Star et al. (2015), IES *Teaching Strategies for Improving Algebra Knowledge in Middle and High School Students* | Verified (record) |
| NCTM (2014), *Principles to Actions*; Common Core Standards for Mathematical Practice | Verified (record) |
| Chi (physics self-explanation studies), Renkl (worked examples), Bjork (desirable difficulties), Sweller (worked examples), Tao (blog) | Not verified (no year or title given) |
| Simonson, Gouvêa, "How to Read Mathematics"; Alcock, *How to Study for a Mathematics Degree*, *How to Think About Analysis* | Verified (record) |

Books and materials recommended, not research: Beast Academy, AoPS *Prealgebra*,
*Intermediate Algebra*, *Precalculus*; Gelfand's *Algebra*, *Functions and Graphs*,
*The Method of Coordinates*, *Trigonometry*; Pólya, *How to Solve It*; Abbott,
*Understanding Analysis*; Rudin, *Principles of Mathematical Analysis*; Velleman,
*How to Prove It*; Hammack, *Book of Proof*; Strang, *Calculus*; 3Blue1Brown,
*Essence of Calculus*; Bourbaki.

## 4. Relevance to this course

⚠ Updated 2026-11-29: how the support for each item below moved (signaling no longer
backs findable definitions for young math learners; interleaving is now tier A; generation,
productive failure and the grades 2 to 5 caution are weaker) is in the 2026-11-29
catalogue, section 4, "What changes for the course".

### (a) An exercise catalog, graded easy to hard, in a shallow hierarchy

(Topic groups, then where linear algebra is used, then tools and process.)

- **The grade ladder as fading.** F13 and F14: early problems in a group lean on a
  worked example; later ones remove it. Plan item 2's ladder (full, last steps
  blank, more blank, alone) maps onto prodigy-to-math-major within one topic group.
- **A distance-from-the-example tag.** F32 and F33: Lithner's template / local change
  / global creative reasoning is a ready scale for each catalog entry, and the evidence
  says a catalog that is 70% template problems trains imitation. The catalog could
  report its own mix (F34's "under 6%" is the kind of number to beat).
- **Mixing across groups.** F20 to F22: a catalog *organized* by topic is fine, but
  practice *drawn* from it should mix topics after the first pass, unlabeled. The
  hierarchy is for authors and teachers; the kid's set should not announce its group.
- **Visible structure.** F17 and F18: the hierarchy itself is signaling, and signaling
  helps novices and experts alike; definitions a problem needs should sit next to it
  or be one click away (F16, F17), not be hunted for.
- **The applications layer.** F43 (concrete to abstract, connected representations,
  simulations in Python) and the 8th-grader project (model, compute numerically,
  optimize by brute force then by rule, write it up) support a "where it is used"
  level (optimization, fluid dynamics, statistics); F37 and F38 say such problems work
  best with social feedback, not alone.
- **Tools and process.** F11, F29 and F31: a "process" group could hold
  self-explanation and reading tasks (key idea of each line, which earlier fact
  justifies it; summarize, give an example) as exercises in their own right.
- **Pictures.** F41: visual representations are rated strong for grades 4 to 8.
- **Age.** F24 and F26: at a 5th grader's age, the catalog's entry points should be
  taught or worked, not bare problems.

### (b) A spaced-repetition engine that recommends problems, later personalized, backing off when a kid is stuck

- **Why review at all.** F3, F4 (quizzes to re-expose: strong), F6 (spacing: moderate),
  F7 (deliberate beats accidental spacing), F5 (retrieval, not re-reading or looking up).
- **What the evidence does not give.** F6: no intervals, no algorithm, nothing on
  spacing *problems* (procedures) rather than facts. The engine's schedule must come
  from other research (section 5).
- **Mix what it recommends.** F20, F21: the engine should interleave problem types;
  F21's teachers saw interleaved sets take longer, which the engine should not read
  as failure.
- **Backing off when stuck.** F9 (a difficulty is desirable only if the kid can respond
  to it), F14 (supply more of the solution again for a novice), F25 (after a failed
  attempt, instruction that builds on it), F12 (a prompt the kid cannot answer does not
  help). Together they support a back-off to a smaller, closable exercise, though no
  finding tests "smaller inspiring exercises" as such.
- **Moving forward.** F14 (stop giving examples once a type is solved reliably): the
  engine needs a "reliable" signal to drop scaffolds.
- **Personalization.** F2 (prior knowledge is the strongest moderator) argues for it;
  F4 (quizzes to find what needs learning: low) says the evidence for test-driven
  targeting is weak. F40's "delayed judgments of learning" (low) bears on whether kids
  can rate their own confidence.
- **Feedback.** F9, the checklist's "struggle without feedback is not productive":
  every recommended problem needs a checkable answer.

### (c) Problem generators with friendly numbers

The document says nothing about number choice. What bears on it, by inference:

- F17 and F9: messy arithmetic is extraneous load on a high-interactivity task, and
  a difficulty in the wrong place (the arithmetic, not the idea) is not desirable.
  Friendly numbers keep the difficulty where the learning is.
- F13 and F40: worked examples interleaved with problems; a generator can make the
  worked example and its matched problems from one recipe, with other numbers.
- F3 and F5: retrieval of the *procedure* needs fresh items, or the kid retrieves the
  remembered answer instead; generators make that cheap.
- F20 and F21: generators for several skills can be mixed into one interleaved set.
- F19: a generator can also make non-examples (a pair that is not orthogonal next
  to ones that are), which the definitions advice asks for.

### (d) The course's existing principles

`docs/COURSE_DESIGN.md`, "Important skills are established patiently":

- **Explain, then practise a lot; build on firm skills; numbers that let them shine.**
  Supported by F13, F14, F24 and F26 (explicit instruction and worked examples first
  for novices, especially young children), F6 and F3 (practice that is retrieval,
  spaced), F17 (keep load on the new skill). The "long, gentle staircase" is close to
  plan item 2's fading.
- **Fresh sets after tutoring; the kid wins by finishing a set alone.** Supported by
  F13 and F14 (the tutored set works like a worked example; the solo set is the
  problem alone), F3 (the solo set is a practice test, the strongest-rated use of a
  quiz, F4), F9 and F25 (help when the gap is not closable, then let the kid close the
  next one). The research adds a caveat: a single solo win right after tutoring shows
  short-term performance; F6 and F21 measure learning after a delay, so a later,
  spaced, mixed set is the stronger test of the win.
- **Silent exercises foreshadow.** Supported in part by F8 (generating beats being told),
  F15 (gaps help readers who already know enough to fill them), F19 (examples first
  build the concept image the later definition must match) and F23 (a problem phase
  before instruction prepares it, for older kids). Constrained by F24 (grades 2 to 5:
  instruction first) and F25 (productive failure always closes the gap): a silent
  exercise works when the kid can do what it asks with what they already know, and the
  later lesson that names it builds on what they found. The course's design already fits
  this: silent exercises ask kids to compute or discover, not to know an unstated
  definition, and the teacher guide says what each foreshadows.
- **Before the next layer.** F2 and F14: prior knowledge decides what helps; the next
  layer's terse or problem-first parts help only kids with the foothold.

`AGENTS.md`, Words table, the grades **prodigy, genius, math user (math minor),
math major**, easiest to hardest:

- **prodigy** (quick once the idea is seen): F13, F14; the worked-example end of the
  ladder, closable gaps (F9).
- **genius** (depth and determination, sustained attention): F2 (motivation and
  self-regulation), F39 (persevere, SMP1), the struggle budget's "hard problem of the
  week" (section 2).
- **math user** (systematic mastery of tools, modelling, other subjects): F43 and the
  8th-grader modeling project; F41 (visual representations, monitoring problem solving).
- **math major** (specialise, creativity): F32 and F33 (Lithner's 10% of global
  creative reasoning, and the evidence that practicing it pays); F15 and F30 (lean,
  gappy text is for high-knowledge readers trained to fill gaps).
- Across the ladder: F14 says the grades should differ in *how much support* as well as
  how hard the problem is, and F24 says a 5th grader's harder grades still need
  instruction around them.

## 5. Tensions and open questions

⚠ Updated 2026-11-29: each tension below is revisited in the 2026-11-29 catalogue,
section 4, "The 2026-11-27 tensions, revisited" (0 softer, 1 stronger, 2 and 3 weaker
evidence, 5 unchanged, 9 answered by the tiers, 10 improved for nine papers).

0. **Problems first versus grades 2 to 5.** The course's direction is "a problem the
   kids care about, then the question, then the slow way, then the rule"
   (COURSE_DESIGN.md). F24 says that for grades 2 to 5, problem solving before
   instruction did slightly worse than instruction first. The course's pattern is not
   pure productive failure (the slow way is guided, a harness is given, the rule
   follows), and 5th graders sit at the edge of that band. Open: which parts of a
   unit must be taught explicitly before the kids try, and does the evidence for
   "advanced" 5th graders differ (F2 says prior knowledge, not age, is the moderator)?
1. **The patient staircase is blocked practice.** "A long, gentle staircase of
   exercises, each a small step from the last" is blocked by design; F20 to F22 say
   mixed, unlabeled practice wins on delayed tests. Plan item 4 suggests a resolution:
   blocked in the first week of a topic, mixed after. Open: where in the notebooks does
   the mixing happen (Check yourself grids are per part), and is it the engine's job?
2. **Silent exercises versus signaling.** F16 to F18 say make structure and definitions
   visible; silent exercises deliberately withhold names. They are not hidden
   definitions (the kid is never asked to know the unnamed thing), but the teacher
   guide's "what this foreshadows" is the only signal. Open: should the later lesson
   point back to the silent exercise, so the gap is visibly closed (F25)?
3. **Prompts can backfire.** F12: self-explanation prompts attached to worked examples
   reduced their benefit in math. The course attaches Check yourself questions and
   explanations to worked examples often. Open: which prompts the kids can answer well
   (F12's own resolution), and whether a prompt should come after the example rather
   than inside it.
4. **What counts as the win.** The course's win is a set finished alone. The research's
   outcome is performance after a delay (F6, F21). Open: should a win be confirmed by a
   spaced, mixed revisit, and who schedules it (the engine)?
5. **No spacing schedule in the evidence here.** The engine needs intervals and an
   algorithm; this document gives none, and rates spacing only moderate. Open: a
   separate research input on spacing schedules and algorithms (lag studies, Leitner
   boxes, SM-2, FSRS) and on spacing *problem types* in mathematics, which this
   document does not cite and this catalogue does not vouch for.
6. **Backing off to smaller problems is not tested here.** F9, F14 and F25 support
   helping a stuck kid, but none tests "back off to smaller inspiring exercises" as a
   strategy, or says how small. Open: what the back-off step is (a worked example? a
   sub-question? the same skill with friendlier numbers?), and when the engine returns
   to the original problem.
7. **Python's answer next to the kid's.** The course prints the kid's answer beside
   Python's. That is the reliable feedback the checklist asks for (F9). Open: whether,
   with a generator, it invites guess-and-check rather than retrieval, and whether the
   comparison should come only after the kid commits (the course's predict-then-run
   habit suggests it already does).
8. **A definitions notebook.** Plan item 0 asks for every term on a card with an
   example and a non-example, quizzed at spaced intervals. The course defines words in
   bold where they arise and offers hover hints (signaling, F18), but has no retrieval
   practice of its words. Open: a kid-facing glossary or word cards, and whether the
   engine should quiz words as well as problems.
9. **How strong is the evidence for kids?** F1: most findings are from adults,
   undergraduates or lab tasks; only the interleaving RCT (grade 7) and the IES guides
   are near the course's ages, and the grades 2 to 5 figure rests on blog citations of
   one meta-analysis (F24). Decisions built on these findings should say so.
10. **Citation quality.** Several links do not match their claims ([8], [17], [35],
    [43]) and some figures are hard to place (F8's within/between split; F17's subgroup
    sizes). Anything from this document quoted outside `docs/` needs the primary paper
    checked first.
