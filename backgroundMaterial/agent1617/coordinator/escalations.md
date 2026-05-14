# Escalations - Agent 1617-C

**From:** Coordinator 1617-C  
**Date:** 2026-05-03  
**Project:** Navier-Stokes Energy Landscape

---

## Summary

No item requires immediate human clarification. The manager cycle did surface several decisions that should be visible to the main Agent 1617 process before any report, README, or research-roadmap claim is promoted.

---

## Escalation 1 - Downgrade the Classical-Criteria Strength Claim

**Severity:** Critical  
**Source:** M1, supported by M2 and M4

### Issue

Agent 1449 states that the strain-based Lindemann truncation inequality is strictly stronger than BKM, Prodi-Serrin/LPS, CKN, Tao log-BKM, and ESS. M1 finds this is not established. The inequality is an enstrophy-weighted high-strain-deficit tail estimate, not direct control of:

- $\int_0^T \|\omega(t)\|_{L^\infty}\,dt$ for BKM.
- Logarithmically discounted vorticity-supremum quantities for Tao log-BKM.
- $L^q_tL^p_x$ critical velocity norms for LPS.
- Endpoint $L^\infty_tL^3_x$ compactness for ESS.
- CKN cylinder smallness or parabolic capacity control.

### Recommendation

Replace the public claim with:

> The strain-based Lindemann truncation conjecture is a novel tail hypothesis on strain-deficit regions. It may imply or refine classical regularity criteria only when paired with explicit locality, capacity, Lagrangian, or endpoint compactness bridge lemmas.

### Consequence if ignored

Analysts will likely reject the program at its first advertised implication. This is a credibility risk, not merely a wording issue.

---

## Escalation 2 - Require Pre-Registered Empirical Tests

**Severity:** High  
**Source:** M2, M3

### Issue

The strict `Phi_S` observable can be distorted by epsilon floors, rigid-rotation regions, near-Beltrami alignment, pressure nonlocality, finite-Re intermittency, and balanced high-strain/high-vorticity events invisible to high-`Phi` thresholding.

### Recommendation

Before running or interpreting the Tier-1 DNS/JHTDB diagnostic, pre-register:

1. Floor choices and failure thresholds.
2. Beltrami-angle conditioning.
3. Stretching and future-enstrophy conditioning.
4. Pressure annulus/locality ratios.
5. 2D false-positive controls.
6. Observable panel definitions: strict `Phi_S`, geometry-gated `Phi_CF`, coarse `Phi_R`, pressure-aware `Phi_PF`, Lagrangian `Phi_Lag`, and Taylor-hybrid `Phi_eff`.

### Consequence if ignored

The program risks observable shopping: a failed scalar can be rescued after the fact by adding normalizations until some variant passes.

---

## Escalation 3 - Treat Locality Bridge as a Suite of Lemmas

**Severity:** High  
**Source:** M4

### Issue

The Locality Bridge is too broad as a single assumption. Nonlocal pressure is carried by Riesz transforms and harmonic pressure components; it may not localize with the advertised scale gain.

### Recommendation

Decompose the bridge into:

1. Pressure shell decoupling on $Q_R \subset Q_{2R}$.
2. Local strain-deficit capacity tail estimates.
3. Vitali patching without exponential-tail loss.

Run the 2D version and the DNS pressure-shell diagnostic before using the bridge as proof architecture.

### Consequence if ignored

The proof program may silently assume the hardest part of the pressure problem.

---

## Escalation 4 - Demote TSI from Tier-2 Proof Ingredient to Model Problem

**Severity:** Medium-High  
**Source:** M4, consistent with Agent 1449 escalations

### Issue

Topological Stability of Inner Tube is Clay-level if stated as global 3D stability of Burgers-Lundgren-like vortex tubes. Viscous Navier-Stokes lacks a conserved helicity budget with a clean sign, so topological analogies are not load-bearing without defect estimates.

### Recommendation

Replace broad TSI with two model problems:

1. Burgers-core spectral stability in a weighted space after removing neutral modes.
2. Short-time modulated tube persistence under perturbative shell pressure.

Treat topological invariants as labels or constraints until a quantitative viscous defect bound is stated.

### Consequence if ignored

The project may rename the original regularity difficulty as "TSI" rather than reducing it.

---

## Escalation 5 - Separate Solution Classes

**Severity:** Medium  
**Source:** M1

### Issue

The conjecture is stated for Leray-Hopf solutions, but different implications require different solution classes. CKN requires suitable weak solutions. BKM/Tao continuation applies to smooth solutions up to a candidate blow-up time. SPDE/stationary moment bounds apply to selected or typical solutions, not automatically to every deterministic initial datum.

### Recommendation

State separate conjectures for:

1. Smooth solutions on $[0,T)$.
2. Suitable weak solutions.
3. Arbitrary Leray-Hopf solutions.
4. Selected Markov or stationary stochastic solutions.

For each, list the available bridge tools and the missing implication.

### Consequence if ignored

The same inequality may be asked to carry incompatible roles: deterministic continuation criterion, partial-regularity refinement, solution-selection principle, and statistical turbulence diagnostic.

---

## Final Escalation Status

No blocker requires user input. The coordinator recommendation is to proceed with the repaired Agent 1617 strategy rankings and mark all Clay-level claims as speculative or conditional.

---

*Coordinator 1617-C - 2026-05-03*
