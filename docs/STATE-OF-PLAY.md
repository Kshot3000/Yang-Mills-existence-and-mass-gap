# State of play — the 2026 existence work, audited from primary sources

Accessed 2026-12-12. **Bottom line:** existence, in the Gross
committee's scoped sense, has a serious Lean-checked construction
judged under a stronger committee acceptance theorem; the public
OpenAI theorem alone is insufficient identification. Mass gap,
infinite-volume uniqueness/convergence, universality, Wilson loops /
area law, particle spectrum, and full human understanding remain open.
November matching / QCD / chiral material is public but only
limited-human-review at summary level. Clay remains unsolved:
https://www.claymath.org/millennium-problems/

**Our audit limitation, stated plainly:** we downloaded and hashed the
two pure-Yang–Mills tarballs (below), but did **not** extract, grep,
or build that untrusted code — an execution-risk check stopped that
step, and processing it (hooks, filters, build scripts) needs Kyle's
explicit go-ahead and isolation. Code counts below are *reported by
the committee*, not observed by us, unless marked observed.

## Primary sources

Committee throughout: Michael R. Douglas, David J. Gross (chair),
Arthur Jaffe, Igor R. Klebanov, Nikita Nekrasov.

- OpenAI announcement, 26 Oct 2026:
  https://openai.com/index/building-scientific-understanding-with-academic-communities/
  Claims rigorous existence for certain interacting 4D gauge theories
  with fermions (QCD and a simplest grand-unified completion included),
  pure Yang–Mills as a subproblem, Balaban-based; natural-language
  Yang–Mills proof produced 9 Sep 2026, QCD 18 Sep, Lean formalization
  finished 16 Oct. No mass-gap claim.
- KITP landing page: https://www.kitp.ucsb.edu/statement-by-the-yangmills-working-group
- 1st statement, Oct 2026: https://www.kitp.ucsb.edu/sites/default/files/YM_working_group.pdf
  (custody/release process; confinement and mass gap explicitly open)
- Rules and procedures: https://www.kitp.ucsb.edu/sites/default/files/RULES%20AND%20PROCEDURES%20OF%20THE%20YANG%20MILLS%20GROUP.pdf
- 2nd statement, 3 Nov 2026: https://www.kitp.ucsb.edu/sites/default/files/2nd-Statement-About-Quantum-YangMills-Theory_Nov-3.pdf
- 3rd statement, 9 Nov 2026: https://www.kitp.ucsb.edu/sites/default/files/3rd-Statement-About-Quantum-YangMills-Theory_Nov-9.pdf
- October Lean submission (Apache-2.0, commit
  `3456e5e75cf8d4cd558955a5c7638fba2d68f464`):
  https://github.com/yang-mills-group/OpenAI-YM-20261028
  Date discrepancy preserved: archive label says submitted 28 Oct; the
  group's later index dates receipt 27 Oct 2026.
- Group results/checks repo (Apache-2.0, commit observed
  `319ecd5274241200b27bb5b143a59133fd670ea6`):
  https://github.com/yang-mills-group/YM
- Assessment 1, 10 Nov 2026, *Validation of the OpenAI Yang–Mills
  construction* (Douglas, Jaffe, Ron Nissim, Fred Rajasekaran, with
  contributors; approved by the entire group; authors say they do not
  yet fully understand the proof):
  https://raw.githubusercontent.com/yang-mills-group/YM/main/docs/assessment-1.pdf
- 4th statement, 25 Nov 2026: https://www.kitp.ucsb.edu/sites/default/files/4th-Statement-About-Quantum-YangMills-Theory_Nov-25.pdf
  Releases all remaining OpenAI material as received — not endorsed,
  each item marked unassessed with known problems; says OpenAI's
  initial test theorem was too weak to identify Yang–Mills and the
  committee's stronger tests were passed.
- Submissions index (commit `923ac56b962c3981c9068f0b47ef47eb6ae3e9d7`):
  https://github.com/yang-mills-group/submissions
  Key distinction: the October assessment has named human authors and
  group approval; later analyses were AI-generated under human
  supervision with limited human review.
- 4 Nov pure-Yang–Mills / perturbative-matching Lean (Apache-2.0,
  commit `c1bb5a5566b2bad9d593980d470439f815895317`):
  https://github.com/yang-mills-group/OpenAI-YM-20261104
- November summary: https://github.com/yang-mills-group/submissions/blob/main/docs/assessments/november-4-assessment.pdf
- Massive QCD Lean: https://github.com/yang-mills-group/OpenAI-QCD-20261104
  and https://github.com/yang-mills-group/QCD/blob/main/docs/README.md
- Chiral SU(5) Lean: https://github.com/yang-mills-group/OpenAI-chiral-20261115
- Natural-language proofs are released: October,
  https://github.com/yang-mills-group/OpenAI-informal-20261027
  (README-reported 1,149 pages); November,
  https://github.com/yang-mills-group/OpenAI-informal-20261115
  (README-reported 1,147 pages). No human author identified in the
  pages read; do not attribute beyond OpenAI models/submitters. No
  license observed on the informal-manuscript repos.

## What the formal work reportedly states

October construction (assessment + README summary; entry point
`Solution.lean`, theorem `YangMills.jointExistence`:
https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/main/Solution.lean ):

- **Groups, in the theorem's wording:** a closed matrix subgroup
  G ⊂ U(m) whose real Lie algebra is nonabelian simple; SU(2)
  specialization included. We did not verify a formal bridge to every
  abstract compact simple group / all global forms — use the
  matrix-group wording.
- **Lattice origin:** one chosen Wilson family per group, discrete
  torus, chosen spacing/volume sequences (not all sequences),
  plaquette action, product Haar measure, gauge-invariant local
  insertions, bare coupling running with positive slope uniformly in
  volume (identified by the committee with the one-loop coefficient
  in its conventions).
- **Limits:** continuum correlations at fixed physical volume first,
  then infinite volume only along subsequences by compactness; any
  chosen subsequential limit decomposes into pure phases, each
  reportedly Osterwalder–Schrader, with OS reconstruction included.
- **Wightman side:** selected phase has cyclic vacuum, tempered fields
  on a common dense domain, positive energy, vacuum unique up to
  scalar *within that phase*, Poincaré covariance, spacelike locality.
  Phase-wise uniqueness is not uniqueness across subsequences.
- **Identification evidence:** gauge-invariant curvature-polynomial
  operator labels, conserved stress tensor and translation Ward
  identity, trace-anomaly-type short-distance law, exclusion of a
  specified finite-mass free/Wick class, asymptotic-freedom running,
  all-finite-degree separated OPE with bounds.
- **Crucial weakness:** OpenAI later told the committee its original
  public target omitted some connections to the lattice construction.
  The committee's judgment rests on its stronger
  `YMReview.Acceptance.combined_acceptance`, not the public theorem
  alone. "`jointExistence` kernel-checks" ≠ "Yang–Mills identified."

Reported verification (committee records, not rerun by us): clean
rebuild on Apple Silicon, Lean 4.32.0, pinned Mathlib cache, 9,470
project modules, about 184 minutes, zero errors; inventory of 250,319
imported project declarations with no project axiom declarations, no
direct `sorryAx`, sole source `sorry` in the separate reference stub;
100,168 declarations behind 17 principal results replayed in a fresh
kernel environment with only `propext`, `Classical.choice`,
`Quot.sound`; Comparator passes 30 Oct / 3 Nov / 5 Nov. Committee's
own limitations: macOS runs without Linux isolation, no external
kernel in those runs, definition review extensive but not exhaustive.

November 4 submission claims perturbative matching to all orders in a
prescribed MS-bar scheme, on top of existence; its README itself says
neither comparator proves a mass gap or uniqueness of the
infinite-volume limit. Review status is the catch: summaries are
AI-generated under human supervision with limited human review, and
comparison of its perturbative reference to conventional Yang–Mills
perturbation theory reportedly remains under review. Treat specifics
as reported, pending our direct read.

## Explicitly open

1. **Positive mass gap** — the October construction provides no
   evidence for or against it; no uniform exponential decay, no OS
   Hamiltonian spectral gap. This is our problem.
2. Convergence/uniqueness of the infinite-volume limit, agreement of
   component theories, universality across lattice actions/sequences.
3. A continuum probability measure (objects are correlations and
   reconstructed fields).
4. Wilson-loop observables, area law/confinement, particle spectrum.
5. October: all-orders perturbative agreement; general exclusion of
   generalized free fields; contact-extension uniqueness.
6. Identification remains human judgment from lattice origin, field
   content, stress tensor/trace, and short-distance/OPE evidence;
   attribution to Balaban and others acknowledged incomplete.
7. QCD / fermions / chiral SU(5): public artifacts, not
   committee-endorsed at October-assessment level. Do not state QCD or
   Standard Model completion as verified.

## Artifacts observed in our container

Downloaded from GitHub tarball endpoints for the exact commits above,
to scratch outside this repo, hashed, **not extracted**:

- OpenAI-YM-20261028 @ `3456e5e`: 22,369,248 bytes, SHA-256
  `dea696849e9c88f685ee9218007ed860403663161abba509d1f87956b3615e35`
- OpenAI-YM-20261104 @ `c1bb5a5`: 65,096,751 bytes, SHA-256
  `b02d5e72677daea91e7e70696eecff78c3ea14972c4553fc627fe09f940aebd9`

Licenses observed on GitHub: both Lean repos and the group YM repo are
Apache-2.0. Not done: extraction, file/line counts from exact trees,
grep for `sorry`/axioms/`native_decide`/`admit`/`unsafe`/`@[extern]`,
rebuild. Rebuild feasibility, observed: no `lean`/`lake`/`elan` on
PATH in this container; the committee's clean build took about 184
minutes on Apple Silicon with a pinned Mathlib cache, and the November
Matching build warns of very large compiler memory. A rebuild needs
Kyle's go-ahead for untrusted code, an isolated environment, Lean
4.32.0 with pinned dependencies, and substantially more RAM/time than
a casual check.

## Independent reactions, labelled

- Scientific American, 11 Nov 2026 (press):
  https://www.scientificamerican.com/article/openais-shepherds-affirm-blockbuster-physics-result/
- Armstrong informalization (expert-led, AI-agent-written, rough draft,
  explicitly to be checked by people):
  https://github.com/scottnarmstrong/yang-mills-informalization
- Hairer-project free-field warning — a reported Lean proof that a
  generalized free field satisfies the *public* joint-existence
  statement; **important but unverified by us**, and it does not by
  itself refute the committee's stronger combined target:
  https://openai-aftermath.mathnt.net/index.php?title=Existence_of_quantum_Yang%E2%80%93Mills_theory_and_quantum_chromodynamics&diff=next&oldid=4325
- Alpöge–Sussman parallel work is tentative by its own README
  (work in progress, largely LLM-written, not satisfactorily vetted):
  https://github.com/ethanwsussman/Yang--Mills-LLM-experiment
  Press claims of a finished certified proof are not corroborated by
  that README and are not used here as fact.
- Ignored as evidence: Zenodo/PhilArchive proof claims and AI news
  aggregators. The legitimate statement-weakness point is documented
  better by the committee itself.
