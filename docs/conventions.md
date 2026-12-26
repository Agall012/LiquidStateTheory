<!-- Notation and conventions | The Fourier, Baxter and Yukawa conventions used on every page. -->
These conventions are used on every page. They follow the multi-Yukawa MSA research notes this project builds toward, so that the final pages connect without change of notation.

## Basic quantities

| Symbol | Meaning |
|---|---|
| $\beta=1/k_BT$ | inverse temperature |
| $\rho$, $\rho_i$ | number density (one component), density of species $i$ |
| $u(r)$, $u_{ij}(r)$ | pair potential |
| $f(r)=e^{-\beta u(r)}-1$ | Mayer function |
| $g(r)$ | radial distribution function (RDF) |
| $h(r)=g(r)-1$ | total correlation function |
| $c(r)$ | direct correlation function (DCF) |
| $\gamma(r)=h(r)-c(r)$ | indirect (series, chain) correlation function |
| $y(r)=g(r)e^{\beta u(r)}$ | cavity distribution function |
| $B(r)$ | bridge function, defined by $g=\exp(-\beta u+\gamma+B)$ |
| $w(r)=-k_BT\ln g(r)$ | potential of mean force |

## Hard spheres and mixtures

- Diameters $\sigma_i$, radii $s_i=\sigma_i/2$, additive contact distance $\sigma_{ij}=s_i+s_j$.
- Density moments $\zeta_k=\sum_i\rho_i\sigma_i^k$. (Many papers use $\xi_k=\frac{\pi}{6}\zeta_k$.)
- $\Delta_0=1-\frac{\pi}{6}\zeta_3$. For one component $\Delta_0=1-\eta$, with packing fraction $\eta=\pi\rho\sigma^3/6$.
- Contact values are written $g_{ij}^c=g_{ij}(\sigma_{ij}^+)$.

<div class="note">

**Two uses of eta.**

On the pages about classical results $\eta$ is the packing fraction. In the multi-Yukawa notes the symbol $\eta^{(n)}$ always carries a mode index and means something else. The superscript keeps them apart.

</div>

## Fourier transforms

For a radial function the three-dimensional Fourier transform is

$$
\tilde f(k)=\int e^{i\mathbf k\cdot\mathbf r}f(r)\,\dd\mathbf r=4\pi\int_0^\infty r^2 f(r)\,j_0(kr)\,\dd r=\frac{4\pi}{k}\int_0^\infty r\sin(kr)\,f(r)\,\dd r,
$$

with $j_0(x)=\sin x/x$, and the inverse is

$$
f(r)=\frac{1}{2\pi^2}\int_0^\infty k^2\tilde f(k)\,j_0(kr)\,\dd k.
$$

The structure factor matrix of a mixture is $\mathcal S_{ij}(k)=\delta_{ij}+\sqrt{\rho_i\rho_j}\,\tilde h_{ij}(k)$.

## Baxter normalization

The Baxter factor is written $q(r)$ (one component) or $q^B_{ij}(r)$ (mixtures), normalized so that

$$
1-\rho\tilde c(k)=\hat Q(k)\hat Q(-k),\qquad \hat Q(k)=1-\rho\int e^{ikr}q(r)\,\dd r ,
$$

and the first Baxter equation reads $2\pi r\,c(r)=-\dfrac{\dd}{\dd r}S(r)$. Baxter's original papers use $Q(r)=q(r)/2\pi$ with $\hat Q(k)=1-2\pi\rho\int e^{ikr}Q(r)\,\dd r$. For mixtures the support of $q^B_{ij}(t)$ begins at $\ell_{ij}=s_j-s_i$, so the factor is oriented and in general $q^B_{ij}\ne q^B_{ji}$.

## Yukawa interactions

A mixture of hard spheres with $M$ factorized Yukawa tails is written

$$
\beta u_{ij}(r)=\begin{cases}\infty, & r<\sigma_{ij},\\[2pt]
-\displaystyle\sum_{n=1}^{M}K_n\,d_i^{(n)}d_j^{(n)}\,\frac{e^{-z_nr}}{r}, & r\ge\sigma_{ij}.\end{cases}
$$

$K_n$ is a signed strength ($K_n>0$ is attraction between like-sign amplitudes), $z_n>0$ an inverse range and $d_i^{(n)}$ a species amplitude. The contact amplitude is $\delta_i^{(n)}=d_i^{(n)}e^{-z_ns_i}$, so that $\beta u_{ij}=-\sum_nK_n\delta_i^{(n)}\delta_j^{(n)}e^{-z_n(r-\sigma_{ij})}/r$.

Two familiar special cases:

- **One-component Yukawa fluid** with contact energy $-\varepsilon$: $\beta u(r)=-\beta\varepsilon\,\sigma\,e^{-z(r-\sigma)}/r$, so $K\delta^2=\beta\varepsilon\sigma$.
- **Primitive model electrolyte**: $\beta u_{ij}=\ell_BZ_iZ_j/r$ with Bjerrum length $\ell_B=\beta e^2/(4\pi\varepsilon_0\varepsilon_r)$. This is the limit $z\to0$ with $K=-\ell_B$ and $d_i=Z_i$. The Debye screening parameter is $\kappa^2=4\pi\ell_B\sum_i\rho_iZ_i^2$.

## Reading the boxes

<div class="result">

**Key result.**

Boxes with a crimson edge hold the results that later pages use.

</div>

<details>
<summary>Derivation</summary>

Derivations are folded into boxes like this one. Click the title to open one.

</details>
