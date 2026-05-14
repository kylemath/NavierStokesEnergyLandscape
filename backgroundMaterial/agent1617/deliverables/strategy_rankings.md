# Agent 1617 Strategy Rankings

**Agent:** 1617
**Date:** 2026-05-03
**Project:** Navier-Stokes Energy Landscape
**Input:** Agent 1449 materials, Agent 1617 manager reports M1-M4, coordinator synthesis, independent critique.

---

## Ranking Table

| Rank | Strategy | Core Idea | Feasibility | Novelty | Risk | Verdict |
|---:|---|---|---|---|---|---|
| 1 | Conditional Implication Lemma | Prove exactly what the 1449 truncation inequality implies, or identify the obstruction. | Medium-High | Medium | Low | Do first |
| 2 | Pre-Registered Observable DNS Panel | Compare strict, geometry-gated, coarse, pressure-aware, Lagrangian, and Taylor-hybrid versions of $\Phi$. | High | Medium | Low-Medium | Best empirical upgrade |
| 3 | Strain-Deficit Failure Catalogue | Build near-Beltrami, rigid-rotation, floor-sensitive, Riesz-cancellation, and high-Re tests. | Medium-High | Medium | Medium | Required before proof investment |
| 4 | Locality Bridge Decomposition | Reduce the bridge to pressure shell decoupling, capacity tail, and Vitali patching tests. | Medium | Medium-High | High | Necessary architecture test |
| 5 | High-$\Phi$ Influence Geometry | Weight high-$\Phi$ sets by backward heat kernels, stochastic trajectory occupation, or parabolic capacity. | Medium | High | Medium-High | Most promising new hybrid |
| 6 | TSI Spectral-Gap Reduction | Turn TSI into Burgers-core spectral stability plus short-time tube modulation. | Medium-Low | Medium | High | Defer until near-term tests pass |
| 7 | Solution-Class Separation | Restate the conjecture for smooth, suitable weak, Leray-Hopf, and selected stochastic solutions. | High | Low-Medium | Low | Immediate cleanup |
| 8 | Cross-Domain Lemma Hygiene | Label every analogy as motivation, candidate lemma, or proved NS estimate. | High | Low-Medium | Low | Immediate report cleanup |

---

## Strategy 1: Conditional Implication Lemma

**The Idea:** Assume the final Agent 1449 truncation inequality and derive its strongest valid consequence. The goal is to replace the README's strength-ordering claim with an actual theorem or a documented obstruction.

**Candidate theorem shape:**

> Let $u$ be a suitable weak solution satisfying the final-form strain-based truncation inequality. Then [specific BKM-like, Prodi-Serrin-like, CKN-capacitary, or weaker estimate] follows under [explicit hypotheses].

**Why it matters:** This is the quickest way to learn whether the proposed conjecture is genuinely stronger than known criteria or merely adjacent to them.

**Next Steps:**

1. Write the exact assumed inequality and solution class.
2. Decompose $\int \|\omega\|_\infty dt$ or an LPS norm by $\Phi$ level sets.
3. Track where local-to-global or pointwise control is missing.
4. Publish either a conditional implication or a clean obstruction note.

**Assessment:** Highest priority. It protects the program from its most visible overclaim.

---

## Strategy 2: Pre-Registered Observable DNS Panel

**The Idea:** Run the Tier 1 numerical test as a pre-registered panel rather than a single observable. The panel should prevent both false rejection of a useful strain-deficit idea and after-the-fact rescue of a failed scalar.

Candidate diagnostics:

$$
\Phi_S = \frac{|\omega|\delta_S^2}{\nu},
$$

where $\delta_S$ uses strain-based dissipation;

$$
\Phi_T = \frac{|\omega|\delta_T^2}{\nu},
$$

where $\delta_T$ is Taylor-scale based;

$$
\Phi_{\rm CF} = \Phi_S D_\xi,
$$

where $D_\xi$ measures vorticity-direction roughness or Constantin-Fefferman coherence failure;

$$
\Phi_R = \frac{\Omega_R}{\sqrt{2}\Sigma_R+\sigma_R},
$$

where $\Omega_R$ and $\Sigma_R$ are parabolic-cylinder RMS vorticity and strain;

$$
\Phi_{\rm PF} = \frac{\Phi_S}{(1+\Pi_R)^\theta},
$$

where $\Pi_R$ records a local CKN-style pressure/energy budget and $\theta$ is pre-registered;

$$
\Phi_{\rm Lag}
= \frac{1}{\tau}\int_{t-\tau}^{t}\Phi_S(X_s,s)\,ds,
$$

where $X_s$ is a Constantin-Iyer or noisy Lagrangian trajectory;

$$
\Phi_{\rm eff}
= \frac{|\omega|\delta_{\rm eff}^2}{\nu},
$$

where $\delta_{\rm eff}$ is a fixed Kolmogorov-Taylor hybrid scale used only as a control or pivot.

**Why it matters:** A single pass/fail $\Phi_S$ test may miss whether the problem is the observable, the scale, or the proof architecture.

**Next Steps:**

1. Pre-register floor choices, scales, pressure exponents, and pass/fail thresholds.
2. Compare tails, residence times, future enstrophy growth, Beltrami angle, and pressure flux conditioned on quantiles.
3. Treat $\Phi_T$ or $\Phi_{\rm eff}$ success cautiously; it may pass by smoothing away hard structure.

**Assessment:** High feasibility and high information value.

---

## Strategy 3: Strain-Deficit Failure Catalogue

**The Idea:** Build examples and simulations that separate harmless from dangerous high-$\Phi$ regions.

Stress tests:

1. Rigid-rotation blobs with smooth cutoffs.
2. ABC/Beltrami and near-Beltrami torus flows.
3. Laminar or low-strain regions affected by the $\epsilon_0$ floor.
4. Riesz-cancellation fields with large local $|\omega|/|S|$.
5. High-Re intermittent bursts with short residence time.
6. Balanced high-$|\omega|$, high-$|S|$ events where $\Phi$ remains moderate.

**Why it matters:** The strict strain-based observable may over-detect benign coherent rotation and under-detect balanced concentration. This catalogue is the fastest way to learn whether high $\Phi$ is a danger signal or only a geometry signal.

**Assessment:** Medium-high feasibility. This is the negative-side companion to the DNS panel.

---

## Strategy 4: Locality Bridge Decomposition

**The Idea:** Replace the broad Locality Bridge with three smaller statements:

1. Pressure shell decoupling on $Q_R \subset Q_{2R}$.
2. Local strain-deficit capacity tails.
3. Vitali patching without exponential-tail loss.

**Why it matters:** Pressure nonlocality is a real Riesz-transform obstacle. If the harmonic pressure or annular shell terms do not become perturbative, the proof architecture must change even if the observable remains useful.

**Next Steps:**

1. Prove or refute the pressure shell estimate in 2D.
2. Measure annular pressure flux in DNS across dyadic cylinders.
3. Compute discrete heat-capacity proxies for $\{\Phi>\beta\}$.
4. Check whether multiscale patching preserves exponential tails or degrades them to power laws.

**Assessment:** Medium feasibility, high strategic importance.

---

## Strategy 5: High-$\Phi$ Influence Geometry

**The Idea:** Preserve Agent 1449's strain-deficit observable, but ask whether high-$\Phi$ regions are dynamically influential. Weight high-$\Phi$ sets by backward heat kernels, stochastic Lagrangian occupation, or parabolic capacity.

Possible object:

$$
\mathcal{I}_\beta(x_0,t_0)
=
\int_0^{t_0}\int_{\{\Phi>\beta\}}
G_\nu(x_0,t_0;y,s)|\omega(y,s)|^2\,dy\,ds,
$$

where $G_\nu$ is the backward heat kernel or a Constantin-Iyer transition density.

**Why it matters:** Raw high-$\Phi$ tails may include harmless coherent rotation. Influence-weighting asks whether dangerous peaks lie on parabolic paths that can affect a potential singular point.

**Next Steps:**

1. Define kernel-weighted high-$\Phi$ occupation for smooth solutions.
2. Compare it to CKN epsilon-regularity quantities.
3. Test numerically whether kernel-weighted tails predict future enstrophy growth better than raw $\Phi$.

**Assessment:** Most promising new Agent 1617 direction. Medium feasibility, high conceptual payoff.

---

## Strategy 6: TSI Spectral-Gap Reduction

**The Idea:** Replace broad TSI language with precise model problems:

1. A spectral gap for the linearized Burgers-vortex or Burgers-Lundgren core after neutral modes are removed.
2. A short-time modulation theorem for tubes under perturbative shell pressure.

**Assessment:** Mathematically clean but long-range. This should not consume major resources until the implication lemma, DNS panel, and locality decomposition justify it.

---

## Strategy 7: Solution-Class Separation

**The Idea:** State the conjecture separately for smooth solutions, suitable weak solutions, arbitrary Leray-Hopf solutions, and selected Markov/stationary stochastic solutions.

**Why it matters:** BKM/Tao, CKN, ESS, and SPDE moment arguments live in different solution classes. A single statement for Leray-Hopf solutions blurs deterministic continuation, partial regularity, selection, and statistical turbulence.

**Assessment:** High feasibility. This is immediate hygiene for all future writeups.

---

## Strategy 8: Cross-Domain Lemma Hygiene

**The Idea:** Tag every cross-domain statement as one of:

1. Motivation.
2. Candidate lemma.
3. Proved Navier-Stokes estimate.

**Assessment:** Easy and important. This would make the project more credible immediately.

---

## Final Recommendation

Agent 1617 should not replace Agent 1449. It should sharpen it. Keep the strain-based Vorticity Lindemann conjecture, but add four guardrails:

1. Prove or downgrade the implication-to-classical-criteria claim.
2. Test multiple observables and influence-weighted variants numerically under pre-registered failure criteria.
3. Treat Locality Bridge and TSI as separately falsifiable dependencies, not assumed future victories.
4. Separate solution classes before advertising deterministic, partial-regularity, or stochastic consequences.

The most novel addition is the influence-geometry strategy: high vorticity peaks should be judged not only by height, but by whether parabolic transport, pressure coupling, and stochastic trajectories make them dynamically reachable.
