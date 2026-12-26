<!-- Bulk structure from FMT | The second functional derivative of the Rosenfeld functional in a uniform fluid is the Percus-Yevick direct correlation function, for any mixture. -->
A density functional for a uniform fluid gives the direct correlation function by differentiating twice. For the Rosenfeld functional the result is exactly the Percus-Yevick DCF of [Wertheim and Thiele](../hard-spheres/py-hard-spheres.html#solution-by-baxter-s-method) and [Lebowitz](../hard-spheres/mixtures.html). FMT and the Baxter solution are two descriptions of one theory.

## The second derivative

Since $\Phi$ depends on the densities only through the $n_\alpha$, the chain rule gives, in a uniform fluid,

$$
c_{ij}(|\mathbf r_1-\mathbf r_2|)=-\sum_{\alpha,\beta}\Phi_{\alpha\beta}\int w^{(\alpha)}_i(\mathbf r-\mathbf r_1)\,w^{(\beta)}_j(\mathbf r-\mathbf r_2)\,\dd\mathbf r,
\qquad \Phi_{\alpha\beta}=\frac{\partial^2\Phi}{\partial n_\alpha\partial n_\beta}\Big|_{\rm bulk}.
$$

In Fourier space the convolution becomes a product:

<div class="result">

**FMT direct correlation function.**

$$
\tilde c_{ij}(k)=-\sum_{\alpha,\beta\in\{0,1,2,3\}}\Phi_{\alpha\beta}\,\hat w^{(\alpha)}_i\hat w^{(\beta)}_j
-\Phi_{V1V2}\big(v^{(1)}_iv^{(2)}_j+v^{(2)}_iv^{(1)}_j\big)-\Phi_{V2V2}\,v^{(2)}_iv^{(2)}_j ,
$$

with $v^{(2)}_i=4\pi R_i^2j_1(kR_i)$, $v^{(1)}_i=R_ij_1(kR_i)$, and in bulk

$$
\Phi_{V1V2}=-\frac{1}{1-n_3},\qquad \Phi_{V2V2}=-\frac{n_2}{4\pi(1-n_3)^2}.
$$

</div>

The scalar second derivatives are elementary; for example $\Phi_{03}=1/(1-n_3)$, $\Phi_{12}=1/(1-n_3)$, $\Phi_{22}=n_2/[4\pi(1-n_3)^2]$, $\Phi_{33}=n_0/(1-n_3)^2+2n_1n_2/(1-n_3)^3+n_2^3/[4\pi(1-n_3)^4]$.

## Comparison with Percus-Yevick

Because every weight vanishes beyond $R_i$, $c_{ij}(r)$ vanishes for $r>R_i+R_j=\sigma_{ij}$. That is already the PY structure. The remarkable fact is that the core part agrees too.

<div class="result">

**Rosenfeld's theorem.** For any additive hard-sphere mixture at any density, the FMT $c_{ij}(r)$ above equals the PY $c_{ij}(r)$. For one component it is the cubic

$$
c(r)=-\lambda_1-6\eta\lambda_2\frac{r}{\sigma}-\frac{\eta\lambda_1}{2}\Big(\frac r\sigma\Big)^3\qquad(r<\sigma).
$$

</div>

**Checks.** The FMT $\tilde c(k)$ has been compared numerically with the transform of the PY cubic for one component at $\eta=0.35$, and with $I-\mathcal Q\mathcal Q^\dagger$ built from the [oriented Baxter factor](../hard-spheres/mixtures.html#the-core-forces-a-quadratic) for a binary mixture with diameter ratio $1.6$; they agree to machine precision at all wavevectors tried. Setting the coefficient of $n_2\,\mathbf n_{V2}^2$ to zero instead of $-3$ changes $\tilde c(k)$ visibly (by about $2\%$ at $k\sigma=2$ and by an order of magnitude at $k\sigma=5.5$), which is how that coefficient is fixed.

## Why it works

The PY DCF of hard spheres is a low-order polynomial in $r$ in the core, and the [Baxter factor](../hard-spheres/mixtures.html#the-finite-rank-structure) has rank two. Both facts say that the PY structure is built from a small number of separable pieces, one function of each species multiplied together. FMT makes the pieces explicit: they are the weights of each sphere, and the coefficients that multiply them are the second derivatives of $\Phi$.

This also explains a limitation. Any functional with this structure gives PY-like structure in the bulk. Improving the bulk equation of state, as the [White Bear functional](refinements.html#the-white-bear-functionals) does, slightly changes $c(r)$ away from PY.

## The test-particle route

Fixing one sphere at the origin and minimizing the functional gives $g(r)$ directly. For FMT this test-particle $g(r)$ is generally closer to simulation than PY near contact, especially with the White Bear functional. It differs from the $g(r)$ obtained from the FMT $c(r)$ through OZ, which is just the PY $g(r)$; the difference measures the inconsistency of the functional, as discussed for closures on the [consistency page](../closures/consistency.html).
