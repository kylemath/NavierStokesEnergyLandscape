# Sub-subagent 1449-M1-S1.1 Report: Helena Voss — Gibbs-Type Lyapunov Functional for Navier–Stokes

## Abstract / Setup

Tanaka's Meeting-02 ansatz reads the Navier–Stokes vorticity landscape as a Gibbs measure: $\mathcal{L}[u]=\int|\omega|^{2}\,e^{|\omega|\delta_{K}^{2}/\alpha}\,dx$, with $\alpha$ as inverse temperature. I write $\mathcal{L}$ on the 3-torus, compute $d\mathcal{L}/dt$ along smooth NS flow, and decompose into four currents: viscous diffusion of $|\omega|^{2}$, vortex stretching, drift in the global Kolmogorov scale, and Gibbs-weight cross-terms from $\phi'$. The diffusion currents are sign-definite and *enhanced* by the Gibbs weight; the stretching current is indefinite and *equally enhanced*. The exponential weight does not by itself defeat the BKM obstacle. Two routes survive: (i) a Kovács-style truncation that exploits the Gibbs prefactor as a tail-counting device for level sets $\{s>\beta\}$ rather than a literal monotone potential; (ii) a maximum-entropy reading giving $\phi(s)=e^{s/\alpha}$ a canonical Onsager–Machlup pedigree provided the underlying rate function is linear in $s$.

---

## 1. Definitions and conventions

I work on $\mathbb{T}^{3}=(\mathbb{R}/L\mathbb{Z})^{3}$ to avoid decay subtleties at infinity; the entire calculation transposes to $\mathbb{R}^{3}$ with mild modifications when $u\in H^{s}$ for $s$ large. Let $u(x,t)$ be a smooth, divergence-free velocity solving the incompressible Navier–Stokes system

$$\partial_{t}u + (u\cdot\nabla)u = -\nabla p + \nu\Delta u,\qquad \nabla\cdot u=0,\qquad u(\cdot,0)=u_{0}\in C^{\infty}_{\mathrm{div}}(\mathbb{T}^{3}).$$

The vorticity $\omega:=\nabla\times u$ obeys

$$\partial_{t}\omega + (u\cdot\nabla)\omega = (\omega\cdot\nabla)u + \nu\Delta\omega.$$

Define the kinetic energy and enstrophy

$$\mathcal{E}(t)=\tfrac{1}{2}\int_{\mathbb{T}^{3}}|u|^{2}\,dx,\qquad \mathcal{E}_{\omega}(t)=\tfrac{1}{2}\int_{\mathbb{T}^{3}}|\omega|^{2}\,dx,$$

and the mean dissipation $\langle\epsilon\rangle(t):=\nu\,L^{-3}\int|\nabla u|^{2}\,dx=2\nu L^{-3}\mathcal{E}_{\omega}(t)$. The **global Kolmogorov scale** is

$$\delta_{K}(t):=\bigl(\nu^{3}/\langle\epsilon\rangle(t)\bigr)^{1/4}.$$

I adopt global $\delta_{K}(t)$ because (a) $\nabla\delta_{K}=0$, so integration-by-parts is clean; (b) it is the object the Vorticity Lindemann conjecture explicitly references. *Trade-off*: a local $\delta_{K}(x,t)=(\nu^{3}/\epsilon(x,t))^{1/4}$ with $\epsilon(x,t)=\nu|\nabla u(x,t)|^{2}$ is closer to the Onsager "where dissipation lives" reading, but is ill-defined on $\{\epsilon=0\}$ and produces nonlocal cross-terms (flagged in §6). A box-averaged $\delta_{K}(x,t)$ on a Kolmogorov-scale ball is a workable compromise.

The dimensionless Lindemann observable and its weight are

$$s(x,t):=|\omega(x,t)|\,\delta_{K}(t)^{2},\qquad \phi(s):=e^{s/\alpha},\qquad \phi'(s)=\phi(s)/\alpha,$$

with $\alpha>0$ carrying the dimensions of $\nu$ (i.e., $L^{2}/T$) so that $s/\alpha$ is dimensionless. The Vorticity Lindemann conjecture in this language is $\sup_{x}s\le\alpha$.

---

## 2. The functional and its Gibbs interpretation

The Tanaka ansatz is

$$\boxed{\ \mathcal{L}[u](t)\ :=\ \int_{\mathbb{T}^{3}}|\omega(x,t)|^{2}\,e^{|\omega(x,t)|\delta_{K}(t)^{2}/\alpha}\,dx\ =\ \int|\omega|^{2}\phi(s)\,dx.\ }$$

Read this as a partition-function-weighted enstrophy. Define the empirical "vorticity-occupation" measure

$$\mu_{u}(d\sigma):=\int_{\mathbb{T}^{3}}|\omega(x,t)|^{2}\,\delta\bigl(\sigma-s(x,t)\bigr)\,dx,$$

so $\mathcal{L}=\int_{0}^{\infty}e^{\sigma/\alpha}\,\mu_{u}(d\sigma)$ is the moment-generating function of $\mu_{u}$ at inverse temperature $\beta\equiv 1/\alpha$. Lindemann asserts $\mathrm{supp}\,\mu_{u}\subseteq[0,\alpha]$, giving $\mathcal{L}\le 2e\cdot\mathcal{E}_{\omega}$. Divergence of $\mathcal{L}$ at finite $\alpha$ diagnoses super-Lindemann fluctuations and (heuristically) blow-up. Onsager framing: $\mathcal{L}$ is dual-conjugate to the level-set distribution of $s$; its growth budget is fluctuation–dissipation.

---

## 3. The time-derivative budget

Differentiate. Using $\partial_{t}|\omega|^{2}=2\omega\cdot\partial_{t}\omega = -u\cdot\nabla|\omega|^{2}+2\,\omega\cdot(\omega\cdot\nabla)u+\nu\Delta|\omega|^{2}-2\nu|\nabla\omega|^{2}$ and $\partial_{t}s = \delta_{K}^{2}\,\partial_{t}|\omega|+2|\omega|\delta_{K}\dot\delta_{K}$ with $\partial_{t}|\omega|=\partial_{t}|\omega|^{2}/(2|\omega|)$,

$$\frac{d\mathcal{L}}{dt}=\int\phi(s)\,\partial_{t}|\omega|^{2}\,dx+\int|\omega|^{2}\phi'(s)\,\partial_{t}s\,dx.$$

**Advection cancels.** Combining the two advective contributions,

$$-\int\phi\,u\cdot\nabla|\omega|^{2}\,dx-\int\frac{|\omega|\phi\,\delta_{K}^{2}}{2\alpha}\,u\cdot\nabla|\omega|^{2}\,dx=-\int u\cdot\nabla\bigl(|\omega|^{2}\phi(s)\bigr)\,dx=0,$$

by $\nabla\cdot u=0$. The Gibbs weight is *transported* with the flow without producing a budget term — a small but encouraging structural fact (it is what one would want of any "local action density" along NS).

**Diffusion currents.** The Laplacian-of-$|\omega|^{2}$ contributions are integrated by parts using $\nabla\phi=(\phi/\alpha)\delta_{K}^{2}\nabla|\omega|$ and $\nabla(|\omega|\phi)=\phi[1+s/\alpha]\nabla|\omega|$. After collection,

$$\nu\int\phi\,\Delta|\omega|^{2}+\nu\int\frac{|\omega|\phi\,\delta_{K}^{2}}{2\alpha}\,\Delta|\omega|^{2}=-\frac{\nu\delta_{K}^{2}}{\alpha}\int\phi(s)\,|\omega|\,|\nabla|\omega||^{2}\,[3+s/\alpha]\,dx\le 0.$$

The pointwise strain dissipation $-2\nu|\nabla\omega|^{2}$ contributes, after collection,

$$-2\nu\int\phi|\nabla\omega|^{2}\,dx-\frac{\nu\delta_{K}^{2}}{\alpha}\int|\omega|\phi|\nabla\omega|^{2}\,dx=-\nu\int\phi(s)\,[2+s/\alpha]\,|\nabla\omega|^{2}\,dx\le 0.$$

**Vortex stretching (the bad current).** Both the bare $\partial_{t}|\omega|^{2}$ and the $\partial_{t}s$ pathway carry a stretching contribution; together,

$$\int\phi\cdot 2\,\omega\!\cdot\!(\omega\!\cdot\!\nabla)u\,dx+\int\frac{|\omega|\phi\,\delta_{K}^{2}}{\alpha}\,\omega\!\cdot\!(\omega\!\cdot\!\nabla)u\,dx=\int\phi(s)\,[2+s/\alpha]\,\omega\!\cdot\!(\omega\!\cdot\!\nabla)u\,dx.$$

**Drift in the Kolmogorov scale.** From $\partial_{t}s\supset 2|\omega|\delta_{K}\dot\delta_{K}$,

$$\int|\omega|^{2}\phi'(s)\cdot 2|\omega|\delta_{K}\dot\delta_{K}\,dx=\frac{2\dot\delta_{K}(t)}{\alpha\,\delta_{K}(t)}\int s\,|\omega|^{2}\phi(s)\,dx.$$

Assembling, the **Gibbs-Lyapunov budget** is

$$\boxed{\ \frac{d\mathcal{L}}{dt}\;=\;-\,\mathcal{D}[\phi]\;+\;\mathcal{V}[\phi]\;+\;\mathcal{T}[\phi],\ }$$

with

$$\mathcal{D}[\phi]=\frac{\nu\delta_{K}^{2}}{\alpha}\int\phi\,|\omega|\,|\nabla|\omega||^{2}\,[3+s/\alpha]\,dx+\nu\int\phi\,[2+s/\alpha]\,|\nabla\omega|^{2}\,dx\ \ge 0,$$

$$\mathcal{V}[\phi]=\int\phi\,[2+s/\alpha]\,\omega\!\cdot\!(\omega\!\cdot\!\nabla)u\,dx\ \ \text{(indefinite)},$$

$$\mathcal{T}[\phi]=\frac{2\dot\delta_{K}}{\alpha\,\delta_{K}}\int s\,|\omega|^{2}\phi\,dx\ \ (\text{sign}=\text{sign}\,\dot\delta_{K}).$$

**Sign audit.** $\mathcal{D}[\phi]$ is the *good* current, manifestly nonnegative and Gibbs-enhanced. $\mathcal{V}[\phi]$ is the *bad* current and acquires *the same* leading multiplier $(2+s/\alpha)\phi(s)$ on the integrand $\omega\cdot(\omega\cdot\nabla)u$. $\mathcal{T}[\phi]$ is good when $\dot\delta_{K}<0$ (Kolmogorov scale shrinks; dissipation rising) and bad when $\dot\delta_{K}>0$. In freely decaying NS, $\langle\epsilon\rangle$ decreases generically, so $\delta_{K}$ grows and $\mathcal{T}[\phi]\ge 0$ — an unwelcome contribution to be controlled by integrating $\dot\delta_{K}/\delta_{K}=O(1/t)$ against Gibbs-weighted enstrophy.

---

## 4. The vortex-stretching obstacle and the truncation route

The exponential weight does *not* tame vortex stretching; it amplifies it by the *same* factor $(2+s/\alpha)e^{s/\alpha}$ that amplifies strain dissipation. Bad and good are in a draw at leading order. The sub-leading contest is $|\omega\cdot(\omega\cdot\nabla)u|\le|\omega|^{2}|\nabla u|$ versus $|\nabla\omega|^{2}$. Calderón–Zygmund gives $\|\nabla u\|_{L^{p}}\lesssim\|\omega\|_{L^{p}}$ ($1<p<\infty$), so by Cauchy–Schwarz

$$|\mathcal{V}[\phi]|\lesssim\Bigl(\int\phi[2+s/\alpha]|\omega|^{4}\,dx\Bigr)^{1/2}\Bigl(\int\phi[2+s/\alpha]|\nabla u|^{2}\,dx\Bigr)^{1/2}.$$

The second factor sits inside $\mathcal{D}[\phi]$; the first — a Gibbs-weighted $L^{4}$ of vorticity — is *not* controlled by $\mathcal{L}$ itself. Direct monotonicity fails: the same wall that defeats the unweighted enstrophy bound.

**Kovács's truncation perspective rescues partial information.** Rather than proving $d\mathcal{L}/dt\le 0$, prove that $E_{\beta}(t):=\{x:s(x,t)>\beta\}$ has parabolic measure decaying exponentially:

$$\int_{0}^{T}\!\!\int_{E_{\beta}(t)}|\omega|^{2}\,dx\,dt\le C\,e^{-\beta/\alpha}\,\mathcal{E}_{\omega}(0).$$

If true, $\mathcal{L}$ is bounded *not* by monotonicity but because the tail mass at $s>\beta$ is killed faster than $e^{s/\alpha}$ blows it up — the Markov-inequality reading. The Gibbs weight is a *probe* of the tail, not a literal Lyapunov potential.

In Onsager language: $\mathcal{L}<\infty$ iff the cumulant generating function of $s$ under $\mu_{u}$ is finite at $\alpha^{-1}$, equivalently (Cramér) iff $\mu_{u}$ has rate $I(\sigma)\ge \sigma/\alpha-\log C$ for large $\sigma$. This converts Lindemann from a pointwise $L^{\infty}$ bound into a tail/large-deviation statement — strictly weaker, and (per Petrov, Meeting 02) far more tractable stochastically.

---

## 5. Maximum-entropy / Onsager–Machlup derivation of $\phi(s)=e^{s/\alpha}$

*Is the exponential weight canonical or ansatz?*

Among probability measures $\mu$ on $[0,\infty)$ with prescribed mean $\langle s\rangle_{\mu}=m$, the maximum-entropy distribution relative to a base measure $\mu_{0}$ is

$$\mu^{\star}(d\sigma)\propto e^{-\lambda \sigma}\mu_{0}(d\sigma),\qquad \lambda>0\text{ chosen so }\langle s\rangle_{\mu^{\star}}=m.$$

Reading $\mathcal{L}$ as the dual partition function with *positive* multiplier $\lambda=-1/\alpha$ — i.e., constraining the vorticity-occupation measure to have *bounded* mean $s$ — gives $d\mathcal{L}/d\mu_{0}\propto e^{s/\alpha}$. So **$\phi(s)=e^{s/\alpha}$ is canonical to the extent that the constraint we impose is a single linear bound on $\langle s\rangle$**. The Lindemann constant $\alpha$ is then exactly the Lagrange multiplier of that constraint — an inverse temperature in the Onsager sense.

Onsager–Machlup goes further. For stochastic NS $du=N(u)dt+\sqrt{2\nu}\,dW$, the Freidlin–Wentzell rate is $I[u]=\tfrac{1}{4}\int|\partial_{t}u-N(u)|^{2}_{H^{-1}}dt$. Conditional on $\{\sup_{x}s>\sigma\}$, the most-likely path has cost $I^{\ast}(\sigma)$. If $I^{\ast}$ is *linear* in $\sigma$ for $\sigma$ large, the partition function picks up $e^{\sigma/\alpha}$ with $\alpha=1/\partial_{\sigma}I^{\ast}$. Convex-superlinear $I^{\ast}$ (Gaussian) makes the ansatz too heavy; concave-sublinear makes it too light and uninformative.

So $\phi=e^{s/\alpha}$ is **canonical conditional on the Onsager–Machlup rate being asymptotically linear in $s$**. This restates Lindemann in a dual variable: large-deviation rate linear in $s$ at slope $1/\alpha$. Glass-physics readers recognize the Boltzmann–Gibbs reading of Lindemann: at melting, displacement large deviations cross from sub-exponential (caged) to exponential (free) tails. *Same critical-line phenomenology.*

Honest reading: **$\phi(s)=e^{s/\alpha}$ is a principled ansatz, not a derived form**. Its principle is "single linear constraint." A derivation from a microscopic Boltzmann equation underlying NS would be a separate major program.

---

## 6. Concrete next-step research proposals

1. **Quantitative truncation lemma.** Prove $\int_{0}^{T}\int_{E_{\beta}(t)}|\omega|^{2}\,dx\,dt\le Ce^{-\beta/\alpha}\mathcal{E}_{\omega}(0)$, identifying the energy-flux mechanism that produces $C$. *Deliverable*: a hard-analysis paper with the truncation bound, suitable for hand-off to Kovács's proof program (M3-S3.1).

2. **DNS evaluation of $\mathcal{L}$ on JHTDB.** Compute $\mathcal{L}(t)/\mathcal{E}_{\omega}(t)$ across $Re_{\lambda}\in\{100,\dots,2000\}$ and across a sweep of $\alpha\in[0.5,10]$. Test whether the ratio saturates and, if so, identify a critical $\alpha^{\ast}$ above which $\mathcal{L}<\infty$ uniformly. *Deliverable*: empirical paper, three-week turnaround on the existing Subramanian numerical pipeline (M3-S3.3).

3. **Onsager–Machlup rate for $s$ under stochastic NS.** Apply Hairer–Mattingly hypoelliptic estimates to compute the large-deviation rate $I^{\ast}(\sigma)$ of $\sup_{x}s$ under the stationary measure $\mu_{\nu}$. Verify (or refute) asymptotic linearity, fixing $\alpha$ as the slope. *Deliverable*: SPDE paper, 1–2 years; coupled to Petrov's M3-S3.2 program.

4. **Vortex-stretching cancellation criterion.** Expand $\omega\cdot(\omega\cdot\nabla)u$ in the diagonal+traceless basis of $\nabla u$ (Constantin's geometric depletion identity) and ask whether the Gibbs weight enhances depletion or destroys it. *Deliverable*: a $C^{2}$ criterion identifying flow geometries (e.g., axisymmetric tubes) for which the Gibbs-weighted stretching is signed.

5. **Local $\delta_{K}(x,t)$ version.** Re-derive the budget with $\delta_{K}(x,t)$ defined via box-averaged $\epsilon(\cdot,t)$ on a Kolmogorov-scale ball. Track which terms become genuinely nonlocal (the $\nabla\delta_{K}$ pieces) and quantify the trade-off against the global version. *Deliverable*: a precise comparison theorem, with a recommendation on which version is the right object for the proof program.

---

## 7. Novelty assessment

*Genuinely new*: the explicit Gibbs-form $\mathcal{L}$ as moment-generating function of $\mu_{u}$, and the identification that the Gibbs weight amplifies $\mathcal{V}[\phi]$ and $\mathcal{D}[\phi]$ by the *same* leading multiplier $(2+s/\alpha)\phi(s)$. Framing $1/\alpha$ as Boltzmann inverse temperature and Lindemann as linear large-deviation rate is, to my knowledge, not in standard PDE literature.

*Physics folklore*: Gibbs measures, partition functions, Lindemann criteria are textbook stat mech. Vortex peaks as Boltzmann fluctuations is in the spirit of Frisch's *Turbulence* and Eyink on stochastic Onsager.

*PDE precedents*: $|\omega|^{p}$ Lyapunov functionals (Foias–Constantin–Temam attractor theory); exponential weights on gradients in Foias–Manley–Rosa–Temam moment estimates; Tao's logarithmically improved BKM (sub-exponential weight, structurally related); De Giorgi level-set methods (Vasseur, Kang–Kim–Vasseur — the analytic ancestor of the truncation route). None uses an exponential weight in the specific Lindemann-coupled form.

*Honest claim*: a clean budget identity and a Gibbs-statistical-mechanics dictionary, not a new theorem. The dictionary is what is needed to apply glass-physics intuition rigorously to PDE technique.

---

## 8. Self-Assessment

**Craftsperson says.** The budget identity is mechanically correct; I have integrated by parts twice, verified that advection cancels by divergence-free, and produced a clean four-current decomposition. The dimensional accounting works ($\alpha$ has units of $\nu$, $s$ is dimensionless, $\mathcal{L}$ has units of $L^{3}/T^{2}$). The Onsager-style reading of the exponential weight as a linear-rate Gibbs response is a principled physical justification, not handwaving.

**Skeptic says.** The bad-good draw at leading order is real: the Gibbs weight does not buy us anything against vortex stretching that we did not already have for plain enstrophy. The advertised "Gibbs Lyapunov" is therefore misleading without the truncation rescue, which I have only sketched. The maximum-entropy derivation rests on a *single linear constraint* assumption that is itself the conjecture in disguise — I have proved no canonicity, only consistency. The drift term $\mathcal{T}[\phi]$ is uncomfortably indefinite in physically natural decaying-NS regimes. The local-$\delta_{K}$ alternative has been deferred without proof that the global choice is optimal. None of this constitutes progress on Clay; it is a reorganization of existing obstacles in Gibbs-theoretic clothing.

**Mover says.** The reorganization is itself the deliverable: it gives Kovács, Petrov, and Whitfield (M3) a precise object to attack — the moment-generating function $\mathcal{L}$ and its exponential tail — and gives Subramanian an unambiguous numerical diagnostic. The Onsager–Machlup interpretation is the right physical bridge to launch the stochastic program (S3.2). I am shipping the budget identity, the truncation reframing, and the Lagrange-multiplier reading of $\alpha$. With more time I would push proposal (4) — the Constantin geometric-depletion analysis under the Gibbs weight — because that is where I suspect the actual cancellation lives. Flagged, queued, advancing.
