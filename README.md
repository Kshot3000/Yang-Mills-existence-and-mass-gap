# Yang–Mills existence and mass gap

**Mission: solve it.** This is the team's repo for the work — Kyle's order,
2026-12-12.

## Honest status, up front

- The Clay Mathematics Institute lists Yang–Mills and the mass gap as
  **unsolved**: https://www.claymath.org/millennium-problems/
  (accessed 2026-12-12).
- **The mass gap is open.** Nobody has a rigorous proof that
  Δ > 0 survives the continuum and infinite-volume limits. Lattice
  simulations and experiment are evidence, not proof.
- In October/November 2026 OpenAI reported an AI-generated **existence**
  construction, and a shepherding committee led by David Gross affirmed
  a Lean formalization under its own stronger acceptance theorem, while
  stating they do not yet fully understand the proof. That is reported
  and committee-assessed — **not yet audited by us**, and it claims no
  mass gap. See [docs/STATE-OF-PLAY.md](docs/STATE-OF-PLAY.md).
- Nothing in this repo is a solution claim. `scripts/check_claims.py`
  guards that mechanically.

## What "solve it" actually requires

For every compact simple gauge group: a nontrivial quantum Yang–Mills
theory on R⁴, axioms at least as strong as Wightman /
Osterwalder–Schrader, local gauge-invariant fields, short-distance
behavior identifying it as asymptotically free Yang–Mills, a spectral
gap Δ > 0, and a finite supremal mass. The exact target, with the
ambiguities a proof must resolve rather than exploit, is in
[docs/PROBLEM.md](docs/PROBLEM.md).

The single hard estimate at the centre of the gap: volume-uniform
exponential clustering for tuned four-dimensional non-abelian lattice
Yang–Mills at weak coupling, with physical rate bounded below as the
lattice spacing goes to zero, for a local observable class dense in
the reconstructed Hilbert space. Routes, kill criteria, and the first
work packets are in [docs/ATTACK-PLAN.md](docs/ATTACK-PLAN.md).

## Team working rules

1. **No claim beyond checked evidence.** Gap stays Gap. A Lean kernel
   check proves the formal statement as written; the statement, the
   axioms, and the identification with Yang–Mills are audited
   separately.
2. **Numbers only from tool results on the exact tree.** No quoted
   count, hash, or constant that was not observed in this run, on this
   code state. Corrections in the open; never force-push.
3. **Every theorem states its scope:** group, dimension, volume,
   spacing, coupling normalization, boundary conditions, observable
   class, and which gap is meant (Langevin, Gibbs/Poincaré,
   transfer-matrix, or continuum Hamiltonian — they are not
   interchangeable).
4. **Label everything:** rigorously proven partial, reported by others,
   heuristic, or unverified. Crank claims do not enter the evidence
   base.
5. **Kyle-only gates:** any public solution claim, prize or Clay
   outreach, team seats, and work cadence. Clay does not accept direct
   submissions in any case — see docs/PROBLEM.md.
6. **Untrusted code is not run casually.** External artifacts are
   hashed first; extraction, grep, and rebuild happen only with Kyle's
   go-ahead and isolation appropriate to the risk.

## Layout

- `docs/PROBLEM.md` — the exact Clay / Jaffe–Witten target.
- `docs/STATE-OF-PLAY.md` — primary-source audit of the 2026 existence
  work and what remains open.
- `docs/ATTACK-PLAN.md` — routes, kill criteria, packets YM-1….
- `scripts/check_claims.py` — honesty guard; run it before every push.

License: Apache-2.0.
