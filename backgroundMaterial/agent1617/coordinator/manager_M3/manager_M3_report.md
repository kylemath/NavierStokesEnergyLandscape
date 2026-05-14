# Manager 1617-M3 Report: Alternate and Hybrid Observables for the Vorticity Lindemann Program

**Agent:** Manager 1617-M3 under Coordinator 1617-C  
**Date:** 2026-05-03  
**Project:** Navier-Stokes Energy Landscape  
**Stream:** Alternate and hybrid observables  
**Required inputs read:** `backgroundMaterial/agent1617/task_decomposition.md`, `README.md`, `backgroundMaterial/evaluations/current_path_evaluation_2026-05-03.md`, `backgroundMaterial/agent1449/agent1449Report.md`, `backgroundMaterial/agent1449/coordinator/coordinator_log.md`, `backgroundMaterial/agent1449/coordinator/escalations.md`, and the Agent 1449 M1/M2/M3 manager reports, with focused checks of M3-S3.1 and M3-S3.3.

---

## Stream Summary

Agent 1449's central observable is

$$
\Phi_S(x,t)
  = \frac{|\omega(x,t)|\delta_K(x,t)^2}{\nu},
\qquad
\delta_K(x,t)
  = \left(\frac{\nu^3}{2\nu |S(x,t)|^2+\epsilon_0}\right)^{1/4}.
$$

In the zero-floor idealization this becomes

$$
\Phi_S = \frac{|\omega|}{\sqrt{2}|S|}.
$$

This is not just dimensional bookkeeping. Its content is the strain-deficit set: regions where antisymmetric rotation dominates symmetric strain. The same reports also show the fragility: if the dissipation uses $|\nabla u|$ instead of $|S|$, the observable is pointwise bounded by algebra and becomes nearly tautological. If the strain denominator is kept, the observable is nontrivial but vulnerable to rigid-rotation false positives, small-$|S|$ floors, single-grid-cell extrema, and over-commitment to local Kolmogorov scaling.

The goal of this stream is therefore not to replace $\Phi_S$ immediately, but to propose a small observable family that asks sharper questions:

1. Is high $\Phi_S$ dangerous only when vorticity direction geometry is unfavorable?
2. Is high $\Phi_S$ supported by nonlocal pressure or energy flux?
3. Does high $\Phi_S$ survive coarse-graining in parabolic cylinders?
4. Does high $\Phi_S$ persist along viscous Lagrangian trajectories?
5. Is the Kolmogorov scale essential, or does a Taylor-scale cap/fallback give a more stable diagnostic?

Summary ranking:

| Observable | Feasibility | Novelty | Main Test | Main Risk | Verdict |
|---|---:|---:|---|---|---|
| Geometry-gated strain-deficit $\Phi_{\rm CF}$ | High | Medium | Direction-roughness vs. high-$\Phi$ tail | Noisy $\nabla \xi$ | Best immediate refinement |
| Pressure-flux normalized $\Phi_{\rm PF}$ | Medium | High | Locality Bridge / pressure budget | Pressure gauge and scale choices | Best bridge diagnostic |
| Coarse parabolic $\Phi_R$ | High | Medium-High | Tail stability across $R$ | May wash out singular geometry | Mandatory robustness test |
| Lagrangian accumulated $\Phi_{\rm Lag}$ | Medium | High | Persistence along Constantin-Iyer paths | Expensive and model-dependent | Best nonlocal-in-time test |
| Hybrid scale $\Phi_{\rm eff}$ | High | Medium | Kolmogorov vs. Taylor pivot | Can become a fitted scale | Best floor-sensitivity control |

---

## Strategy Findings

### 1. Geometry-Gated Strain-Deficit Observable

**Status:** Recommended. This is the closest refinement to the current program.

Let

$$
\xi = \frac{\omega}{|\omega|}
$$

where $|\omega|$ exceeds a small reporting threshold. Define a local direction-roughness factor at scale $\ell$ by either

$$
D_\xi(x,t;\ell)
  =
  \left(
    \fint_{B_\ell(x)}
    |\xi(y,t)-\xi(x,t)|^2\,dy
  \right)^{1/2},
$$

or, when gradients are reliable,

$$
D_\xi(x,t;\ell)
  =
  \frac{\ell |\nabla \xi(x,t)|}{1+\ell |\nabla \xi(x,t)|}.
$$

Use $\ell=\delta_{\rm eff}$, with $\delta_{\rm eff}$ initially set to the floored strain Kolmogorov scale or to a coarse parabolic test scale. Then define

$$
\boxed{
\Phi_{\rm CF}(x,t;\ell)
  =
  \Phi_S(x,t) D_\xi(x,t;\ell).
}
$$

**Dimensionless check.** $\Phi_S$ is dimensionless. $D_\xi$ is dimensionless because $\xi$ is dimensionless and $\ell|\nabla \xi|$ is dimensionless. Hence $\Phi_{\rm CF}$ is dimensionless.

**Why non-tautological.** This is not algebraically bounded by the velocity gradient decomposition. It combines a magnitude ratio, $|\omega|/|S|$, with an independent geometric quantity, the variation of the vorticity direction. A rigid-rotation patch has $|S|\approx 0$ and therefore enormous $\Phi_S$, but if $\xi$ is nearly constant then $D_\xi\approx 0$ and $\Phi_{\rm CF}$ suppresses the false positive.

**What it tests.** It tests whether the real obstruction is merely "rotation bigger than strain" or the stricter Constantin-Fefferman failure mode: high rotation relative to strain plus insufficient vorticity-direction coherence.

**Pros.**

- Preserves the strain-deficit insight.
- Reduces laminar/rigid rotation blowups of $\Phi_S$.
- Directly interfaces with geometric depletion of nonlinearity.
- Computable from DNS velocity gradients, with second derivatives only needed for the gradient version of $D_\xi$.

**Cons.**

- $\xi$ is unstable where $|\omega|$ is small, so a reporting threshold is mandatory.
- $\nabla \xi$ is numerically noisy; the ball-average definition is safer for JHTDB.
- It may downweight coherent vortex tubes that are dynamically important but not singularly dangerous.

**Immediate empirical test.** On each JHTDB snapshot, compare right-tail PDFs and peak locations for $\Phi_S$ and $\Phi_{\rm CF}$. A useful refinement would show that the extreme $\Phi_S$ tail splits into two classes: coherent false positives suppressed by $D_\xi$, and rough-direction events that remain high. Report the conditional expectation

$$
\mathbb{E}\left[D_\xi \mid \Phi_S > \beta\right]
$$

as $\beta$ and $Re_\lambda$ vary.

**Assessment.** High feasibility, medium novelty, high diagnostic value. This should be added to the Tier-1 DNS run.

### 2. Local Pressure-Flux Normalized Observable

**Status:** Recommended, but mark as more exploratory than $\Phi_{\rm CF}$.

For a parabolic cylinder

$$
Q_R^\nu(x,t)=B_R(x)\times[t-R^2/\nu,t],
$$

define the dimensionless CKN-style pressure/energy budget

$$
\Pi_R(x,t)
 =
 \frac{1}{\nu^2 R^2}
 \int_{t-R^2/\nu}^{t}
 \int_{B_R(x)}
 \left(
   |u-u_{B_R}|^3 + |p-p_{B_R}|^{3/2}
 \right)\,dy\,ds.
$$

Here $u_{B_R}$ and $p_{B_R}$ are local spatial averages or standard gauge choices. Define

$$
\boxed{
\Phi_{\rm PF}(x,t;R)
 =
 \frac{\Phi_S(x,t)}{(1+\Pi_R(x,t))^{1/3}}.
}
$$

The exponent $1/3$ is not sacred; it is chosen as a first Reynolds-like normalization because $\Pi_R$ is built from cubic velocity scaling. The empirical protocol should also test exponents $0$, $1/6$, $1/3$, and $1/2$.

**Dimensionless check.** Under $y=(x-x_0)/R$, $\tau=(t-t_0)\nu/R^2$, $v=Ru/\nu$, and $q=R^2p/\nu^2$, the integral of $|v|^3+|q|^{3/2}$ over $dy\,d\tau$ equals the displayed $\Pi_R$. Thus $\Pi_R$ is dimensionless, so $\Phi_{\rm PF}$ is dimensionless.

**Why non-tautological.** Pressure is a nonlocal Riesz-transform quantity. Normalizing by a parabolic pressure/energy budget is not determined by the pointwise algebra of $S$ and $\omega$. It tests whether high local strain deficit is excessive relative to the energy actually delivered into the parent cylinder.

**What it tests.** This is the observable version of the Locality Bridge. If high $\Phi_S$ events are harmless unless backed by high $\Pi_R$, then $\Phi_{\rm PF}$ should have a tighter, more Reynolds-stable tail than $\Phi_S$. Conversely, if $\Phi_{\rm PF}$ has the same bad tail, then pressure nonlocality is not the missing normalizer.

**Pros.**

- Directly targets the weakest proof dependency: local-to-global pressure control.
- Uses fields available in DNS/JHTDB, at least where pressure is queryable or reconstructible.
- Gives a bridge between the Lindemann diagnostic and CKN quantities.

**Cons.**

- Pressure gauges and boundary handling matter.
- The scale $R$ must be chosen; $R=\delta_K$ is too local for pressure, while $R=\lambda_T$ may be too blunt.
- If the normalization exponent is tuned after seeing data, it risks becoming a fitted statistic rather than a principled observable.

**Immediate empirical test.** Compute $\Pi_R$ for $R/\eta\in\{2,4,8,16\}$ in HIT snapshots and for wall-normal adapted cylinders in channel flow. Plot the tail of $\Phi_{\rm PF}$ against $\Phi_S$. The key statistic is whether the scaling exponent of $\sup \Phi_{\rm PF}$ versus $Re_\lambda$ is closer to zero than the scaling exponent of $\sup \Phi_S$.

**Assessment.** Medium feasibility, high strategic value. It is not the cleanest conjectural object yet, but it is the cleanest test of whether pressure flux should enter the final observable.

### 3. Coarse-Grained Parabolic Cylinder Observable

**Status:** Strongly recommended as a robustness requirement.

Define parabolic local RMS quantities

$$
\Omega_R(x,t)
 =
 \left(
   \fint_{Q_R^\nu(x,t)} |\omega(y,s)|^2\,dy\,ds
 \right)^{1/2},
\qquad
\Sigma_R(x,t)
 =
 \left(
   \fint_{Q_R^\nu(x,t)} |S(y,s)|^2\,dy\,ds
 \right)^{1/2}.
$$

Then define

$$
\boxed{
\Phi_R(x,t)
 =
 \frac{\Omega_R(x,t)}{\sqrt{2}\Sigma_R(x,t)+\sigma_R}.
}
$$

Here $\sigma_R$ is not an arbitrary epsilon floor; it should be a reported measurement floor, for example the derivative-noise level estimated by comparing adjacent spectral truncations or grid coarsenings. In exact data one sets $\sigma_R=0$.

**Dimensionless check.** Both $\Omega_R$ and $\Sigma_R$ have units $T^{-1}$, so the ratio is dimensionless.

**Why non-tautological.** This preserves the strain-vorticity separation. It is not bounded by $|\omega|/|\nabla u|$ because the denominator uses only symmetric strain, and the numerator uses vorticity. Coarse-graining removes the pure pointwise reciprocal singularity that enters through $1/|S(x,t)|$.

**What it tests.** It tests whether high strain-deficit behavior is a coherent parabolic event or a local/grid/floor artifact. If the original program is robust, the right tail should not disappear immediately when $R$ is increased from the grid scale to a few Kolmogorov lengths.

**Pros.**

- Easy to compute from existing fields.
- Avoids the worst small-denominator artifacts.
- Naturally compatible with CKN parabolic cylinders and capacity language.
- Produces a scale spectrum rather than a single fragile number.

**Cons.**

- Coarse-graining can erase the exact structures that would matter near a singularity.
- The observed tail may depend strongly on filter shape.
- It weakens the original pointwise Lindemann metaphor.

**Immediate empirical test.** Compute $\Phi_R$ for $R/\eta\in\{1,2,4,8,16,32\}$, where $\eta=(\nu^3/\langle\epsilon\rangle)^{1/4}$ is the global Kolmogorov length. Require any serious conjectural observable to show a stable tail over at least one decade of $R/\eta$, or to identify a sharply preferred scale. Compare ball averages, Gaussian filters, and spectral cutoffs.

**Assessment.** High feasibility. This should be a required falsification guard before any theorem-building around pointwise $\Phi_S$.

### 4. Lagrangian Path-Integrated Observable

**Status:** Promising and speculative.

Let $X_s$ be a Constantin-Iyer backward noisy trajectory ending at $(x,t)$:

$$
dX_s = u(X_s,s)\,ds + \sqrt{2\nu}\,dW_s,
\qquad X_t=x.
$$

For a window $\tau>0$, define

$$
\boxed{
\Phi_{\rm Lag}(x,t;\tau)
 =
 \frac{1}{\tau}
 \int_{t-\tau}^{t}
 \Phi_S(X_s,s)\,ds.
}
$$

A stretching-weighted version is

$$
\boxed{
A_{\rm Lag}(x,t;\tau)
 =
 \int_{t-\tau}^{t}
 \Phi_S(X_s,s)|S(X_s,s)|\,ds.
}
$$

The first is a time average of the original dimensionless diagnostic. The second asks whether high $\Phi_S$ coincides with accumulated stretching exposure.

**Dimensionless check.** $\Phi_{\rm Lag}$ is dimensionless because it is the average of a dimensionless quantity over time. $A_{\rm Lag}$ is dimensionless because $|S|\,ds$ is dimensionless.

**Why non-tautological.** Pointwise $\Phi_S$ can be large because of an instantaneous small denominator. A Lagrangian average is sensitive to persistence along advective-diffusive paths, which is not algebraically determined by local $|\omega|/|S|$.

**What it tests.** It tests whether high strain-deficit events are dynamically persistent enough to affect BKM-like pathwise stretching, or whether they are instantaneous Eulerian spikes with little trajectory-level consequence.

**Pros.**

- Interfaces directly with the M1 Lagrangian Lindemann direction.
- Reduces single-cell and single-snapshot artifacts.
- Natural for stochastic stationary formulations and noisy flow maps.

**Cons.**

- Computationally heavier than Eulerian diagnostics.
- Requires time-resolved data, so high-$Re$ single snapshots are insufficient.
- The result may depend on the trajectory noise convention and interpolation scheme.

**Immediate empirical test.** Use `isotropic1024coarse`, which has a time history, and sample $10^4$ to $10^5$ backward stochastic trajectories ending in the top $0.1\%$ of $\Phi_S$ and in matched control regions. Compare the distributions of $\Phi_{\rm Lag}$ and $A_{\rm Lag}$. A meaningful Lagrangian refinement should separate persistent dangerous events from pointwise high-$\Phi_S$ false positives.

**Assessment.** Medium feasibility, high conceptual value. This should be Stage 1.5: after the Eulerian JHTDB run, before a long SPDE proof program.

### 5. Hybrid Kolmogorov-Taylor Scale Observable

**Status:** Recommended as a control, not as the flagship unless the strict Kolmogorov form fails.

Define a capped effective length

$$
\delta_{\rm eff}(x,t)^{-2}
 =
 \delta_K(x,t)^{-2} + (c_T\lambda_T(t))^{-2},
$$

equivalently

$$
\delta_{\rm eff}(x,t)
 =
 \min_{\rm smooth}\{\delta_K(x,t),c_T\lambda_T(t)\},
$$

where $\lambda_T$ is the Taylor microscale and $c_T$ is fixed before testing, for example $c_T\in\{1/4,1/2,1,2\}$. Then set

$$
\boxed{
\Phi_{\rm eff}(x,t)
 =
 \frac{|\omega(x,t)|\delta_{\rm eff}(x,t)^2}{\nu}.
}
$$

**Dimensionless check.** $|\omega|$ has units $T^{-1}$, $\delta_{\rm eff}^2$ has units $L^2$, and $\nu$ has units $L^2T^{-1}$, so the quotient is dimensionless.

**Why non-tautological.** The scale is not built from $|\nabla u|$ and therefore does not algebraically bound $|\omega|/|\nabla u|$. The local strain scale remains active in high-dissipation regions, while the Taylor cap prevents laminar low-strain voids from creating arbitrary large length scales.

**What it tests.** It tests whether the 1449 conjecture is really a Kolmogorov-scale statement or a more forgiving mesoscale statement. It also tests the severity of the epsilon-floor artifact without replacing it by a hidden percentile convention.

**Pros.**

- Very easy to add to Subramanian's pipeline.
- Directly addresses the stated CONDITIONAL PASS path in Agent 1449.
- Less sensitive to near-zero local dissipation.

**Cons.**

- If $c_T$ is tuned after the fact, the observable becomes non-predictive.
- Taylor-scale success would weaken the local energy-landscape story.
- A global $\lambda_T$ may miss anisotropic or wall-bounded local structure.

**Immediate empirical test.** Pre-register $c_T$ values and compare $\Phi_S$, pure $\Phi_T=|\omega|\lambda_T^2/\nu$, and $\Phi_{\rm eff}$ on identical snapshots. Report whether a Reynolds-stable exponential tail appears only after the Taylor cap. If yes, downgrade the strict local-Kolmogorov conjecture and promote the hybrid only as an empirical pivot.

**Assessment.** High feasibility, medium theoretical depth. It is the right safety valve against over-dependence on $\delta_K$, but it should not be allowed to rescue every failure by parameter tuning.

---

## Recommended Tests

### Tier A: Additions to the Existing JHTDB Diagnostic

1. Compute $\Phi_S$, $\Phi_{\rm CF}$, $\Phi_R$, $\Phi_{\rm eff}$, and where pressure is available $\Phi_{\rm PF}$ on the same HIT snapshots.
2. For every observable report:
   $$
   \sup_x \Phi,\quad
   q_{1-10^{-6}}(\Phi),\quad
   \mathbb{P}(\Phi>\beta),\quad
   \int_{\{\Phi>\beta\}}|\omega|^2\,dx.
   $$
3. Replace "PASS/FAIL for $\Phi$" with "observable comparison":
   - strict pass: $\Phi_S$ is already stable and alternatives agree;
   - geometric pass: $\Phi_{\rm CF}$ is stable while $\Phi_S$ has coherent false positives;
   - locality pass: $\Phi_R$ and $\Phi_{\rm PF}$ are stable over a scale range;
   - Taylor pivot: only $\Phi_{\rm eff}$ or $\Phi_T$ is stable;
   - fail: all dimensionless variants grow with $Re_\lambda$ or have non-collapsing tails.

### Tier B: Floor and Scale Sensitivity

For all local observables, repeat with multiple floors or no artificial floor where feasible:

$$
\epsilon_{\rm floor}
\in
\{q_{10^{-4}},q_{10^{-3}},q_{10^{-2}},q_{10^{-1}}\}.
$$

The report should distinguish three cases:

- floor-insensitive: candidate survives;
- floor-sensitive only in low-$|\omega|$ regions: geometry or threshold fix likely adequate;
- floor-sensitive in high-enstrophy tail: candidate should not be promoted.

### Tier C: Lagrangian Follow-Up

Run the Lagrangian diagnostic only after the Eulerian candidates are ranked. Use the top two Eulerian observables as integrands along Constantin-Iyer trajectories. This avoids spending trajectory compute on variants already killed by static DNS.

### Tier D: Pressure/Locality Bridge Probe

For $\Phi_{\rm PF}$, compare inner and parent cylinders:

$$
\Pi_R,\quad \Pi_{2R},\quad
\frac{\Pi_R}{1+\Pi_{2R}}.
$$

If high observable events depend on parent pressure flux but not inner flux, the Locality Bridge is empirically suspect. If inner and parent budgets remain locked across high tails, the bridge has numerical support.

---

## Risks

1. **Observable shopping.** The largest risk is inventing enough variants that one passes by chance. Pre-register scales, floors, exponents, and pass/fail rules before running the expensive diagnostics.

2. **Losing the non-tautology.** Any variant that puts $|\nabla u|$ or a denominator containing the antisymmetric gradient directly under $|\omega|$ risks returning to the gradient-tautology problem. The denominator must keep the strain-vs-rotation separation.

3. **Over-normalizing away the obstruction.** $\Phi_{\rm PF}$ and $\Phi_{\rm eff}$ can make tails look better by dividing by exactly the hard dynamics. A good observable should sharpen the question, not hide the dangerous set.

4. **Numerical derivative noise.** $\Phi_{\rm CF}$ depends on vorticity direction variation; $\Phi_{\rm PF}$ depends on pressure; $\Phi_R$ depends on filtering. All three need resolution and filter-sensitivity reporting.

5. **Speculative status of proof relevance.** DNS-stable tails do not prove a theorem. They only justify which mathematical statement is worth attacking. The report should never claim a Clay proof or a theorem-level implication unless the missing implication lemma is actually written.

---

## Self-Assessment

**Craftsperson says.** The proposed family is coherent: each observable is dimensionless, computable from DNS or local pressure/velocity-gradient fields, and preserves the central strain-deficit insight without reverting to the gradient-tautology. The strongest recommendation is $\Phi_{\rm CF}$ plus $\Phi_R$: geometry-gated pointwise strain deficit, checked against scale-stable parabolic averaging. These can be added to the existing JHTDB plan with little disruption.

**Skeptic says.** The whole exercise risks becoming curve-fitting. Once $\Phi_S$ is allowed to acquire direction factors, pressure budgets, coarse scales, path averages, and Taylor caps, the original conjecture may dissolve into a family of diagnostics. The only antidote is pre-registration and harsh failure criteria. If strict $\Phi_S$ fails and only a heavily normalized variant passes, the honest conclusion is not "the conjecture survived"; it is "the original conjecture was too local or too Kolmogorov-specific."

**Mover says.** Run the comparison. The program does not need one sacred scalar yet; it needs to learn which scalar survives contact with data. A five-observable panel can cheaply separate false positives, pressure nonlocality, scale fragility, and path persistence. That is enough to decide whether Agent 1617 should refine the 1449 conjecture, pivot to a hybrid, or kill the Lindemann route before it consumes proof years.

---

*Manager 1617-M3 under Coordinator 1617-C*  
*Navier-Stokes Energy Landscape, 2026-05-03*
