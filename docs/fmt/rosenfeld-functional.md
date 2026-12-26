<!-- The Rosenfeld functional | Constructing the fundamental measure free energy from the exact low-density limit, dimensional analysis and scaled particle theory. -->
Rosenfeld (1989) assumed that the excess free energy is local in the weighted densities, $\beta\mathcal F_{\ex}=\int\Phi(\{n_\alpha(\mathbf r)\})\,\dd\mathbf r$, and found $\Phi$ from three requirements. The construction is short and every step can be checked.

## Three requirements

1. **Exact low-density limit.** By the [deconvolution of the Mayer function](geometry.html#deconvolution-of-the-mayer-function), $\Phi\to n_0n_3+n_1n_2-\mathbf n_{V1}\cdot\mathbf n_{V2}$ as the densities go to zero.
2. **Dimensions.** $\Phi$ is a free energy density in units of $k_BT$, so it has dimensions of inverse volume. Since $n_3$ is dimensionless and $n_2,n_1,n_0$ have dimensions $L^{-1},L^{-2},L^{-3}$, the only scalar combinations allowed are

   $$
   \Phi=f_1(n_3)\,n_0+f_2(n_3)\,n_1n_2+f_3(n_3)\,n_2^3 ,
   $$

   plus vector terms of the same dimensions.
3. **Scaled particle theory.** The excess chemical potential of a test sphere of radius $R$ is $\beta\mu^{\ex}(R)=\sum_\alpha\frac{\partial\Phi}{\partial n_\alpha}\,\xi_\alpha(R)$, with $\xi_\alpha=1,R,4\pi R^2,\frac43\pi R^3$ the integrals of its weights. As $R\to\infty$, inserting the sphere costs the work $PV$ against the bulk pressure, so

   $$
   \frac{\partial\Phi}{\partial n_3}=\beta P .
   $$

## Solving the scaled-particle condition

In a uniform fluid the pressure is $\beta P=n_0+\sum_\alpha n_\alpha\,\partial\Phi/\partial n_\alpha-\Phi$, so the third requirement is a differential equation for $\Phi$:

$$
\frac{\partial\Phi}{\partial n_3}=n_0-\Phi+\sum_\alpha n_\alpha\frac{\partial\Phi}{\partial n_\alpha}.
$$

Inserting the dimensional form and separating the three monomials:

$$
(1-n_3)f_1'=1,\qquad (1-n_3)f_2'=f_2,\qquad (1-n_3)f_3'=2f_3 .
$$

<div class="result">

**Solution.**

$$
f_1=-\ln(1-n_3),\qquad f_2=\frac{1}{1-n_3},\qquad f_3=\frac{C}{(1-n_3)^2}.
$$

The low-density limit fixes the integration constants of $f_1$ and $f_2$. The constant $C$ is fixed by the exact third virial coefficient: the one-component compressibility factor is $Z=1+4\eta+(7+72\pi C)\eta^2+\dots$, and the exact $10\eta^2$ requires $C=1/24\pi$.

</div>

<details>
<summary>Derivation of the bulk pressure</summary>

For uniform densities, $\beta\mathcal F/V=\sum_i\rho_i[\ln\Lambda_i^3\rho_i-1]+\Phi$ and each $n_\alpha$ is linear in the $\rho_i$, so $\sum_i\rho_i\,\partial n_\alpha/\partial\rho_i=n_\alpha$. Then

$$
\beta P=\sum_i\rho_i\frac{\partial(\beta\mathcal F/V)}{\partial\rho_i}-\frac{\beta\mathcal F}{V}=n_0+\sum_\alpha n_\alpha\frac{\partial\Phi}{\partial n_\alpha}-\Phi .
$$

With the solution above this gives

$$
\beta P=\frac{n_0}{1-n_3}+\frac{n_1n_2}{(1-n_3)^2}+\frac{n_2^3}{12\pi(1-n_3)^3},
$$

which indeed equals $\partial\Phi/\partial n_3$.

</details>

## The vector terms

The scalar form gives the correct bulk thermodynamics but the wrong structure. The vector weights restore it:

<div class="result">

**Rosenfeld functional.**

$$
\Phi=-n_0\ln(1-n_3)+\frac{n_1n_2-\mathbf n_{V1}\cdot\mathbf n_{V2}}{1-n_3}+\frac{n_2^3-3n_2\,\mathbf n_{V2}\cdot\mathbf n_{V2}}{24\pi(1-n_3)^2}.
$$

</div>

- The term $-\mathbf n_{V1}\cdot\mathbf n_{V2}/(1-n_3)$ completes the exact low-density limit of requirement 1.
- The coefficient $-3$ in $n_2^3-3n_2\,\mathbf n_{V2}^2$ is the one for which the bulk second derivative of $\Phi$ is the Percus-Yevick direct correlation function at all densities; with any other coefficient the bulk $c(r)$ is wrong beyond second order in density. This is shown on the [next page](bulk-structure.html).

Both vector terms vanish in a uniform fluid, so they do not change the bulk thermodynamics.

## Bulk thermodynamics

With $n_0=\zeta_0$, $n_1=\frac12\zeta_1$, $n_2=\pi\zeta_2$ and $n_3=\frac\pi6\zeta_3=1-\Delta_0$ (notation of the [conventions page](../conventions.html#hard-spheres-and-mixtures)):

<div class="result">

**Bulk limit.**

$$
\beta P=\frac{\zeta_0}{\Delta_0}+\frac{\pi\zeta_1\zeta_2}{2\Delta_0^2}+\frac{\pi^2\zeta_2^3}{12\Delta_0^3},
$$

$$
\beta\mu_i^{\ex}=-\ln\Delta_0+\frac{\pi\zeta_2}{2\Delta_0}\,\sigma_i+\Big[\frac{\pi\zeta_1}{2\Delta_0}+\frac{\pi^2\zeta_2^2}{8\Delta_0^2}\Big]\sigma_i^2+\frac{\pi\beta P}{6}\,\sigma_i^3 .
$$

These are the [PY compressibility and scaled particle](../hard-spheres/mixtures.html#scaled-particle-theory) results. For one component, $Z=(1+\eta+\eta^2)/(1-\eta)^3$.

</div>

The chemical potential comes from $\beta\mu_i^{\ex}=\sum_\alpha\frac{\partial\Phi}{\partial n_\alpha}\xi_\alpha(R_i)$: the four derivatives multiply the Euler characteristic, mean radius, area and volume of sphere $i$. The cubic dependence on $\sigma_i$ is the scaled-particle result, now derived from a functional that also applies to inhomogeneous fluids.
