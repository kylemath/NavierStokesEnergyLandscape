# Lindemann Toy Demonstration

This is a 1D toy demonstration of the Vorticity Lindemann conjecture from Meeting 02
of the Navier-Stokes Energy Landscape project. It is **not** a proof or a 3D test;
it is an empirical sanity check on the simplest reductions of the conjecture.

## Models

- **Viscous Burgers** ($u_t + u u_x = \nu u_{xx}$) — known to be regular for any $\nu > 0$.
- **Viscous Constantin–Lax–Majda (CLM)** ($\omega_t = \omega \cdot H[\omega] + \nu \omega_{xx}$) — known to admit finite-time blow-up for sufficient amplitude / small viscosity.

## Observable

For 1D models, identify $\omega = u_x$ (Burgers) or $\omega$ itself (CLM). Define:

$$\Phi(t) = \sup_x |\omega(x,t)| \cdot \delta_K(t)^2$$

where the global Kolmogorov scale is

$$\delta_K(t) = \left(\frac{\nu^3}{\varepsilon(t)}\right)^{1/4}, \qquad
\varepsilon(t) = \nu \int |\omega|^2 \, dx.$$

The conjecture (1D toy form): $\sup_t \Phi(t)$ is bounded; moreover $\Phi/\nu$ tends to a universal constant as $\nu \to 0$.

## Results

**Burgers (regular):**
| $\nu$ | $\sup_t \Phi$ | $\Phi/\nu$ |
|-------|--------------:|-----------:|
| $10^{-2}$  | 0.055 | 5.5  |
| $5\cdot 10^{-3}$ | 0.040 | 8.0 |
| $2\cdot 10^{-3}$ | 0.025 | 12.4 |
| $10^{-3}$  | 0.014 | 14.4 |
| $5\cdot 10^{-4}$ | 0.007 | 14.3 |

**Observation:** $\Phi/\nu$ *saturates* near a universal constant $\alpha \approx 14$ as $\nu \to 0$. This is empirical support for the universality form of the energy-landscape conjecture in the 1D Burgers setting.

**CLM (mixed regime):**
- Subcritical (`amp=1, nu=1e-3`): $\Phi$ small and bounded — regular.
- Supercritical (`amp ≥ 2, nu=1e-3`): finite-time blow-up of $\sup |\omega|$ near the inviscid blow-up time $t^* \approx 2/\text{amp}$. $\Phi$ trajectory grows toward blow-up but is partially regularized at the grid scale (artifact of discretization).

## Caveats

- 1D models miss the *vector* nature of vorticity — no helicity, no genuine 3D vortex stretching geometry.
- Discretization regularizes blow-up at the grid scale; true singular behavior cannot be observed.
- The constant $\alpha \approx 14$ is for *Burgers* only. In 3D NS the analogous constant would differ.
- A serious numerical test of the 3D conjecture must be run on the Johns Hopkins Turbulence Database (Subramanian's deliverable in Meeting 02 action items).

## Files

- `lindemann_toy.py` — simulation driver; runs Burgers and CLM, dumps `results/lindemann_toy.json`.
- `plot_results.py` — generates `results/phi_trajectories.png` and `results/burgers_universality.png`.

## Running

```bash
python -m venv venv
source venv/bin/activate
pip install numpy scipy matplotlib
python lindemann_toy.py
python plot_results.py
```
