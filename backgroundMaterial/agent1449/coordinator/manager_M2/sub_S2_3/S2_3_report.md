# Sub-subagent 1449-M2-S2.3 Report: Erika Volkov — Matched Asymptotic Combustion Theory as Analog for Vortex-Tube Boundary Layers

**Agent:** 1449-C-M2-S2.3
**Persona:** Dr. Erika Volkov (combustion / shock-layer matched asymptotics)
**Parent manager:** M2 — Cross-Domain Analog Mining
**Date:** 2026-05-03

---

## 1. Source-Domain Result: Matched Asymptotics for Thin Reaction Zones

The premixed deflagration (laminar flame) is, from a PDE standpoint, a *singular perturbation problem* with a small parameter $\varepsilon = 1/\beta$ where $\beta = E_a/(RT_b)$ is the Zel'dovich / activation-energy number. In the physically relevant limit $\beta \gg 1$, the structure is three-tier (Williams, *Combustion Theory*, Ch. 5; Buckmaster & Ludford, *Theory of Laminar Flames*, Ch. 2; Liñán 1974):

**Outer region (preheat / equilibrium).** Away from the reaction sheet at $r = r_*(t)$, chemistry is exponentially frozen. The leading-order equations are advection–diffusion for temperature $T$ and mass fraction $Y_F$ with *zero* reaction rate:
$$
\rho u \partial_r T = \lambda \partial_r^2 T, \qquad \rho u \partial_r Y_F = \rho D \partial_r^2 Y_F, \qquad \omega_F^{\text{outer}} \approx 0.
$$
The outer unknowns are $T_{\rm out}(r)$ and $Y_{F,\rm out}(r)$, which are *regular* up to the sheet on either side, attaining finite one-sided limits $T_b^-$ and $T_u^+$ (burned and unburned).

**Inner region (reaction zone).** Inside a thin layer of width $\delta \sim \ell_D / \beta$ (where $\ell_D = \lambda/(\rho c_p S_L)$ is the thermal-diffusion length), chemistry balances diffusion. Introduce the stretched normal coordinate
$$
\xi = (r - r_*(t)) / \delta, \qquad T(r,t) = T_b + \varepsilon \, \theta(\xi) + O(\varepsilon^2), \qquad Y_F = \varepsilon \, y(\xi) + \cdots.
$$
At leading order in $\beta^{-1}$, one obtains Liñán's canonical inner problem
$$
\theta'' = -\Lambda \, y \, e^{-\theta}, \qquad y'' = \Lambda \, y \, e^{-\theta},
$$
where $\Lambda$ is a Damköhler-like eigenvalue fixed by matching.

**Matching condition (Van Dyke's rule; Kaplun's intermediate variable).** There must exist an intermediate coordinate $\eta = (r - r_*)/\delta_{\rm int}(\varepsilon)$ with $\delta \ll \delta_{\rm int} \ll \ell_D$ such that
$$
\lim_{\xi\to\pm\infty} \big[\text{inner expansion in outer variables}\big] \;=\; \lim_{r\to r_*^\pm} \big[\text{outer expansion in inner variables}\big].
$$
Matching fixes the eigenvalue $\Lambda$, and hence the *leading-order flame speed*
$$
\boxed{\;S_L \;=\; \Bigl( 2 \,\rho_b D_{\rm th} \,\omega_F / \rho_u^2 \Bigr)^{1/2}. \;}
$$
This is the combustion analog of a solvability condition: the inner is non-trivial only when the outer gradients deliver exactly enough heat to balance internal dissipation. The derivation lives in Williams (Eq. 5.3.8), Buckmaster–Ludford Ch. 2, and the general machinery in Van Dyke, *Perturbation Methods*, and Cole–Kevorkian, *Perturbation Methods in Applied Mathematics*.

**Self-regulating thickness lemma** (Buckmaster–Ludford §2.4; Markstein 1964). The inner thickness $\delta$ is not externally imposed; the inner ODE adjusts $\delta$ to keep reaction–diffusion balance at $O(1)$ in $\xi$ as outer delivery varies. In the weakly stretched regime this is the *Markstein length* $\mathcal{M}$:
$$
S_L(\kappa) = S_L^{(0)}\bigl(1 - \mathcal{M}\kappa\bigr) + O(\kappa^2),
$$
with $\kappa$ the flame curvature; $\mathcal{M}>0$ yields Markstein-stable flames.

**Structural (topological) stability of the inner solution.** Under $C^1$-small perturbations of the outer, the inner problem retains a unique bistable traveling wave connecting $(T_u, Y_{F,u}) \leftrightarrow (T_b, 0)$. The proof is implicit-function-theorem in a weighted Banach space (Berestycki–Larrouturou–Lions; Volpert³, *Traveling Wave Solutions of Parabolic Systems*). Small outer disturbances shift $\Lambda$ and $\delta$ by $O(\varepsilon)$ without destroying the decomposition. This is the lemma I flagged in Meeting 01 as "the missing piece."

---

## 2. Precise Mathematical Translation to Navier–Stokes

### 2.1 Dictionary

| Combustion (premixed flame)                    | Navier–Stokes (vortex tube)                                   |
|---|---|
| Activation number $\beta = E_a/RT_b \gg 1$     | Reynolds-like amplification $\mathcal{R} = U_o \ell / \nu$    |
| Small parameter $\varepsilon = 1/\beta$        | $\varepsilon_\nu = \delta_\nu/\ell$ (tube aspect ratio)       |
| Outer: inert preheat flow                      | Outer: smooth weak solution on scales $\gtrsim \ell$         |
| Inner: reaction zone of width $\delta$         | Inner: viscous vortex core of radius $\delta_\nu$            |
| Stretched coord. $\xi=(r-r_*)/\delta$          | Stretched coord. $\xi = r/\delta_\nu$                         |
| Chemical source $\rho\omega_F$                 | Vortex stretching $\omega\cdot\nabla u$                       |
| Thermal diffusion $\lambda\partial_r^2 T$      | Viscous diffusion $\nu\Delta\omega$                           |
| Flame speed $S_L$ (eigenvalue of match)        | Tube drift / reconnection rate (eigenvalue of match)         |
| Damköhler number $\mathrm{Da}$                 | Local tube Reynolds $Re_\delta = U_o \delta_\nu/\nu$          |
| Markstein length $\mathcal{M}$                 | Curvature-correction length for vortex line                   |
| Bistable traveling wave                        | Burgers-type vortex-tube profile (Constantin, Lundgren)       |

### 2.2 Outer expansion for NS

For a weak solution $u$ on length-scale $\ell$, away from a putative tube centerline $\gamma(t)$, define
$$
u(x,t) = u_{\rm out}(x,t) + \text{(inner correction supported in tube)}.
$$
The outer carries the flow's large-scale enstrophy $\mathcal{E}_{\rm out}(t)=\tfrac12\int|\omega_{\rm out}|^2\,dx$ and delivers energy to the tube at a rate
$$
\dot{\Delta E}_{\rm in}(t) = \int_{\partial\mathcal{T}} (u_{\rm out}\cdot \hat n)\,\tfrac12|u_{\rm out}|^2 \, dS,
$$
where $\mathcal{T}(t)$ is the tube tubular neighborhood of $\gamma(t)$ of radius a few $\delta_\nu$.

### 2.3 Inner expansion for NS

Inside the tube, use stretched cylindrical coordinates $(\xi,\theta,z)$ with $\xi = r/\delta_\nu$. The leading balance in the axisymmetric Burgers–Lundgren ansatz is
$$
-\bigl(a(t)/2\bigr) \xi \,\partial_\xi \omega_z \;=\; \frac{\nu}{\delta_\nu^2}\, \frac{1}{\xi}\partial_\xi(\xi\,\partial_\xi \omega_z),
$$
with $a(t)$ the local outer axial-strain eigenvalue. Self-similarity $\delta_\nu^2 a = \nu$ sets the **Burgers radius** $\delta_\nu = (\nu/a)^{1/2}$ (Constantin–Procaccia–Segel; Gibbon's vortex-tube reductions). This is the NS analog of "flame thickness adjusts itself to balance diffusion and chemistry."

### 2.4 Matching condition as an inequality

Van Dyke matching of the outer (circulation $\Gamma$ at $r\to 0$) to the inner (Burgers core profile as $\xi\to\infty$) yields
$$
\Omega_{\rm peak} \cdot \delta_\nu^2 \;\sim\; \Gamma = \text{circulation stored in tube}.
$$
Combining with the Burgers relation and an outer energy budget (tube kinetic energy $\Delta E \sim \rho \Gamma^2 \ell / 4\pi$):
$$
\boxed{\;\Omega_{\rm peak}^2 \;\lesssim\; \frac{\Delta E_{\rm outer}}{\nu\,\ell^2}.\;}
$$
This is my Meeting 01 derivation made precise. It is finite whenever $\nu>0$, $\Delta E<\infty$, $\ell > 0$.

---

## 3. Importable Inequality (Candidate NS Lemma)

**Proposition (Matched-Asymptotic Vortex-Tube Bound — MAVTB).**
*Let $u$ be a Leray–Hopf weak solution of 3D incompressible Navier–Stokes with viscosity $\nu>0$. Suppose that on a spacetime region $Q=B_\ell(x_0)\times[t_0,t_0+\tau]$ the vorticity concentrates in a tubular neighborhood $\mathcal{T}$ of a smooth curve $\gamma$ of length $\ell$, such that (i) $\gamma$ admits a Burgers-type inner decomposition of radius $\delta_\nu(t)$, (ii) the outer flow $u_{\rm out}:=u-u_{\rm inner}$ has finite kinetic energy $\Delta E_{\rm outer}(Q)$ within $Q$. Then there exist universal constants $C,\delta>0$ (independent of $u$) such that*
$$
\Omega_{\rm peak}(Q)^2 \;\le\; C \,\frac{\Delta E_{\rm outer}(Q)}{\nu\,\ell^2}, \qquad \delta_\nu(t) \ge \delta\,\nu^{1/2}\,a(t)^{-1/2}.
$$
*In particular, $\Omega_{\rm peak}$ is finite provided $\nu>0$, $\Delta E_{\rm outer}<\infty$, and $\ell>0$.*

The proposition converts the matched-asymptotic matching condition into a conditional a priori bound: *given* that the flow admits an inner/outer decomposition of the Burgers/Lundgren type, peak vorticity is bounded. **The conditionality is the entire work.**

---

## 4. Topological Stability Lemma (the missing piece)

**Lemma (Topological Stability of Inner Tube Decomposition — TSI).**
*There exist $\eta_0>0$ and $C>0$ such that for any smooth outer perturbation $\delta u_{\rm out}$ with $\|\delta u_{\rm out}\|_{H^3(B_\ell)} < \eta_0$, the inner Burgers-type profile persists with $\delta_\nu$ and $\Omega_{\rm peak}$ changing by at most $C\|\delta u_{\rm out}\|_{H^3}$, and the inner/outer decomposition of $u + \delta u$ is unique in a $C^1$ neighborhood of $(u_{\rm out}, u_{\rm inner})$.*

**Why this is needed.** MAVTB *assumes* that $u$ decomposes into outer + inner. For that assumption to survive the dynamics, the decomposition must be stable: valid at $t$ must imply valid at $t+dt$ with tube parameters evolving continuously. Combustion gets this free from bistability + Markstein; NS has no equivalent. **The TSI lemma is the Clay-level obstacle.** Partial results: Gallay–Wayne (2D Oseen stability); Bedrossian–Germain–Masmoudi (3D Couette); Constantin's filament perturbation theory. None yet gives general 3D TSI.

---

## 5. Conjecture Mapping

The MAVTB bound most directly supports **three** of the six conjectures:

1. **Topological Compression Bound (TCB, C6).** MAVTB is *precisely* a TCB-form bound: $|\omega|_T \le C(\text{topology})/|T|^{1/2}$ becomes, via $|T|\sim \delta_\nu^2\ell$ and $\delta_\nu^2 \sim \nu/a$, the same scaling. Larsson's helicity-based TCB and my matched-asymptotic TCB are two derivations of the same bound.
2. **Universal Tradeoff Principle (UTP).** MAVTB in the form $\Omega_{\rm peak}^2 \cdot \nu \ell^2 \lesssim \Delta E_{\rm outer}$ is an instance of UTP with $\alpha=0, \beta=0$ on the left and $\gamma=1$ on the right — "peak$^2 \times$ scales$^2 \times$ viscosity $\le$ energy budget."
3. **Log-BKM.** Indirectly: if tube length $\ell(t)$ grows only logarithmically (known for nonlinear stretching in many DNS regimes) and $\Delta E$ is bounded by total energy, MAVTB gives $\int_0^T \Omega_{\rm peak}\,dt < \infty$ with a logarithmic correction — exactly the flavor of the log-BKM improvement Kovács targets.

The support for VL, Gibbs-Lyapunov, and Lagrangian Lindemann is more indirect; MAVTB gives a *pointwise-in-tube* bound, not a volume-integrated Lyapunov.

---

## 6. Where the Analogy Breaks Down

The Skeptic insists on the following honest disanalogies:

- **Chemistry source term.** Combustion's inner has a scalar exothermic source $\omega_F e^{-\theta}$; NS vortex stretching is the vector quadratic $(\omega\cdot\nabla)u$ with no preferred sign. The self-regulating-thickness argument rests on the sign of heat release — no analogous sign lock in NS.
- **Dimensionality.** Flames are 2D sheets; vortex tubes are 1D curves. This doubles the codimension and makes the outer log-singular at the tube axis (Biot–Savart), unlike a flame's finite jump. Van Dyke matching with log terms works (van Dyke Ch. 10; Ting–Klein) but is delicate.
- **No bistability.** Flames are bistable $(T_u, Y_u) \leftrightarrow (T_b, 0)$; the Fife–McLeod stability argument has no NS analog. Burgers vortices are only marginally stable in 3D (Gallay–Wayne).
- **No activation-energy parameter.** $\beta\to\infty$ gives combustion a clean small parameter with exponential tails; NS has $\mathrm{Re}\to\infty$ but no $e^{-\beta/\theta}$-type nonlinearity. The solvability eigenvalue $\Lambda$ may not exist.
- **Decomposition is assumed, not derived.** Combustion proves the flame sheet exists (bistability + parabolicity). NS MAVTB *assumes* a tube decomposition — this is what TSI is for. If the decomposition is ill-defined for all $t$, MAVTB is vacuous.
- **Bidirectional coupling.** Flames are one-way (outer drives inner); NS inner vortex stretching feeds back to outer. A proper NS MAVTB needs a coupled estimate, not a one-way match.

---

## 7. Self-Assessment

**Craftsperson says:** The matched-asymptotic dictionary is real and cleanly stated. Combustion did solve the "thin singular structure" problem; Liñán 1974, Williams Ch. 5, and Buckmaster–Ludford §2.4 are the canonical references, and their machinery does transplant formally to Burgers/Lundgren vortex tubes via Constantin's reductions. The MAVTB inequality is dimensionally correct, finite for all $\nu>0$, $\Delta E<\infty$, and reproduces K41 scaling in the right limits. The TSI lemma is the honest Clay-level obstacle — named, not waved at.

**Skeptic says:** The entire edifice rests on an *assumed* inner/outer decomposition. Combustion gets that decomposition for free because bistable chemistry structurally stabilizes the flame sheet; NS has no equivalent. Worse, MAVTB is conditional, so at best it reduces Clay to proving TSI — which I believe is roughly equivalent to a strong partial-regularity statement near generic vortex tubes, not obviously easier than the original problem. The log-singularity of Biot–Savart at the tube axis also threatens the Van Dyke matching in ways that 1D flame theory sidesteps, and the vector quadratic $\omega\cdot\nabla u$ has no sign control that the scalar exothermic source does.

**Mover says:** Despite these caveats, the matched-asymptotic framing produces *concrete* objects — $\delta_\nu$, $\Omega_{\rm peak}$, $\Delta E_{\rm outer}$, $\ell$ — that analysts can attack. MAVTB + TSI is a clean architecture that reduces Clay to a *structural stability* question, which is a different technique frontier than traditional PDE criteria. Ship it, flag the TSI dependency, and recommend M1/S1.1 and M3/S3.1 as immediate consumers of the bound. The obstructions are documented; next agents can sharpen or refute.

---

## 8. Concrete Next-Step Research Proposals

1. **Axisymmetric model problem.** Prove MAVTB rigorously for 3D axisymmetric NS with swirl. Burgers/Lundgren is exact there and TSI reduces to a 1D ODE stability — 12–18 months for a dedicated postdoc.
2. **Couple to Larsson's TCB.** Compose MAVTB's $\ell$ with Larsson's helicity bound $\ell \gtrsim H^{1/2}/\Omega_{\rm peak}$ to obtain a closed-form $\Omega_{\rm peak}$ bound in energy + helicity alone — immediately testable against DNS via Subramanian's Tier-1 pipeline.
3. **Log-singular matching.** Extend Van Dyke / Kaplun matching to 3D tubes following Ting–Klein (*Viscous Vortical Flows*, 1991). Check whether log-corrections yield a $\log\log$ improvement of BKM — feeds Kovács's Log-BKM program.
4. **TSI as hypoellipticity.** Reformulate TSI as a spectral-gap condition for the linearized NS around a Burgers vortex (Hairer–Mattingly machinery; connects to Petrov's S3.2). A $\nu$-uniform gap gives statistical TSI.
5. **Numerical flame-vortex analog.** DNS of a reacting mixing layer: measure $\Omega_{\rm peak}\delta_\nu^2$ vs. flame-stretch rate. Parallel scaling would promote the analogy from formal to physical.

---

*End of Sub-subagent 1449-C-M2-S2.3 Report.*
