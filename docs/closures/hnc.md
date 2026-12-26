<!-- Hypernetted chain | The hypernetted chain closure, its free-energy functional, its closed-form chemical potential and its Debye-Hueckel limit. -->
## Closure

The HNC closure (van Leeuwen, Groeneveld and de Boer 1959; Morita 1958) neglects the bridge function:

$$
g(r)=\exp\big[-\beta u(r)+h(r)-c(r)\big],\qquad c=h-\ln g-\beta u .
$$

Two derivations are on the [overview page](overview.html): diagrams ($B=0$) and the functional expansion of $c^{(1)}$. As $r\to\infty$ it gives $c\to-\beta u$ automatically.

## Variational formulation

HNC is the stationarity condition of a free-energy functional of $h$ alone (Morita and Hiroike 1960):

<div class="result">

**HNC free-energy functional.**

$$
\frac{\beta F_{\ex}}{V}=\frac{\rho^2}{2}\int\Big[g\ln g-h+\beta u\,g-\tfrac12h^2\Big]\dd\mathbf r
+\frac12\int\frac{\dd\mathbf k}{(2\pi)^3}\Big[\rho\tilde h(k)-\ln\big(1+\rho\tilde h(k)\big)\Big].
$$

</div>

<details>
<summary>Derivation: stationarity gives HNC and OZ</summary>

Vary $h(r)$. The real-space term gives $\frac{\rho^2}{2}\,[\ln g+\beta u-h]$. For the $k$-space term, $\delta\tilde h(k)/\delta h(\mathbf r)=e^{i\mathbf k\cdot\mathbf r}$, so its derivative is

$$
\frac12\int\frac{\dd\mathbf k}{(2\pi)^3}e^{i\mathbf k\cdot\mathbf r}\,\rho\Big[1-\frac{1}{1+\rho\tilde h}\Big]
=\frac{\rho^2}{2}\int\frac{\dd\mathbf k}{(2\pi)^3}e^{i\mathbf k\cdot\mathbf r}\,\frac{\tilde h}{1+\rho\tilde h}=\frac{\rho^2}{2}\,c(r),
$$

where OZ was used to identify $\tilde c=\tilde h/(1+\rho\tilde h)$. Stationarity, $\ln g+\beta u-h+c=0$, is the HNC closure.

**Low-density check.** With $h\approx f$ and $g\approx e^{-\beta u}$, $g\ln g+\beta u g=0$, and the $k$-space term is $\frac12\cdot\frac{\rho^2}{2}\int f^2$. The total is $-\frac{\rho^2}{2}\int f=\rho^2B_2$, the second virial free energy.

</details>

Because thermodynamics follows from a stationary functional, the HNC **energy and virial routes are consistent** with each other: differentiating $F_{\ex}$ with respect to $\beta$ or to volume at fixed $h$ (the envelope theorem) gives the energy and virial expressions computed with the HNC $g$. The compressibility route remains inconsistent.

## Closed-form chemical potential

The Kirkwood charging integral can be done exactly in HNC (Morita 1960):

$$
\beta\mu_i^{\ex}=\sum_j\rho_j\int\Big[\tfrac12h_{ij}^2-c_{ij}-\tfrac12h_{ij}c_{ij}\Big]\dd\mathbf r .
$$

This makes HNC convenient for phase equilibria and for solvation free energies.

## Debye-Hückel limit

For point charges, $\beta u_{ij}=\ell_BZ_iZ_j/r$, linearize HNC: $g\approx1+h$, so $c_{ij}\approx-\beta u_{ij}$. Then OZ in Fourier space gives

$$
\tilde c_{ij}=-\frac{4\pi\ell_BZ_iZ_j}{k^2},\qquad
\tilde h_{ij}=-\frac{4\pi\ell_BZ_iZ_j}{k^2+\kappa^2},\qquad h_{ij}(r)=-\ell_BZ_iZ_j\frac{e^{-\kappa r}}{r},
$$

with $\kappa^2=4\pi\ell_B\sum_k\rho_kZ_k^2$. This is Debye-Hückel theory. The [MSA](msa.html) is this same linearization with the hard core restored exactly, and its [ionic solution](../yukawa/ionic-msa.html) reduces to Debye-Hückel as $\sigma\to0$.

<details>
<summary>Derivation of the Debye-Hückel <span class="math inline">$h$</span></summary>

The matrix $\tilde C=-\frac{4\pi\ell_B}{k^2}\mathbf v\mathbf v^T$ with $v_i=\sqrt{\rho_i}Z_i$ has rank one, so $(I-\tilde C)^{-1}=I-\frac{4\pi\ell_B/k^2}{1+4\pi\ell_B|\mathbf v|^2/k^2}\mathbf v\mathbf v^T$. Since $\tilde H=(I-\tilde C)^{-1}-I$ and $4\pi\ell_B|\mathbf v|^2=\kappa^2$, $\tilde H=-\frac{4\pi\ell_B}{k^2+\kappa^2}\mathbf v\mathbf v^T$.

</details>

## Strengths and weaknesses

- Exact to first order in density for $g$; exact through $B_3$.
- Good for long-ranged potentials (ionic fluids, plasmas), where it is the standard reference closure.
- For hard spheres it overestimates the first peak and gives a poor equation of state; its virial $\eta^3$ coefficient is too large.
- HNC solutions may cease to exist inside the spinodal region well before the true critical point (the no-solution boundary).
