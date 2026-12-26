# Hard-sphere mixtures

!!! links "Builds on / leads to"
    **Builds on:** [Baxter factorization](baxter-factorization.md#mixtures), [PY hard spheres](py-hard-spheres.md).
    **Leads to:** the hard-sphere reference of the [ionic](../yukawa/ionic-msa.md) and [multi-Yukawa MSA](../yukawa/multi-yukawa.md).

Lebowitz (1964) solved PY for additive hard-sphere mixtures by extending Wertheim's Laplace method. Baxter (1970) rederived it with the matrix factorization. Here the Baxter route is followed in the notation of the multi-Yukawa notes.

## Geometry of the oriented factor

The factor $q^B_{ij}(t)$ is supported on $\ell_{ij}\le t\le\sigma_{ij}$ with $\ell_{ij}=s_j-s_i$. It is convenient to use the **lower-support coordinate**
$$
x=t+s_i-s_j\in[0,\sigma_i],\qquad \sigma_i-x=\sigma_{ij}-t .
$$
So $x$ runs across the diameter of species $i$ whatever $j$ is. This coordinate makes the size ordering automatic and is used throughout the multi-Yukawa notes.

## The core forces a quadratic

Take $\ell_{ij}<r<\sigma_{ij}$ in the [second mixture Baxter equation](baxter-factorization.md#mixtures). For $t$ in the support of $q^B_{kj}$, $\ell_{kj}\le t\le\sigma_{kj}$, one has $|r-t|<\sigma_{ik}$, so $h_{ik}(|r-t|)=-1$ throughout the integral. Hence
$$
q^{B\prime}_{ij}(r)=2\pi r\big(1-R^{(0)}_j\big)+2\pi R^{(1)}_j,\qquad R^{(p)}_j=\sum_k\rho_k\int t^p\,q^B_{kj}(t)\,\dd t .
$$
The slope depends only on $j$, the column index. Writing $q^{B\prime}_{ij}=P_j\,(x-s_i)+C_j$ with $P_j=2\pi(1-R^{(0)}_j)$ and $C_j-s_jP_j=2\pi R^{(1)}_j$, and integrating from $q^B_{ij}(\sigma_{ij})=0$:

!!! result "PY hard-sphere mixture factor"
    With $b_0=2\pi/\Delta_0$ and $\lambda_0=\pi\zeta_2/\Delta_0$,
    $$
    q^{B,0}_{ij}(t)=-b_0\,(\sigma_i-x)\Big[s_j+\tfrac12(1+\lambda_0s_j)\,x\Big],\qquad 0\le x\le\sigma_i ,
    $$
    and zero otherwise. Equivalently, $P_j=b_0(1+\lambda_0s_j)$ and $C_j=b_0s_j$.

??? note "Derivation of the coefficients"
    Integrating $q^{B\prime}_{ij}=P_j(x-s_i)+C_j$ from contact gives, in the centred coordinate $y=x-s_i\in[-s_i,s_i]$, $q^B_{ij}=\frac{P_j}{2}(y^2-s_i^2)+C_j(y-s_i)$. The two basis functions $\frac12(y^2-s_i^2)$ and $y-s_i$ have zeroth moments over $x\in[0,\sigma_i]$ are $-\frac23s_i^3$ and $-2s_i^2$, and their first centred moments are $0$ and $\frac23s_i^3$. With $m_p=\sum_i\rho_is_i^p$,
    $$
    R^{(0)}_j=-\tfrac23m_3P_j-2m_2C_j,\qquad \textstyle\sum_k\rho_k\mu^{(1)}_{kj}=s_jR^{(0)}_j+\tfrac23m_3C_j .
    $$
    Substituting in $P_j=2\pi(1-R^{(0)}_j)$ and $C_j-s_jP_j=2\pi\sum_k\rho_k\mu^{(1)}_{kj}$ gives $\Delta_0C_j=2\pi s_j$ and $\Delta_0P_j=2\pi+4\pi m_2C_j$, since $1-\frac{4\pi}{3}m_3=\Delta_0$. With $m_2=\zeta_2/4$ this is the result. In the multi-Yukawa notes the same calculation is carried out with Yukawa basis functions added to the polynomials.

## Contact values

The jump of $q^{B\prime}_{ij}$ at $t=\sigma_{ij}$ gives $2\pi\sigma_{ij}g_{ij}^c=b_0\,(s_i+s_j+\lambda_0s_is_j)$:

!!! result "PY contact values (Lebowitz)"
    $$
    g_{ij}^{\HS,c}=\frac{1}{\Delta_0}+\frac{\pi\zeta_2}{4\Delta_0^2}\,\frac{\sigma_i\sigma_j}{\sigma_{ij}}
    =\frac{1}{1-\xi_3}+\frac{3\xi_2}{(1-\xi_3)^2}\,\frac{\sigma_i\sigma_j}{\sigma_i+\sigma_j},
    $$
    with $\xi_n=\frac{\pi}{6}\zeta_n$.

The direct correlation functions follow from the first Baxter equation. For $\sigma_i<\sigma_j$, $c_{ij}(r)$ is constant for $r<(\sigma_j-\sigma_i)/2$ (one sphere inside the other's exclusion shell) and a cubic polynomial in $r$ plus a $1/r$ term up to $\sigma_{ij}$.

## Equations of state

With $\xi_n=\frac\pi6\sum_i\rho_i\sigma_i^n$:

!!! result "PY and BMCSL mixtures"
    $$
    \frac{\pi\beta P_c}{6}=\frac{\xi_0}{1-\xi_3}+\frac{3\xi_1\xi_2}{(1-\xi_3)^2}+\frac{3\xi_2^3}{(1-\xi_3)^3},
    \qquad
    \frac{\pi\beta P_v}{6}=\frac{\xi_0}{1-\xi_3}+\frac{3\xi_1\xi_2}{(1-\xi_3)^2}+\frac{3\xi_2^3}{(1-\xi_3)^2},
    $$
    $$
    \frac{\pi\beta P_{\rm BMCSL}}{6}=\frac{\xi_0}{1-\xi_3}+\frac{3\xi_1\xi_2}{(1-\xi_3)^2}+\frac{(3-\xi_3)\,\xi_2^3}{(1-\xi_3)^3}.
    $$
    BMCSL (Boublík 1970; Mansoori, Carnahan, Starling and Leland 1971) is $\frac23P_c+\frac13P_v$, the mixture analogue of Carnahan-Starling. Its contact values are $g_{ij}=\frac{1}{1-\xi_3}+\frac{3\xi_2D_{ij}}{(1-\xi_3)^2}+\frac{2\xi_2^2D_{ij}^2}{(1-\xi_3)^3}$ with $D_{ij}=\sigma_i\sigma_j/(\sigma_i+\sigma_j)$.

## Scaled particle theory

Reiss, Frisch and Lebowitz (1959) computed the reversible work $W(R)$ to create a spherical cavity of radius $R$. For small $R$ it is known exactly (at most one particle centre fits); for large $R$ it is $PV_R$ plus surface terms. Interpolating with a cubic in $R$ gives
$$
\beta\mu_i^{\ex}=-\ln(1-\xi_3)+\frac{3\xi_2}{1-\xi_3}\sigma_i+\Big[\frac{3\xi_1}{1-\xi_3}+\frac{9\xi_2^2}{2(1-\xi_3)^2}\Big]\sigma_i^2+\frac{\pi\beta P}{6}\sigma_i^3 ,
$$
and the resulting pressure is exactly the PY compressibility $P_c$. The coincidence is not accidental: both theories are exact for the low-order geometry of overlapping spheres. Rosenfeld's fundamental measure theory (1989) builds a density functional whose bulk limit is this SPT/PY result, which is one reason the PY hard-sphere mixture sits at the base of classical DFT.

## The finite-rank structure

The factor $q^{B,0}_{ij}$ is a sum of two products of a function of $i$ and a function of $j$:
$$
q^{B,0}_{ij}(t)=-b_0(\sigma_i-x)\,s_j-\tfrac{b_0}{2}(\sigma_i-x)x\,(1+\lambda_0s_j).
$$
After Laplace transformation, $\hat q^{B,0}(p)$ is a matrix of rank at most two, however many species there are. This is why polydisperse PY hard spheres are as easy as monodisperse ones. Each Yukawa tail added to the potential adds separable terms of the same kind, which is the starting point of the [multi-Yukawa](../yukawa/multi-yukawa.md) problem.
