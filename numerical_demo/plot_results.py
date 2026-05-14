"""Plot Phi(t) trajectories from lindemann_toy.py results.

Produces three diagnostic figures:
    1. Burgers: Phi(t) for various viscosities — should be uniformly bounded.
    2. Burgers: Phi(t)/nu for various viscosities — should converge to a UNIVERSAL constant.
    3. CLM: Phi(t)/nu trajectories — should diverge for blow-up runs.
"""

import json
import numpy as np
import matplotlib.pyplot as plt


def main() -> None:
    with open('results/lindemann_toy.json') as f:
        data = json.load(f)

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    ax = axes[0]
    for run in data['burgers']:
        nu = run['nu']
        ax.plot(run['times'], run['phi'], label=fr'$\nu={nu:.0e}$', lw=1.5)
    ax.set_xlabel(r'time $t$')
    ax.set_ylabel(r'$\Phi(t) = \sup_x|\omega| \cdot \delta_K^2$')
    ax.set_title(r'Burgers (regular): $\Phi(t)$ remains bounded')
    ax.legend(loc='best', fontsize=9)
    ax.grid(True, alpha=0.3)

    ax = axes[1]
    for run in data['burgers']:
        nu = run['nu']
        phi = np.array(run['phi'])
        ax.plot(run['times'], phi / nu, label=fr'$\nu={nu:.0e}$', lw=1.5)
    ax.set_xlabel(r'time $t$')
    ax.set_ylabel(r'$\Phi(t)/\nu$ (universality test)')
    ax.set_title(r'Burgers: $\Phi/\nu$ saturates to a universal constant $\approx 14$')
    ax.axhline(14, color='k', ls='--', lw=0.8, alpha=0.5)
    ax.legend(loc='best', fontsize=9)
    ax.grid(True, alpha=0.3)

    ax = axes[2]
    for run in data['clm']:
        amp = run['amp']
        nu = run['nu']
        phi = np.array(run['phi'])
        times = np.array(run['times'])
        label = fr'amp={amp:.0f}, $\nu={nu:.0e}$' + (' ✗' if run['blew_up'] else ' ✓')
        ax.plot(times, phi / nu, label=label, lw=1.5)
    ax.set_xlabel(r'time $t$')
    ax.set_ylabel(r'$\Phi(t)/\nu$')
    ax.set_title(r'CLM: $\Phi/\nu$ trajectory; blow-up runs marked ✗')
    ax.set_yscale('log')
    ax.legend(loc='best', fontsize=8)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('results/phi_trajectories.png', dpi=130, bbox_inches='tight')
    print('Wrote results/phi_trajectories.png')

    fig2, ax2 = plt.subplots(figsize=(7, 5))
    nus = sorted({r['nu'] for r in data['burgers']}, reverse=True)
    peak_phi_over_nu = []
    for nu in nus:
        runs = [r for r in data['burgers'] if r['nu'] == nu]
        peak_phi_over_nu.append(max(np.max(r['phi']) for r in runs) / nu)
    ax2.plot(nus, peak_phi_over_nu, 'o-', lw=2, ms=8, color='#1976d2')
    ax2.set_xscale('log')
    ax2.set_xlabel(r'viscosity $\nu$')
    ax2.set_ylabel(r'$\sup_t \Phi(t)\,/\,\nu$')
    ax2.set_title(r'Burgers: peak $\Phi/\nu$ vs $\nu$ — universality of constant')
    ax2.axhline(14, color='k', ls='--', lw=0.8, alpha=0.5,
                label=r'asymptotic constant $\alpha\approx 14$')
    ax2.legend(loc='best')
    ax2.grid(True, alpha=0.3)
    ax2.invert_xaxis()
    plt.tight_layout()
    plt.savefig('results/burgers_universality.png', dpi=130, bbox_inches='tight')
    print('Wrote results/burgers_universality.png')


if __name__ == '__main__':
    main()
