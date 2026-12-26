<!-- Perturbation theory | Zwanzig's high-temperature expansion, the Barker-Henderson and Weeks-Chandler-Andersen theories, and where the MSA fits among them. -->
Perturbation theory treats a realistic potential as a reference with known structure plus a perturbation whose effect is averaged over that structure. For simple liquids the reference is hard spheres, and the [PY solution](../hard-spheres/py-hard-spheres.html) or its Carnahan-Starling and Verlet-Weis refinements supply $g_0(r)$.

## The high-temperature expansion

Split $u(r)=u_0(r)+u_1(r)$ and write $U_1$ for the total perturbation energy. Since $e^{-\beta U}=e^{-\beta U_0}e^{-\beta U_1}$, the configurational integral is $Z=Z_0\langle e^{-\beta U_1}\rangle_0$, and the cumulant expansion of the logarithm gives

<div class="result">

**Zwanzig expansion.**

$$
\beta F=\beta F_0+\beta\langle U_1\rangle_0-\frac{\beta^2}{2}\Big(\langle U_1^2\rangle_0-\langle U_1\rangle_0^2\Big)+O(\beta^3).
$$

For a pairwise perturbation the first-order term needs only the reference RDF:

$$
\frac{\beta F_1}{N}=\frac{\rho}{2}\int\beta u_1(r)\,g_0(r)\,\dd\mathbf r=2\pi\rho\int_0^\infty r^2\,\beta u_1(r)\,g_0(r)\,\dd r .
$$

</div>

The second-order term needs three- and four-body correlations of the reference. Barker and Henderson approximated it by treating the number of particles in each shell as fluctuating like a macroscopic volume of the reference fluid (the macroscopic compressibility approximation):

$$
\frac{\beta F_2}{N}\approx-\pi\rho\left(\frac{\partial\rho}{\partial\beta P}\right)_0\int_0^\infty r^2\,\big[\beta u_1(r)\big]^2g_0(r)\,\dd r .
$$

**The Gibbs-Bogoliubov inequality.** Jensen's inequality, $\langle e^{-\beta U_1}\rangle_0\ge e^{-\beta\langle U_1\rangle_0}$, gives $F\le F_0+\langle U_1\rangle_0$ for any reference. Minimizing the right side over a reference parameter, such as a hard-sphere diameter, gives a variational theory.

**The van der Waals limit.** Take hard spheres as the reference and approximate $g_0=1$ outside the core. Then $F_1/N=-a\rho$ with $a=-2\pi\int_\sigma^\infty r^2u_1(r)\,\dd r$, the van der Waals attraction. Perturbation theory is the systematic correction to this mean-field picture.

## Choosing the reference

A real repulsion is soft, so the reference is not exactly hard spheres. Two prescriptions dominate.

**Barker-Henderson (1967).** Split at the zero of the potential, $u_0=u$ for $r<\sigma$ and $u_1=u$ for $r>\sigma$, and replace the soft reference by hard spheres of diameter

$$
d=\int_0^\sigma\big[1-e^{-\beta u_0(r)}\big]\,\dd r ,
$$

which makes the second virial coefficients of the reference and of the hard spheres agree to first order in the softness.

**Weeks-Chandler-Andersen (1971).** Split at the minimum $r_m$ of the potential: $u_0=u+\varepsilon$ for $r<r_m$ (purely repulsive) and $u_1=-\varepsilon$ there, $u_1=u$ beyond. The reference cavity function is approximated by the hard-sphere one, $g_0(r)\approx e^{-\beta u_0(r)}y_{\HS}(r;d)$, with $d$ fixed by requiring the two fluids to have the same compressibility to first order in the difference of their Boltzmann factors:

$$
\int r^2\,y_{\HS}(r;d)\Big[e^{-\beta u_0(r)}-e^{-\beta u_{\HS}(r;d)}\Big]\dd r=0 .
$$

The integrand is the WCA "blip function". Because the attractive forces largely cancel in a dense liquid, the WCA first-order theory is accurate for the structure as well as the thermodynamics.

## Where the MSA fits

To first order in the tail strength the MSA $g$ is the PY hard-sphere $g$, so the MSA energy route reproduces first-order perturbation theory with the PY reference. Beyond first order the MSA resums the ring (chain) diagrams of $-\beta u_1$ with the hard-core constraint imposed exactly. That is the same resummation made by the optimized random phase approximation (ORPA) of Andersen and Chandler, which is the [MSA with a PY reference](../closures/msa.html#three-origins). The EXP approximation exponentiates the ORPA correction, $g_{\rm EXP}=g_0\exp(h_{\rm ORPA}-h_{0})$, which repairs the negative contact values of the MSA at strong coupling.

So the analytic [Yukawa MSA](../yukawa/yukawa-msa.html) can be read as a perturbation theory around hard spheres that is summed to all orders in a particular class of diagrams, with the advantage that its free energy is in closed form.
