<!-- FMT beyond hard spheres | Adding attractions, chain connectivity, association and electrostatics to a fundamental measure reference. -->
Most applications use FMT as the hard-sphere part of a larger functional. The other parts are taken from the theories developed earlier in these notes.

## The general structure

$$
\beta\mathcal F_{\ex}=\beta\mathcal F_{\HS}^{\rm FMT}+\beta\mathcal F_{\rm att}+\beta\mathcal F_{\rm chain}+\beta\mathcal F_{\rm assoc}+\beta\mathcal F_{\rm el}+\dots
$$

Each term is chosen so that its bulk limit is a good bulk theory. The hard-sphere term supplies the packing structure; the rest is added on top.

## Attractions

**Mean field.** The simplest choice is

$$
\beta\mathcal F_{\rm att}=\frac12\sum_{ij}\iint\rho_i(\mathbf r)\rho_j(\mathbf r')\,\beta u^{\rm att}_{ij}(|\mathbf r-\mathbf r'|)\,\dd\mathbf r\,\dd\mathbf r' ,
$$

the inhomogeneous form of the van der Waals term of [perturbation theory](../beyond/perturbation-theory.html#the-high-temperature-expansion). It gives qualitatively correct wetting and capillary condensation.

**Bulk-correlation expansions.** A better choice expands the excess free energy beyond hard spheres to second order around the bulk fluid,

$$
\beta\mathcal F_{\rm corr}\approx-\frac12\sum_{ij}\iint\Delta c_{ij}(|\mathbf r-\mathbf r'|)\,\Delta\rho_i(\mathbf r)\,\Delta\rho_j(\mathbf r')\,\dd\mathbf r\,\dd\mathbf r' ,
$$

where $\Delta c_{ij}=c_{ij}-c^{\HS}_{ij}$ is the part of the bulk DCF not already in the hard-sphere functional and $\Delta\rho_i=\rho_i-\rho_i^b$. This is where the integral-equation theories enter: the [MSA](../closures/msa.html) supplies $\Delta c_{ij}$ in closed form for [Yukawa](../yukawa/yukawa-msa.html) and [Coulomb](../yukawa/ionic-msa.html) tails.

## Chains and association

Wertheim's thermodynamic perturbation theory treats association and chain connectivity through the fraction of unbonded sites. Yu and Wu (2002) wrote it as a functional of the FMT weighted densities, replacing the bulk contact value $g^{\HS}(\sigma)$ by the same expression evaluated with local $n_\alpha$. This gives the inhomogeneous version of SAFT, used for polymers and associating fluids at interfaces.

## Electrostatics

For charged hard spheres the functional usually has three parts: the FMT hard-sphere term, the mean-field Coulomb (Poisson) term, and a correction for ionic correlations. Rosenfeld (1993) built an early version for Yukawa-charged hard spheres using the bulk MSA direct correlation functions. Later functionals expand around a reference bulk fluid with the MSA $\Delta c_{ij}$, or use MSA-based weighted densities. In all of them, the analytic MSA of the [Yukawa part](../yukawa/index.html) is what makes the correlation term explicit.

## Where this leads

The pages on [hard spheres](../hard-spheres/index.html) and the [MSA](../yukawa/index.html) give the bulk inputs; this part gives the inhomogeneous framework that uses them.
