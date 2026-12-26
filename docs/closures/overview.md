# Closures and the bridge function

!!! links "Builds on / leads to"
    **Builds on:** [OZ](../oz/ornstein-zernike.md), [diagrams](../oz/diagrams.md).
    **Leads to:** [HNC](hnc.md), [PY](percus-yevick.md), [MSA](msa.md), [consistency](consistency.md).

## The general form

The [exact closure](../oz/diagrams.md#the-exact-closure-relation) $g=\exp(-\beta u+\gamma+B)$, with $\gamma=h-c$, turns every closure into a choice of $B$ as a functional of $\gamma$ (or of $h$ and $c$):

| Closure | Bridge function | Closure relation |
|---|---|---|
| Hypernetted chain (HNC) | $B=0$ | $g=e^{-\beta u+\gamma}$, i.e. $c=h-\ln g-\beta u$ |
| Percus-Yevick (PY) | $B=\ln(1+\gamma)-\gamma$ | $g=e^{-\beta u}(1+\gamma)$, i.e. $c=f\,y=g\,(1-e^{\beta u})$ |
| Mean spherical (MSA) | not of this form | $g=0$ in the core, $c=-\beta u$ outside |
| Reference HNC (RHNC) | $B=B_{\HS}(r;\sigma_{\rm eff})$ | $g=e^{-\beta u+\gamma+B_{\HS}}$ |
| Martynov-Sarkisov | $B=\sqrt{1+2\gamma}-1-\gamma$ | |
| Verlet (modified) | $B=-\dfrac{\gamma^2/2}{1+\alpha\gamma}$, $\alpha\approx0.8$ | |
| Rogers-Young | interpolates PY and HNC | $g=e^{-\beta u}\Big[1+\dfrac{e^{f(r)\gamma}-1}{f(r)}\Big]$, $f=1-e^{-\alpha r}$ |
| Zerah-Hansen (HMSA) | interpolates HNC and MSA | $g=e^{-\beta u_R}\Big[1+\dfrac{e^{f(r)(\gamma-\beta u_A)}-1}{f(r)}\Big]$ |

Expanding PY's bridge function, $B_{\rm PY}=-\gamma^2/2+\gamma^3/3-\dots$, shows that PY is a partial resummation that is negative for positive $\gamma$, which is the usual sign of the true bridge function in dense repulsive fluids. HNC overestimates correlations there; PY partly corrects that.

## Closures from functional expansions

Percus (1962) derived HNC and PY by a single idea: put one particle at the origin and regard its interaction $u(r)$ as an external field $\phi(\mathbf r)$ acting on the others. Then the inhomogeneous density is $\rho(\mathbf r)=\rho\,g(r)$ and the perturbation is $\Delta\rho(\mathbf r)=\rho h(r)$. Start from the [Euler-Lagrange equation](../oz/ornstein-zernike.md#density-functional-derivation),
$$
\ln\rho(\mathbf r)+\beta\phi(\mathbf r)-c^{(1)}(\mathbf r;[\rho])=\ln\rho-c^{(1)}_0 ,
$$
the right side being the uniform fluid. Different closures follow from expanding different functionals to first order in $\Delta\rho$, using $\delta c^{(1)}/\delta\rho=c^{(2)}=c$.

!!! result "HNC: expand $c^{(1)}$"
    $c^{(1)}(\mathbf r;[\rho])\approx c^{(1)}_0+\int c(|\mathbf r-\mathbf r'|)\,\Delta\rho(\mathbf r')\,\dd\mathbf r'$ gives
    $$
    \ln g(r)+\beta u(r)=\rho\int c(|\mathbf r-\mathbf r'|)h(r')\,\dd\mathbf r'=\gamma(r)
    $$
    by OZ. This is the HNC closure.

!!! result "PY: expand $e^{c^{(1)}}$"
    The Euler-Lagrange equation says $\rho(\mathbf r)e^{\beta\phi(\mathbf r)}\propto e^{c^{(1)}(\mathbf r)}$. Expanding $e^{c^{(1)}}$ to first order instead,
    $$
    g(r)e^{\beta u(r)}=y(r)=1+\rho\int c(|\mathbf r-\mathbf r'|)h(r')\,\dd\mathbf r'=1+\gamma(r).
    $$
    This is the PY closure.

The two closures therefore differ only in which function of $c^{(1)}$ is assumed linear in the density perturbation. Expanding in other variables (for example $\Delta\rho/\rho$ in a hard-sphere reference) generates further closures; this is the route to RHNC and to many modern density-functional closures.

## Closures from linearization

The MSA is obtained differently. Outside a hard core, expand HNC for small $h$: $\ln g=\ln(1+h)\approx h$, so $c=h-\ln g-\beta u\approx-\beta u$. Inside the core keep the exact condition $g=0$. This is developed on the [MSA page](msa.md).

## Choosing a closure

- **Short-ranged repulsion (hard spheres, soft spheres):** PY and its refinements; RHNC and Rogers-Young for quantitative work.
- **Long-ranged interactions (Coulomb, dipoles):** HNC, because PY handles long-ranged tails poorly; the MSA for analytic insight.
- **Analytic theory:** PY for hard spheres and sticky spheres, and the MSA for Yukawa, Coulomb and dipolar tails, are solvable in closed form by [Baxter's method](../hard-spheres/baxter-factorization.md). This is why they underlie much of analytic liquid state theory and many density functionals.
