# Manager M4 Report: Locality Bridge and TSI Reduction

**Agent:** 1617-C-M4  
**Date:** 2026-05-03  
**Project:** Navier-Stokes Energy Landscape  
**Input:** `backgroundMaterial/agent1617/task_decomposition.md`, `README.md`, `backgroundMaterial/evaluations/current_path_evaluation_2026-05-03.md`, `backgroundMaterial/agent1449/agent1449Report.md`, `backgroundMaterial/agent1449/coordinator/coordinator_log.md`, `backgroundMaterial/agent1449/coordinator/escalations.md`, and the 1449 M1-M3 manager/subreport stream.

---

## Stream Summary

This stream narrows two fragile dependencies from Agent 1449:

1. **Locality Bridge:** a proposed conversion of non-local pressure flux on a parent parabolic cylinder $Q_{2R}$ into local control on $Q_R$, modulo an explicit error.
2. **TSI:** topological stability of inner Burgers-Lundgren-type vortex tubes, originally imported from matched asymptotic combustion theory.

The audit conclusion is conservative. Both dependencies are too broad in their original form. They should not be treated as single lemmas on the way to Clay regularity. They should be split into small tests: localized pressure decomposition, capacity-tail estimates on the strain-deficit set, axisymmetric Burgers-vortex spectral stability, short-time tube modulation, and numerical falsification of the proposed scale losses.

The likely M1-M3 integration is as follows. M1 would press for capacity and Lagrangian formulations but warn that equivalences are not proved. M2 would preserve the cross-domain heuristics but demote "imported lemmas" to "templates." M3 would insist that the strain-based observable is the only non-tautological one and that JHTDB-style tests should precede Tier-2 proof work. M4 therefore treats Locality Bridge and TSI as conditional bridges, not results.

| Dependency | Current Status | Best Narrow Target | Feasibility | Risk |
|---|---|---|---:|---:|
| Locality Bridge | Named but not proved | Pressure shell decoupling on $Q_R \subset Q_{2R}$ | Medium | High |
| Strain-deficit tail | Central obstruction | Capacity/enstrophy tail for $\{\Phi>\beta\}$ | Medium-Low | High |
| TSI | Clay-level as stated | Spectral gap for perturbed Burgers cores | Medium in models | Very High in 3D |
| Topological budget | Heuristic | Defect-bounded crossing/helicity proxy | Low | High |

---

## Strategy Findings

### Finding 1: Locality Bridge should become a pressure-decomposition problem

The phrase "non-local pressure flux on $Q_{2R}$ controlled by local quantities on $Q_R$" is too vague. The workable version should use the standard decomposition
$$
p = p_{\mathrm{loc}} + p_{\mathrm{harm}},
\qquad
-\Delta p_{\mathrm{loc}} = \partial_i\partial_j[(u_i u_j)\chi_{2R}],
$$
where $p_{\mathrm{harm}}$ is harmonic in $B_R$. The real question is whether the harmonic pressure flux can be made perturbative in the local energy inequality after subtracting affine or mean modes.

**Testable Lemma 1: Pressure Shell Decoupling.**  
**Statement.** Let $u$ be a suitable weak solution on $Q_{2R}(z_0)$. After subtracting the spatial mean of $p$ on each time slice, the pressure contribution in the local energy inequality on $Q_R$ satisfies
$$
\left|\int_{Q_R} p\,u\cdot\nabla\varphi\right|
\le C\,\mathcal{E}_{2R}^{\mathrm{loc}}(u)\,\mathcal{A}_{2R}(u)
  + C\,\mathrm{Err}_{\mathrm{shell}}(R),
$$
where $\mathcal{E}_{2R}^{\mathrm{loc}}$ is a CKN-type local energy quantity, $\mathcal{A}_{2R}$ is an annular pressure/velocity norm on $Q_{2R}\setminus Q_R$, and $\mathrm{Err}_{\mathrm{shell}}(R)$ has an explicit positive scale gain, ideally $O(R^{1/2})$ after normalization.

**Assumptions.** Suitable weak solution; local pressure decomposition; cutoff functions supported in $Q_{2R}$; no pointwise vorticity control.

**Evidence supporting it.** A proof in 2D; a proof for axisymmetric no-swirl flows; numerically observed decay of the annular pressure contribution as $R$ shrinks; stability under changing cutoffs.

**Evidence refuting it.** A smooth solution family where distant high-energy annuli produce order-one harmonic pressure flux in $Q_R$ while all local CKN quantities remain small.

**Role in strategy.** This is the smallest useful Locality Bridge. If it fails, the proof architecture cannot rely on local pressure bookkeeping, though the Lindemann observable may still be useful empirically.

### Finding 2: The bridge should be tested on the strain-deficit set, not all high-vorticity sets

With strain-based $\epsilon=2\nu|S|^2$,
$$
\Phi_{\mathrm{dimless}}=\frac{|\omega|\delta_K^2}{\nu}
=\frac{|\omega|}{\sqrt{2}|S|}
$$
up to the robust floor. Thus high $\Phi$ means high vorticity relative to symmetric strain, not merely high vorticity. The natural target is
$$
\Sigma_\beta=\{(x,t): |S(x,t)| < |\omega(x,t)|/(\sqrt{2}\beta)\}.
$$

**Testable Lemma 2: Local Strain-Deficit Capacity Tail.**  
**Statement.** On $Q_R(z_0)$, assume the pressure shell term from Lemma 1 is perturbative. Then there are constants $C,\alpha$ such that
$$
\mathrm{cap}_\pi(\Sigma_\beta\cap Q_R)
\le C\,\exp(-\beta/\alpha)\,
\bigl[\Phi_{2R}^{\mathrm{CKN}}(u)+\mathrm{Err}_{\mathrm{shell}}(R)\bigr]
$$
for $\beta>\alpha$, where $\Phi_{2R}^{\mathrm{CKN}}$ is the dimensionless CKN parent-cylinder budget.

**Assumptions.** Lemma 1; a fixed parabolic capacity adapted to the heat operator; strain-based $\Phi$; suitable weak solution.

**Evidence supporting it.** Parabolic Adams-Hedberg strong-type estimates in the required scaling; capacity decay in explicit self-similar candidate fields; JHTDB estimates showing exponential tail for $\Phi$ and for discretized $\mathrm{cap}_\pi(\Sigma_\beta)$.

**Evidence refuting it.** A strain-deficit set with small spacetime measure but positive or slowly decaying heat capacity; power-law rather than exponential decay in DNS.

**Role in strategy.** This is the clean version of the M1-M3 bridge: M1 capacity, M3 strain-deficit obstruction, and M2 exponential-tail heuristics meet in one falsifiable statement.

### Finding 3: A global truncation lemma should be a patching theorem, not a first target

The 1449 global truncation inequality is too ambitious as a first analytic goal. The intermediate claim should be that local estimates patch without losing the exponential tail.

**Testable Lemma 3: Vitali Patching Without Tail Loss.**  
**Statement.** Suppose Lemma 2 holds on every cylinder in a parabolic Vitali cover of $\{\Phi>\beta\}$ with uniformly summable shell errors. Then
$$
\int_0^T\int_{\{\Phi>\beta\}}|\omega|^2\,dx\,dt
\le C\,\mathcal{E}_\omega(0)\exp(-\beta/\alpha')
$$
for some finite $\alpha'$ depending only on the local constants and covering multiplicity.

**Assumptions.** Lemma 2; finite overlap; enstrophy measure absolutely continuous with respect to the chosen capacity at the required scale.

**Evidence supporting it.** A written covering proof in 2D or for smooth finite-time intervals; no degradation beyond $\alpha'\le c\alpha$; successful numerical patching across dyadic cylinders.

**Evidence refuting it.** Shell errors accumulate across scales, destroying exponential decay or replacing it by power-law decay.

**Role in strategy.** This prevents a common overclaim. Locality plus capacity is not enough unless multiscale patching preserves the tail.

### Finding 4: TSI should first be an axisymmetric spectral-gap problem

As stated, TSI asks that inner Burgers-Lundgren tubes persist under general 3D perturbations of the outer flow. That is too close to the original regularity problem. The narrower version is a linearized stability problem around a known core.

**Testable Lemma 4: Burgers-Core Spectral Stability.**  
**Statement.** Let $\Omega_a(r)$ be an axisymmetric Burgers vortex with outer strain $a>0$ and radius $\delta=(\nu/a)^{1/2}$. For perturbations orthogonal to translation, rotation, and circulation modes, the linearized vorticity operator $L_a$ satisfies
$$
\langle L_a f,f\rangle_{X_a}
\le -c\,a\,\|f\|_{X_a}^2
$$
in a weighted space $X_a$, up to explicitly controlled non-axisymmetric coupling terms.

**Assumptions.** Fixed positive strain $a$; weighted space chosen to remove neutral modes; perturbative non-axisymmetric modes.

**Evidence supporting it.** Existing Oseen/Burgers vortex stability estimates; numerical spectrum with a gap proportional to $a$; proof for axisymmetric-with-swirl or small non-axisymmetric perturbations.

**Evidence refuting it.** Spectrum accumulating at zero under physically relevant 3D perturbations; non-normal transient growth exceeding the viscous damping on the tube time scale.

**Role in strategy.** This converts TSI from a topological slogan into a concrete operator problem.

### Finding 5: Tube persistence should be short-time modulation, not global topological stability

**Speculative idea.** Topology may help label tube families, but it should not be assumed to supply a hard radius floor. Kinetic helicity is not conserved with useful sign in viscous NS, and crossing-number bounds are geometric-energy constraints, not automatic stability mechanisms.

**Testable Lemma 5: Short-Time Modulated Tube Persistence.**  
**Statement.** Assume a vorticity field in $Q_R$ is $\eta$-close in $X_a$ to a Burgers-core tube with parameters $(\gamma,a,\Gamma,\delta)$, and assume the shell pressure term from Lemma 1 is perturbative. Then for time $c/a$, the solution remains $C\eta$-close to a modulated tube whose parameters solve an ODE system with errors bounded by $\eta+\mathrm{Err}_{\mathrm{shell}}(R)$.

**Assumptions.** Lemma 1; Lemma 4; smooth initial data; no reconnection event inside the time slab.

**Evidence supporting it.** Modulation theorem in axisymmetric or slender-tube regimes; DNS showing parameters drift continuously until reconnection; residual estimates matching the ODE.

**Evidence refuting it.** Generic perturbations break the tube ansatz immediately; reconnection or elliptic instability occurs before time $c/a$ even when the spectral gap is present.

**Role in strategy.** This is the practical TSI replacement. It is local in time and falsifiable, and it does not pretend to prevent all singular scenarios.

---

## Recommended Tests

1. **Two-dimensional Locality Bridge test.** Prove or refute Lemma 1 in 2D Navier-Stokes. If the pressure shell cannot be controlled even there, the 3D bridge is likely misformulated.

2. **Axisymmetric vortex-tube test.** Establish Lemmas 4 and 5 in the axisymmetric-with-swirl or small non-axisymmetric regime. This is the fairest analytic laboratory for TSI.

3. **JHTDB pressure-shell diagnostic.** Extend the 1449 Subramanian pipeline to measure the ratio
$$
\frac{|\int_{Q_R} p\,u\cdot\nabla\varphi|}
{\Phi_{2R}^{\mathrm{CKN}}+\epsilon}
$$
across dyadic $R$, with annular pressure terms tracked separately.

4. **Discrete capacity computation.** Compute heat-capacity proxies for $\Sigma_\beta$ in DNS and in explicit model fields. The test should distinguish measure-small from capacity-small.

5. **Burgers-vortex spectral numerics.** Compute spectra and pseudospectra of $L_a$ with non-axisymmetric modes. A strong spectral gap with bad pseudospectral growth should be treated as only partial support.

6. **Counterexample search.** Construct smooth fields with large rigid-rotation patches, small local strain, and distant pressure forcing. These are the natural stress tests for both Locality Bridge and strain-based $\Phi$.

### Meeting-Of-Minds Material

**Agenda.**
1. Lock the target form of Lemma 1: pressure shell decoupling or a weaker pressure renormalization statement.
2. Decide whether Lemma 2 should use capacity, enstrophy mass, or both.
3. Decide whether TSI is only Lemma 4 plus Lemma 5, or whether any topological invariant is truly load-bearing.
4. Specify the first three tests to run before further Tier-2 investment.

**Key claims to adjudicate.**
- The pressure non-locality can be localized with an explicit scale gain.
- High $\Phi$ is best interpreted as a strain-deficit event, not a generic high-vorticity event.
- Capacity is the right size notion for $\Sigma_\beta$.
- Burgers-vortex spectral stability is a meaningful first proxy for TSI.
- Topology supplies labels and obstructions, but not by itself a regularity mechanism.

**Expected disagreements.**
- **Hard analyst:** Will resist exponential tails and demand a precise pressure decomposition plus covering proof before accepting any global truncation statement.
- **Numerical analyst:** Will prioritize JHTDB tail and pressure-shell measurements, but will warn that finite-Re evidence cannot establish uniform $\nu$-bounds.
- **Geometric topologist:** Will argue that helicity/crossing structure is being undervalued, but may concede that viscous defect bounds must be quantified.
- **SPDE person:** Will prefer stationary moment formulations, but will object that passing from invariant measures or selected solutions to all Leray-Hopf solutions is a major gap.

---

## Risks

1. **Locality may fail in the pressure harmonic part.** The Riesz-transform pressure is genuinely non-local; subtracting means may not be enough.

2. **Capacity may be the wrong refinement.** The chosen parabolic capacity must match the heat operator, the local energy inequality, and enstrophy weighting simultaneously. This is not automatic.

3. **Exponential tails may be false.** DNS could show stretched-exponential or power-law tails for $\Phi$; that would not kill all diagnostics, but it would refute the strongest 1449 truncation form.

4. **TSI may hide the original problem.** A full 3D tube-stability theorem may be equivalent in difficulty to strong partial regularity near intense vortex structures.

5. **Topology may not survive viscosity quantitatively.** Kinetic helicity and related invariants have viscous defect terms with no clean sign. Treat topological claims as speculative unless a defect estimate is stated.

6. **No Clay claim follows.** Even success on all five lemmas gives a conditional architecture and perhaps strong partial regularity. It does not prove the Clay theorem or exclude capacity-zero singular sets.

---

## Self-Assessment

**Craftsperson says.** The stream has turned two broad dependencies into five concrete research statements. The Locality Bridge is now a pressure-shell estimate plus a capacity-tail target; TSI is now a spectral-gap and modulation problem. These are narrow enough for analysts, numericians, and geometers to attack independently.

**Skeptic says.** The strongest pieces remain conditional. Lemma 2 depends on Lemma 1 and a nontrivial capacity theory; Lemma 5 depends on a spectral gap plus a no-reconnection interval. None of this proves regularity. The word "topological" is still dangerous unless converted into a quantitative defect inequality.

**Mover says.** This is now meeting-ready. Start with Lemma 1 in 2D, Lemma 4 around Burgers vortices, and DNS pressure-shell measurements. If those fail, the program learns quickly. If they survive, the next meeting has real mathematics to refine rather than a grand bridge to admire.

---

*Manager 1617-C-M4 - Navier-Stokes Energy Landscape*
