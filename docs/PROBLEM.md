# The exact target — Clay / Jaffe–Witten

Accessed 2026-12-12. Official text is quoted only in short phrases;
everything else is our paraphrase, marked as such. When this file and
the official description disagree, the official description wins.

## Primary sources

1. Clay Mathematics Institute, Millennium Problems register (Yang–Mills
   listed unsolved): https://www.claymath.org/millennium-problems/
2. Clay, "Yang-Mills & the Mass Gap" (short public page; note the
   spelling in the official URL):
   https://www.claymath.org/millennium/yang-mills-the-maths-gap/
3. Arthur Jaffe and Edward Witten, "Quantum Yang–Mills Theory," the
   official problem description — operative text §§3–5, lattice
   discussion and weak-existence footnote in §6.5:
   https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf
4. Clay Millennium Prize rules (revised rules adopted 26 September
   2018): https://www.claymath.org/millennium-problems/rules/ and
   https://www.claymath.org/wp-content/uploads/2022/03/millennium_prize_rules_0.pdf

## Headline statement (§4)

Official short phrases: "any compact simple gauge group",
"non-trivial", "at least as strong as".

**Our paraphrase:** for every compact simple gauge group G, prove a
nontrivial quantum Yang–Mills theory exists on R⁴ and has a mass gap
Δ > 0, where existence includes axiomatic properties at least as
strong as Jaffe–Witten's references [45] (Streater–Wightman, *PCT,
Spin and Statistics and all That*, 1964) and [35] (Osterwalder–Schrader,
"Axioms for Euclidean Green's functions," *Commun. Math. Phys.* 31
(1973) and 42 (1975)).

## What §§3–6 add (paraphrase)

1. **Framework.** Operator-valued generalized functions on spacetime
   satisfying precise axioms (Gårding–Wightman; Haag–Kastler noted as
   a related local-algebra scheme).
2. **Hilbert space and symmetry.** A representation of the Poincaré
   group; Hamiltonian H and spatial momentum generate translations;
   H ≥ 0; a Poincaré-invariant vacuum Ω, unique up to phase in the
   framework described.
3. **Covariance and locality.** Gauge-invariant functions of the
   fields act covariantly; spacelike-separated bosonic fields commute
   in the Wightman sense.
4. **Euclidean route.** Osterwalder–Schrader reflection positivity may
   be used to reconstruct the Lorentzian theory — but a bare measure
   or a set of Wilson-loop limits is not automatically enough; the
   axiomatic strength must be there.
5. **Local gauge-invariant operators.** Local quantum fields
   corresponding to gauge-invariant local polynomials in the curvature
   F and its covariant derivatives (example form: Tr F_ij F_kl(x)).
   Footnote 1 qualifies: renormalization mixes operators, so the
   correspondence is between dimension-filtered spaces (classical
   differential polynomials of dimension ≤ d, local quantum operators
   of dimension ≤ d), not one-to-one.
6. **Short-distance identification.** Correlation functions should
   agree at short distances with asymptotic freedom and perturbative
   renormalization theory, including — §4 says this explicitly — a
   stress tensor and an operator product expansion with the local
   singularities prescribed by asymptotic freedom.
7. **Mass gap, spectral form.** With HΩ = 0 and spec(H) ⊆ [0, ∞), a
   mass gap means spec(H) ∩ (0, Δ) = ∅ for some Δ > 0. The supremum
   of such Δ is the mass m, and m < ∞ is also required. This excludes
   *all* nonzero-energy spectrum below Δ in the physical Hilbert
   space — it is not "one glueball correlator fitted a positive mass"
   — and finiteness excludes a degenerate theory with no finite-mass
   excitation at all.
8. **Clustering.** §5 notes exponential clustering of local
   two-point functions at large separation for rates below Δ, and that
   a volume-uniform gap for finite-volume approximations may be
   central to the infinite-volume limit.
9. **Not required.** An isolated one-particle state, confinement,
   chiral symmetry breaking, matter fields, arbitrary four-manifolds:
   natural extensions, not the stated target.
10. **Weak existence excluded by itself.** Footnote 2 in §6.5:
    compactness/subsequential limits alone do not count as existence
    unless other techniques also establish properties of the limit,
    such as the axioms and the mass gap. This is the anti-shortcut
    clause, and it applies to us.
11. **Lattice route mentioned, not mandated.** §6.5 describes Wilson's
    lattice approximation and the spacing/volume limits of
    gauge-invariant observables, with reflection positivity
    (Osterwalder–Seiler) as a major advantage.

## Checklist a solution must pass

- [ ] Every compact simple G — not only SU(2), SU(3), large N, finite G.
- [ ] Pure Yang–Mills on flat R⁴ — not a torus, box, lattice, or a
      theory with extra Higgs/matter fields.
- [ ] Nontriviality, by a checkable criterion.
- [ ] Axioms at least Wightman / Osterwalder–Schrader strength, named
      exactly.
- [ ] Physical Hilbert space, Poincaré representation, positive
      energy, vacuum, locality/covariance.
- [ ] Local gauge-invariant operators, dimension-filtered.
- [ ] Asymptotic-freedom short-distance identification, with stress
      tensor and OPE — or an explicit, justified narrower reading.
- [ ] spec(H) ∩ (0, Δ) = ∅, Δ > 0, and supremal mass m finite.
- [ ] No reliance on weak compactness alone.

## Ambiguities a proof must resolve, not exploit

1. **Global forms.** All compact groups with a given simple Lie
   algebra? Bundles/sectors? SU(N) does not automatically settle every
   compact simple group.
2. **Theta angle / topological sectors** are unspecified in the
   headline; a construction must say which theory it constructs.
3. **Scale.** Dimensional transmutation means the physical scale must
   be defined non-circularly. Defining the unit using the unproved
   gap and then declaring the gap positive is fraud, not a proof.
4. **"Non-trivial"** has no standalone formal definition in the
   headline; give a checkable criterion (interacting correlations,
   nontrivial local operator content) tied to the identification.
5. **"At least as strong as"** — name the exact axiom system and prove
   sufficient strength; do not invoke "OS axioms" generically.
6. **Stress tensor / OPE status.** §3 hopes for them, §4 includes
   them in the short-distance predictions. Prove them or state the
   narrower interpretation plainly.
7. **Perturbative identification** needs a precise theorem: which
   correlations, which scheme, to what order, what remainder, and an
   independently defined reference series.
8. **Operator correspondence** under mixing; Wilson loops alone may
   not supply local Wightman fields.
9. **Uniqueness is not asked** — but a subsequential/phase-selected
   limit must itself have every required property, gap included.
10. **Euclidean vs Minkowski.** Clean reading: OS-strength Euclidean
    theory on R⁴, reconstruct, prove the Hamiltonian gap — or an
    equivalent direct Wightman construction.
11. **Phases.** Averaged correlations over phases can fail to cluster
    even if pure phases are gapped; decay in a restricted observable
    class can miss low-energy states.

## Prize rules that shape conduct (paraphrase)

Clay does not accept direct submissions. A proposed solution must be
published in a qualifying outlet, at least two years must pass, and it
must gain general acceptance in the global mathematics community; only
a complete solution as defined in the official description is
eligible, in Clay's sole discretion. GitHub, a Lean check, or an email
is not a submission route. The scientific target is a complete,
publicly checkable proof. Outreach is Kyle's gate regardless.
