<!-- Classical density functional theory | The grand potential as a functional of the density, the direct correlation functions as its derivatives, and why hard spheres need a special functional. -->
Classical density functional theory (DFT) is the framework that FMT lives in. It turns the statistical mechanics of an inhomogeneous fluid into the minimization of a functional of the one-body density.

## The variational principle

For a fluid of species $i$ in external potentials $\phi_i(\mathbf r)$, at temperature $T$ and chemical potentials $\mu_i$, define

$$
\Omega[\{\rho_i\}]=\mathcal F[\{\rho_i\}]+\sum_i\int\rho_i(\mathbf r)\big[\phi_i(\mathbf r)-\mu_i\big]\dd\mathbf r .
$$

Mermin's theorem (extended to classical fluids by Evans, 1979) states that the intrinsic free energy $\mathcal F$ is a unique functional of the densities, independent of $\phi_i$, and that $\Omega$ is minimized by the equilibrium densities, where it equals the grand potential.

<div class="result">

**Euler-Lagrange equation.** Split $\mathcal F=\mathcal F_{\rm id}+\mathcal F_{\ex}$ with $\beta\mathcal F_{\rm id}=\sum_i\int\rho_i\big[\ln(\Lambda_i^3\rho_i)-1\big]\dd\mathbf r$. Then

$$
\rho_i(\mathbf r)=\Lambda_i^{-3}\exp\Big[\beta\mu_i-\beta\phi_i(\mathbf r)+c^{(1)}_i(\mathbf r)\Big],\qquad
c^{(1)}_i(\mathbf r)=-\frac{\delta\beta\mathcal F_{\ex}}{\delta\rho_i(\mathbf r)} .
$$

In terms of the bulk density, $\rho_i(\mathbf r)=\rho_i^b\exp\big[-\beta\phi_i(\mathbf r)+c^{(1)}_i(\mathbf r)-c^{(1)}_{i,b}\big]$.

</div>

The one-body direct correlation function $c^{(1)}_i$ is the excess part of the local chemical potential, $-k_BTc^{(1)}_i$. Without it this is the barometric (ideal gas) law.

## The correlation hierarchy

Higher derivatives define the direct correlation functions:

$$
c^{(2)}_{ij}(\mathbf r_1,\mathbf r_2)=\frac{\delta c^{(1)}_i(\mathbf r_1)}{\delta\rho_j(\mathbf r_2)}=-\frac{\delta^2\beta\mathcal F_{\ex}}{\delta\rho_i(\mathbf r_1)\,\delta\rho_j(\mathbf r_2)} .
$$

As shown on the [OZ page](../oz/ornstein-zernike.html#density-functional-derivation), $c^{(2)}$ is linked to $h$ by the OZ equation, because the two density-response kernels are inverse operators. So a free-energy functional is a closure, and a closure is a statement about $\mathcal F_{\ex}$.

Two exact consequences:

- **The bulk limit.** For uniform densities, $\beta\mathcal F_{\ex}/V$ is the excess free energy density and the bulk $c^{(2)}_{ij}(r)$ is the bulk direct correlation function. A good functional must give both correctly.
- **The test-particle route (Percus).** Fix one particle of species $j$ at the origin and let it act as the external potential $\phi_i=u_{ij}$. The minimizing density is $\rho_i(r)=\rho_ig_{ij}(r)$. This gives $g$ from a functional without the OZ equation; with an approximate functional it generally differs from the $g$ that the same functional gives through $c^{(2)}$ and OZ.

## Why hard spheres need a special functional

The simplest approximations treat the excess free energy as local or as a function of a smoothed density.

**Local density approximation (LDA).** $\beta\mathcal F_{\ex}\approx\int f_{\ex}(\rho(\mathbf r))\,\dd\mathbf r$ with $f_{\ex}$ the bulk excess free energy density. Near a hard wall the density varies on the scale of one diameter, and the LDA fails completely: it gives no layering and can predict local packing fractions above close packing.

**Weighted density approximations.** Tarazona (1985) and Curtin and Ashcroft (1985) evaluated the bulk excess free energy per particle at a smoothed density $\bar\rho(\mathbf r)=\int\rho(\mathbf r')w(|\mathbf r-\mathbf r'|;\bar\rho)\,\dd\mathbf r'$, with the weight chosen so that the functional reproduces the bulk $c^{(2)}$. These describe layering and freezing qualitatively, but the weight must be constructed numerically and the generalization to mixtures is awkward.

FMT replaces a single density-dependent weight by several fixed weights, derived from the geometry of one sphere, and gets mixtures for free.
