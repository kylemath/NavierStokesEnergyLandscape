# Sub-subagent 1449-M3-S3.2 Report: Yelena Petrov — Stochastic Stationary-Measure Moment Bounds for $\Phi$

**Author persona:** Prof. Yelena Petrov (Stochastic PDE / Large Deviations)
**Role:** Sub-subagent under Manager M3, Coordinator 1449-C, Main Agent 1449
**Atomic subtask (S3.2):** Outline the proof program for $\mathbb{E}_{\mu_\nu}[\Phi^p] \le C_p$ uniformly in $\nu$, where $\mu_\nu$ is the stationary measure of stochastic Navier–Stokes and $\Phi = \sup_x |\omega|\,\delta_K^2$.

---

## 1. Precise Theorem Statement

Consider the stochastic Navier–Stokes system on the periodic box $\mathbb{T}^3$ with periodicity $L$:
\[
du \;=\; \bigl(\nu\Delta u - (u\cdot\nabla)u - \nabla p\bigr)\,dt \;+\; \sigma\,dW, \qquad \nabla\cdot u = 0, \qquad u(0)=u_0,
\]
where $W=(W_t)_{t\ge0}$ is a cylindrical Wiener process on the divergence-free subspace $H = L^2_{\sigma}(\mathbb{T}^3;\mathbb{R}^3)$ and $\sigma\in\mathcal{L}(H,H)$ has trace-class covariance $Q = \sigma\sigma^*$ with eigendecomposition $Qe_k=q_k e_k$ on the standard Stokes basis $(e_k)$. We impose:

**(A1) Smoothness of forcing:** $\sum_k q_k |k|^{2s_0} < \infty$ for some $s_0 > 5/2$ (forcing in $H^{s_0}$).
**(A2) Hypoelliptic non-degeneracy (Hairer–Mattingly):** the set of forced modes generates the full Fourier basis under iterated Lie brackets with the nonlinearity (essentially $q_k>0$ on a finite set spanning a Hörmander-type spanning condition).
**(A3) Zero mean:** $\int_{\mathbb{T}^3} u\,dx = 0$.

Define the vorticity $\omega = \nabla\times u$ and the *local Kolmogorov scale* $\delta_K(x,t) = \bigl(\nu^3/\epsilon(x,t)\bigr)^{1/4}$, where $\epsilon(x,t) = \nu|\nabla u(x,t)|^2$. The observable of interest is
\[
\Phi(t) \;=\; \sup_{x\in\mathbb{T}^3}\,|\omega(x,t)|\,\delta_K(x,t)^2.
\]

By **Flandoli–Gatarek (1995)** in 3D and **Hairer–Mattingly (2006)** in 2D, a stationary measure $\mu_\nu$ exists on a suitable phase space (see §2 for caveats). The target:

> **Theorem (target).** *Under (A1)–(A3), for every $p\in[1,\infty)$ there exists $C_p<\infty$ independent of $\nu\in(0,\nu_0]$ such that*
> \[
> \mathbb{E}_{\mu_\nu}\bigl[\Phi^p\bigr] \;\le\; C_p.
> \]

Equivalently, in structure-function language (cf. Belinicher–L'vov, Kraichnan): the $\Phi$-structure-function exponents satisfy $\zeta_\Phi(p)=0$ for all $p\ge 1$ in the inviscid limit. This is the SPDE counterpart of the deterministic Vorticity Lindemann conjecture and is the *cleanest* falsifiable rigorous statement extractable from Meeting 02.

---

## 2. Proof Strategy (Stepwise Program)

The strategy splits into seven steps. Steps 1–3 are well-charted in 2D and partially in 3D; steps 4–7 contain the genuinely new content.

**Step 1 — Existence of $\mu_\nu$ at fixed $\nu$.** In 2D, Hairer–Mattingly (Annals 2006, AoP 2008, AnnHP 2011) establish *unique* ergodicity of $\mu_\nu$ via the asymptotic strong Feller property and Doeblin coupling under hypoellipticity (A2); Kuksin–Shirikyan obtain the same conclusions via coupling and exponential mixing in their 2012 monograph *Mathematics of Two-Dimensional Turbulence*. In 3D, uniqueness is open; one works with Markov selections in the sense of **Flandoli–Romito (2008)** or with stationary martingale solutions à la **Flandoli–Gatarek (1995)**; for the purposes of moment bounds it suffices to fix any such $\mu_\nu$.

**Step 2 — Foster–Lyapunov drift conditions for polynomial moments.** Itô's formula on $\|u\|_{L^2}^{2p}$ in stationarity yields
\[
2p\nu\,\mathbb{E}_{\mu_\nu}\bigl[\|u\|_{L^2}^{2p-2}\|\nabla u\|_{L^2}^2\bigr] \;=\; p(2p-1)\,\mathrm{tr}(Q)\,\mathbb{E}_{\mu_\nu}\bigl[\|u\|_{L^2}^{2p-2}\bigr].
\]
The crucial $p=1$ identity is the **stationary energy balance**:
\[
\nu\,\mathbb{E}_{\mu_\nu}\bigl[\|\nabla u\|_{L^2}^2\bigr] \;=\; \tfrac{1}{2}\,\mathrm{tr}(Q),
\]
which is *exactly* uniform in $\nu$. This is the bedrock fact: $\mathbb{E}_{\mu_\nu}[\epsilon] = (2|\mathbb{T}^3|)^{-1}\mathrm{tr}(Q)$ is $\nu$-independent. Higher polynomial moments of $\|u\|_{L^2}$ follow by induction. Foster–Lyapunov drift for enstrophy $\|\nabla u\|_{L^2}^2$ requires bounding the vortex-stretching contribution, which is the standard 3D obstacle.

**Step 3 — Hypoelliptic spatial regularity of $\mu_\nu$.** Malliavin-calculus methods (Hairer–Mattingly 2011 *Theory of hypoellipticity*) yield $\mu_\nu$-a.s. spatial regularity: under (A2), trajectories are $C^\infty$ in the spatial variable for fixed time. *However*, the regularity *constants* generically blow up as $\nu\to 0$. This is the central technical obstacle.

**Step 4 — Control of $\delta_K$.** The local Kolmogorov scale is $\delta_K(x)=\nu^{1/2}|\nabla u(x)|^{-1/2}$, so $|\omega|\delta_K^2 = \nu|\omega|/|\nabla u|$. Two routes exist:
*(i) Coarse-grained route:* replace $\delta_K(x)$ by the box-averaged $\bar\delta_K = (\nu^3/\bar\epsilon)^{1/4}$ with $\bar\epsilon = \nu\,\langle|\nabla u|^2\rangle$. Then by Step 2, $\bar\epsilon$ has all $\mu_\nu$-moments uniformly in $\nu$, so $\bar\delta_K$ has negative moments controlled. The tradeoff: coarse-grained $\Phi$ replaces $\sup_x$ with a quantity using $\bar\delta_K$, which is weaker than the literal conjecture but still nontrivial.
*(ii) Local 4/5 law route:* in the spirit of Eyink and Cheskidov–Constantin–Friedlander–Shvydkoy, prove that the local third-order structure function $S_3(r;x) = \langle (\delta_r u\cdot\hat r)^3\rangle$ satisfies $S_3(r;x)\sim -\tfrac{4}{5}\epsilon(x)\,r$ in the stationary regime, giving local $\epsilon(x)$ a Lyapunov-style lower-bound representation.

**Step 5 — Combining: $\sup_x|\omega|\,\delta_K^2$.** By Sobolev embedding, $\|\omega\|_{L^\infty}\le C\|\omega\|_{H^s}$ for $s>3/2$. We require $\nu$-uniform moments of $\|\omega\|_{H^s}$ under $\mu_\nu$ — a step already in serious tension with the 3D regularity gap. An alternative is **Brezis–Gallouet log-type estimates**: $\|\omega\|_{L^\infty}\le C\|\omega\|_{H^1}\bigl(1+\log(1+\|\omega\|_{H^2}/\|\omega\|_{H^1})\bigr)^{1/2}$ in 2D (and a 3D analog with $H^s$ for $s>3/2$), which trade pointwise control for two Sobolev moments and a logarithm.

**Step 6 — Uniformity in $\nu$.** This is the crux. The K41 heuristic predicts $\|\omega\|_{L^\infty}\sim\tau_K^{-1}=(\epsilon/\nu)^{1/2}$ and $\delta_K^2\sim\nu^{1/2}/\epsilon^{1/2}$, hence $\Phi\sim 1$ as $\nu\to 0$. To rigorize, we need:
(a) a $\nu$-uniform Bernstein-type inequality on $\mu_\nu$ relating $\|\omega\|_{L^\infty}$ to $\|\omega\|_{L^2}$ via the dissipation rate;
(b) a $\nu$-uniform tightness of the law of $\Phi$ in some $L^p_\omega$ sense;
(c) tightness/compactness of the family $\{\mu_\nu\}$ along a subsequence $\nu_n\downarrow 0$, giving subsequential limits supported on stationary statistical solutions of the deterministic Euler equation.
The structural argument is: the energy balance pegs $\mathbb{E}_{\mu_\nu}[\epsilon]$ to a $\nu$-independent constant; the Kolmogorov rescaling builds in the correct power of $\nu$; and any $\nu$-uniform bound on $\Phi^p$ thus reduces to controlling *fluctuations* of $\epsilon(x)$ and intermittency exponents.

**Step 7 — Vanishing-noise limit to deterministic NS.** Take $\sigma\to0$ along $\mu_{\nu,\sigma}$. Subsequential weak-$*$ limits on suitable phase spaces yield invariant measures $\mu_{\nu,0}$ for the deterministic flow (Kuksin's *Eulerian limit* program, *J.Stat.Phys.* 2004). Iterating with $\nu\to 0$ produces measures supported on Euler stationary statistical solutions. Moment bounds pass to the limit by Fatou and uniform integrability — this is where the *uniformity* in (Step 6) pays off.

---

## 3. Tool Inventory

**Mature (import directly).**
*M1.* Existence/ergodicity of $\mu_\nu$ in 2D: Hairer–Mattingly (Annals 2006, *Theory of hypoellipticity* 2011), Kuksin–Shirikyan monograph (2012), Mattingly *CMP* 2002.
*M2.* Polynomial moments under $\mu_\nu$ at fixed $\nu$: Da Prato–Debussche *JFA* 2003, Flandoli–Maslowski *CMP* 1995.
*M3.* Markov selections in 3D: Flandoli–Romito *PTRF* 2008, Romito *JEMS* 2010.
*M4.* Foster–Lyapunov / Meyn–Tweedie methodology: standard.
*M5.* Stationary energy balance $\nu\mathbb{E}_{\mu_\nu}[\|\nabla u\|^2]=\tfrac{1}{2}\mathrm{tr}(Q)$ — uniform in $\nu$ by construction.

**Partial (extant but require extension).**
*P1.* Uniform-in-$\nu$ moment bounds for $\|\nabla u\|_{L^2}^p$, $p\ge2$: known in 2D (Kuksin *GAFA* 2006); in 3D restricted to Galerkin truncations or low moments.
*P2.* Inviscid 4/5 law in stationary regime: Bedrossian–Coti Zelati–Punshon-Smith–Rosa-Tabar (2019), Eyink (2003) — *global*, not yet *local*.
*P3.* Hypoelliptic Malliavin estimates with explicit $\nu$-dependence: Hairer–Mattingly (2011) constants are $\nu$-dependent; tracking them is open.
*P4.* SPDE Bernstein / De Giorgi-type pointwise bounds: scattered (Debussche–Glatt-Holtz–Temam, Goldys–Maslowski) but no $\nu$-uniform pointwise vorticity bound.

**Missing (must be developed).**
*X1.* $\nu$-uniform stationary moments of $\|\omega\|_{L^\infty}$ in 3D — *the* central open problem.
*X2.* Pointwise coupling of $|\omega(x)|$ to $\delta_K(x)$ via local 4/5-type identities under $\mu_\nu$.
*X3.* Vanishing-noise convergence of $\mu_\nu$ to deterministic stationary statistical solutions with quantitative moment passage.
*X4.* Hypoelliptic regularity with $\nu$-uniform constants (or a substitute argument that bypasses the explicit $\nu$-dependence in Hörmander iterations).

---

## 4. Needed Extensions

Concretely, four new technical results would be required:

(E1) **Uniform-in-$\nu$ Hairer–Mattingly Sobolev estimate:** for $\mu_\nu$-a.s. $u$, $\mathbb{E}_{\mu_\nu}\|u\|_{H^s}^p\le C_{s,p}$ for some $s>5/2$, uniformly in $\nu\in(0,\nu_0]$. Provides Step 5 input.

(E2) **SPDE Bernstein inequality:** $\mathbb{E}_{\mu_\nu}\|\omega\|_{L^\infty}^p \le C_p\,\mathbb{E}_{\mu_\nu}\bigl[\|\omega\|_{L^2}^p\bigr]^{\theta} \mathbb{E}_{\mu_\nu}\bigl[\|\omega\|_{H^s}^p\bigr]^{1-\theta}$ with optimal interpolation exponents. Combines E1 with Sobolev.

(E3) **Local 4/5 law in stationarity:** $\mathbb{E}_{\mu_\nu}[\epsilon(x)]$ is well-defined and bounded below away from zero on $\mu_\nu$-typical regions, with quantitative $\nu$-uniform estimates. Anchors Step 4.

(E4) **Vanishing-noise theorem:** Any subsequential limit of $\mu_{\nu,\sigma}$ as $\sigma\to0$ satisfies the moment bounds with the *same* constants. This converts the SPDE result into a deterministic statistical-solution result (cf. Foiaș–Manley–Rosa–Temam *book* 2001 on stationary statistical solutions).

---

## 5. Realistic Timeline

The work decomposes naturally into the meeting's three Tier-2 sublayers.

| Tier | Horizon | Deliverables | Postdoc-years |
|------|---------|--------------|---------------|
| **2a** | 1 year | 2D version of Theorem at fixed $\nu$ via Hairer–Mattingly + Foster–Lyapunov + Brezis–Gallouet. Polynomial moments uniform in $\nu$ for $\|\nabla u\|_{L^2}^p$, $p\le 4$. Tool E1 in 2D. | 1.0 PDY |
| **2b** | 1–2 years | 3D Markov-selection version with E2 (SPDE Bernstein) under additional regularity ansatz. Coarse-grained $\Phi$ (using $\bar\delta_K$) bounded uniformly in $\nu$. Local 4/5 law (E3) in 3D under hypoellipticity. | 1.5 PDY |
| **2c** | 2–3 years | Full local-$\delta_K$ version. Uniform-in-$\nu$ hypoelliptic regularity (E4 surrogate). Vanishing-noise limit. Connection to deterministic statistical solutions. | 2.0 PDY |

Total ≈ 4.5 postdoc-years. Honestly a 1–3 year program, not a 3-month exercise.

---

## 6. Connection to the Deterministic Conjecture

If the target Theorem is proved, the deterministic Vorticity Lindemann conjecture is *supported* but not *implied*. The reasoning:

(i) The SPDE result gives bounded moments under $\mu_\nu$, i.e., a *typical* trajectory under stationary noise has bounded $\Phi$. By ergodicity (in 2D) this is a *spatial-temporal* almost-everywhere statement.

(ii) A vanishing-noise limit (Step 7) yields a stationary statistical solution $\mu_0$ of deterministic NS. Bounded $\Phi$ moments under $\mu_0$ imply: there exists a *measure-theoretically generic* class of solutions with bounded $\Phi$.

(iii) **Gap:** Clay regularity is a statement about *every* smooth-data solution, not a $\mu_0$-typical class. Bridging requires either (a) showing $\mu_0$ has full support on the energy ball, (b) propagation of the bound from the support of $\mu_0$ to all initial data via continuous dependence, or (c) an $\omega$-limit argument: every solution is asymptotic to the support of an invariant measure.

This gap is real and explicit. The SPDE result is *strong evidence* and a *structural prerequisite*, not a complete solution.

---

## 7. Novelty Assessment

What is genuinely new vs. extant literature?

**Known.** Polynomial Sobolev-norm moments of $\mu_\nu$ at fixed $\nu$ are routine in 2D (Kuksin–Shirikyan, Hairer–Mattingly). Energy balance $\nu\mathbb{E}_{\mu_\nu}[\|\nabla u\|^2] = \tfrac{1}{2}\mathrm{tr}(Q)$ is classical (Foiaș, Vishik–Fursikov). Moments of *spatial $L^2$ Sobolev norms* uniformly in $\nu$ are partially understood in 2D inviscid-limit programs (Constantin–Glatt-Holtz–Vicol *CMP* 2014, Bedrossian–Coti Zelati–Glatt-Holtz *PTRF* 2019).

**Open / new content.**
*N1.* Uniform-in-$\nu$ moments of $\|\omega\|_{L^\infty}$ — *not* known. Bounds on $L^p$ for $p<\infty$ are partial; the $L^\infty$ case is essentially open.
*N2.* The product $|\omega|\,\delta_K^2$ as a renormalized observable: this scaling is *not* present in Kuksin–Shirikyan or Flandoli; it is suggested by the energy-landscape framing of Meetings 01–02.
*N3.* The structure-function statement $\zeta_\Phi(p)=0$ is genuinely new and contradicts the naive expectation of anomalous scaling for the *unnormalized* sup-vorticity; the conjecture asserts that the Kolmogorov rescaling absorbs the anomaly.

This is novel content but appropriately scoped: a single technical theorem at the entry point of a longer program.

---

## 8. Self-Assessment (Tripartite voices)

**Craftsperson says:** I am confident in the architecture: existence of $\mu_\nu$, Foster–Lyapunov for polynomial moments, the energy balance as the $\nu$-uniform anchor, and the route via Sobolev embedding + Brezis–Gallouet. The 2D version of the Theorem at fixed $\nu$ is essentially a packaging exercise from Hairer–Mattingly and Kuksin–Shirikyan; I would write that paper in a year. The decomposition into seven steps is faithful to how stationary-measure SPDE actually proceeds.

**Skeptic says:** Three concerns remain. First, the 3D ergodicity gap is structural — without uniqueness of $\mu_\nu$, *every* statement is implicitly "for some Markov selection," and the vanishing-noise limit may depend on the choice. Second, the $L^\infty$-vorticity moment uniformly in $\nu$ is *the* hard problem, and I have given no route that bypasses E1, which is itself open. Third, the local-$\delta_K$ control in Step 4 hides the same difficulty as the deterministic conjecture: bounding local dissipation from below on $\mu_\nu$-typical sets needs either a stationary local 4/5 law or a substitute via vortex-tube geometry, coupling back to the topological-compression program in S2.1/S2.4. The program risks circularity at this junction.

**Mover says:** Despite the doubts, the SPDE entry point is *the right one*. It converts a regularity problem into a stationary-measure moment problem, where mature machinery (Hairer–Mattingly, Kuksin–Shirikyan, Flandoli–Gatarek, Da Prato–Debussche) applies. Even partial progress — Tier 2a in 2D, or Tier 2b for the coarse-grained $\bar\Phi$ — produces a publishable result and actionable evidence for or against the Lindemann conjecture. I recommend Manager M3 commission Tier 2a immediately and revisit 2b/2c after the Subramanian numerics (S3.3) and Kovács truncation lemma (S3.1) constrain $\alpha$. With more time I would refine Step 4 using Larsson's topological inputs and re-examine Markov-selection independence via Stroock–Varadhan martingale uniqueness under (A2).

---

*End of report.*
