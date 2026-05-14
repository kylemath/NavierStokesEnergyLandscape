"""Vorticity Lindemann demonstration on toy 1D models.

Purpose:
    Empirically test the energy-landscape conjecture in two toy worlds:
    (A) Viscous Burgers equation — known regular for any viscosity > 0.
    (B) Constantin-Lax-Majda (CLM) model — known to blow up in finite time
        even with viscosity for a class of initial data; with sufficient
        viscosity it is regular.

The Vorticity Lindemann conjecture (Meeting 02, C1) says:
    Phi(t) := sup_x |omega(x,t)| * delta_K(x,t)^2 <= alpha < infinity
                                                   uniformly in time and viscosity.

For 1D toy models we use:
    omega -> u_x (Burgers) or omega itself (CLM)
    delta_K(x,t) ~ (nu / |omega|^2)^(1/2)  (local Kolmogorov-like scale)
    => Phi := sup_x |omega| * (nu / |omega|^2) = nu / |omega| ... (this is the wrong scaling)

A better local scale: delta_K = (nu^3 / epsilon)^(1/4) globally, where
    epsilon(t) = nu * integral |u_x|^2 dx
This is a global Kolmogorov scale.

So: Phi(t) := sup_x |omega(x,t)| * delta_K(t)^2

Burgers (regular): expect Phi bounded uniformly.
CLM (blows up):    expect Phi -> infinity at the blow-up time.

This is a *toy* demonstration. The genuine 3D Navier-Stokes test should be
done on DNS data (Subramanian's Stage 2 deliverable).
"""

import numpy as np
from scipy.fft import fft, ifft, fftfreq


def kolmogorov_scale(u_x: np.ndarray, dx: float, nu: float) -> float:
    """Compute global Kolmogorov-like scale from current state.

    delta_K = (nu^3 / epsilon)^(1/4),  epsilon = nu * integral |u_x|^2 dx
    """
    epsilon = nu * np.sum(u_x**2) * dx
    if epsilon <= 1e-30:
        return float('inf')
    return (nu**3 / epsilon) ** 0.25


def phi_observable(u_x: np.ndarray, dx: float, nu: float) -> float:
    """The Lindemann observable: Phi = sup |omega| * delta_K^2."""
    delta_K = kolmogorov_scale(u_x, dx, nu)
    if not np.isfinite(delta_K):
        return 0.0
    return float(np.max(np.abs(u_x)) * delta_K ** 2)


def dealias_mask(N: int) -> np.ndarray:
    """2/3-rule dealiasing mask for Fourier modes."""
    cutoff = N // 3
    mask = np.ones(N, dtype=float)
    mask[cutoff:N - cutoff + 1] = 0.0
    return mask


def burgers_step(u: np.ndarray, k: np.ndarray, dealias: np.ndarray,
                 nu: float, dt: float) -> np.ndarray:
    """One ETD-RK4 step of viscous Burgers using exponential integrator.

    u_t + u u_x = nu u_xx

    Splits linear (viscous) part exactly via exp(-nu k^2 dt) and treats the
    nonlinear (transport) part with RK4 in the rotating frame. Dealiasing
    is applied to nonlinear products.
    """
    L_op = -nu * (k ** 2)

    def nonlin(uhat: np.ndarray) -> np.ndarray:
        u_real = ifft(uhat).real
        u_x = ifft(1j * k * (uhat * dealias)).real
        return -fft(u_real * u_x) * dealias

    uhat = fft(u)
    e = np.exp(L_op * dt)
    e2 = np.exp(L_op * dt / 2.0)

    a = nonlin(uhat)
    b = nonlin(e2 * (uhat + 0.5 * dt * a))
    c = nonlin(e2 * uhat + 0.5 * dt * b)
    d = nonlin(e * uhat + dt * e2 * c)

    uhat_new = e * uhat + (dt / 6.0) * (e * a + 2 * e2 * (b + c) + d)
    return ifft(uhat_new).real


def clm_step(omega: np.ndarray, k: np.ndarray, dealias: np.ndarray,
             nu: float, dt: float) -> np.ndarray:
    """One ETD-RK4 step of viscous Constantin-Lax-Majda model.

    omega_t = omega * H[omega] + nu omega_xx,  H = Hilbert transform.
    H corresponds to multiplication by -i sign(k) in Fourier space.
    """
    L_op = -nu * (k ** 2)
    sign_k = np.zeros_like(k, dtype=complex)
    sign_k[k > 0] = -1j
    sign_k[k < 0] = 1j

    def nonlin(omhat: np.ndarray) -> np.ndarray:
        om = ifft(omhat).real
        H_om = ifft(sign_k * (omhat * dealias)).real
        return fft(om * H_om) * dealias

    omhat = fft(omega)
    e = np.exp(L_op * dt)
    e2 = np.exp(L_op * dt / 2.0)

    a = nonlin(omhat)
    b = nonlin(e2 * (omhat + 0.5 * dt * a))
    c = nonlin(e2 * omhat + 0.5 * dt * b)
    d = nonlin(e * omhat + dt * e2 * c)

    omhat_new = e * omhat + (dt / 6.0) * (e * a + 2 * e2 * (b + c) + d)
    return ifft(omhat_new).real


def run_burgers(nu: float, N: int = 2048, T: float = 1.5, n_record: int = 300):
    """Run viscous Burgers and record Phi(t)."""
    L = 2 * np.pi
    dx = L / N
    x = np.linspace(0, L, N, endpoint=False)
    k = 2 * np.pi * fftfreq(N, d=dx)
    dealias = dealias_mask(N)

    u = np.sin(x) + 0.5 * np.sin(2 * x + 0.7)

    cfl_factor = 0.05
    u_max_est = max(np.max(np.abs(u)), 1.0)
    dt = min(cfl_factor * dx / u_max_est, 0.5 * dx ** 2 / max(nu, 1e-14), T / 5000)
    n_steps = int(T / dt) + 1
    record_every = max(1, n_steps // n_record)

    times, phis, sup_omega, energy = [], [], [], []
    for step in range(n_steps):
        if step % record_every == 0:
            u_x = ifft(1j * k * fft(u)).real
            times.append(step * dt)
            phis.append(phi_observable(u_x, dx, nu))
            sup_omega.append(float(np.max(np.abs(u_x))))
            energy.append(0.5 * float(np.sum(u ** 2)) * dx)
        u = burgers_step(u, k, dealias, nu, dt)

    return {
        'model': 'Burgers',
        'nu': nu,
        'times': np.array(times),
        'phi': np.array(phis),
        'sup_omega': np.array(sup_omega),
        'energy': np.array(energy),
    }


def run_clm(nu: float, N: int = 2048, T: float = 1.0, n_record: int = 300,
            amp: float = 1.0):
    """Run viscous CLM model and record Phi(t).

    Initial omega = amp * sin(x). For sufficient amp / small nu, this blows up.
    Inviscid CLM blow-up time for amp*sin(x) is t* = (4/amp) * arctan(amp/2)
    for amp > 0; tied closely to amp.
    """
    L = 2 * np.pi
    dx = L / N
    x = np.linspace(0, L, N, endpoint=False)
    k = 2 * np.pi * fftfreq(N, d=dx)
    dealias = dealias_mask(N)

    omega = amp * np.sin(x)

    cfl_factor = 0.02
    omega_max_est = max(np.max(np.abs(omega)), 1.0)
    dt = min(cfl_factor / omega_max_est, 0.5 * dx ** 2 / max(nu, 1e-14), T / 10000)
    n_steps = int(T / dt) + 1
    record_every = max(1, n_steps // n_record)

    times, phis, sup_omega, energy = [], [], [], []
    blew_up = False
    blow_time = None
    for step in range(n_steps):
        if step % record_every == 0:
            t = step * dt
            sup = float(np.max(np.abs(omega)))
            times.append(t)
            phis.append(phi_observable(omega, dx, nu))
            sup_omega.append(sup)
            energy.append(0.5 * float(np.sum(omega ** 2)) * dx)
            if sup > 1e8 or not np.isfinite(sup):
                blew_up = True
                blow_time = t
                break
        omega = clm_step(omega, k, dealias, nu, dt)
        if not np.isfinite(omega).all():
            blew_up = True
            blow_time = step * dt
            break

    return {
        'model': 'CLM',
        'nu': nu,
        'amp': amp,
        'times': np.array(times),
        'phi': np.array(phis),
        'sup_omega': np.array(sup_omega),
        'energy': np.array(energy),
        'blew_up': blew_up,
        'blow_time': blow_time,
    }


if __name__ == '__main__':
    import json, os

    os.makedirs('results', exist_ok=True)

    print('=== Viscous Burgers (regular) — sweep nu ===')
    print(f'  {"nu":>10s}  {"sup_t Phi":>10s}  {"Phi/nu":>10s}  {"sup |omega|":>12s}')
    burgers_runs = []
    for nu in [1e-2, 5e-3, 2e-3, 1e-3, 5e-4]:
        res = run_burgers(nu=nu, N=2048, T=2.0)
        peak_phi = float(np.max(res['phi']))
        peak_omega = float(np.max(res['sup_omega']))
        print(f'  {nu:>10.1e}  {peak_phi:>10.4f}  {peak_phi/nu:>10.4f}  {peak_omega:>12.2f}')
        burgers_runs.append({
            'nu': nu,
            'peak_phi': peak_phi,
            'peak_phi_over_nu': peak_phi / nu,
            'peak_omega': peak_omega,
            'times': res['times'].tolist(),
            'phi': res['phi'].tolist(),
            'sup_omega': res['sup_omega'].tolist(),
        })

    print()
    print('=== Viscous CLM (vortex-stretching, can blow up) — sweep amp at fixed nu ===')
    print(f'  {"amp":>6s}  {"nu":>10s}  {"sup_t Phi":>10s}  {"sup |omega|":>12s}  {"status":>14s}')
    clm_runs = []
    for amp, nu in [(1.0, 1e-3), (2.0, 1e-3), (4.0, 1e-3), (8.0, 1e-3),
                     (4.0, 1e-4), (8.0, 1e-4)]:
        res = run_clm(nu=nu, N=2048, T=2.0, amp=amp)
        peak_phi = float(np.max(res['phi']))
        peak_omega = float(np.max(res['sup_omega']))
        status = 'BLEW UP' if res['blew_up'] else 'bounded'
        bt = res['blow_time']
        info = f'  {amp:>6.1f}  {nu:>10.1e}  {peak_phi:>10.4f}  {peak_omega:>12.2f}  {status:>14s}'
        if bt:
            info += f'  t*={bt:.4f}'
        print(info)
        clm_runs.append({
            'amp': amp,
            'nu': nu,
            'peak_phi': peak_phi,
            'peak_phi_over_nu': peak_phi / nu,
            'peak_omega': peak_omega,
            'blew_up': res['blew_up'],
            'blow_time': res['blow_time'],
            'times': res['times'].tolist(),
            'phi': res['phi'].tolist(),
            'sup_omega': res['sup_omega'].tolist(),
        })

    out = {'burgers': burgers_runs, 'clm': clm_runs}
    with open('results/lindemann_toy.json', 'w') as f:
        json.dump(out, f, indent=2)
    print('\nWrote results/lindemann_toy.json')
