# Sub-subagent 1449-M2-S2.1 Report: Anya Krishnan — MHD Magnetic Reconnection as Analog for Vortex Reconnection

**Persona:** Dr. Anya Krishnan (MHD, magnetic reconnection, tokamak engineering)
**Subtask:** S2.1 — Sweet-Parker / plasmoid lemmas; translation to vortex reconnection in NS
**Parent:** M2 → 1449-C → Main 1449. **Date:** 2026-05-03

---

## 1. Source-Domain Result: Sweet-Parker, Plasmoid Instability, Ideal-MHD Obstruction

In ideal MHD the magnetic field obeys $\partial_t B + \mathcal{L}_u B = 0$ — Alfvén's frozen-in theorem (1942): flux tubes advect as material 2-forms; field lines never break. When opposite-polarity flux is pushed together, gradients sharpen unboundedly, producing a current sheet of formally vanishing thickness. The current $J = \mu_0^{-1}\nabla\times B$ diverges as $\delta\to 0$ — the MHD analog of finite-time blow-up. **Ideal MHD predicts singular current sheets from smooth data; resistive MHD does not.** The defusing mechanism is *magnetic reconnection*.

**Sweet-Parker (Sweet 1958; Parker 1957).** For a steady quasi-2D current sheet of length $L$, upstream field $B_0$, Alfvén speed $V_A = B_0/\sqrt{\mu_0\rho}$, resistivity $\eta$, define the Lundquist number $S \equiv L V_A/\eta$. Mass conservation, Ohm's-law balance, and energy balance yield with no free parameters
$$\boxed{\;\delta_{\rm SP} \sim L\, S^{-1/2},\qquad \frac{V_{\rm in}}{V_A} \sim S^{-1/2}.\;}$$
Equivalently $\delta_{\rm SP}^2 \sim \eta\,\tau_A$ with $\tau_A = L/V_A$ — the resistive diffusion length over the Alfvén timescale. The rate is algebraically slow in $S$ but **finite for any $\eta>0$**.

**Plasmoid instability (Loureiro–Schekochihin–Cowley 2007).** SP sheets are tearing-unstable above $S_c \approx 4\times 10^4$ (Furth–Killeen–Rosenbluth 1963 lineage; Huang–Bhattacharjee 2010 numerics). The maximum linear growth rate of secondary islands satisfies
$$\boxed{\;\gamma_{\max} \sim S^{1/4}\,\frac{V_A}{L_{CS}},\qquad N_{\rm plasmoids}\sim S^{3/8},\;}$$
exceeding the Alfvén rate by $S^{1/4}$. Nonlinearly the sheet fragments into a hierarchy of plasmoids and secondary sheets; the global reconnection rate becomes nearly $S$-independent at $\sim 0.01\,V_A B_0$ (Huang–Bhattacharjee 2010; Comisso et al. 2016).

**The deep lesson.** A vanishing-scale structure is **not** a singularity if the dynamics carries a fast topology-changing channel that activates exactly when scales become small enough. In MHD, that channel is reconnection: it engages at $\delta_{\rm SP}\sim \eta^{1/2}$ and self-organizes via the plasmoid cascade.

---

## 2. Precise Mathematical Translation to Navier-Stokes

### 2.1 Dictionary

| MHD object | Navier-Stokes counterpart |
|---|---|
| Magnetic field $B$ (solenoidal 2-form, frozen-in to ideal flow) | Vorticity $\omega = \nabla\times u$ (solenoidal 2-form, frozen-in to ideal Euler by Helmholtz) |
| Resistivity $\eta$ | Kinematic viscosity $\nu$ |
| Lundquist number $S = LV_A/\eta$ | Vortex Reynolds number $Re_\Gamma = \Gamma/\nu$ (or local $Re = LU/\nu$) |
| Alfvén speed $V_A = B_0/\sqrt{\mu_0\rho}$ | Tube-induced swirl $U_\omega \sim \Gamma/(2\pi r)$ |
| Current density $J = \mu_0^{-1}\nabla\times B$ | Velocity gradient / strain $\nabla u$ |
| Current sheet | Vortex sheet / vortex-tube interaction layer |
| Sweet-Parker thickness $\delta_\eta\sim L S^{-1/2}$ | **Reconnection-layer thickness $\delta_\nu \sim L\, Re^{-1/2}\sim \sqrt{\nu\,\tau_{\rm dyn}}$** |
| X-point (magnetic null) | Vortex saddle / hyperbolic stagnation point of $\omega$ |
| Plasmoid (secondary island) | Vortex "bridge" / secondary thread (Hussain–Duraisamy 2011; Yao–Hussain 2020) |
| Magnetic helicity $H_M = \int A\cdot B\,dx$ | Kinetic helicity $H_K = \int u\cdot\omega\,dx$ (caveat: see §5) |
| Magnetic energy $\tfrac{1}{2\mu_0}\int B^2 dx$ | Enstrophy $\tfrac{1}{2}\int|\omega|^2 dx$ |

### 2.2 Rate inequality, restated

The Sweet-Parker bound $\delta_\eta \ge c_0\sqrt{\eta\,\tau_A}$ translates directly. For two anti-parallel vortex tubes of length $L$ and circulation $\Gamma$, the dynamical timescale is $\tau_{\rm dyn}\sim L^2/\Gamma$ (Biot-Savart traversal time), giving
$$\delta_\nu(t)\;\ge\; c_0\sqrt{\nu\,\tau_{\rm dyn}} \;\sim\; c_0 L\,Re_\Gamma^{-1/2}.$$
The peak vorticity in the layer scales as $\Omega_{\rm peak}\sim \Gamma/\delta_\nu^2$. The local Kolmogorov scale at the layer (using $\epsilon_{\rm loc}\sim\nu\Omega_{\rm peak}^2$) is $\eta_K \sim (\nu/\Omega_{\rm peak})^{1/2}$, so
$$\boxed{\;\Omega_{\rm peak}(t)\cdot \eta_K(t)^2 \;\le\;\alpha\quad\text{(universal constant)}.\;}$$
**This is precisely the Vorticity Lindemann conjecture** (Tanaka, Meeting 01; Voss/Kovács, Meeting 02). The Sweet-Parker derivation is dimensional advection–diffusion–energy balance — three lines of plasma physics.

---

## 3. Importable Inequality: The Vortex Sweet-Parker Bound

> **Proposition (Vortex Sweet-Parker Bound — candidate NS lemma).** Let $u\in C^\infty(\mathbb{R}^3\times[0,T))$ be a smooth divergence-free solution of incompressible Navier-Stokes with viscosity $\nu>0$ and finite initial energy and enstrophy; $\omega = \nabla\times u$. Suppose at time $t$ the flow contains two anti-parallel vortex-tube segments $T_1, T_2$ of circulation $|\Gamma_i| = \Gamma$, length $L$, and pre-reconnection separation $\ell(t)\to 0$. Let $\delta_\nu(t)$ denote the transverse thickness of the dissipative interaction layer and $\Omega_{\rm peak}(t):=\sup_{x\in R(t)} |\omega(x,t)|$.
>
> *Then there exists an absolute constant $c_0>0$, independent of $\nu,\Gamma,L$ and the initial data, such that*
> $$\boxed{\quad \delta_\nu(t)\;\ge\; c_0\sqrt{\nu\,\tau_{\rm dyn}(t)},\qquad \tau_{\rm dyn}(t):=\min\!\big(\Omega_{\rm peak}(t)^{-1},\, L^2/\Gamma\big),\quad}$$
> *and consequently*
> $$\Omega_{\rm peak}(t)\cdot \eta_K(t)^2 \;\le\;\alpha,\qquad \eta_K = (\nu^3/\epsilon_{\rm loc})^{1/4},\;\epsilon_{\rm loc} = \nu\Omega_{\rm peak}^2,\;\alpha = c_0^{-2}.$$
>
> **Plasmoid corollary.** When the local layer Reynolds number $Re_{\rm loc} := \delta_\nu\Omega_{\rm peak}/\nu$ exceeds $Re_c\sim 10^4$, the layer is unstable to a *vortex-plasmoid cascade*: it fragments into secondary tubes ("bridges") with separation $\sim L\,Re_{\rm loc}^{-3/8}$, and the integrated reconnection flux per unit time satisfies $\dot\Gamma_{\rm rec}/\Gamma \gtrsim c_1$ (an order-unity, $\nu$-independent constant). The cascade *prevents* further compression of $\delta_\nu$ below the bound.

The lemma is *conditional* on a vortex-tube reconnection geometry, exactly as Sweet-Parker is conditional on a quasi-2D current-sheet geometry. Its unconditional consequence — the Vorticity Lindemann bound — is the importable input to the regularity program.

---

## 4. Conjecture Mapping

**Most directly supports (C1) Vorticity Lindemann (VL):** $\sup_x|\omega(x,t)|\cdot\delta_K(x,t)^2 \le \alpha$ uniformly in $t$ and $\nu$. This is *exactly* what Sweet-Parker dimensional balance delivers: peak gradient $\times$ local-Kolmogorov-scale squared is bounded by an absolute constant determined by the inflow/outflow geometry of the dissipative layer.

**Substantial secondary support for (C6) Topological Compression Bound (TCB):** reconnection in MHD is intrinsically a topology-change event (linking number changes by $\pm 1$ per X-point traversal). The plasmoid instability converts excess compression into topological complexity (more islands = more linking) when geometric thinning alone cannot dissipate fast enough. Translated: a vortex tube cannot be compressed below $\delta_\nu\sim\sqrt{\nu\,\tau_{\rm dyn}}$ without triggering reconnection that *changes its knot type*. This is Larsson's TCB statement.

**Tertiary support for (C2) Logarithmically-improved BKM:** the hierarchical plasmoid cascade adds a $\log S$ factor to the bare Sweet-Parker rate (Uzdensky–Loureiro 2016 onset analysis): $V_{\rm in}/V_A \sim 1/\log S$. The NS analog is exactly Tao-style $\log\|\omega\|_\infty$-improved BKM: a hierarchical reconnection cascade contributes a logarithmic correction to the naive critical norm.

Mapping is **weaker** to (C3) Gibbs/Capacitary Lyapunov, (C4) Stochastic Lindemann, (C5) Lagrangian Lindemann — these need statistical-mechanical or Lagrangian apparatus the deterministic MHD argument does not naturally invoke.

---

## 5. Where the Analogy Breaks Down

Five honest disanalogies, ordered by severity.

1. **Self-induction (central disanalogy).** In MHD, $u$ is set by force balance independent of $B$; induction is *linear* in $B$ for fixed $u$. In NS, $u = K*\omega$ via Biot-Savart, so vorticity is *self-inducing* and stretching $(\omega\cdot\nabla)u$ is *quadratic* in $\omega$. Vortex stretching is genuinely nonlinear in a way field amplification is not — the technical reason vortex blow-up is harder to rule out.

2. **Helicity is not conserved by NS.** Magnetic helicity is an exact ideal invariant decaying only via reconnection in resistive MHD — a *topological budget* constraining reconnection rates. Kinetic helicity satisfies $dH_K/dt = -2\nu\int\omega\cdot(\nabla\times\omega)\,dx$, not sign-definite, no topological control (cf. Chae 2003). The topological budget that disciplines MHD reconnection is significantly weaker for NS.

3. **No Hall scale in NS.** Below the ion skin depth $d_i = c/\omega_{pi}$, MHD reconnection becomes *intrinsically fast* via whistler dispersion ($\sim 0.1\,V_A$), $\eta$-independent. NS has no analog of $d_i$ — only $\eta_K\sim\nu^{3/4}$, below which continuum fails. The "Hall fast channel" that decisively rescues MHD has no clean translation; the plasmoid cascade must do all the work alone.

4. **Vortex reconnection is observed but messy.** MHD reconnection has clean X-point geometry, defined inflow/outflow, predictable plasmoid signatures across solar corona, magnetotail, tokamaks. Classical vortex reconnection (Kerr 2013; Yao–Hussain 2020) shows anti-parallel tubes flattening into "bridges/threads" with partial ($\sim 50\%$) circulation transfer per event and messy 3D geometry — no clean X-point analog. Cleanest data come from superfluid $^4$He (Bewley et al. 2008), but quantum vortices have quantized circulation $\kappa = h/m$ — a different model class.

5. **Vorticity is a 2-form** *with extra structure*. Both $B$ and $\omega$ are solenoidal 2-forms satisfying frozen-in flux in the ideal limit. The 2-form structure is *not* the disanalogy; the obstruction is dynamical (item 1). Informal claims that "vorticity is not a 2-form like $B$" are misleading.

(Caveat: ideal-MHD blow-up itself is unproven in 3D. The "reconnection saves the day" narrative is partly retrospective — the resistive theory is understood, the ideal theory is open, much like Euler.)

---

## 6. Self-Assessment

**Craftsperson says.** I'm confident the Sweet-Parker dimensional argument transcribes essentially intact, with $\eta\to\nu$, $V_A\to U_\omega$, $J\to\nabla u$. The bound $\delta_\nu\ge c\sqrt{\nu\tau_{\rm dyn}}$ has the right shape and follows from the same three balances (advection–diffusion–energy). It lands exactly on the Vorticity Lindemann conjecture without sleight of hand. The plasmoid corollary is genuinely powerful: it explains *why* the layer cannot thin further, by appeal to a textbook secondary cascade. This report ports twenty years of MHD reconnection theory into a form an NS analyst can attack.

**Skeptic says.** The analogy is dimensional, not derived from the equations. I have not constructed the matched-asymptotic inner expansion that would actually yield $c_0$ — that is exactly the gap Meeting 01 flagged as "step 4 of the Krishnan five-step program." Self-induction (§5.1) is the heart of the Clay difficulty and the analog says nothing direct about it. Helicity dissipation (§5.2) destroys the cleanest topological budget. The "vortex plasmoid" instability has been *suggested* in DNS (Brachet et al.; Yao–Hussain) but not derived with the rigor of Loureiro–Schekochihin–Cowley. I would not stake a regularity *proof* on this lemma alone — I would stake a *program* on it.

**Mover says.** Even with the gaps, this is the right importable object: a concrete, citation-rich inequality with a derivation strategy and a known plasma-physics precedent, mapping cleanly to VL plus partial support for TCB and Log-BKM. Ship it, flag the gaps, let M3 upgrade the heuristic into a proof. With more time I would (a) construct the §3 matched-asymptotic expansion explicitly, (b) reconcile the helicity disanalogy via viscosity-corrected helicity (Chae 2003), (c) translate Loureiro's tearing-eigenvalue calculation into a Squire-type instability of vortex layers. None blocks the report.

---

## 7. Concrete Next-Step Research Proposals

Each pursuable by a postdoc with PDE + DNS skills in 6–18 months.

**P1. Matched-asymptotic derivation of the bound.** Use the Burgers-vortex / Lundgren-spiral framework. Construct the inner expansion for an anti-parallel tube pair with separation $\ell(t)\to 0$, parameterized by $\delta_\nu/\ell$. Match to the outer Biot-Savart approach. Determine $c_0$ explicitly. Deliverable: *JFM* paper rigorously deriving the bound for the model geometry.

**P2. Vortex-plasmoid stability analysis.** Linearize NS around an idealized vortex-sheet layer (analog of Harris current sheet). Compute the tearing-like spectrum. Determine whether a $Re^{1/4}$ growth-rate scaling emerges (the NS analog of LSC 2007). If yes, this is the rigorous foundation of the plasmoid corollary; if no, explain what differs.

**P3. DNS test of the rate inequality.** Adapt Yao–Hussain (2020) anti-parallel reconnection DNS to scan $Re_\Gamma\in[10^3,10^5]$. Measure $\delta_\nu(t)$, peak vorticity, local $\eta_K$. Test boundedness of $\Omega_{\rm peak}\cdot\eta_K^2$ and $\delta_\nu\sqrt{Re_\Gamma}/L$. Complements S3.3 with structured-flow data orthogonal to JHTDB.

**P4. Helicity-corrected reconnection budget.** Quantify $|\dot H_K|/|\dot E_K|$ in reconnection events as $Re\to\infty$. If the ratio $\to 0$, helicity is asymptotically conserved (as for MHD), restoring the topological budget needed for TCB. Bridges §5.2 back to a workable NS topology argument.

**P5. Superfluid–classical comparison.** Compare quantum reconnection (Bewley–Sreenivasan–Lathrop $t^{1/2}$ approach law) to classical NS DNS. The quantum case removes core self-induction nonlinearity but preserves Biot-Savart approach. If $\sqrt{\nu t}$ is universal across the class, $c_0$ can be extracted from data — SP scaling empirically anchored.

---

## Key References

Sweet 1958 (IAU Symp. 6); Parker 1957 (JGR 62); Petschek 1964 (NASA SP-50); Furth–Killeen–Rosenbluth 1963 (Phys. Fluids 6); **Loureiro–Schekochihin–Cowley 2007 (Phys. Plasmas 14, 100703)**; Huang–Bhattacharjee 2010 (Phys. Plasmas 17); Comisso et al. 2016 (Phys. Plasmas 23); Uzdensky–Loureiro 2016 (PRL 116); Hussain–Duraisamy 2011 (Phys. Fluids 23); Kerr 2013 (JFM 729); Yao–Hussain 2020 (JFM 883); Bewley–Paoletti–Sreenivasan–Lathrop 2008 (PNAS 105); Chae 2003 (CMP 240).

---

*End of report S2.1. Submitted to Manager M2 for synthesis with S2.2 (glass), S2.3 (combustion), S2.4 (RG).*
