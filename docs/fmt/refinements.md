<!-- Refinements of FMT | Dimensional crossover, the zero-dimensional cavity, Tarazona's tensor term and the White Bear functionals. -->
Rosenfeld's functional is excellent for fluids, but two of its limits expose problems. Fixing them gave the modern versions of FMT.

## Dimensional crossover

A functional for three-dimensional spheres can be tested by forcing the density into lower dimensions.

- **One dimension.** Confining the centres to a line, the Rosenfeld functional reduces to Percus's exact functional for hard rods (1976). This is a strong check, since it is an exact result that was not used in the construction.
- **Two dimensions.** Confining the centres to a plane gives a reasonable but not exact hard-disk functional.
- **Zero dimensions.** Consider a cavity so small that it can hold at most one sphere, with mean occupation $\bar\eta\le1$. The exact excess free energy is

  $$
  \beta F^{\ex}_{0D}=(1-\bar\eta)\ln(1-\bar\eta)+\bar\eta .
  $$

  For density profiles concentrated at a point, the vector densities can grow as large as the scalar ones, and the Rosenfeld term $n_2^3-3n_2\,\mathbf n_{V2}^2$ becomes negative and large. The functional then fails to reproduce the 0D limit and gives a divergent, unphysical free energy for the strongly peaked densities of a crystal.

The 0D limit matters because a crystal is a lattice of nearly zero-dimensional cages. A functional that fails it cannot describe freezing.

## The $q_3$ correction

Rosenfeld, Schmidt, Löwen and Tarazona (1997) replaced the third term by

$$
\Phi_3=\frac{n_2^3\,(1-\xi^2)^3}{24\pi(1-n_3)^2},\qquad \xi=\frac{|\mathbf n_{V2}|}{n_2}.
$$

It agrees with Rosenfeld's term to second order in $\xi$, so the bulk thermodynamics and the bulk DCF at that order are unchanged, and it vanishes when $\xi\to1$, which is the 0D configuration. With it, FMT describes the hard-sphere fluid-solid transition.

## Tarazona's tensor term

Tarazona (2000) introduced a second-rank tensor weighted density,

$$
T_{ab}(\mathbf r)=\sum_i\int\rho_i(\mathbf r')\,\frac{(r-r')_a(r-r')_b}{|\mathbf r-\mathbf r'|^2}\,\delta\big(R_i-|\mathbf r-\mathbf r'|\big)\,\dd\mathbf r',
$$

and the third term

$$
\Phi_3=\frac{3}{16\pi(1-n_3)^2}\Big[\mathbf n_{V2}\cdot T\cdot\mathbf n_{V2}-n_2\,\mathbf n_{V2}\cdot\mathbf n_{V2}-\operatorname{Tr}T^3+n_2\operatorname{Tr}T^2\Big].
$$

In a uniform fluid $T=\frac{n_2}{3}I$, so $\operatorname{Tr}T^2=n_2^2/3$, $\operatorname{Tr}T^3=n_2^3/9$, and the bracket is $\frac29n_2^3$: the term reduces to Rosenfeld's $n_2^3/[24\pi(1-n_3)^2]$. The tensor term recovers the exact 0D limit for spherical cavities and gives accurate crystal free energies.

## The White Bear functionals

The Rosenfeld bulk limit is the PY compressibility equation of state, which overestimates the pressure at high density. Roth, Evans, Lang and Kahl (2002), and independently Yu and Wu (2002), modified the third term so that the bulk limit is the BMCSL equation of state:

<div class="result">

**White Bear functional.**

$$
\Phi_{\rm WB}=-n_0\ln(1-n_3)+\frac{n_1n_2-\mathbf n_{V1}\cdot\mathbf n_{V2}}{1-n_3}
+\big(n_2^3-3n_2\,\mathbf n_{V2}\cdot\mathbf n_{V2}\big)\,\frac{n_3+(1-n_3)^2\ln(1-n_3)}{36\pi\,n_3^2(1-n_3)^2}.
$$

As $n_3\to0$ the last factor tends to $1/[24\pi(1-n_3)^2]$, so the exact low-density limit is kept.

</div>

<details>
<summary>Check of the low-density limit</summary>

Expand $(1-n_3)^2\ln(1-n_3)=-n_3+\frac32n_3^2-\frac13n_3^3+O(n_3^4)$. Then $n_3+(1-n_3)^2\ln(1-n_3)=\frac32n_3^2+O(n_3^3)$, and the factor is $\frac{3/2}{36\pi}=\frac{1}{24\pi}$ at leading order.

</details>

The price is that the White Bear functional no longer satisfies the scaled-particle condition $\partial\Phi/\partial n_3=\beta P$ exactly, so the chemical potential of a large solute is slightly inconsistent with the pressure. Hansen-Goos and Roth (2006) restored that consistency in the **White Bear Mark II** functional by also modifying the coefficient of the $n_1n_2$ term. The q3 or tensor modifications can be applied to either White Bear version.

## Which version to use

| Version | Bulk equation of state | 0D limit | Typical use |
|---|---|---|---|
| Rosenfeld (1989) | PY compressibility | fails | fluids; analytic link to PY |
| Rosenfeld q3 (1997) | PY compressibility | correct | freezing |
| Tarazona tensor (2000) | PY compressibility | correct | crystals |
| White Bear (2002) | BMCSL | fails unless tensor/q3 added | fluids at walls and in pores |
| White Bear II (2006) | close to BMCSL, consistent | as above | accurate adsorption and solvation |
