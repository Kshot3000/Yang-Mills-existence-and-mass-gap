# Attack plan — the mass gap

Accessed 2026-12-12. Target: docs/PROBLEM.md. Starting state:
docs/STATE-OF-PLAY.md. Every route below is marked rigorously proven
partial vs heuristic, with the exact missing estimate and a kill
criterion. Review anchors: Douglas, "The Yang–Mills Millennium
problem," *Nature Reviews Physics* 8 (2026), 86–97,
https://doi.org/10.1038/s42254-025-00909-2 (bibliographic data and
abstract verified; full text not yet audited by us); Chatterjee,
"Yang-Mills for probabilists," https://arxiv.org/abs/1803.01950 ;
Jaffe–Witten, https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf

## The bridge: spectral gap ⇔ exponential clustering

Let H ≥ 0, HΩ = 0, P_Ω the vacuum projection. A gap Δ > 0 (unique
vacuum) is spec(H) ⊆ {0} ∪ [Δ, ∞), equivalently
‖e^(−tH)(1−P_Ω)‖ ≤ e^(−Δt). Hence truncated correlations of local
observables decay like C(A,B) e^(−Δt) in Euclidean time separation.
Conversely, one rate m > 0 bounding ⟨ψ, e^(−tH) ψ⟩ ≤ C_ψ e^(−mt) for
every ψ ⊥ Ω in a dense local class forces spec(H) ∩ (0, m) = ∅, by
the spectral measure.

Caveats that kill naive arguments:

- The **same rate** must serve a dense/cyclic local class; prefactors
  may depend on the observable. One plaquette, one Wilson loop, or one
  glueball channel can miss lighter states.
- Clustering to zero is not a gap. A uniform exponential rate is.
- Finite-volume transfer matrices have positive gaps for trivial
  compactness reasons. Only volume-uniform gaps in physical units say
  anything.
- Boundary conditions matter; decay under arbitrary boundary
  conditions is stronger than decay in one selected state.

On the lattice, with spacing a, tuned β(a), dimensionless gap
Δ_lat: we need liminf Δ_lat / a > 0 as a → 0 and physical volume
→ ∞, scale fixed independently, for all local gauge-invariant
observables in a dense class, with reflection positivity and rotation
invariance recovered, plus the finiteness side m < ∞. Fixed-β gaps are
the wrong regime: asymptotic freedom tunes the bare coupling weak as
a → 0.

**Central missing estimate:** volume-uniform exponential clustering
for tuned 4D non-abelian lattice Yang–Mills at weak coupling, physical
rate bounded below as a → 0, for a sufficiently rich local class.

## Routes

### 1. Wilson lattice + constructive RG (Balaban) — main bet, IR open

Proven partial (review level; read exact theorems before building):
gauge-covariant lattice RG, small/large-field analysis, UV stability
and asymptotic-freedom coupling flow in 4D (Balaban, *Commun. Math.
Phys.* 109 (1987) 249–301, 116 (1988) 1–22; bibliography
https://ncatlab.org/nlab/show/Tadeusz+Balaban ); reflection positivity
of the Wilson approximation (Osterwalder–Seiler, via Jaffe–Witten).
This is also the reported base of the 2026 existence construction.

Missing: after RG flow to a fixed physical scale ℓ, volume-uniform
exponential clustering with rate ≥ c/ℓ independent of a and volume,
for the full local class, preserving enough locality/reflection
positivity to reconstruct H. At the physical scale the coupling is not
perturbatively small; large fields and center/topological effects
cannot be discarded.

Kill: assumed exact locality or temporal factorization of effective
actions; small-field control at the final scale; volume-dependent gap
bounds; reflection positivity of truncated effective actions without
proof; partition-function convergence passed off as local-field control.

### 2. IR-cutoff continuum construction (Magnen–Rivasseau–Sénéor)

Proven partial (abstract): basis for pure SU(2) YM₄ Schwinger
functions, trivial sector, fixed infrared cutoff, no UV cutoff,
regularized axial gauge (*Commun. Math. Phys.* 155 (1993) 325–383;
record https://www.osti.gov/etdeweb/biblio/5877797 ). Page-level
caveats about deferred details are unverified by us.

Missing: remove the IR cutoff uniformly, extend beyond SU(2)/trivial
sector/gauge-fixed functions to gauge-invariant local fields with OS
positivity, prove cutoff-independent clustering. Kill: fixed IR
cutoff, gauge-fixed class only, or lost reflection positivity.

### 3. Strong coupling + functional inequalities

Proven partial: classical strong-coupling reflection positivity,
convergent expansions, lattice gap/area law at strong coupling;
Shen–Zhu–Zhu, Langevin dynamics, unique infinite-volume measure,
log-Sobolev/Poincaré and exponential decay in explicit strong-coupling
ranges for SO(N)/SU(N), https://arxiv.org/pdf/2204.12737 (Higgs
extension https://arxiv.org/abs/2401.13299 is not pure continuum YM).

Missing: extend volume-uniform clustering from small β to the tuned
trajectory β(a) → ∞ with Δ_lat/a bounded below — a multiscale
argument that bad regions are rare and do not percolate. Kill:
slightly better strong-coupling constants with no scaling mechanism;
Langevin gap relabelled as Hamiltonian gap (they connect only through
specific theorems); finite-volume compactness.

### 4. Probabilistic lattice route: all couplings, center, finite groups

Proven partial: Chatterjee's conditional confinement mechanism —
exponential decay under arbitrary boundary conditions plus nontrivial
center implies area-law conclusions; it does not prove the decay for
4D SU(3) at weak coupling (https://arxiv.org/abs/2006.16229v4 ).
Adhikari–Cao: exponential decay at weak coupling for **finite** gauge
groups, https://arxiv.org/abs/2202.10375 — finite groups have a
discrete defect gap unlike a continuous Lie group, so this is not the
continuum problem.

Missing: continuous non-abelian G in 4D, decay at every β > 0 with
quantitative β → ∞ control matching asymptotic-freedom scaling. Even
"gap at each fixed β" leaves the rate, continuum limit, rotation
invariance, local fields, and identification. Kill: finite-subgroup
limits without dense-limit control; assuming confinement to get the gap.

### 5. Random surfaces and loop equations

Proven partial: Cao–Park–Sheffield surface expansions for Wilson
loops, https://arxiv.org/abs/2307.06790v2 ; Cao–Nissim–Sheffield
expanded area-law regimes, particularly large N,
https://arxiv.org/abs/2505.16585v2 . An exact expansion is not an
estimate, and area law alone is not the full Hamiltonian gap.

Missing: uniform weak-coupling bounds at fixed continuous G in 4D —
surface entropy, cancellations, merger terms — strong enough for all
local correlations with correct scaling. Kill: formal identities
without uniform estimates; large-N constants that never give SU(2).

### 6. Stochastic quantization / SPDE

Proven partial: 3D Yang–Mills–Higgs on a torus, renormalized flow,
local-in-time solutions, gauge covariance in law (Chandra–Chevyrev–
Hairer–Shen, https://arxiv.org/abs/2201.03487 ). 4D is critical, not
subcritical. Missing: 4D global dynamics, invariant measure, OS
reconstruction, volume-uniform clustering, and a theorem connecting
stochastic mixing to the physical gap. Kill: mixing time relabelled
as mass gap; 3D torus control extrapolated to 4D infinite volume.

### 7. Gradient / Wilson flow observables

Proven partial: finite-lattice flow ODE facts; Lüscher's all-orders
perturbative finiteness of positive-flow-time correlations,
https://arxiv.org/abs/1006.4518 . Heuristic for Clay: flow is a good
scale-setting/smoothing tool, but smoothing at fixed physical scale
does not create a gap. Missing: nonperturbative uniform bounds as
a → 0 at fixed flow time, exponential decay, and recovery of unflowed
local fields or proof flowed fields suffice.

### 8. Tensor RG / rigorous numerics / partition-function zeros

Roadmap, not proof: https://arxiv.org/html/2612.06189 . Missing:
certified truncation errors uniform in volume and RG steps, zero-free
regions uniform in volume. Kill: empirical truncation control,
unbounded bond dimension, finite-volume zeros only. Numerics without
rigorous enclosures are diagnostics, never evidence of proof.

## Order of battle

1. Specification frozen (docs/PROBLEM.md); every theorem states scope.
2. Bridge lemmas before hard estimates — clean, checkable, formalizable.
3. Audit the reported existence construction ourselves (gated on
   Kyle's go-ahead for untrusted code). If we use it, the problem
   becomes exponential clustering in that exact theory/phase; do not
   assume its observables, scale, or phase match a lattice argument.
4. Main bet: lattice RG plus a new IR clustering mechanism. Strong
   coupling, surfaces, center symmetry, SPDE, flow, and TRG are
   candidate IR mechanisms or diagnostics, not standalone proofs.
5. Anti-crank filter on every slice: β fixed or tuned? Volume uniform?
   Finite G, large N, SU(2), or every compact simple G? Which gap?
   Wilson loops only or dense local fields? Does the constant survive
   a → 0 in physical units? Reflection positivity? m < ∞?

## First packets (one work session each)

- **YM-1 Bridge lemma, checked.** Prove in notes (Lean if toolchain
  lands) the abstract implication: uniform exponential decay for a
  dense local class ⇒ transfer-matrix/Hamiltonian gap, with exact
  hypotheses. No Yang–Mills estimate claimed.
- **YM-2 Balaban dependency audit.** Exact model, group, volume,
  coupling range, effective-action locality, observables controlled —
  table of proved / not proved / needed for gap, with theorem numbers
  from the papers themselves.
- **YM-3 Conventions file.** Wilson action, β normalization, groups,
  and the Shen–Zhu–Zhu strong-coupling theorem restated for SU(2),
  d = 4, in team conventions. Prevents convention errors forever after.
- **YM-4 Finite-group fault line.** Chatterjee and Adhikari–Cao in one
  notation; isolate the first lemma that uses finiteness of G.
- **YM-5 Loop-equation audit.** Master loop equation for a small
  rectangle in team notation; name the term uncontrolled at weak
  coupling. One page, no new bound claimed.
- **YM-6 Existence-artifact audit (Kyle-gated).** Isolated extraction
  of the hashed October tarball, statement/axiom grep with context,
  main theorem file+line, rebuild only with pinned toolchain and
  resources. Blocked until Kyle approves processing untrusted code.
- **YM-7 Magnen–Rivasseau–Sénéor scope note.** Exact main theorem,
  cutoff dependence of constants, composite operators in or out.
- **YM-8 SPDE scope note.** "3D, torus, Higgs, local in time" vs Clay
  target; which objects could transfer to a lattice hybrid.

## Unverified in this plan

Full text of Douglas 2026; primary full texts of Balaban and
Osterwalder–Seiler 1978 (scope from Jaffe–Witten and later reviews);
page-level MRS caveats; any late-2026 anisotropic-lattice preprint
seen only in secondary results. YM-2 and YM-7 exist to close exactly
these gaps.
