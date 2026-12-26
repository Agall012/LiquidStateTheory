<!-- Fundamental measure theory | Rosenfeld's density functional for hard-sphere mixtures, built from the geometry of a single sphere, whose bulk limit is the PY and scaled-particle theory. -->
Classical density functional theory needs the excess free energy $\mathcal F_{\ex}[\{\rho_i\}]$ of an inhomogeneous fluid. For hard spheres, Rosenfeld (1989) found a functional whose bulk limit is the [PY compressibility and scaled particle results](../hard-spheres/mixtures.html#scaled-particle-theory) and whose second functional derivative in bulk is the [PY direct correlation function](../hard-spheres/py-hard-spheres.html#solution-by-baxter-s-method). It is built entirely from weighted densities that measure the geometry of a single sphere.

## The functional framework

As on the [OZ page](../oz/ornstein-zernike.html#density-functional-derivation), the equilibrium density minimizes the grand potential, and

$$
\ln\Lambda_i^3\rho_i(\mathbf r)-c^{(1)}_i(\mathbf r)=\beta\mu_i-\beta\phi_i(\mathbf r),\qquad
c^{(1)}_i=-\frac{\delta\beta\mathcal F_{\ex}}{\delta\rho_i(\mathbf r)},\qquad
c_{ij}(\mathbf r_1,\mathbf r_2)=-\frac{\delta^2\beta\mathcal F_{\ex}}{\delta\rho_i(\mathbf r_1)\,\delta\rho_j(\mathbf r_2)} .
$$

Any approximate functional therefore defines a closure, through its bulk $c_{ij}$ and the OZ equation, and any bulk equation of state is a constraint on the functional.

## Weighted densities

For a sphere of radius $R_i=s_i$, define the weight functions

$$
w^{(3)}_i(r)=\Theta(R_i-r),\qquad w^{(2)}_i(r)=\delta(R_i-r),\qquad \mathbf w^{(V2)}_i(\mathbf r)=\frac{\mathbf r}{r}\,\delta(R_i-r),
$$

$$
w^{(1)}_i=\frac{w^{(2)}_i}{4\pi R_i},\qquad w^{(0)}_i=\frac{w^{(2)}_i}{4\pi R_i^2},\qquad \mathbf w^{(V1)}_i=\frac{\mathbf w^{(V2)}_i}{4\pi R_i}.
$$

Their integrals are the volume, surface area, mean radius of curvature and Euler characteristic of the sphere: $\frac43\pi R_i^3$, $4\pi R_i^2$, $R_i$ and $1$. The weighted densities are convolutions with the density profiles, $n_\alpha(\mathbf r)=\sum_i\int\rho_i(\mathbf r')\,w^{(\alpha)}_i(\mathbf r-\mathbf r')\,\dd\mathbf r'$.

<div class="result">

**Rosenfeld's deconvolution of the Mayer function.** For hard spheres $i$ and $j$,

$$
-f_{ij}=w^{(3)}_i\ast w^{(0)}_j+w^{(0)}_i\ast w^{(3)}_j+w^{(2)}_i\ast w^{(1)}_j+w^{(1)}_i\ast w^{(2)}_j-\mathbf w^{(V2)}_i\ast\mathbf w^{(V1)}_j-\mathbf w^{(V1)}_i\ast\mathbf w^{(V2)}_j .
$$

The overlap of two spheres is a sum of products of single-sphere measures. This is the Gauss-Bonnet theorem applied to the overlap region.

</div>

## The Rosenfeld functional

Write $\beta\mathcal F_{\ex}=\int\Phi(\{n_\alpha(\mathbf r)\})\,\dd\mathbf r$. Three requirements fix $\Phi$: the exact second virial coefficient (from the deconvolution), dimensional analysis (each term of $\Phi$ has dimensions of inverse volume), and the scaled-particle condition that $\partial\Phi/\partial n_3$ equals the bulk pressure for an infinitely large particle. The result is

<div class="result">

**Rosenfeld (1989).**

$$
\Phi=-n_0\ln(1-n_3)+\frac{n_1n_2-\mathbf n_{V1}\cdot\mathbf n_{V2}}{1-n_3}+\frac{n_2^3-3n_2\,\mathbf n_{V2}\cdot\mathbf n_{V2}}{24\pi(1-n_3)^2}.
$$

</div>

<details>
<summary>Derivation of the bulk limit</summary>

In a uniform fluid the vector densities vanish and, in the notation of the [conventions page](../conventions.html#hard-spheres-and-mixtures),

$$
n_0=\zeta_0,\qquad n_1=\tfrac12\zeta_1,\qquad n_2=\pi\zeta_2,\qquad n_3=\tfrac\pi6\zeta_3=1-\Delta_0 .
$$

The pressure follows from $\beta P=\sum_i\rho_i\,\partial(\Phi+\Phi_{\rm id})/\partial\rho_i-(\Phi+\Phi_{\rm id})$, which for $\Phi$ homogeneous in the densities gives

$$
\beta P=\frac{n_0}{1-n_3}+\frac{n_1n_2}{(1-n_3)^2}+\frac{n_2^3}{12\pi(1-n_3)^3}
=\frac{\zeta_0}{\Delta_0}+\frac{\pi\zeta_1\zeta_2}{2\Delta_0^2}+\frac{\pi^2\zeta_2^3}{12\Delta_0^3},
$$

the PY compressibility (scaled particle) equation of state of the [mixtures page](../hard-spheres/mixtures.html#equations-of-state).

</details>

Two properties make this functional more than a fit:

- **Bulk structure.** Its second functional derivative in a uniform fluid is the PY direct correlation function $c_{ij}(r)$ of Lebowitz, including the cubic polynomial of [Wertheim and Thiele](../hard-spheres/py-hard-spheres.html#solution-by-baxter-s-method). The density functional and the Baxter solution are two descriptions of the same theory.
- **Dimensional crossover.** Restricting the density to a plane or a line, the functional gives sensible two- and one-dimensional hard-disk and hard-rod free energies; for the one-dimensional limit it reduces to Percus's exact hard-rod functional. Rosenfeld's original form fails in the zero-dimensional limit (a cavity holding at most one sphere), which Tarazona's tensor weights repair and which matters for freezing.

## The White Bear functional

Replacing the PY bulk input by the more accurate BMCSL equation of state, Roth, Evans, Lang and Kahl (2002), and independently Yu and Wu (2002), obtained

$$
\Phi_{\rm WB}=-n_0\ln(1-n_3)+\frac{n_1n_2-\mathbf n_{V1}\cdot\mathbf n_{V2}}{1-n_3}
+\big(n_2^3-3n_2\,\mathbf n_{V2}\cdot\mathbf n_{V2}\big)\,\frac{n_3+(1-n_3)^2\ln(1-n_3)}{36\pi\,n_3^2(1-n_3)^2}.
$$

As $n_3\to0$ the last factor tends to $1/[24\pi(1-n_3)^2]$, so the low-density limit is unchanged, while the bulk pressure becomes [BMCSL](../hard-spheres/mixtures.html#equations-of-state).

## Beyond hard spheres

Functionals for fluids with Yukawa or Coulomb tails are usually written as a hard-sphere FMT term plus a correction expanded around a bulk direct correlation function. The analytic MSA results of the [Yukawa](../yukawa/yukawa-msa.html) and [ionic](../yukawa/ionic-msa.html) pages make that bulk direct correlation function available in closed form, which is one reason the MSA appears so often in density functional theory for charged and attractive fluids.
