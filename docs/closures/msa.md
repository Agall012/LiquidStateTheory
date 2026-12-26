# Mean spherical approximation

!!! links "Builds on / leads to"
    **Builds on:** [HNC](hnc.md) (linearization), [PY](percus-yevick.md) (hard-core structure).
    **Leads to:** [hard-core Yukawa MSA](../yukawa/yukawa-msa.md), [ionic MSA](../yukawa/ionic-msa.md), [multi-Yukawa MSA](../yukawa/multi-yukawa.md), [consistency](consistency.md).

## Closure

For a hard core plus a tail, $\beta u_{ij}=\infty$ for $r<\sigma_{ij}$ and $\beta u_{ij}=\beta u^t_{ij}$ outside, the MSA (Lebowitz and Percus 1966) imposes

!!! result "MSA closure"
    $$
    h_{ij}(r)=-1\quad(r<\sigma_{ij}),\qquad c_{ij}(r)=-\beta u^t_{ij}(r)\quad(r>\sigma_{ij}).
    $$
    The first condition is exact. The second is the large-$r$ asymptote of the exact $c$, imposed at all $r$ outside the core. Inside the core $c_{ij}$ is unknown and is determined by the OZ equation.

With $u^t=0$ the MSA is the PY theory of hard spheres. In the multi-Yukawa notes the core DCF is written $c_{ij}=c^{\HS}_{ij}+c^Y_{ij}$, where $c^{\HS}_{ij}$ is the PY hard-sphere DCF at the same state; $c^Y$ is then the Yukawa correction, which is not simply the tail continued into the core.

## Three origins

1. **Spherical model.** Lebowitz and Percus obtained the MSA as the continuum analogue of the Berlin-Kac spherical model for a lattice gas with an extended hard core: the occupation constraint is replaced by a single global (spherical) constraint, which makes the model Gaussian outside the core. Hence the name.
2. **Linearized HNC.** Outside the core, expand the HNC closure $c=h-\ln(1+h)-\beta u$ to first order in $h$. This gives $c=-\beta u$; inside, keep $g=0$. The MSA is therefore "Debye-Hückel with an exact hard core".
3. **Optimized random phase approximation.** The random phase approximation $c=c_{\rm ref}-\beta u^t$ violates the core condition. Andersen and Chandler (1972) restored it by adding to $c$ inside the core the function that makes $h=-1$ there. With a PY hard-sphere reference this ORPA is the MSA.

## Why the MSA is analytically solvable

Outside the core $c$ is known exactly; inside, $h$ is known exactly. This is the same split as PY hard spheres. When $-\beta u^t$ is a finite sum of Yukawa functions $e^{-zr}/r$, its one-dimensional representation is a sum of exponentials. The Baxter factor $q(r)$ is then a polynomial in the core plus exponential tails with the same inverse ranges, and the whole problem reduces to a finite set of algebraic equations (Waisman 1973; Høye and Blum 1977). The Coulomb potential is the limit $z\to0$ of a Yukawa, and the dipolar hard-sphere MSA was solved by Wertheim (1971) by a related decomposition.

## Thermodynamics

The energy route is the natural one for the MSA, because the internal energy involves only $g$ outside the core, where the closure is the asymptotically correct one. For Yukawa and Coulomb tails, Høye and Stell (1977) showed that the energy-route free energy can be obtained in closed form. The structure is

$$
\beta\Delta F=\beta\Delta U+\text{(a cubic and quadratic function of the scaling parameters }\Gamma),
$$

for example $\beta\Delta F/V=\beta\Delta U/V+\Gamma^3/3\pi$ for the [primitive model](../yukawa/ionic-msa.md). Blum and Rosenfeld (1991) showed that the MSA free energy is the extremum of a simple functional of $\Gamma$; differentiating that functional at fixed $\Gamma$ gives the chemical potentials and pressure without differentiating the solution.

The virial and compressibility routes give different results from the energy route. The compressibility route uses $\tilde c(0)$, which includes the core part of $c$ where the MSA is least accurate.

## Weaknesses

- Outside the core, $c=-\beta u$ is exact only asymptotically. Near contact for strong coupling, the MSA $g(r)$ can become negative (for example between like-charged ions at low temperature).
- Strong attraction near the critical region: the MSA, like other closures, has a no-solution region and branch points; the physical solution is the branch continuously connected to zero coupling.
- Thermodynamic inconsistency between routes, which the [generalized MSA and SCOZA](consistency.md#closures-that-enforce-consistency) address.
