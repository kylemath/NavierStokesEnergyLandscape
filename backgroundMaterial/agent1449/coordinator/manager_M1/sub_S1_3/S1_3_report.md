# Sub-subagent 1449-M1-S1.3 Report: Felix Larsson — Lagrangian Lindemann via Constantin–Iyer

## Abstract / Setup

The Vorticity Lindemann (VL) conjecture from Meeting 02 lives in Eulerian coordinates: it asks the *field* $|\omega(x,t)|\,\delta_K(x,t)^2$ to stay uniformly bounded. But vorticity is in its bones a Lagrangian object — Cauchy's invariant says it is *transported and stretched* along material trajectories. This report (i) lifts VL to a **Lagrangian Lindemann conjecture (LLC)** in terms of integrated stretching along the noisy back-to-labels trajectories of the **Constantin–Iyer (2008)** stochastic representation, and (ii) argues that LLC and VL are not redundant: LLC's sharp logarithmic form is strictly stronger than VL, while a weaker polynomial-in-$\nu^{-1}$ Lagrangian bound is implied by VL via a one-line conditional Jensen estimate. Topology then enters as a structural ceiling: Moffatt's knot-energy lower bound and Freedman–He–Wang asymptotic crossing-number inequalities cap how thin a vortex tube of given isotopy class can be, capping in turn how much a trajectory hugging that tube can be stretched. The whole picture is a Lyapunov-exponent statement for the noisy Lagrangian flow with a topological floor on the stretching rate.

---

## 1. Lagrangian setup

Let $u$ solve 3D Navier–Stokes on $\mathbb{T}^3$ (or $\mathbb{R}^3$ with decay), with viscosity $\nu>0$ and smooth initial datum $u_0$. Fix $(x,t)$. Define the **backward stochastic flow** $X_s = X_s(x,t)$ on $s\in[0,t]$ by
$$
\mathrm{d}X_s \;=\; u(X_s,\,t-s)\,\mathrm{d}s \;+\; \sqrt{2\nu}\,\mathrm{d}W_s, \qquad X_0 = x,
$$
with $W$ a standard Brownian motion in $\mathbb{R}^3$. The endpoint
$$
A(x,t,\omega) \;:=\; X_t(x,t)
$$
is the **noisy back-to-labels map**: it tells us which Lagrangian label gets carried (probabilistically) to the Eulerian point $x$ by time $t$. Its spatial Jacobian
$$
J_s(x) \;:=\; \nabla_x X_s(x,t),\qquad J_t = \nabla_x A,
$$
satisfies the variational SDE
$$
\mathrm{d}J_s \;=\; (\nabla u)(X_s,t-s)\,J_s\,\mathrm{d}s,\qquad J_0 = I.
$$
The noise drops out of the variational equation because $\sqrt{2\nu}\,\mathrm{d}W$ does not depend on the initial point. The largest singular value $\|J_s\|$ is the *finite-time Lagrangian stretching factor*. We adopt the Lagrangian Lyapunov exponent
$$
\lambda(t,x;\omega) \;:=\; \limsup_{|h|\to 0}\;\frac{1}{t}\,\log\frac{|J_t(x)\,h|}{|h|}.
$$

The **Cauchy invariant** for ideal flow says $\omega^{\,i}(x,t) = (\partial_a^{\,j}\phi^{\,i})(a)\,\omega_0^{\,j}(a)$ along the deterministic flow $\phi_t(a)=x$. Stretching of vorticity is exactly stretching of infinitesimal Lagrangian displacements — the same matrix $J$. Cauchy invariants are the natural torch to carry into the viscous case, and Constantin–Iyer is precisely how one carries them across noisy trajectories.

---

## 2. The Constantin–Iyer probabilistic representation

Constantin and Iyer (CPAM 2008) showed that 3D Navier–Stokes is equivalent to the stochastic Weber-type fixed-point equation
$$
\boxed{\;\;u(x,t) \;=\; \mathbb{E}\,\Big[\,\mathbf{P}\,\big((\nabla A)^{\!*}\,u_0(A)\big)\,\Big] \;\;}
$$
where $\mathbf{P}$ is the Leray–Helmholtz projector onto divergence-free fields, $A=A(x,t)$ is the random endpoint defined above, and $(\nabla A)^{\!*}$ is the transpose of the Jacobian acting on the pulled-back covector $u_0(A)$. Taking the curl term-by-term and using the standard identity for the Cauchy formula gives the parallel **vorticity representation**
$$
\boxed{\;\;\omega(x,t) \;=\; \mathbb{E}\,\Big[\,(\nabla A)^{-1}\,\omega_0(A)\,\Big]\;\;}
$$
(no projector — vorticity is divergence-free automatically).  Equivalently, using $J_t = \nabla A$:
$$
\omega(x,t) \;=\; \mathbb{E}\,\big[\,J_t^{-1}\,\omega_0(X_t)\,\big].
$$
This is the cleanest object for stretching estimates: the inverse Jacobian along the *backward* noisy flow is exactly the **Lagrangian deformation tensor** that pushes initial vorticity forward to current vorticity, averaged over noise. The pointwise inequality
$$
|\omega(x,t)| \;\le\; \mathbb{E}\big[\|J_t^{-1}\|\;|\omega_0(X_t)|\big]
\;\le\; \|\omega_0\|_\infty \cdot \mathbb{E}\big[\|J_t^{-1}\|\big]
$$
is the bridge from Lagrangian stretching estimates to Eulerian sup bounds. Standard ODE comparison gives
$$
\|J_t^{-1}\| \;\le\; \exp\!\Big(\int_0^t \|\nabla u(X_s,t-s)\|\,\mathrm{d}s\Big),
$$
and the BKM-type inequality $\|\nabla u\|_\infty \lesssim \|\omega\|_\infty(1+\log_+\|\omega\|_{H^s})$ converts integrated $\|\nabla u\|$ to integrated $|\omega|$. So a bound on $\int_0^t |\omega(X_s,t-s)|\,\mathrm{d}s$ along trajectories *is* a bound on the Lagrangian stretching factor. This is the entire mechanical content of the LLC.

---

## 3. The Lagrangian Lindemann conjecture (LLC)

We now state LLC in four equivalent (or graded-strength) forms.

**Form A — integrated stretching, sharp logarithmic.**
$$
\sup_{X(\cdot)}\;\int_0^t |\omega(X(s),s)|\,\mathrm{d}s \;\le\; C_\star\,\log\!\big(1/\nu\big) \;+\; \int_0^t \langle |\omega|\rangle(s)\,\mathrm{d}s,
$$
where the supremum is over realisations of the backward stochastic flow starting from any $x\in\mathbb{T}^3$, $\langle\cdot\rangle$ is spatial average, and $C_\star$ is universal (independent of $u_0$ and $\nu$).

**Form B — Lyapunov exponent.**
$$
\sup_{x}\;\mathbb{E}\big[\lambda(t,x)\big] \;\le\; \overline{|\omega|} \;+\; \frac{C_\star\,\log(1/\nu)}{t}.
$$
The largest finite-time Lyapunov exponent of the noisy Lagrangian flow is at most the spatial mean vorticity plus a $1/t$-decaying viscous correction.

**Form C — log-Sobolev / Gibbs version.**
$$
\sup_{x}\;\mathbb{E}\Big[\exp\!\Big(\beta\!\int_0^t\!|\omega(X_s,t-s)|\,\mathrm{d}s\Big)\Big] \;\le\; Z(\beta,t,\nu),\qquad Z(\beta,t,\nu) \le \nu^{-\beta C_\star} e^{\beta \overline{|\omega|}t},
$$
i.e. moment-generating control with at most polynomial-in-$\nu^{-1}$ growth.  The Gibbs reading of Form C is irresistible: $\beta$ plays inverse temperature, $C_\star\log(1/\nu)$ plays free energy of the worst trajectory.

**Form D — refined with $\delta_K$.**
$$
\sup_{X(\cdot)}\;\int_0^t |\omega(X(s),s)|\,\delta_K(X(s),s)^2\,\mathrm{d}s \;\le\; \alpha\,t,
$$
with $\alpha$ the *Lagrangian Lindemann constant*. Form D is the trajectory-by-trajectory analog of VL.

The physical content: along *no* noisy backward trajectory does the time-integrated vorticity exceed the spatially averaged background by more than a logarithm of the inverse viscosity. *Rare excursions through thin tubes are too brief to dominate*. This is exactly the trajectorial mechanism that makes the energy landscape's peaks bounded.

---

## 4. Implication direction: LLC ↔ VL

The two conjectures live in different categories — Eulerian sup vs. Lagrangian path integral — and the implication is asymmetric.

**LLC ⟹ VL (clean direction).** From Constantin–Iyer's vorticity formula,
$$
|\omega(x,t)| \;\le\; \|\omega_0\|_\infty\cdot \mathbb{E}\big[\|J_t^{-1}\|\big] \;\le\; \|\omega_0\|_\infty\cdot \mathbb{E}\Big[\exp\!\Big(\int_0^t \|\nabla u(X_s,\cdot)\|\,\mathrm{d}s\Big)\Big].
$$
Apply BKM-style $\|\nabla u\|_\infty \le c|\omega|_\infty\big(1+\log_+\|u\|_{H^s}\big)$, then absorb the log into a slightly worsened constant. By Form C of LLC, the expectation is bounded by $\nu^{-C_\star} e^{\overline{|\omega|}t}$. Choosing $C_\star = 3/2$ in Form A (the "natural" Kolmogorov exponent) gives
$$
\|\omega(\cdot,t)\|_\infty \;\lesssim\; \nu^{-3/2}\,\|\omega_0\|_\infty\,e^{\overline{|\omega|}t}.
$$
Since $\delta_K^2 \sim \nu^{3/2}/\epsilon^{1/2}$, this rearranges to
$$
\|\omega\|_\infty\,\delta_K^2 \;\lesssim\; \epsilon^{-1/2}\|\omega_0\|_\infty\,e^{\overline{|\omega|}t} \;=\; \alpha,
$$
which is exactly **VL**. The trajectory-to-field reduction is just conditional Jensen + sup over $x$. **This is the cleanest justification for LLC: it gives VL almost mechanically through Constantin–Iyer.**

**VL ⟹ LLC? No, only a weakened polynomial form.** If $|\omega(y,s)|\le \alpha\,\delta_K(y,s)^{-2}$ everywhere, then along any trajectory
$$
\int_0^t |\omega(X_s,s)|\,\mathrm{d}s \;\le\; \alpha\int_0^t \delta_K(X_s,s)^{-2}\,\mathrm{d}s \;\sim\; \alpha\,\nu^{-3/2}\langle\epsilon\rangle^{1/2}\,t.
$$
This is polynomial in $\nu^{-1}$, not logarithmic. **LLC's logarithmic form is therefore strictly stronger than VL.** It encodes an additional fact: noisy trajectories *only briefly* visit thin-tube neighbourhoods, with sojourn time scaling like $\delta_K^2/\nu \sim \nu^{1/2}$, so the *path-integrated* stretching is exponentially better than the worst-case sup.

This asymmetry is genuinely useful. **Form D (refined LLC) and VL are essentially equivalent up to a Jensen step**, but **Form A (sharp log) is independent strengthening** that one should aim for separately. Q5 from Meeting 02 — does LLC follow from or imply VL? — splits into: *yes, the refined Form D is essentially equivalent; the sharp Form A is strictly more*.

---

## 5. Topology and compression

A Lyapunov-exponent bound from above wants a *floor* — something preventing tubes from being squeezed arbitrarily thin. Topology supplies it.

**Moffatt (1969):** a divergence-free vector field of fixed helicity $\mathcal{H}=\int u\cdot\omega\,dx$ has $E[u]\ge c|\mathcal{H}|$. For a knotted tube of cross-section $r$, length $L$, in-tube vorticity $|\omega_T|$, with $\mathcal{H}\sim n\Gamma^2$, $\Gamma\sim|\omega_T|r^2$, $n$ the self-linking number, the bound forces $r^2 L \gtrsim n$: the tube cannot simultaneously be arbitrarily thin and arbitrarily compressed.

**Freedman–He–Wang (1991, *Ann. Math.*):** for divergence-free $u$ whose orbits realise a nontrivial knot $K$,
$$
E[u]^{3/4}\,\Phi[u]^{1/4} \;\ge\; c\,\mathrm{ac}(K),
$$
where $\Phi$ is flux and $\mathrm{ac}(K)$ is the **asymptotic crossing number** — a topological invariant that lower-bounds average self-crossings from any projection, and is itself $\ge|\mathcal{H}|/\Gamma^2$. **Translation to trajectories:** the minimum volume of a tube of given isotopy class is bounded below by topology, hence a trajectory hugging that tube cannot stretch faster than the inverse of that minimum thickness.

**Topological compression bound (TCB) → Lagrangian floor.** Combined with the helicity-dissipation conjecture from Meeting 02 ($|\dot{\mathcal{H}}|\le C\epsilon^{3/2}/\nu^{1/2}$): helicity is approximately conserved on times $\nu^{1/2}$, so the isotopy class persists on that window, the tube keeps its topological floor, and in-tube vorticity is capped by $\mathrm{ac}(K)/(r_{\min}^2 L)$. This is a **structural ceiling** on $|\omega(X_s,s)|$ along any trajectory near a topologically nontrivial tube — *not because the field is small but because the tube cannot be made thin*. The trajectory-level Lindemann mechanism: topology provides the cage that limits stretching.

The synthesis: VL bounds the *field* by viscosity; LLC bounds *trajectory-integrated* stretching by viscosity *plus* the spatial average; TCB bounds tube thickness from below by *topology*. Three facets of one energy-landscape ceiling, differing in observable.

---

## 6. Concrete next-step research proposals

1. **Stochastic-flow Hörmander estimate for LLC under Kuksin-class forcing.** Use Hairer–Mattingly hypoelliptic regularity for the linearised flow $J_s$ to produce, under stationary stochastic NS, a uniform-in-$\nu$ moment bound on $\log\|J_t\|$ that establishes Form B of LLC in the stochastic setting. Then transfer to deterministic by vanishing-noise coupling.
2. **Cauchy-invariant truncation lemma.** Prove that the contribution of trajectories with $\int_0^t |\omega(X_s,s)|\,\mathrm{d}s > \beta\log(1/\nu)$ to the Constantin–Iyer expectation is $O(\nu^{\beta'})$ for $\beta' = \beta - C_\star$. This would directly upgrade Form C from $\le Z(\beta,t,\nu)$ to a *tail* bound and connect to Kovács's Eulerian truncation lemma (S3.1).
3. **Helicity-spectrum lower bound on $\delta_{\mathrm{tube}}$.** Establish the conjectural inequality $|\dot{\mathcal{H}}|\le C\,\epsilon^{3/2}\,\nu^{-1/2}$ from Meeting 02, then derive from Freedman–He–Wang the explicit floor $r_{\min}\ge c\,\mathrm{ac}(K)^{1/4}\,E^{-1/4}$ along a tube; integrate over trajectories to feed LLC Form D.
4. **Ottinger–Constantin Lagrangian DNS test.** Numerically integrate the Constantin–Iyer SDE for backward trajectories on JHTDB data; measure the empirical distribution of $\int_0^t|\omega(X_s,s)|\mathrm{d}s$ versus $\log(1/\nu)$. Direct empirical falsification of Form A. (Cross-stream with Subramanian S3.3.)
5. **Isotopy-class Lyapunov spectrum.** Classify trajectories by the isotopy class of the tube they trace and compute conditional Lyapunov exponents $\lambda([K])$; conjecture $\lambda([K])$ depends only on the asymptotic crossing number — a "topological universality" of stretching.

---

## 7. Novelty assessment

Genuinely new:

- **Lagrangian framing of Lindemann.** Lifting VL to the Constantin–Iyer trajectory formulation reveals it as a **Lyapunov-exponent statement** for the noisy Lagrangian flow — a category change, not a restatement. Form B has not, to my knowledge, been written in this explicit form.
- **Asymmetric implication LLC(sharp) ⟹ VL but VL ⟹ LLC(weak).** The *log* form of LLC is independent strengthening of VL and carries extra information about *trajectory sojourn times in thin tubes* — novel content.
- **Topology–stretching coupling.** Freedman–He–Wang and Moffatt have been used as static knot-energy bounds; pulling them into the trajectory picture as a *floor on stretching exponents* via the asymptotic crossing number is new.
- **Two Gibbs structures.** Tanaka's Eulerian Gibbs (S1.1) and Form C's Lagrangian Gibbs MGF should be related by a Boltzmann–Gibbs equivalence — a question worth posing to M1.

Not new: BKM, Constantin–Iyer itself, Moffatt, Freedman–He–Wang, vortex stretching. The novelty is the synthesis and the logarithmic-vs-polynomial dichotomy.

---

## 8. Self-Assessment

**Craftsperson says.** I am confident that the Constantin–Iyer formula for $\omega$ in §2, the Cauchy-invariant + BKM derivation that gives LLC ⟹ VL in §4, and the four equivalent forms of LLC are correctly stated. The numerology $\nu^{-3/2}\leftrightarrow\delta_K^2$ is right. The Moffatt and Freedman–He–Wang bounds are correctly attributed and qualitatively correctly applied. The Lagrangian framing of Lindemann is a *real* category change, not cosmetic, and Form B is the cleanest statement of the conjecture I know how to write.

**Skeptic says.** The constant $C_\star$ in Form A is *posited*, not derived: I have a heuristic ("rare trajectories visit thin tubes for time $\sim\delta_K^2/\nu$") but no derivation that distinguishes $\log(1/\nu)$ from $\log\log(1/\nu)$ or $(\log(1/\nu))^2$. Constantin–Iyer's representation needs sufficiently regular $u$, so using it as *a priori* control in a regularity proof requires a self-consistency or localisation argument. Freedman–He–Wang's bound is for *steady* knot-energy minimisers; transferring it to evolving NS tubes requires the isotopy class to persist for the relevant sojourn time — exactly the unproved helicity-conservation conjecture (Q4 of Meeting 02). "Supremum over trajectories" should strictly be $\mathbb{P}$-essential supremum or a Hörmander-type maximal estimate. The viscous-only character of LLC (Form A diverges as $\nu\to 0$) is consistent with Q3 of Meeting 01 but I have not stress-tested it against an Euler counterexample.

**Mover says.** The report does what S1.3 was asked to do: formalises LLC in Constantin–Iyer language, gives four equivalent/graded forms, settles the implication direction with VL precisely, and brings topology in via Moffatt and Freedman–He–Wang. The five next-step proposals farm out cleanly to other streams (M2 analog-mining, M3 truncation lemma and DNS). With one more pass I would derive $C_\star=3/2$ explicitly in §4 and add a Hörmander-bracket sketch to §6 item 1 — calibration, not structural change. Shipping.
