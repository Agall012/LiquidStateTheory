# The Ornstein-Zernike equation

!!! links "Builds on / leads to"
    **Builds on:** [distribution functions](../foundations/distribution-functions.md), [structure factor](../foundations/structure-factor.md).
    **Leads to:** [diagrams](diagrams.md), every closure, [Baxter factorization](../hard-spheres/baxter-factorization.md).

## Definition

Ornstein and Zernike (1914) proposed that the correlation between particles 1 and 2 is the sum of a **direct** part $c(r_{12})$ and an **indirect** part propagated through a third particle, which is itself correlated with 2:

!!! result "OZ equation"
    $$
    h(r_{12})=c(r_{12})+\rho\int c(r_{13})\,h(r_{32})\,\dd\mathbf r_3 .
    $$
    For a mixture:
    $$
    h_{ij}(r)=c_{ij}(r)+\sum_k\rho_k\int c_{ik}(|\mathbf r-\mathbf r'|)\,h_{kj}(r')\,\dd\mathbf r' .
    $$

Iterating the equation gives the **chain sum**
$$
h=c+\rho\,c\ast c+\rho^2\,c\ast c\ast c+\cdots,
$$
so $h$ is the sum of all chains of direct correlations. The indirect function $\gamma=h-c=\rho\,c\ast h$ is the sum of chains with at least two links.

## Fourier and matrix forms

The convolution theorem turns OZ into algebra:
$$
\tilde h(k)=\frac{\tilde c(k)}{1-\rho\tilde c(k)},\qquad S(k)=1+\rho\tilde h(k)=\frac{1}{1-\rho\tilde c(k)} .
$$
For mixtures, with $\tilde H_{ij}=\sqrt{\rho_i\rho_j}\tilde h_{ij}$ and $\tilde C_{ij}=\sqrt{\rho_i\rho_j}\tilde c_{ij}$,
$$
(I+\tilde H)(I-\tilde C)=I,\qquad \mathcal S=(I-\tilde C)^{-1}.
$$
The symmetrized form keeps both matrices symmetric. All closures are solved in this form numerically, alternating between Fourier space (OZ) and real space (closure).

## Density-functional derivation

The OZ equation is most transparent as the statement that two functional derivatives are inverse to each other. This is the form that connects liquid state theory to classical density functional theory.

Write the intrinsic Helmholtz free energy as ideal plus excess, $\mathcal F[\rho]=k_BT\int\rho(\ln\Lambda^3\rho-1)\,\dd\mathbf r+\mathcal F_{\ex}[\rho]$, and define the direct correlation functions as derivatives of the excess part:
$$
c^{(1)}(\mathbf r;[\rho])=-\frac{\delta\beta\mathcal F_{\ex}}{\delta\rho(\mathbf r)},\qquad
c^{(2)}(\mathbf r_1,\mathbf r_2;[\rho])=\frac{\delta c^{(1)}(\mathbf r_1)}{\delta\rho(\mathbf r_2)}=-\frac{\delta^2\beta\mathcal F_{\ex}}{\delta\rho(\mathbf r_1)\delta\rho(\mathbf r_2)} .
$$
The Euler-Lagrange equation of the grand potential is
$$
\psi(\mathbf r)\equiv\beta\mu-\beta\phi(\mathbf r)=\ln\Lambda^3\rho(\mathbf r)-c^{(1)}(\mathbf r;[\rho]).
$$

!!! result "OZ as inverse response"
    $$
    \frac{\delta\psi(\mathbf r_1)}{\delta\rho(\mathbf r_2)}=\frac{\delta(\mathbf r_1-\mathbf r_2)}{\rho(\mathbf r_1)}-c^{(2)}(\mathbf r_1,\mathbf r_2),
    \qquad
    \frac{\delta\rho(\mathbf r_1)}{\delta\psi(\mathbf r_2)}=\rho(\mathbf r_1)\delta(\mathbf r_1-\mathbf r_2)+\rho(\mathbf r_1)\rho(\mathbf r_2)h(\mathbf r_1,\mathbf r_2).
    $$
    These two kernels are inverse operators. Writing out $\int\frac{\delta\rho(1)}{\delta\psi(3)}\frac{\delta\psi(3)}{\delta\rho(2)}\dd3=\delta(1-2)$ gives the inhomogeneous OZ equation
    $$
    h(1,2)=c^{(2)}(1,2)+\int c^{(2)}(1,3)\,\rho(3)\,h(3,2)\,\dd 3 ,
    $$
    which reduces to the homogeneous form for uniform $\rho$.

??? note "Derivation"
    The first kernel is the derivative of the Euler-Lagrange equation. The second is the [grand canonical response](../foundations/distribution-functions.md#functional-generation) written with $\rho^{(2)}=\rho\rho(1+h)$. Their product is
    $$
    \int\big[\rho_1\delta_{13}+\rho_1\rho_3h_{13}\big]\Big[\frac{\delta_{32}}{\rho_3}-c_{32}\Big]\dd3
    =\delta_{12}-\rho_1c_{12}+\rho_1h_{12}-\rho_1\int h_{13}\rho_3c_{32}\,\dd3 .
    $$
    Setting this equal to $\delta_{12}$ and dividing by $\rho_1$ gives $h_{12}=c_{12}+\int h_{13}\rho_3c_{32}\dd3$, which is the OZ equation (the two orderings are equivalent by symmetry of $h$ and $c$).

Two consequences used later:

- **Closures as approximate functionals.** Any approximate $\mathcal F_{\ex}$ generates a $c^{(2)}$ and hence, through OZ, a structure. Conversely the [functional-expansion derivations](../closures/overview.md#closures-from-functional-expansions) of HNC and PY treat one particle of the fluid as the source of an external field.
- **Compressibility.** At $k=0$ the inverse-response statement is $\partial\beta\mu/\partial\rho=1/\rho-\tilde c(0)$, the [compressibility route](../foundations/thermodynamic-routes.md#compressibility-route).

## Asymptotics and the original problem

Ornstein and Zernike introduced $c$ to explain critical opalescence. Assume $c(r)$ is short ranged even where $h$ is long ranged. Expanding $\tilde c(k)=\tilde c(0)-\frac{k^2}{6}4\pi\int r^4c\,\dd r+\dots$,
$$
S(k)\simeq\frac{S(0)}{1+\xi^2k^2},\qquad \xi^2=\frac{2\pi\rho}{3}\,S(0)\int_0^\infty r^4c(r)\,\dd r,
$$
whose inverse transform is $h(r)\simeq\frac{S(0)}{4\pi\rho\,\xi^2}\frac{e^{-r/\xi}}{r}$. As the critical point is approached $S(0)\to\infty$, $\xi\to\infty$, and $h$ becomes long ranged even though $c$ stays short ranged.

More generally, away from the critical point, $c(r)\to-\beta u(r)$ as $r\to\infty$. The decay of $h$ is set by the complex zeros of $1-\rho\tilde c(k)$ in the upper half plane: the pole nearest the real axis gives either monotonic or damped oscillatory decay, and the crossover between the two is the Fisher-Widom line. The same zeros reappear in the [Baxter factorization](../hard-spheres/baxter-factorization.md) as the condition that $\hat Q(k)$ has no zeros in the upper half plane.
