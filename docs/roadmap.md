<!-- Roadmap | How the topics depend on each other, and three threads that run through the notes. -->
{{roadmap}}

## Three threads to follow

**The closure thread.** [OZ](oz/ornstein-zernike.html) leaves one equation for two unknown functions. The [diagrammatic analysis](oz/diagrams.html) shows that the missing equation is the exact relation $g=\exp(-\beta u+h-c+B)$ with an unknown bridge function $B$. Every closure is an approximation to $B$: [HNC](closures/hnc.html) sets $B=0$, [PY](closures/percus-yevick.html) sets $B=\ln(1+\gamma)-\gamma$, and the [MSA](closures/msa.html) linearizes HNC outside a hard core.

**The factorization thread.** The [one-dimensional representation](foundations/structure-factor.html#the-one-dimensional-representation) of a radial Fourier transform turns the OZ equation into a convolution on a line. When $c(r)$ has finite range, or finite range plus exponential tails, [Baxter's factorization](hard-spheres/baxter-factorization.html) splits $1-\rho\tilde c(k)$ into a product of two functions analytic in opposite half planes. This gives two real-space equations that are solved in closed form for [PY hard spheres](hard-spheres/py-hard-spheres.html), [mixtures](hard-spheres/mixtures.html), [sticky spheres](hard-spheres/sticky-spheres.html), and the [Yukawa](yukawa/yukawa-msa.html), [ionic](yukawa/ionic-msa.html) and [multi-Yukawa](yukawa/multi-yukawa.html) MSA.

**The thermodynamics thread.** The [three routes](foundations/thermodynamic-routes.html) give different answers for any approximate closure. The [consistency page](closures/consistency.html) shows why, and why the MSA energy route is special: for Yukawa and Coulomb tails the MSA internal energy and free energy depend on the state only through a small number of scaling parameters $\Gamma$.
