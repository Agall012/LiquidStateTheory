# Distribution functions

!!! links "Builds on / leads to"
    **Builds on:** classical statistical mechanics (canonical and grand canonical ensembles).
    **Leads to:** [thermodynamic routes](thermodynamic-routes.md), [structure factor](structure-factor.md), [Ornstein-Zernike](../oz/ornstein-zernike.md).

## Reduced densities

Consider $N$ classical particles in volume $V$ with potential energy $U_N(\mathbf r^N)$ and configurational integral $Z_N=\int e^{-\beta U_N}\,\dd\mathbf r^N$. The $n$-particle density is
$$
\rho^{(n)}_N(\mathbf r_1,\dots,\mathbf r_n)=\frac{N!}{(N-n)!}\,\frac{1}{Z_N}\int e^{-\beta U_N(\mathbf r^N)}\,\dd\mathbf r_{n+1}\cdots \dd\mathbf r_N .
$$
It is the probability density of finding *some* particle at $\mathbf r_1$, another at $\mathbf r_2$, and so on. Its normalization is $\int\rho^{(n)}_N\,\dd\mathbf r^n=N!/(N-n)!$.

In the grand canonical ensemble with activity $z=e^{\beta\mu}/\Lambda^3$ and grand partition function $\Xi=\sum_N z^NZ_N/N!$,
$$
\rho^{(n)}(\mathbf r^n)=\frac{1}{\Xi}\sum_{N\ge n}\frac{z^N}{(N-n)!}\int e^{-\beta U_N}\,\dd\mathbf r_{n+1}\cdots\dd\mathbf r_N ,
\qquad \int\rho^{(2)}\,\dd\mathbf r_1\dd\mathbf r_2=\langle N(N-1)\rangle .
$$

The $n$-particle distribution functions are $g^{(n)}=\rho^{(n)}/\prod_i\rho^{(1)}(\mathbf r_i)$. For a homogeneous isotropic fluid $\rho^{(1)}=\rho$ and $g^{(2)}(\mathbf r_1,\mathbf r_2)=g(r_{12})$, the **radial distribution function**. With a particle fixed at the origin, $\rho g(r)$ is the mean density at distance $r$.

!!! result "Definitions used everywhere"
    $$
    h(r)=g(r)-1,\qquad y(r)=e^{\beta u(r)}g(r),\qquad w(r)=-k_BT\ln g(r).
    $$
    For a mixture, $\rho^{(2)}_{ij}(r)=\rho_i\rho_jg_{ij}(r)$ and $h_{ij}=g_{ij}-1$.

## Functional generation

Put the fluid in an external potential $\phi(\mathbf r)$ and define $\psi(\mathbf r)=\beta\mu-\beta\phi(\mathbf r)$. Then $\ln\Xi$ generates the densities:
$$
\rho^{(1)}(\mathbf r)=\frac{\delta\ln\Xi}{\delta\psi(\mathbf r)},\qquad
\frac{\delta\rho^{(1)}(\mathbf r_1)}{\delta\psi(\mathbf r_2)}=\rho^{(2)}(\mathbf r_1,\mathbf r_2)-\rho^{(1)}(\mathbf r_1)\rho^{(1)}(\mathbf r_2)+\delta(\mathbf r_1-\mathbf r_2)\rho^{(1)}(\mathbf r_1).
$$

??? note "Derivation"
    Write $\Xi=\sum_N\frac{1}{N!\Lambda^{3N}}\int\exp\big[\sum_{a=1}^N\psi(\mathbf r_a)-\beta U_N\big]\dd\mathbf r^N$. The derivative with respect to $\psi(\mathbf r)$ brings down $\sum_a\delta(\mathbf r-\mathbf r_a)$, the microscopic density $\hat\rho(\mathbf r)$, so $\delta\ln\Xi/\delta\psi=\langle\hat\rho(\mathbf r)\rangle=\rho^{(1)}$. A second derivative gives the connected correlation $\langle\hat\rho(\mathbf r_1)\hat\rho(\mathbf r_2)\rangle-\langle\hat\rho(\mathbf r_1)\rangle\langle\hat\rho(\mathbf r_2)\rangle$. Splitting $\langle\hat\rho\hat\rho\rangle$ into $a\ne b$ terms ($\rho^{(2)}$) and $a=b$ terms ($\delta(\mathbf r_1-\mathbf r_2)\rho^{(1)}$) gives the result.

For the homogeneous fluid the second derivative is $\rho\,\delta(\mathbf r_{12})+\rho^2h(r_{12})$. This density-response function is the starting point of the [density-functional derivation of OZ](../oz/ornstein-zernike.md#density-functional-derivation).

## Fluctuations and the compressibility sum rule

Integrating the pair density over both positions in the grand ensemble gives
$$
\frac{\langle N^2\rangle-\langle N\rangle^2}{\langle N\rangle}=1+\rho\int h(r)\,\dd\mathbf r .
$$
The left side equals $\rho k_BT\kappa_T$ by the thermodynamics of the grand ensemble. This is the [compressibility route](thermodynamic-routes.md#compressibility-route).

## Low-density expansion

At low density only pairs matter and $g(r)=e^{-\beta u(r)}[1+O(\rho)]$. The first correction comes from a third particle interacting with both:
$$
y(r_{12})=1+\rho\int f(r_{13})f(r_{23})\,\dd\mathbf r_3+O(\rho^2).
$$
The full expansion of $y$ in powers of $\rho$, organized by graphs, is developed in the [diagrammatic foundations](../oz/diagrams.md). Note that $y$ is continuous even where $u$ is singular. For hard spheres $y(r)$ is smooth through $r=\sigma$ while $g$ jumps from $0$ to $g(\sigma^+)$, and $c(r)=-y(r)$ inside the core in the PY approximation.

## The Yvon-Born-Green hierarchy

Differentiating the definition of $\rho^{(2)}$ with respect to $\mathbf r_1$ gives an exact relation to $\rho^{(3)}$, for pairwise additive potentials:
$$
-k_BT\,\nabla_1\rho^{(2)}(\mathbf r_1,\mathbf r_2)=\rho^{(2)}(\mathbf r_1,\mathbf r_2)\nabla_1u(r_{12})+\int\rho^{(3)}(\mathbf r_1,\mathbf r_2,\mathbf r_3)\nabla_1u(r_{13})\,\dd\mathbf r_3 .
$$
Equivalently, the mean force on particle 1 is $-\nabla_1w(r_{12})$, the direct force plus the averaged force of all other particles. This is why $w$ is called the potential of mean force. Closing the hierarchy with Kirkwood's superposition $g^{(3)}\approx g(r_{12})g(r_{13})g(r_{23})$ gives the Born-Green-Yvon integral equation. That closure is less accurate than the OZ-based closures below and is not developed further here, but it is historically the first integral equation theory of liquids.
