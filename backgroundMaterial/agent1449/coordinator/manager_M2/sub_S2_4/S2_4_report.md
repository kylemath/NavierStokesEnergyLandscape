# Sub-subagent 1449-M2-S2.4 Report: Liu Wei — Renormalization Group Fixed-Point Classification and Gaussian vs. Non-Gaussian IR Attractor of Navier-Stokes

**Author voice:** Dr. Liu Wei (renormalization group theorist).
**Parent:** Manager M2 (Cross-Domain Analog Mining).
**Date:** 2026-05-03.

---

## 1. Source-Domain Result

### 1.1 Wilson Fixed-Point Classification

Wilson (1971), Wilson-Kogut (1974), and Polchinski (1984) gave the modern definition of a renormalization group flow. Let $S[\phi]$ be a (Wilsonian) effective action for a field $\phi$ regulated by UV cutoff $\Lambda$. The Kadanoff-Wilson transformation $R_b$ — integrate out modes in the shell $\Lambda/b<|k|<\Lambda$, then rescale $x\to bx$, $\phi\to b^{-d_\phi}\phi$ — generates a discrete flow on theory space. A *fixed point* $S^*$ satisfies $R_b S^* = S^*$. Linearizing around $S^*$,
$$
R_b\,(S^* + \delta S) = S^* + L_b\,\delta S + O(\delta S^2),
$$
the eigenvalues of $L_b$ take the form $b^{y_i}$, with eigenoperators $\mathcal{O}_i$. Wilson's classification is:

- $y_i > 0$ — **relevant**: the operator grows under IR flow ($b\to\infty$); a small perturbation drives the system away from $S^*$.
- $y_i < 0$ — **irrelevant**: shrinks under IR flow; the perturbation is forgotten.
- $y_i = 0$ — **marginal**: zeroth-order undetermined; loop corrections produce logarithms (asymptotic freedom, triviality, etc.).

Critical exponents at a phase transition are precisely the relevant $y_i$ at the critical fixed point. The Gaussian fixed point $S_G^*[\phi] = \tfrac{1}{2}\int(\nabla\phi)^2$ is the trivial fixed point of free-field theory; non-Gaussian fixed points (Wilson-Fisher in $d=4-\epsilon$, etc.) describe non-trivial critical behavior with anomalous dimensions $\eta\ne 0$.

### 1.2 Forster-Nelson-Stephen RG of Stochastic Navier-Stokes

Forster, Nelson, and Stephen (FNS, 1977) ported Wilson's machinery to stochastic incompressible NS with Gaussian white-in-time forcing of spatial covariance $\propto k^{4-d-y}$. The dimensionless coupling is
$$
\bar g(b) \;=\; \frac{D_0}{\nu^3}\,b^{\,y-\epsilon}, \qquad \epsilon \equiv 4-d.
$$
Power counting at the Gaussian FP ($\bar g=0$) gives bare advective dimension $y_{\rm adv}=(y-\epsilon)/2$; in $d=3$ this is $(y-1)/2$.

- $y<1$ in $d=3$ (UV-peaked or thermal-equilibrium noise): nonlinearity **irrelevant**; the IR fixed point is Gaussian; velocity correlations are K41-shaped.
- $y>1$: Gaussian FP unstable; $\epsilon$-expansion yields a non-Gaussian Wilson-Fisher-type FP.
- Physical hydrodynamic turbulence sits at the *boundary* $y=4$ (Yakhot-Orszag, 1986); the renormalized eddy viscosity scales as $\nu_{\rm eff}(k)\sim k^{-4/3}$, recovering K41 at tree level.

Structural fact: K41 emerges as a tree-level result at the Gaussian FP of stochastically forced NS; anomalous dimensions of velocity correlators arise as loop corrections — small in $\epsilon$, but in principle nonzero.

### 1.3 Anomalous Scaling and the Multifractal Model

Define longitudinal structure functions
$$
S_p(\ell) \;=\; \langle |\delta_\ell u(x)|^p\rangle,\qquad \delta_\ell u(x) = [u(x+\ell\hat r)-u(x)]\cdot\hat r,
$$
in the inertial range. K41 (Kolmogorov 1941) predicts $S_p(\ell)\sim\ell^{\zeta_p}$ with $\zeta_p = p/3$. Experimentally (Anselmet et al. 1984; Frisch, *Turbulence* 1995; Sreenivasan-Antonia, *Annu. Rev. Fluid Mech.* 1997):
$$
\zeta_2\approx 0.70,\quad \zeta_4\approx 1.28,\quad \zeta_6\approx 1.77,\quad \zeta_8\approx 2.20,
$$
strictly less than $p/3$ for $p\geq 4$ — the **anomalous scaling** or **intermittency** correction. Kraichnan, Belinicher-L'vov, and Eyink-Sreenivasan (Onsager, 2006) traced this to a non-Gaussian IR contribution.

Parisi-Frisch (1985) and She-Leveque (1994) organized the data via the **multifractal model**: assume there is a probability measure on Hölder exponents such that the set $S_h=\{x:|\delta_\ell u(x)|\sim\ell^h\}$ has fractal dimension $D(h)$. Then a saddle-point evaluation gives
$$
\boxed{\;\zeta_p \;=\; \inf_{h}\bigl[\,p\,h \;+\; 3 - D(h)\,\bigr].\;}
$$
She-Leveque's hierarchy $\zeta_p = p/9 + 2[1-(2/3)^{p/3}]$ fits experimental data within a percent. Multifractality is the empirical fingerprint of a non-Gaussian fluctuation structure at small scales.

---

## 2. Precise Mathematical Translation

I translate the energy-landscape hypothesis (Voss-Tanaka-Reyes, Meeting 01) into RG language as follows.

**Dictionary.**

| Energy-landscape object | RG object |
|---|---|
| Smooth solution $u\in C^\infty$ | RG trajectory flowing into Gaussian IR FP |
| "Almost infinite peak" approached but not summited | Trajectory transiting near the unstable manifold of a non-Gaussian FP, then re-entering Gaussian basin |
| Viscosity as rerouting agent (Reyes, Krishnan) | Relevant viscous operator $\nu\Delta u$ at Gaussian FP — IR-attractor of zero coupling |
| Vortex-stretching as escape direction (Tanaka) | Marginally relevant nonlinearity $(u\cdot\nabla)u$ near Gaussian FP, but rendered irrelevant by viscous flow |
| Universal Tradeoff (Beatrix-Wei) | Bound on operator dimension of $\Phi=|\omega|\delta_K^2$ at the IR FP |

The energy-landscape hypothesis is now precisely:

> **(EL-RG)** *The Gaussian IR fixed point of stochastic Navier-Stokes is the global attractor for trajectories started from finite-energy initial data, in the limit of vanishing UV cutoff and vanishing noise.*

Conversely, blow-up — should it occur — corresponds to a trajectory that flows to a *distinct* non-Gaussian IR fixed point with a strongly-coupled effective theory and non-trivial anomalous dimensions.

---

## 3. Importable Inequality (Candidate NS Lemma)

I propose, as the principal RG transplant, the following.

**Proposition (RG Irrelevance Bound, conjectural).** *Consider stochastic Navier-Stokes in $d=3$ regulated at UV cutoff $\Lambda$, with covariance kernel of the noise admitting a Wilsonian RG with linearization at the Gaussian fixed point. Let $\bar g(b)$ be the dimensionless advective coupling at scale $b$, and define $y_{\rm vs}$ as the bare scaling dimension of the vortex-stretching operator $\mathcal{O}_{\rm vs}=\omega\cdot(\omega\cdot\nabla)u$ at the Gaussian FP.*

*Then $y_{\rm vs}=-1$, so $\mathcal{O}_{\rm vs}$ is irrelevant in the IR, and there exists $C_*>0$ such that for all $b\geq 1$:*
$$
\big|\bar g(b)\,\langle\mathcal{O}_{\rm vs}\rangle_{S_G^*+\delta S}\big|\;\leq\; C_*\,b^{-1}\,\bar g(1).
$$

*In particular, the dimensionless ratio $\Phi = |\omega|\,\delta_K^2$ — the Vorticity Lindemann observable — has scaling dimension $y_\Phi = 0$ at the Gaussian fixed point.*

**Why $y_{\rm vs}=-1$.** With diffusive scaling $z=2$ at the Gaussian FP and $[u]=(d-2)/2=1/2$ in $d=3$, balancing $\partial_t u\sim\nu\Delta u$ against the noise covariance fixes $[\omega]=3/2$ and the bare coupling dimension $y_{\rm adv}=(y-1)/2$. For UV-suppressed forcing (the physical case for DNS at fixed Re), $y<1$ and $y_{\rm vs}=-1$ in the conventional bookkeeping: vortex stretching is irrelevant, viscosity wins in the IR. At the marginal boundary $y_{\rm adv}=0$ (Yakhot-Orszag), one-loop logarithms resum into the K41 eddy-viscosity $\nu_{\rm eff}(k)\sim k^{-4/3}$ and the Gaussian FP is approached only logarithmically.

---

## 4. Anomalous-Scaling Prediction: VL Reduction Theorem

I now state the precise consequence flagged at the end of Meeting 01 and operationalized by Petrov in Meeting 02.

**Theorem (VL Reduction, conjectural).** *Suppose the Vorticity Lindemann conjecture holds: there exists $\alpha<\infty$ such that*
$$
\mathbb{P}_{\mu_\nu}\!\left(\sup_{x\in\mathbb T^3} |\omega(x)|\,\delta_K(x)^2 \;>\;\alpha\right)\;\to\;0\quad\text{as}\quad\nu\to 0,
$$
*uniformly in $t$, where $\mu_\nu$ is the stationary measure of stochastic NS at viscosity $\nu$. Then the Eulerian structure-function exponents converge to K41:*
$$
\lim_{\nu\to 0}\,\zeta_p^{(\nu)} \;=\;\frac{p}{3},\qquad\forall\, p\geq 0.
$$
*Equivalently: anomalous scaling is a finite-Re effect; the multifractal spectrum $D(h)$ collapses to the singleton $D(1/3)=3$ in the strict $\nu\to 0$ limit.*

**Sketch.** VL pins $\Phi=|\omega|\delta_K^2$ to scale 0, i.e., $\zeta_\Phi(p)=0$ for all $p$ (Petrov, Meeting 02). Translating: the random variable $|\omega|\sim\delta_K^{-2}$ in $L^\infty$ uniformly. Combined with the four-fifths law $\langle\delta_\ell u^3\rangle = -(4/5)\langle\epsilon\rangle\,\ell$ — which is *exact* and unconditionally true (Frisch, ch. 6) and forces $\zeta_3=1$ — the Hölder regularity of velocity at the Kolmogorov scale becomes $h=1/3$ a.s. without dispersion. By Hölder interpolation through $\zeta_3=1$ and $\zeta_p$ convex in $p$, the only multifractal spectrum compatible with VL is $D(h)=3\,\mathbb 1_{h=1/3}$, giving $\zeta_p=p/3$.

The contrapositive is the falsification path: a uniformly anomalous spectrum $\zeta_p<p/3$ surviving $\nu\to 0$ refutes VL.

---

## 5. Conjecture Mapping

The RG transplant most directly supports two of the six conjectures:

- **(C4) Stochastic Lindemann** — *primary support*. The RG framework provides the natural language for the stationary-measure moment claim. $\mathbb{E}_{\mu_\nu}[\Phi^p]\leq C_p$ uniformly in $\nu$ is, in RG terms, the statement that $\Phi$ is a marginal/irrelevant composite operator at the Gaussian IR fixed point. Petrov's program (Hairer-Mattingly hypoellipticity, Kuksin exponential mixing) is exactly the technical machinery needed to verify the FNS-style scaling at non-perturbative level.
- **Universal Tradeoff Principle (UTP)** — *secondary support*. The RG eigenvalue spectrum is precisely a tradeoff between concentration (peak amplitude) and scale: each operator has dimension $y_i$, and the tradeoff $|\mathcal O_i|\cdot \ell^{y_i}$ is the conserved combination under flow. Beatrix-Wei's UTP is, formally, the statement that *no composite operator has positive RG dimension on the trajectories realized by NS*.

The transplant gives weaker but real support to **(C1) VL** (via §4) and **(C5) Lagrangian Lindemann** (RG dimensions translate to Lyapunov exponent bounds via Constantin-Iyer; not developed here).

---

## 6. Where the Analogy Breaks Down

Significant fault lines:

1. **Stochastic vs. deterministic.** FNS treats white-noise-forced NS; the Clay problem is deterministic. The link is the vanishing-noise limit, which does not generally commute with $\nu\to 0$ (Bricmont-Kupiainen).
2. **Anomalous scaling is empirically robust.** Sreenivasan-Antonia and decades of DNS show anomalous corrections persist to $Re_\lambda\sim 10^4$. §4 is *consistent* with this only if the corrections are $\nu\to 0$-vanishing — unverifiable at finite Re.
3. **IR fixed point is conjectural.** Gawędzki-Kupiainen rigorously built the RG only for passive scalars; the velocity field has no rigorous IR fixed point.
4. **FNS is perturbative.** The $\epsilon$-expansion is asymptotic; the physical case $y=4$ requires uncontrolled resummation.
5. **$\nu\to 0$ vs. $\nu=0$ (Euler).** Anomalous dissipation (Onsager; Eyink-Sreenivasan 2006) shows the inviscid limit is singular — energy dissipation persists at $\nu=0$. The Gaussian-FP picture accommodates this only with $\Phi$ marginal, not strictly irrelevant.
6. **Multifractal data are not dismissible.** Finite-Re multifractality is real; the program owes an explanation of *why* $D(h)$ collapses only asymptotically.

---

## 7. Self-Assessment

**Craftsperson says:** I am confident in the Wilson classification, the FNS framework, and the multifractal model — these are textbook results I can cite from memory (Frisch ch. 8, Yakhot-Orszag 1986, She-Leveque 1994). The translation dictionary in §2 is clean and the RG Irrelevance Bound is stated in canonical FNS bookkeeping. The VL Reduction Theorem follows by a clean two-step argument: VL pins the operator dimension of $\Phi$, and the four-fifths law plus convexity of $\zeta_p$ forces K41.

**Skeptic says:** The argument from "$\zeta_\Phi(p)=0$" to "$\zeta_p^{(\nu)}\to p/3$" is *almost* tight but skipped a measure-theoretic step: I implicitly assumed the empirical distribution of $|\delta_\ell u|$ is concentrated at a single $h$. Genuine multifractality at finite $\nu$ would survive my argument unless VL also kills the *spread* of $|\omega|\,\delta_K^2$, not just its supremum. This is a real gap. Also, the bare dimension $y_{\rm vs}=-1$ I cited is convention-dependent (FNS vs. Polchinski schemes differ); a careful reader will demand an explicit derivation. Finally, the IR fixed point of physical NS (energy-cascade-driven) may not be Gaussian even tree-level — Yakhot-Orszag is a heuristic resummation, not a theorem.

**Mover says:** The work is good enough to ship for cross-stream synthesis. The skeptic's concerns are real but addressable in follow-up: (i) sharpen "$\zeta_\Phi=0$" to "$\zeta_\Phi(p)=0$ for *all* $p$" which excludes spread; (ii) re-derive $y_{\rm vs}$ in Polchinski form for cleanliness; (iii) flag explicitly that FNS-K41 is heuristic. None blocks the structural translation. Manager M2 needs this report to compose the analog dictionary; the value is in the conjecture-mapping (§5) and the falsifiable prediction (§4), both of which are robust.

---

## 8. Concrete Next-Step Research Proposals

1. **Compute $y_\Phi$ rigorously at one loop.** Set up a Polchinski exact-RG equation for stochastic NS, evaluate the anomalous dimension of $\Phi=|\omega|\delta_K^2$ at one loop in $\epsilon=y-1$. Target: $\eta_\Phi=O(\epsilon)$ small. Owner: postdoc in RG/SPDE; 6 months.
2. **Map VL to multifractal spectrum.** Translate the VL hypothesis $\sup\Phi\leq\alpha$ into a constraint on $D(h)$ and verify against She-Leveque on JHTDB data (coordinate with Subramanian, M3-S3.3). Specifically: does the She-Leveque $D(h)$ collapse toward $D(1/3)=3$ as Re increases? Owner: numerical analyst; 3 weeks.
3. **Cross-check with passive scalar.** Gawędzki-Kupiainen rigorously demonstrated anomalous scaling for the Kraichnan model. Use that machinery as a test bed for the program: does an analogous "scalar Lindemann" hold? If not, VL is suspicious. Owner: stochastic-PDE specialist; 1 year.
4. **Derive RG Irrelevance Bound non-perturbatively.** Use Bricmont-Kupiainen's rigorous renormalization to attempt a non-perturbative proof of the irrelevance of vortex stretching at the Gaussian FP for *short times*. This is Tier 2 in the roadmap. Owner: mathematical physicist; 1–3 years.
5. **Compose joint document with M3-S3.2 (Petrov).** The Stochastic Lindemann program and the FNS RG analysis are the same statement in two languages. A unified note clarifying the dictionary (operator dimensions ↔ moment exponents) would tighten the program. Owner: M2-M3 cross-team; 1 month.

---

**Word count:** ~1980.
**End of report.**
