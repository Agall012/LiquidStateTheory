<!-- Fluids at walls and in pores | The FMT Euler-Lagrange equation, its planar form, and the exact contact sum rule that it satisfies at a hard wall. -->
FMT was built to describe hard spheres where the density varies on the scale of one diameter: at walls, in pores and around solutes. This page sets up the equations; no numerical solutions are shown.

## The Euler-Lagrange equation

Differentiating $\beta\mathcal F_{\ex}=\int\Phi\,\dd\mathbf r$ with respect to $\rho_i$ gives the one-body direct correlation function as a sum of convolutions:

<div class="result">

**FMT one-body direct correlation function.**

$$
c^{(1)}_i(\mathbf r)=-\sum_\alpha\int\frac{\partial\Phi}{\partial n_\alpha}(\mathbf r')\,w^{(\alpha)}_i(\mathbf r'-\mathbf r)\,\dd\mathbf r' ,
$$

and the density satisfies $\rho_i(\mathbf r)=\rho_i^b\exp\big[-\beta\phi_i(\mathbf r)+c^{(1)}_i(\mathbf r)-c^{(1)}_{i,b}\big]$.

</div>

Note the argument $\mathbf r'-\mathbf r$: the weighted densities use $w(\mathbf r-\mathbf r')$, so this is a correlation rather than a convolution. For the scalar weights the two are the same; for the odd vector weights it changes the sign. In practice the equation is solved by Picard iteration with mixing (or Anderson acceleration), each step being a set of fast Fourier transforms.

## Planar geometry

When $\rho_i$ depends only on $z$, integrating the weights over the plane reduces them to functions of $z-z'$ on $|z-z'|<R_i$:

$$
n_3(z)=\pi\sum_i\int_{z-R_i}^{z+R_i}\rho_i(z')\big[R_i^2-(z-z')^2\big]\dd z',\qquad
n_2(z)=2\pi\sum_iR_i\int_{z-R_i}^{z+R_i}\rho_i(z')\,\dd z',
$$

$$
n_{V2,z}(z)=2\pi\sum_i\int_{z-R_i}^{z+R_i}\rho_i(z')\,(z-z')\,\dd z',
$$

with $n_1,n_0,n_{V1}$ obtained by the same factors $1/4\pi R_i$ and $1/4\pi R_i^2$ inside the sum. Only the $z$ component of the vector densities survives.

<details>
<summary>Derivation of the planar weights</summary>

A sphere centred at height $z'$ cuts the plane at height $z$ in a disc of radius $s=\sqrt{R^2-(z-z')^2}$; integrating $\Theta(R-r)$ over the plane gives its area $\pi[R^2-(z-z')^2]$. For the surface weight, $\int\delta(R-r)\,\dd^2x=\int_0^\infty\delta\big(R-\sqrt{s^2+\Delta z^2}\big)2\pi s\,\dd s=2\pi R$, using $s\,\dd s=r\,\dd r$. The vector weight carries the extra factor $\Delta z/r=\Delta z/R$ on the shell, giving $2\pi\Delta z$.

</details>

## The contact theorem at a hard wall

A hard wall excludes the centres of species $i$ from $z<R_i$. Exact statistical mechanics gives the contact theorem $\beta P=\sum_i\rho_i(R_i^+)$: the bulk pressure equals the total density at contact. FMT satisfies this exactly, with the pressure of its own bulk equation of state.

<details>
<summary>Derivation</summary>

Move the wall into the fluid by $\delta$, so that $\phi_i(z)\to\phi_i(z-\delta)$. At the minimum of $\Omega$ only the explicit dependence on $\phi$ contributes:

$$
\frac{1}{A}\frac{\dd\Omega}{\dd\delta}=-\sum_i\int\rho_i(z)\,\phi_i'(z)\,\dd z .
$$

For a semi-infinite system $\Omega=-PV+\gamma A$, and moving the wall reduces the volume by $A\,\delta$, so the left side is $P$, where $P$ is the bulk pressure that the same functional gives. For a hard wall, $\rho_ie^{\beta\phi_i}$ is continuous and $e^{-\beta\phi_i}=\Theta(z-R_i)$, so $-\beta\rho_i\phi_i'=\rho_ie^{\beta\phi_i}\,\delta(z-R_i)$ and the integral is $\rho_i(R_i^+)$. The argument uses only the variational principle and translational invariance of $\mathcal F$, so it holds for any approximate functional, with its own pressure.

</details>

With the Rosenfeld functional the contact density is therefore the PY compressibility pressure; with the [White Bear functional](refinements.html#the-white-bear-functionals) it is the more accurate BMCSL pressure. This is one reason the White Bear version is preferred at walls.

## Other geometries

- **Spherical solutes and the test-particle route.** With radial symmetry the weights reduce to one-dimensional integrals in $r$, and the test-particle density around a fixed sphere gives $g(r)$, as described on the [bulk-structure page](bulk-structure.html#the-test-particle-route).
- **Slit pores and confinement.** Two walls give oscillatory solvation forces and capillary effects; in narrow pores the functional is probed close to its quasi-two-dimensional and quasi-one-dimensional limits, which is where the [refinements](refinements.html) matter.
- **Mixtures at walls.** The same weights handle any size ratio, which is why FMT is used for depletion and size segregation at surfaces.
