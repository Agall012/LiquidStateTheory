# Structure factor and transforms

!!! links "Builds on / leads to"
    **Builds on:** [distribution functions](distribution-functions.md).
    **Leads to:** [OZ in Fourier space](../oz/ornstein-zernike.md), [Baxter factorization](../hard-spheres/baxter-factorization.md).

## Static structure factor

With $\hat\rho_{\mathbf k}=\sum_ae^{-i\mathbf k\cdot\mathbf r_a}$, the static structure factor measured in X-ray or neutron scattering is
$$
S(k)=\frac1N\langle\hat\rho_{\mathbf k}\hat\rho_{-\mathbf k}\rangle=1+\rho\tilde h(k)\qquad(k\neq0).
$$
For a mixture, the Ashcroft-Langreth partial structure factors are
$$
\mathcal S_{ij}(k)=\delta_{ij}+\sqrt{\rho_i\rho_j}\,\tilde h_{ij}(k).
$$
As $k\to0$, $S(0)=\rho k_BT\kappa_T$, the [compressibility route](thermodynamic-routes.md#compressibility-route). At large $k$, $S(k)\to1$, and for hard cores the approach is governed by the contact value: $S(k)-1\sim4\pi\rho\sigma\,g(\sigma^+)\cos(k\sigma)/k^2$.

## Radial Fourier transforms

For a radial function,
$$
\tilde f(k)=\frac{4\pi}{k}\int_0^\infty r\sin(kr)f(r)\,\dd r,
\qquad
f(r)=\frac{1}{2\pi^2r}\int_0^\infty k\sin(kr)\tilde f(k)\,\dd k .
$$
So $r f(r)$ and $k\tilde f(k)$ are sine-transform pairs. Two consequences:

- Small $k$: $\tilde f(k)=\tilde f(0)-\frac{k^2}{6}\,4\pi\int r^4f\,\dd r+O(k^4)$, from $j_0(x)=1-x^2/6+\dots$.
- Large $k$: a jump of $f$ at $r=\sigma$ produces a $\cos(k\sigma)/k^2$ tail; a jump in $f'$ produces $\sin(k\sigma)/k^3$.

## The one-dimensional representation

This identity is the starting point of Baxter's method. Define the even function
$$
J(r)=2\pi\int_{|r|}^\infty t\,f(t)\,\dd t ,\qquad\text{so that}\qquad 2\pi r f(r)=-J'(r)\quad (r>0).
$$

!!! result "Radial transform as a one-dimensional transform"
    $$
    \tilde f(k)=\int_{-\infty}^{\infty}e^{ikr}J(r)\,\dd r .
    $$
    If $f(r)=0$ for $r>R$, then $J(r)=0$ for $|r|>R$.

??? note "Derivation"
    Since $J$ is even, $\int_{-\infty}^\infty e^{ikr}J\,\dd r=2\int_0^\infty\cos(kr)J(r)\,\dd r$. Integrate by parts: the boundary term $[2\sin(kr)J(r)/k]_0^\infty$ vanishes, leaving $-\frac2k\int_0^\infty\sin(kr)J'(r)\,\dd r=\frac{4\pi}{k}\int_0^\infty r\sin(kr)f(r)\,\dd r=\tilde f(k)$.

Thus a three-dimensional convolution of radial functions, $\int a(|\mathbf r-\mathbf r'|)b(r')\dd\mathbf r'$, becomes an ordinary convolution of the corresponding $J$ functions on the line. A finite-range $c(r)$ gives a compactly supported $J_c$, and $1-\rho\tilde c(k)$ becomes the Fourier transform of $\delta(r)-\rho J_c(r)$, a function on $[-R,R]$. This is the setting in which the [Wiener-Hopf factorization](../hard-spheres/baxter-factorization.md) works.

In the multi-Yukawa notes the same function appears as $S^B_{ij}(r)$, with $2\pi r\,c_{ij}(r)=-\dd S^B_{ij}/\dd r$.
