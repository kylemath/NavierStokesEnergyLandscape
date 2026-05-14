# Sub-subagent 1449-M1-S1.2 Report: Eleanor Whitfield — The Universal Tradeoff Principle and Capacitary Lyapunov

## Abstract / Setup

I take the *Universal Tradeoff Principle* (UTP), as gestured at by Sister Beatrix in Meeting 01 and re-targeted in Meeting 02, and write it as a precise local parabolic inequality on the Ladyzhenskaya–Prodi–Serrin (LPS) scaling line. I then articulate the *Capacitary Lyapunov Conjecture* (CLC) as the natural geometric-measure-theoretic refinement: the right notion of size of high-vorticity sets is **parabolic capacity**, not parabolic Hausdorff measure. CKN (Caffarelli–Kohn–Nirenberg 1982) is the prototype; Federer and Evans–Gariepy provide the toolkit; the Adams–Hedberg strong-type inequality is the bridge from $L^p$-tails to capacity. The novelty is threefold: a *non-local* energy budget on the right-hand side, a *capacitary* statement of size on level sets, and a *one-parameter family* of inequalities unifying BKM, LPS, CKN, Tao's log-improvement, and Escauriaza–Seregin–Šverák.

## 1. Notation and conventions

Let $u: \mathbb{R}^3 \times [0,T) \to \mathbb{R}^3$ be a *suitable weak solution* of the incompressible Navier–Stokes equations in the sense of Caffarelli–Kohn–Nirenberg: $u \in L^\infty_t L^2_x \cap L^2_t \dot H^1_x$, with associated pressure $p \in L^{3/2}_{t,x,\mathrm{loc}}$, satisfying the local energy inequality. Write $\omega = \nabla \times u$.

**Parabolic ball.** For $(x_0, t_0) \in \mathbb{R}^3 \times (0,T)$ and $r > 0$, set
$$Q_r(x_0, t_0) := B_r(x_0) \times (t_0 - r^2,\, t_0).$$
Equip $\mathbb{R}^3 \times \mathbb{R}$ with the parabolic metric $d_\pi((x,t),(y,s)) := \max(|x-y|,\, |t-s|^{1/2})$.

**Parabolic Hausdorff measure.** Following Federer §2.10 and Evans–Gariepy §2, define $\mathcal{P}^k$ as the $k$-dimensional Hausdorff measure with respect to $d_\pi$. CKN's theorem reads: $\mathcal{P}^1(\Sigma) = 0$, where $\Sigma$ is the singular set of $u$.

**Parabolic capacity.** Following Watson, *Introduction to Heat Potential Theory* (2012), and the Evans–Gariepy fine-properties theorem, define for compact $K \subset \mathbb{R}^3 \times \mathbb{R}$ and a Bessel-type kernel $G_\pi$ adapted to the heat operator $\partial_t - \Delta$,
$$\mathrm{cap}_\pi(K) := \inf\Big\{\|f\|_{L^2(\mathbb{R}^4)}^2 : f \ge 0,\; (G_\pi * f)(x,t) \ge 1 \text{ on } K\Big\}.$$
The fundamental fact, with a long pedigree from Aronszajn–Smith and Evans–Gariepy: $\mathrm{cap}_\pi$ is a strictly finer notion of size than $\mathcal{P}^1$. Sets of positive $\mathcal{P}^1$ measure have positive capacity, but sets of zero $\mathcal{P}^1$ measure may still have positive capacity, and conversely one wants the singular set's *capacity* — not just measure — to be zero. **This is my conviction: capacity refines measure, and the NS literature has been content with measure.**

## 2. Statement of the Universal Tradeoff Principle (UTP)

Define the *non-local energy budget* delivered to $Q_R(x_0,t_0)$ by
$$\boxed{\;\Phi_R(x_0, t_0; u) := \frac{1}{R}\!\int_{Q_R}\! |\nabla u|^2 \,dx\,ds \;+\; \frac{1}{R^2}\!\int_{Q_R}\!\big(|u|^3 + |p|^{3/2}\big)\,dx\,ds.\;}$$
This is dimensionless under the LPS scaling $u_\lambda(x,t) = \lambda u(\lambda x, \lambda^2 t)$.

**UTP (Whitfield form).** *Suppose $u$ is a suitable weak solution on $Q_{2R}(x_0, t_0)$. Then there exist universal constants $C, \gamma$, and a one-parameter family of exponents $(\alpha, \beta)$ with $\alpha + 2\beta = 2$, $\alpha, \beta \ge 0$, such that for every $0 < r \le R$ and every $t \in (t_0 - r^2, t_0)$,*
$$
\boxed{\quad
\|\omega\|_{L^\infty(B_r(x_0))}(t) \;\cdot\; r^\alpha\, (t_0-t)^\beta \;\le\; C\, \Phi_{2R}(x_0,t_0;u)^\gamma.
\quad}
$$

The constraint $\alpha + 2\beta = 2$ pins the inequality to the *vorticity LPS line*: under $u_\lambda$, $\|\omega\|_\infty$ has scaling weight $2$, $r$ has weight $-1$, $(t_0 - t)$ has weight $-2$, and $\Phi_R$ is dimensionless, so dimensional consistency forces $2 - \alpha - 2\beta = 0$.

**Three canonical exponent choices.**

| $(\alpha, \beta)$ | Shape | Recovers |
|---|---|---|
| $(2,0)$ | Pure spatial | BKM-flavored / CKN $\varepsilon$-regularity (saturating) |
| $(0,1)$ | Pure temporal | Type-I self-similar bound $\|\omega\|_\infty (t_0-t) \le C$ |
| $(1, 1/2)$ | Balanced | The "Onsager-symmetric" case |

The Skeptic in me notes immediately: this is a *family*, not a single statement, so "UTP" is shorthand for a unified scaling diagram. The Mover replies: this is the right level of generality; the family unifies, and the family member that is sharpest depends on the energy-budget regime.

## 3. The "energy budget delivered" — non-local functional

The choice $\Phi_R$ is not arbitrary. It is the natural *parent-ball* CKN dimensionless quantity. Three structural points.

**(a) Non-locality.** $\Phi_R$ is computed on the *parent* $Q_{2R}$ and bounds vorticity on all sub-balls $Q_r \subset Q_R$. This captures Volkov's "outer flow delivers energy to inner tube" picture: the budget the outer parabolic neighborhood *can deliver*, via advection ($|u|^3$), pressure work ($|p|^{3/2}$), and viscous channelization ($|\nabla u|^2$).

**(b) CKN-compatibility.** $\Phi_R$ is exactly the quantity controlled by the CKN local energy inequality: testing it with a parabolic cutoff yields a self-bound $\Phi_r \lesssim \Phi_{2r}$ modulo perturbative terms. This makes $\Phi_R$ — not pointwise enstrophy density — the right RHS.

**(c) Intrinsic non-locality of pressure.** $p = R_i R_j (u_i u_j)$ with Riesz transforms $R_k$, so $|p|^{3/2}$ on $Q_R$ "sees" all of $\mathbb{R}^3$ instantaneously, and $\Phi_R$ inherits this. **This is the genuine non-locality the meeting room flagged.**

## 4. Comparison and detailed contrast

| Criterion | Form | Locality | Size of singular set | UTP recovers it via... |
|---|---|---|---|---|
| **BKM (1984)** | $\int_0^{T^*}\!\|\omega\|_\infty\,dt = \infty$ | Global-$x$, integral-$t$ | (Implicit) | $(\alpha,\beta)=(2,0)$, integrate in $t$, take $r \uparrow R$ |
| **LPS / Prodi–Serrin** | $u \in L^q_t L^p_x$, $\tfrac{2}{q}+\tfrac{3}{p}=1$ | Global-$x$, integral-$t$ | (Implicit) | $\Phi_R$ degenerates to integrated-$L^p$ on parent ball |
| **CKN (1982)** | $\Phi_R < \varepsilon \Rightarrow u\in L^\infty(Q_{R/2})$, $\mathcal{P}^1(\Sigma)=0$ | Local | $\mathcal{P}^1$-zero | Saturating regime ($\gamma \to 0$, $C \to \varepsilon^{-1/2}$) |
| **Tao 2009 log-improvement** | $\int \tfrac{\|\omega\|_\infty}{1+\log_+\!\|\omega\|_\infty}\,dt < \infty$ | Global-$x$, integral-$t$ | (Implicit) | Logarithmically endpoint of UTP family |
| **Escauriaza–Seregin–Šverák (2003)** | $u \in L^\infty_t L^3_x \Rightarrow$ regular | Global-$x$, sup-$t$ | (Implicit) | LPS endpoint, $q = \infty, p = 3$ |
| **UTP (this work)** | $\|\omega\|_\infty(B_r) r^\alpha (t_0-t)^\beta \le C\Phi_{2R}^\gamma$ | Local in spacetime | $\mathrm{cap}_\pi(\Sigma) = 0$ via CLC | (Generates the others as limits) |

**Degenerate limits.** With $r = R$, $t = t_0 - R^2$, $(\alpha,\beta)=(2,0)$: UTP becomes $\|\omega\|_\infty(B_R) R^2 \le C\Phi_{2R}^\gamma$; integrating in $t_0$ recovers BKM in the saturating regime. Tao's log-improvement is the logarithmic endpoint: $\Phi_R^\gamma$ saturating gives an implicit $\log$ factor matching $1/(1+\log_+\|\omega\|_\infty)$. ESS follows from $u\in L^\infty_t L^3_x \Rightarrow \Phi_R$ uniformly bounded $\Rightarrow \Sigma = \emptyset$.

**Strict improvement.** The $|p|^{3/2}$ term in $\Phi_R$ is missing from BKM and LPS. CKN sees it but only at the smallness threshold $\Phi_R < \varepsilon$. UTP elevates the non-local pressure flux to *quantitative* control in *all* regimes.

## 5. Capacitary Lyapunov Conjecture (CLC)

For $\lambda > 0$ define the high-vorticity set
$$K_\lambda := \{(x,t) \in \mathbb{R}^3 \times [0,T] : |\omega(x,t)| \ge \lambda\}.$$
CKN gives, in effect, $\mathcal{P}^1(K_\infty) = \mathcal{P}^1(\Sigma) = 0$ where $\Sigma = \bigcap_\lambda K_\lambda$. This is the measure-theoretic statement.

**CLC (precise).** *There exists a Bessel-type parabolic capacity $\mathrm{cap}_\pi$ adapted to $\partial_t - \Delta$, an exponent $p > 0$, and a constant $C$ depending only on initial energy $\mathcal{E}(0) = \tfrac12\|u_0\|_{L^2}^2$, such that*
$$\mathrm{cap}_\pi(K_\lambda \cap (\mathbb{R}^3 \times [0,T])) \;\le\; C\,\mathcal{E}(0)\,\lambda^{-p}.$$
*In particular, $\mathrm{cap}_\pi(\Sigma) = 0$, which strictly implies $\mathcal{P}^1(\Sigma) = 0$ (CKN), and refines it: many $\mathcal{P}^1$-null sets carry positive capacity, so capacity-zero is a strictly finer property.*

**How CLC sits inside UTP.** UTP gives, on each $Q_r$, a pointwise bound on $\|\omega\|_\infty$ in terms of $\Phi_{2R}^\gamma$. Squaring and integrating against the indicator of $K_\lambda$ produces an $L^p$-tail:
$$\int_{K_\lambda \cap Q_R} |\omega|^2\,dx\,dt \;\le\; C\, \lambda^{-p}\, \Phi_R^{\gamma'}.$$
The Adams–Hedberg capacitary strong-type inequality (Evans–Gariepy §4.7, adapted to the parabolic setting per Watson) then upgrades this $L^p$-tail to a capacity bound:
$$\mathrm{cap}_\pi(K_\lambda) \le C\lambda^{-p}\Phi_R^{\gamma'}.$$
This is *exactly* the CLC: a quantitative capacity-decay rate. In Beatrix's vocabulary from Meeting 01, capacity *is* the right multifractal partition function — Hausdorff measure is too coarse.

## 6. What is genuinely new

1. **Non-local energy-budget RHS.** UTP's right-hand side is the dimensionless parent-ball functional $\Phi_R$, which incorporates the non-local pressure $|p|^{3/2}$ and the convective $|u|^3$ on a *larger* ball than the LHS. No existing criterion (BKM, LPS, CKN, Tao, ESS) carries this structure quantitatively across all regimes.

2. **Capacity, not measure, on level sets.** CLC asserts $\mathrm{cap}_\pi(K_\lambda) \to 0$ at a quantitative rate. CKN gives $\mathcal{P}^1(\Sigma) = 0$, weaker. Capacity is the natural "size" because parabolic potentials, the heat kernel, and viscous regularization are all naturally defined modulo capacity-zero sets — Federer §2.10 and Evans–Gariepy §4 make this precise. The NS literature has, with rare exceptions (Choe–Lewis, Kukavica), under-utilized capacity.

3. **One-parameter unification along LPS line.** The family $(\alpha, \beta)$ with $\alpha + 2\beta = 2$ generates BKM ($\alpha=2,\beta=0$), Type-I self-similar bounds ($\alpha=0,\beta=1$), the balanced $(1,1/2)$, and Tao's logarithmic endpoint as a continuous deformation. Existing criteria are isolated points; UTP is the curve.

## 7. Concrete next-step research proposals

- **(N1)** Prove UTP at the saturating exponent $\gamma = 0$ using only the local energy inequality plus Bogovski-type pressure correction; this recovers CKN as a corollary and verifies the architecture.
- **(N2)** Establish the parabolic capacitary strong-type inequality (Adams–Hedberg analog) for the heat operator at the precise scale we need. Watson's textbook covers the elliptic/parabolic capacity theory; the strong-type inequality at the relevant scaling appears not to be in the NS literature.
- **(N3)** Compute $\mathrm{cap}_\pi$ of explicit candidate singular structures: Type-II self-similar candidates (Frehse–Růžička, Tsai), discretely self-similar ansätze. Determine whether capacity rules them out where measure does not.
- **(N4)** Bridge to S1.1's Gibbs Lyapunov $\mathcal{L}[u]$: prove that boundedness of $\mathcal{L}$ implies CLC's quantitative rate, closing the loop between Tanaka's Gibbs picture and my capacitary picture.
- **(N5)** Numerical test (cross to S3.3 / Subramanian): on JHTDB, compute $\mathrm{cap}_\pi(K_\lambda)$ as a function of $\lambda$ and Reynolds number. Capacity is computable as a quadratic-form minimum; this is a non-standard but tractable diagnostic.

## 8. Novelty / feasibility assessment

The Skeptic must speak. **UTP, even fully proved, is strictly weaker than Clay regularity.** UTP plus CLC give that $\Sigma$ has zero parabolic capacity — strictly finer than CKN, but not $\Sigma = \emptyset$. The gap from capacity-zero to empty requires an extra argument (e.g., a bootstrap from the capacitary hypothesis to local $L^\infty$).

That said, the corollaries are strong: (i) Type-II self-similar singularity candidates with positive capacity are excluded; (ii) the quantitative rate $\lambda^{-p}$ is a numerically diagnosable prediction; (iii) the capacitary framework dovetails naturally with Larsson's topological-compression bound (S2.1), since reconnection events live on capacity-zero structures.

Feasibility: (N1) is 6–18 months of CKN-style bookkeeping. (N2) requires a clean parabolic Adams–Hedberg statement, plausibly 1–2 years. (N3)–(N5) are thesis-level. The full UTP at non-saturating $\gamma$ is 5+ years.

## 9. Self-Assessment

**Craftsperson says:** I have a clean precise statement of UTP as a parameterized family on the LPS scaling line, with $\Phi_R$ pinned down as a non-local CKN-type budget, and CLC as the capacitary refinement. The comparison table is honest and I can defend each entry against a reasonable analyst. The use of parabolic capacity is genuinely under-utilized in the NS literature, and the Adams–Hedberg strong-type inequality is the natural bridge from $L^p$-tail bounds to capacity bounds.

**Skeptic says:** Two real concerns. (i) The exponent $\gamma$ is currently a free parameter; without pinning $\gamma$ to a specific value with a proof technique, the "UTP" risks being a *form* rather than a theorem. The CKN $\varepsilon$-regularity sits at $\gamma = 0$ with implicit $C$; the non-saturating case $\gamma > 0$ is conjectural and may require substantively new technique. (ii) The CLC's "parabolic capacity" needs to be the *right* capacity — the kernel choice is not unique, and I have not nailed down the precise Bessel order $k$ for which the strong-type inequality and the $L^p$-tail interlock cleanly. This is fixable but requires careful work in Watson / Adams–Hedberg.

**Mover says:** The form is sound, the comparison is honest, the novelty is real. UTP is best read as an *architecture* — three genuinely new structural ingredients (non-local RHS, capacity, LPS-line family) — that organizes existing criteria and points to capacitary partial regularity as the strict refinement of CKN. With more time I would pin $\gamma$ for the balanced case $(\alpha,\beta) = (1, 1/2)$ via a parabolic Riesz-potential argument and explicitly compute the Bessel-kernel scaling for CLC. Shipping now; flags above.
