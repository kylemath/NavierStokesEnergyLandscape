# Sub-subagent 1449-M3-S3.3 Report: Rajiv Subramanian — Numerical Vorticity-Lindemann Diagnostic Specification on JHTDB

**Author persona:** Dr. Rajiv Subramanian (DNS / JHTDB specialist) — Stream M3 — Atomic subtask S3.3: design the numerical diagnostic for $\Phi(t; Re)$ on the Johns Hopkins Turbulence Database with explicit pass/fail criteria.

---

## 1. Precise Statement of the Diagnostic

Define the **local Vorticity–Lindemann observable**
$$
\Phi(x,t) \;=\; |\omega(x,t)| \,\delta_K(x,t)^2,
\qquad
\delta_K(x,t) = \left(\frac{\nu^3}{\epsilon(x,t)}\right)^{1/4},
\qquad
\epsilon = 2\nu\,S_{ij}S_{ij},
$$
its spatial supremum $\Phi(t) = \sup_x \Phi(x,t)$, and its time supremum $\Phi^\star(Re) = \sup_{t\in[0,T_{\max}]} \Phi(t)$. We additionally compute the **Taylor-microscale variant**
$$
\Phi_T(t) = \sup_x |\omega|\,\delta_T^2,
\qquad
\delta_T = \lambda_T = \sqrt{15\nu \langle u'^2\rangle/\langle\epsilon\rangle},
$$
and the **mean-field variant** $\Phi_{\mathrm{mf}}(t) = \sup_x|\omega|\,\langle\delta_K\rangle^2$ where $\langle\delta_K\rangle = (\nu^3/\langle\epsilon\rangle)^{1/4}$.

**Conjecture under test (Tanaka, Meeting 02):** there exists a finite constant $\alpha$, independent of $Re_\lambda$ and of initial data within a reasonable forcing class, such that
$$
\boxed{\;\Phi^\star(Re) \le \alpha \quad \forall\, Re_\lambda < \infty\;}
\quad\Longleftrightarrow\quad \zeta_\Phi(p) := \lim_{Re\to\infty}\frac{\log \mathbb{E}[\Phi^p]}{\log Re_\lambda} = 0 \;\forall p\ge 1.
$$
The diagnostic measures $\Phi^\star(Re_\lambda)$, fits its scaling, and checks whether $\zeta_\Phi(p)\equiv 0$ is consistent with the data. The mean-field variant is a strictly weaker version (because $\langle\delta_K\rangle\ge \delta_K$ in regions where $\epsilon$ peaks) and serves as a sanity floor: a fail of $\Phi_{\mathrm{mf}}^\star$ is a strong fail.

---

## 2. Datasets

JHTDB is hosted at Johns Hopkins (Meneveau, Eyink, Burns, *et al.*) and accessed through the SciServer / `pyJHTDB` interface. Concrete datasets:

| Dataset | Resolution | $Re_\lambda$ (or $Re_\tau$) | $\nu$ | Use |
|---|---|---|---|---|
| `isotropic1024coarse` | $1024^3$ | $Re_\lambda \approx 433$ | $1.85\times 10^{-4}$ | primary HIT, full time history (5028 snapshots, $T\!=\!10.056$) |
| `isotropic4096` | $4096^3$ | $Re_\lambda \approx 610$ | $1.732\times 10^{-4}$ | single snapshot, statistical convergence at moderate $Re$ |
| `isotropic8192` | $8192^3$ | $Re_\lambda \approx 1300$ | tabulated | single snapshot, highest-$Re$ HIT publicly available |
| `mhd1024` | $1024^3$ | $Re_\lambda \approx 186$, $Re_M\approx 220$ | $1.1\times 10^{-4}$ | cross-validation against Krishnan's reconnection picture (S2.1) |
| `channel` | $2048{\times}512{\times}1536$ | $Re_\tau = 1000$ | $5\times 10^{-5}$ | wall-bounded; $\Phi$ near-wall vs. core |
| `channel5200` | $10240{\times}1536{\times}7680$ | $Re_\tau = 5200$ | tabulated | ultra-high-$Re$ wall-bounded |
| `mixinglayer` | $1024{\times}640{\times}1024$ | $Re_\lambda\!\sim\!250$ | $5\times 10^{-5}$ | anisotropy stress test |
| `transition_bl` | $3320{\times}224{\times}2048$ | $Re_\theta\!\in\![80,\!4300]$ | $1/800$ | $\Phi$ during laminar–turbulent transition |

The HIT trio (`isotropic1024coarse`, `isotropic4096`, `isotropic8192`) gives a near-decade range in $Re_\lambda$ at controlled isotropy and provides our primary scaling fit. Channel and mixing layer probe robustness against anisotropy and walls. MHD is the structural cross-check Krishnan asked for in Meeting 01. Transitional BL stresses the conjecture during a regime where $\delta_K$ is ill-defined (near-laminar patches with $\epsilon\to 0$) and so probes the regularization choice.

This collection of datasets has been used in Ishihara–Gotoh–Kaneda's high-$Re$ DNS lineage and in Yeung's Lagrangian work; the JHTDB versions are reproductions/extensions of those, with the major advantage that the *raw fields* are queryable, not just statistics.

---

## 3. Field Extraction Protocol

**Vorticity.** For the periodic cubes (`isotropic*`, `mhd1024`), request the velocity-gradient field directly from JHTDB (`getVelocityGradient`, server-side spectral); never DIY-difference. For `channel` and `transition_bl`, JHTDB returns 8th-order finite differences in $x,z$ and B-spline derivatives in $y$.

**Local dissipation.** $\epsilon(x,t) = 2\nu S_{ij}S_{ij}$ with $S_{ij} = \tfrac{1}{2}(\partial_i u_j + \partial_j u_i)$.

**Local Kolmogorov scale.** $\delta_K(x,t) = (\nu^3/\epsilon)^{1/4}$. Because $\epsilon$ has a thick left tail (laminar patches), the naive supremum is dominated by the reciprocal of vanishing dissipation. **Regularize** by $\epsilon \mapsto \max(\epsilon, \epsilon_{\mathrm{floor}})$ with $\epsilon_{\mathrm{floor}} = q_{0.001}(\epsilon)$ (0.1-percentile of the global $\epsilon$ distribution): invisible to bulk and to high-$\epsilon$ intermittent extremes, but suppresses the $1/\epsilon$ divergence in laminar voids. Report all results both floored and unfloored; the $\sup_x|\omega|\delta_K^2$ is floor-insensitive precisely when its suprema lie on the high-$|\omega|$, high-$\epsilon$ intermittent structures the conjecture predicts.

**Mean and alternative scales.** $\langle\delta_K\rangle(t) = (\nu^3/\langle\epsilon\rangle)^{1/4}$; $\lambda_T(t) = \sqrt{15\nu \langle u'^2\rangle/\langle\epsilon\rangle}$; $L = u'^3/\langle\epsilon\rangle$; local Taylor $\lambda_T(x) = (15\nu u'^2/\epsilon(x))^{1/2}$.

**Resolution check.** Compute $k_{\max}\eta$ per snapshot ($\approx 1.4$ for `isotropic1024coarse`, $\approx 1.5$ for `isotropic4096`); both clear the Pope/Frisch threshold $k_{\max}\eta \ge 1$. Flag any snapshot with $k_{\max}\eta<1$.

---

## 4. Computed Quantities

For each dataset and each time snapshot:

1. **Spatial fields** $|\omega(x,t)|$, $\epsilon(x,t)$, $\delta_K(x,t)$, $\Phi(x,t)$.
2. **Trajectories** $\Phi(t)$, $\Phi_T(t)$, $\Phi_{\mathrm{mf}}(t)$, $\langle\epsilon\rangle(t)$, $\sup|\omega|(t)$.
3. **Time supremum** $\Phi^\star = \sup_{t\in[0,T]}\Phi(t)$, computed both as raw maximum and as the $1{-}10^{-6}$ quantile (robust against single-grid-cell spikes from quadrature noise).
4. **Pointwise PDF** of $\Phi(x,t_0)$ for a fixed snapshot $t_0$: bulk, left tail, right tail. Compute on the uniform grid; use $10^9$ samples (full $1024^3$ cube).
5. **Scaling** of $\Phi^\star$ vs. $Re_\lambda$. Linear fit $\log\Phi^\star = p\log Re_\lambda + c$ with bootstrap 95% CI on $p$.
6. **Multifractal scan** $\zeta_\Phi(p)$: for $p\in\{0.5,1,2,3,4,5,6\}$, fit $\log \mathbb{E}[\Phi^p]$ vs. $\log Re_\lambda$; report each slope. Predicted: $\zeta_\Phi(p)\equiv 0$.
7. **Spatial localization.** For each snapshot, find the $x^\star$ where $\Phi$ peaks. Cross-reference with the $Q$-criterion ($Q = \tfrac{1}{2}(|\Omega|^2 - |S|^2)$) and the $\lambda_2$-criterion to test whether $\Phi$-peaks live on tube cores or sheets. Pope (2000, §6.3) and Yeung's tracking studies suggest tubes; we verify.
8. **Helicity-corrected variant.** Define
   $$
   \Phi_H(x,t) = \big(|\omega| - |\omega\cdot u|/|u|\big)\,\delta_K^2,
   $$
   subtracting the locally-Beltrami component. If $\Phi_H^\star$ scales like $\Phi^\star$, helicity is not the regulator. If $\Phi_H^\star$ is markedly tighter, Larsson's TCB (S2-side) gains support.
9. **Joint PDF** of $(\log|\omega|, \log\delta_K)$ — anti-correlation is the conjecture's geometric content.

---

## 5. Plots to Produce

- **Plot 1.** Time-series $\Phi(t)$ for `isotropic1024coarse`, `isotropic4096`, `isotropic8192` (single snapshot points for the latter two), overlaid. Linear $y$-axis.
- **Plot 2.** $\log_{10}\Phi^\star$ vs. $\log_{10}Re_\lambda$ across all HIT datasets, with linear fit and 95% CI band.
- **Plot 3.** PDF of pointwise $\Phi(x)$ for a single snapshot, log-$y$ axis, with $Re_\lambda$ as a parameter ($\sim$3 curves overlaid). Predicted: curves collapse on a $Re$-independent right tail.
- **Plot 4.** Same as Plot 3 but for $\Phi_T$ and $\Phi_{\mathrm{mf}}$ — the alternative normalizations. Decides whether $\delta_K$ or $\delta_T$ is the right scale.
- **Plot 5.** $\zeta_\Phi(p)$ vs. $p$, with horizontal reference line at $0$. Errors as 95% CI from bootstrap.
- **Plot 6.** Iso-surface visualization: in a single `isotropic1024coarse` snapshot, draw iso-surfaces of $\Phi$ at the 99.9-percentile, colored by $|\omega|$, with $Q=Q_{99}$ iso-surfaces overlaid in transparent.
- **Plot 7.** Joint PDF heatmap of $(\log|\omega|,\log\delta_K)$ pointwise. Overlay isolines of $\Phi=\mathrm{const}$.
- **Plot 8 (channel).** $\Phi$ profile vs. wall-distance $y^+$ for `channel` and `channel5200`. Identifies whether the conjecture has a near-wall obstruction.
- **Plot 9 (transitional).** $\Phi(t)$ during laminar-to-turbulent transition in `transition_bl` — does $\Phi$ spike in the transition window?

---

## 6. Precise Pass/Fail Criteria

**PASS** (all four required):
- (P1) $\Phi^\star(Re_\lambda) \le \alpha$ with explicit $\alpha < 10$ across all HIT datasets.
- (P2) Scaling exponent $|p| < 0.05$ with 95% CI excluding $p\ge 0.10$.
- (P3) Right tail of pointwise PDF of $\Phi$ decays at least exponentially with rate independent of $Re_\lambda$ (slope of $\log P$ vs. $\Phi$ stable across the three HIT runs).
- (P4) $\zeta_\Phi(p) < 0.05$ for all $p\le 4$.

**CONDITIONAL PASS:** (P1)–(P4) fail for $\delta_K$ but hold for $\delta_T$ (Taylor microscale). Conclusion: the right Lindemann scale is $\delta_T$, not $\delta_K$. Document $\alpha_T$ and the inferred $Re$-scaling of $\Phi^\star/\Phi_T^\star$.

**FAIL:** $\Phi^\star \sim Re_\lambda^p$ with $p > 0.05$ (95% CI excluding $0$) under both $\delta_K$ and $\delta_T$ normalizations. Report $p$, the dataset(s) responsible, and whether the failure is bulk or tail-driven.

**AMBIGUOUS:** the high-$Re_\lambda$ run (`isotropic8192`) shows a single snapshot peak that is statistically dominated by one rare event (rank-1 of the $\Phi$ PDF carries $>10\%$ of the integrated tail mass). In this case we *cannot* distinguish bounded-with-rare-spike from slowly-growing scaling; we must request additional independent realizations. The required ensemble size is $N \gtrsim 50$ independent eddy-turnover-time snapshots at each $Re_\lambda$, which is currently *unavailable* at $Re_\lambda=1300$ (only one snapshot exists publicly).

---

## 7. Robustness Checks

- **Taylor-microscale alternative.** Re-run with $\delta_T$ in lieu of $\delta_K$; Frisch's multifractal picture predicts distinct scalings.
- **Helicity correction.** Compute $\Phi_H$ to subtract Beltrami components.
- **Isotropy diagnostics.** Velocity-derivative skewness $S_3 = \langle(\partial_1 u_1)^3\rangle/\langle(\partial_1 u_1)^2\rangle^{3/2}$ — expected $-0.5\pm 0.05$ at high $Re$; flatness $K_4$ should grow with $Re$ as $K_4\sim Re_\lambda^{0.39}$ (Ishihara-Gotoh-Kaneda 2009). Verify $\langle u_i u_j\rangle/\langle u_k u_k\rangle$ is diagonal within $5\%$ for the periodic cubes.
- **Resolution check.** Compare $\Phi^\star$ on `isotropic1024coarse` vs. `isotropic4096` truncated to the coarser grid: they should agree at matched $Re_\lambda$ (which they don't — but the *relative* scaling at fixed grid should be controlled).
- **Time-windowing.** Verify the time window covers $\ge 5$ large-eddy-turnover times $T_L = L/u'$. For `isotropic1024coarse`, $T_L\approx 2$, so the available $T = 10$ gives $\sim 5\,T_L$ — borderline. Bootstrap the supremum from the trajectory to estimate the gap to the asymptotic max.
- **Dealiasing.** Confirm that JHTDB's stored fields use $2/3$-dealiasing; if not, recompute $\omega, \epsilon$ on a Galerkin-truncated copy. Report $k_{\max}\eta$ for each dataset.
- **Floor sensitivity.** Repeat all results with $\epsilon_{\mathrm{floor}}\in\{q_{0.0001},q_{0.001},q_{0.01},q_{0.1}\}$. The $\Phi^\star$ should be insensitive to all four if the supremum lives on intermittent high-$\epsilon$ structures.

---

## 8. Reproducibility & Code

**Pipeline:** `pyJHTDB` for queries → `numpy`/`scipy` for derived fields → `h5py` for storage → `matplotlib` for figures.

**Data schema:** each snapshot stored as `dataset_<name>_<t>.h5` with groups `/u`, `/grad_u`, `/omega`, `/epsilon`, `/Phi`, `/Phi_T`, `/Phi_H`, plus a `/meta` group recording $\nu$, $Re_\lambda$, $\langle\epsilon\rangle$, $k_{\max}\eta$, $\epsilon_{\mathrm{floor}}$.

**Compute cost.** Roughly $\sim 4{,}000$ CPU-hr for `isotropic1024coarse` (100 snapshots), $\sim 1{,}000$ + $\sim 8{,}000$ CPU-hr for `isotropic4096` and `isotropic8192` single-snapshot extractions; total $\sim 25{,}000$ CPU-hr, dominated by pyJHTDB query latency, achievable in 2–3 weeks of wall time on a modest cluster.

**Reproducibility.** All scripts in `git` with deterministic seeds; figures regenerable from stored HDF5 via `make figures`.

---

## 9. Three-Week Deliverable Plan

- **Week 1:** Extract $u$, $\nabla u$, $\omega$, $\epsilon$, $\delta_K$ from `isotropic1024coarse` (50 snapshots) and `isotropic4096` (1 snapshot). Validate by reproducing published $\langle\epsilon\rangle$, $\lambda_T$, $L$, $Re_\lambda$ within $2\%$. Build pipeline and HDF5 schema.
- **Week 2:** Compute $\Phi(t)$, $\Phi^\star$, pointwise PDFs, joint PDF, helicity correction at the two HIT $Re_\lambda$. Produce Plots 1, 3, 4, 7. Iterate on $\epsilon$-floor choice; document floor sensitivity.
- **Week 3:** Add `isotropic8192` snapshot, `channel`, `mhd1024`. Compute scaling fits, $\zeta_\Phi(p)$, multifractal scan. Produce Plots 2, 5, 6, 8. Write report applying the §6 pass/fail criteria. Flag any AMBIGUOUS verdicts and quantify the additional realizations needed.

---

## 10. Self-Assessment (Tripartite)

**Craftsperson says:** This spec is shippable as written. Every dataset name, formula, plot, and threshold is concrete. The pyJHTDB pipeline is mature, the field-extraction protocol uses server-side spectral derivatives (no DIY differencing), and the regularization for $\epsilon\to 0$ is principled (percentile floor with sensitivity analysis). The pass/fail criteria are unambiguous numerical thresholds, not vibes. A competent postdoc with cluster access can execute this in 3 weeks and produce a paper-ready figure set. The conjecture has a non-trivial chance of being supported: published DNS at $Re_\lambda\!\sim\!430$ already shows $\sup|\omega|\eta^2 \!\sim\! O(1)$ on isolated tube cores (Ishihara et al.).

**Skeptic says:** Three honest worries. First, $\sup_x$ is brutally sensitive to the $\epsilon$-floor; the conjecture's verdict could shift with the percentile choice, and "percentile-floor" is not theory-neutral. Second, `isotropic8192` is a *single* snapshot — we cannot distinguish "bounded with rare spike" from "slowly growing with $Re$" at the top of the range without an ensemble; the AMBIGUOUS verdict is the likely honest answer there. Third, the conjecture's geometric content (peaks of $|\omega|$ coinciding with troughs of $\delta_K$) could be a dimensional-analysis tautology; we must check whether $\Phi$ stays *strictly below* $\alpha$ or merely *saturates* it generically.

**Mover says:** Ship the spec. The Skeptic's worries are documented in §6 (ambiguous verdict) and §7 (floor sensitivity) and would not be resolved by further redesign — only by running the diagnostic. Meeting the 3-week timeline produces the evidence Kovács, Petrov, and Whitfield need before investing 1–10 years in proof attempts. If we get a CONDITIONAL PASS with $\delta_T$, the entire program pivots to a Taylor-scale Lindemann conjecture — *that pivot itself is high-value output*. With more time I would add a Lagrangian variant per Larsson's S1.3 and request additional `isotropic8192` realizations from the JHTDB team. Flag and ship.

