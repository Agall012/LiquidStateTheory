# Thermodynamic consistency

!!! links "Builds on / leads to"
    **Builds on:** [thermodynamic routes](../foundations/thermodynamic-routes.md), [HNC](hnc.md), [PY](percus-yevick.md), [MSA](msa.md).
    **Leads to:** [PY hard-sphere equations of state](../hard-spheres/py-hard-spheres.md#equations-of-state).

## Why the routes disagree

The three routes are derived from the exact $g$ and use different identities of statistical mechanics: the virial theorem, the fluctuation formula, and the derivative of $\ln Z$ with respect to $\beta$. An approximate $g$ satisfies none of these identities in general. For example, consistency between virial and compressibility requires
$$
\frac{\partial}{\partial\rho}\Big[\rho-\frac{2\pi\beta\rho^2}{3}\int r^3u'g\,\dd r\Big]=1-\rho\tilde c(0),
$$
which is a condition on the density derivative of $g$ that no closure written pointwise in $r$ can guarantee.

## How the classical closures fare

| Closure | Energy-virial | Virial-compressibility | Notes |
|---|---|---|---|
| HNC | consistent | inconsistent | follows from the [HNC free-energy functional](hnc.md#variational-formulation) |
| PY | (energy route undefined for hard spheres) | inconsistent | HS: virial EOS low, compressibility EOS high |
| MSA | inconsistent | inconsistent | energy route preferred; closed-form free energy for Yukawa and Coulomb tails |

For PY hard spheres the two routes bracket the simulation data, and the [Carnahan-Starling](../hard-spheres/py-hard-spheres.md#equations-of-state) equation is their weighted average,
$$
Z_{\rm CS}=\tfrac23Z_c+\tfrac13Z_v=\frac{1+\eta+\eta^2-\eta^3}{(1-\eta)^3}.
$$

## Closures that enforce consistency

These closures contain a free parameter or function chosen so that two routes agree.

- **Rogers-Young (1984).** Mix PY and HNC with $f(r)=1-e^{-\alpha r}$ and fix $\alpha$ by virial-compressibility consistency. PY at short range, HNC at long range.
- **Zerah-Hansen HMSA (1986).** The same idea with HNC and MSA, for potentials with a soft repulsive part $u_R$ and attractive part $u_A$.
- **Modified HNC (Rosenfeld and Ashcroft 1979).** Use the hard-sphere bridge function, assumed universal, with an effective diameter fixed by consistency.
- **Generalized MSA (Waisman 1973; Høye, Stell and Waisman 1976).** Add a Yukawa term to the MSA $c(r)$ outside the core, with amplitude and range chosen to reproduce a prescribed equation of state (for hard spheres, Carnahan-Starling). Because the added term is Yukawa, the problem stays within the [Yukawa MSA](../yukawa/yukawa-msa.md) and remains analytic.
- **SCOZA (Høye and Stell).** Write $c=c_{\HS}+K(\rho,T)\,w(r)$ outside the core in MSA form, and determine $K(\rho,T)$ by requiring energy-compressibility consistency. The result is a partial differential equation in $(\rho,T)$, which gives accurate critical behaviour.

## The energy route of the MSA

For the MSA with Yukawa or Coulomb tails, the energy route has an extra property: the internal energy depends on the state only through the solution of a small algebraic system (one scaling parameter $\Gamma$ for the restricted primitive model, an $M\times M$ matrix for $M$ Yukawa modes). Integrating the energy over the coupling strength then gives the free energy in closed form. This is the structure exploited throughout the [Yukawa and ionic MSA pages](../yukawa/index.md).
