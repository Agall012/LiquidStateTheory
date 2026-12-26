# Thermodynamic routes

!!! links "Builds on / leads to"
    **Builds on:** [distribution functions](distribution-functions.md).
    **Leads to:** [thermodynamic consistency](../closures/consistency.md), [PY hard spheres](../hard-spheres/py-hard-spheres.md), and the energy-route thermodynamics of the [MSA](../closures/msa.md).

For a pairwise additive potential, $g(r)$ determines the thermodynamics in three independent ways. With the exact $g$ all three agree. With an approximate $g$ they do not, and the disagreement measures the quality of the approximation.

## Energy route

The excess internal energy is the average of the pair potential:
$$
\frac{U^{\ex}}{N}=\frac{\rho}{2}\int u(r)g(r)\,\dd\mathbf r=2\pi\rho\int_0^\infty r^2u(r)g(r)\,\dd r .
$$
For a mixture, $U^{\ex}/V=2\pi\sum_{ij}\rho_i\rho_j\int_0^\infty r^2u_{ij}g_{ij}\,\dd r$.

The free energy follows by **coupling-constant integration**. Write $u_\lambda=u_0+\lambda u_1$ with $g_\lambda$ the RDF at coupling $\lambda$. Since $\partial(\beta F)/\partial\lambda=\beta\langle\partial U_\lambda/\partial\lambda\rangle$,
$$
\frac{\beta F-\beta F_0}{V}=\frac{\rho^2}{2}\int_0^1\dd\lambda\int\beta u_1(r)\,g_\lambda(r)\,\dd\mathbf r .
$$
When the perturbation is a tail of strength $K$, as in the Yukawa problems later, $\lambda$ can be identified with $K/K_0$ at fixed temperature.

## Virial route

The pressure follows from the virial theorem (or from the volume derivative of $Z_N$ under a uniform scaling $\mathbf r\to V^{1/3}\mathbf s$):
$$
\frac{\beta P}{\rho}=1-\frac{2\pi\beta\rho}{3}\int_0^\infty r^3\,u'(r)\,g(r)\,\dd r .
$$

### The contact theorem

For a hard core $u'$ is singular, but $u'g=-k_BT\,y\,\dd e^{-\beta u}/\dd r$ is not, because $y$ is continuous. For hard spheres $e^{-\beta u}=\Theta(r-\sigma)$, whose derivative is $\delta(r-\sigma)$, so

!!! result "Hard-sphere virial pressure"
    $$
    \frac{\beta P}{\rho}=1+\frac{2\pi}{3}\rho\sigma^3g(\sigma^+)=1+4\eta\,g(\sigma^+),
    \qquad
    \beta P=\sum_i\rho_i+\frac{2\pi}{3}\sum_{ij}\rho_i\rho_j\sigma_{ij}^3g_{ij}(\sigma_{ij}^+).
    $$
    With a hard core plus a continuous tail $u^t$, add $-\frac{2\pi\beta}{3}\sum_{ij}\rho_i\rho_j\int_{\sigma_{ij}}^\infty r^3u^{t\prime}_{ij}g_{ij}\,\dd r$.

## Compressibility route

From the fluctuation formula of the [previous page](distribution-functions.md#fluctuations-and-the-compressibility-sum-rule),
$$
\chi_T\equiv\left(\frac{\partial\beta P}{\partial\rho}\right)_T^{-1}=1+\rho\int h(r)\,\dd\mathbf r=1+\rho\tilde h(0)=S(0).
$$
Using the [OZ equation](../oz/ornstein-zernike.md), $1+\rho\tilde h(0)=1/[1-\rho\tilde c(0)]$, so
$$
\left(\frac{\partial\beta P}{\partial\rho}\right)_T=1-\rho\tilde c(0)=1-4\pi\rho\int_0^\infty r^2c(r)\,\dd r .
$$
This route needs a density integration to give the pressure itself.

### Mixtures: Kirkwood-Buff

For a mixture the compressibility route becomes a matrix statement about chemical potentials:

!!! result "Compressibility route for mixtures"
    $$
    \frac{\partial\beta\mu_i}{\partial\rho_j}\bigg|_{T,\rho_{k\ne j}}=\frac{\delta_{ij}}{\rho_i}-\tilde c_{ij}(0),
    \qquad
    \frac{\partial\beta P}{\partial\rho_j}=1-\sum_i\rho_i\tilde c_{ij}(0).
    $$

??? note "Derivation"
    In the grand ensemble, $\partial\langle N_i\rangle/\partial(\beta\mu_j)=\langle N_iN_j\rangle-\langle N_i\rangle\langle N_j\rangle=V[\rho_i\delta_{ij}+\rho_i\rho_j\tilde h_{ij}(0)]$. This is the Kirkwood-Buff relation. In matrix form with $D=\operatorname{diag}(\rho_i)$ it is $\partial\boldsymbol\rho/\partial\beta\boldsymbol\mu=D+D\tilde HD$. The mixture OZ equation gives $(D+D\tilde HD)^{-1}=D^{-1}-\tilde C$ at $k=0$, which inverts to the first formula. The second follows from Gibbs-Duhem, $\dd\beta P=\sum_i\rho_i\,\dd\beta\mu_i$ at fixed $T$.

## Chemical potential: Kirkwood charging

Couple one test particle to the rest with $u_\lambda(r)$, $\lambda\in[0,1]$. Then
$$
\beta\mu^{\ex}=\rho\int_0^1\dd\lambda\int\frac{\partial\beta u_\lambda(r)}{\partial\lambda}\,g(r;\lambda)\,\dd\mathbf r .
$$
For most closures this needs the whole family $g(r;\lambda)$. The [HNC closure](../closures/hnc.md#closed-form-chemical-potential) is special: its charging integral can be done in closed form.

## Summary of the routes

| Route | Needs | Gives directly |
|---|---|---|
| Energy | $g(r)$ over the range of $u$ | $U$, then $F$ by coupling integration |
| Virial | $g(r)$, contact values for hard cores | $P$ |
| Compressibility | $\tilde c(0)$ or $\tilde h(0)$ | $\partial P/\partial\rho$, $\partial\mu_i/\partial\rho_j$ |
| Charging | $g(r;\lambda)$ for a test particle | $\mu^{\ex}$ |
