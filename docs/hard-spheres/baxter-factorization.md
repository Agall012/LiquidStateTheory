# Baxter factorization

!!! links "Builds on / leads to"
    **Builds on:** [one-dimensional representation](../foundations/structure-factor.md#the-one-dimensional-representation), [OZ](../oz/ornstein-zernike.md).
    **Leads to:** [PY hard spheres](py-hard-spheres.md), [mixtures](mixtures.md), [sticky spheres](sticky-spheres.md), all [Yukawa MSA solutions](../yukawa/index.md).

Baxter (1968, 1970) showed that when $c(r)$ vanishes beyond some range $R$, the OZ equation can be rewritten as two real-space equations on finite intervals, one involving $c$ and one involving $h$. Each closure condition then applies on exactly the interval where it is known.

## The factorization

Suppose $c(r)=0$ for $r>R$. By the [one-dimensional representation](../foundations/structure-factor.md#the-one-dimensional-representation),
$$
1-\rho\tilde c(k)=1-\rho\int_{-R}^{R}e^{ikr}J_c(r)\,\dd r,\qquad 2\pi r\,c(r)=-J_c'(r).
$$
This is an entire function of $k$. For real $k$ it equals $1/S(k)>0$. A theorem on such functions (Wiener-Hopf, or Paley-Wiener) then guarantees the factorization:

!!! result "Baxter factorization"
    $$
    1-\rho\tilde c(k)=\hat Q(k)\,\hat Q(-k),\qquad \hat Q(k)=1-\rho\int_0^{R}e^{ikr}q(r)\,\dd r ,
    $$
    with $q(r)$ real, supported on $[0,R]$, and $\hat Q(k)$ free of zeros in the upper half plane $\operatorname{Im}k\ge0$.

$\hat Q(k)$ is analytic and bounded in the upper half plane, and $\hat Q(-k)$ in the lower half plane. The zero-free condition picks out the unique factor continuously connected to $q=0$ at zero density. Other factorizations exist (moving zeros between the half planes), and they give unphysical solutions. In the [multi-Yukawa MSA](../yukawa/multi-yukawa.md) this condition becomes the choice of the principal branch of the algebraic equations.

## The first Baxter equation

Multiply out the factorization and compare the coefficients of $e^{ikr}$.

!!! result "First Baxter equation"
    For $0<r<R$,
    $$
    J_c(r)=q(r)-\rho\int_r^{R}q(t)\,q(t-r)\,\dd t,
    \qquad
    2\pi r\,c(r)=-q'(r)+\rho\int_r^{R}q'(t)\,q(t-r)\,\dd t .
    $$
    The second form assumes $q(R)=0$ (true for PY hard spheres; the [sticky case](sticky-spheres.md) has a jump at $R$).

??? note "Derivation"
    $$
    \hat Q(k)\hat Q(-k)=1-\rho\int_0^Re^{ikr}q(r)\dd r-\rho\int_0^Re^{-ikr}q(r)\dd r+\rho^2\iint e^{ik(t-t')}q(t)q(t')\,\dd t\,\dd t' .
    $$
    In the double integral put $r=t-t'$. Then the coefficient of $e^{ikr}$ is $\rho^2\int q(t)q(t-r)\,\dd t$. Comparing with $1-\rho\int e^{ikr}J_c$ and taking $r>0$ (where the $e^{-ikr}$ term contributes nothing) gives $J_c(r)=q(r)-\rho\int_r^Rq(t)q(t-r)\dd t$. Differentiate, using $\partial_rq(t-r)=-q'(t-r)$, integrate by parts and use $q(R)=0$.

## The second Baxter equation

The OZ equation is $[1-\rho\tilde c][1+\rho\tilde h]=1$, so
$$
\hat Q(-k)\,\big[1+\rho\tilde h(k)\big]=\frac{1}{\hat Q(k)} .
$$
The right side is analytic and tends to $1$ in the upper half plane, so it is $1$ plus the transform of a function supported on $r>0$. Write $\tilde h=\int e^{ikr}J_h(r)\dd r$ with $J_h(r)=2\pi\int_{|r|}^\infty t\,h(t)\dd t$ and require the left side to have no $e^{ikr}$ components with $r<0$:

!!! result "Second Baxter equation"
    For $r>0$,
    $$
    J_h(r)=q(r)+\rho\int_0^{R}q(t)\,J_h(r-t)\,\dd t,
    \qquad
    2\pi r\,h(r)=-q'(r)+2\pi\rho\int_0^{R}(r-t)\,h(|r-t|)\,q(t)\,\dd t .
    $$
    Writing $h=g-1$ and integrating the $-1$ terms gives the form used in the multi-Yukawa notes,
    $$
    2\pi r\,g(r)=a\,r+b-q'(r)+2\pi\rho\int_0^R(r-t)\,g(|r-t|)\,q(t)\,\dd t,
    \qquad a=2\pi\Big(1-\rho\!\int_0^Rq\Big),\ \ b=2\pi\rho\!\int_0^Rt\,q .
    $$

??? note "Derivation"
    The coefficient of $e^{ikx}$ in $\hat Q(-k)[1+\rho\tilde h(k)]$ is
    $$
    \rho J_h(x)-\rho q(-x)-\rho^2\int_0^Rq(t)J_h(x+t)\,\dd t .
    $$
    For $x<0$ this must vanish. Put $r=-x>0$ and use $J_h(-y)=J_h(y)$: $J_h(r)=q(r)+\rho\int_0^Rq(t)J_h(r-t)\dd t$. Differentiate with $J_h'(y)=-2\pi y\,h(|y|)$. The $-1$ in $h=g-1$ contributes $2\pi\rho\int(r-t)q(t)\dd t=r\,2\pi\rho\mu_0-2\pi\rho\mu_1$, with $\mu_p=\int_0^Rt^pq$.

## How the equations are used

The two equations split the work exactly along the closure:

- The **second** equation holds for all $r>0$. Inside the core, $h=-1$ is known, and the equation becomes a condition on $q'$ alone. For PY hard spheres this forces $q(r)$ to be a quadratic polynomial.
- The **first** equation, evaluated *outside* the core where $c$ is known ($c=0$ for PY, $c=-\beta u$ for the MSA), fixes the exterior part of $q$. It then gives $c(r)$ *inside* the core once $q$ is known.
- The **contact value** follows from the jump of $q'$ at $r=\sigma$ in the second equation, since the integral term is continuous: $2\pi\sigma\,g(\sigma^+)=q'(\sigma^-)-q'(\sigma^+)$ (plus a $\delta$-function term in the sticky case).
- The **compressibility** is $1-\rho\tilde c(0)=\hat Q(0)^2=(1-\rho\mu_0)^2$.

## Mixtures

For a mixture with $\tilde C_{ij}=\sqrt{\rho_i\rho_j}\tilde c_{ij}$ the factorization is a matrix one. In the notation of the multi-Yukawa notes,
$$
I-\tilde C(k)=\mathcal Q(k)\,\mathcal Q(k)^\dagger,\qquad
\mathcal Q_{ij}(k)=\delta_{ij}-\sqrt{\rho_i\rho_j}\int e^{ikt}q^B_{ij}(t)\,\dd t ,
$$
with $q^B_{ij}(t)$ supported on $t\ge\ell_{ij}=s_j-s_i$. The lower limit can be negative: the factor is **oriented**, and $q^B_{ij}\neq q^B_{ji}$ in general.

!!! result "Mixture Baxter equations"
    $$
    2\pi r\,c_{ij}(r)=-\frac{\dd}{\dd r}S^B_{ij}(r),\qquad
    S^B_{ij}(r)=q^B_{ij}(r)+q^B_{ji}(-r)-\sum_k\rho_k\int q^B_{ik}(t)\,q^B_{jk}(t-r)\,\dd t ,
    $$
    $$
    2\pi r\,h_{ij}(r)=-q^{B\prime}_{ij}(r)+2\pi\sum_k\rho_k\int(r-t)\,h_{ik}(|r-t|)\,q^B_{kj}(t)\,\dd t,\qquad r>\max(0,\ell_{ij}).
    $$

??? note "Derivation"
    Expanding $(\mathcal Q\mathcal Q^\dagger)_{ij}$ gives $\delta_{ij}-\sqrt{\rho_i\rho_j}\big[\int e^{ikt}q^B_{ij}+\int e^{-ikt}q^B_{ji}\big]+\sqrt{\rho_i\rho_j}\sum_k\rho_k\iint e^{ik(t-t')}q^B_{ik}(t)q^B_{jk}(t')$. Matching coefficients of $e^{ikr}$ against $\delta_{ij}-\sqrt{\rho_i\rho_j}\int e^{ikr}J_{c,ij}$ gives $J_{c,ij}=S^B_{ij}$. For the second equation write OZ as $(I+\tilde H)\mathcal Q=(\mathcal Q^\dagger)^{-1}$; the right side is analytic in the lower half plane, so the left side has no components on the corresponding half line. This gives the integrated equation $J_{h,ij}(r)=q^B_{ij}(r)+\sum_k\rho_k\int J_{h,ik}(r-t)q^B_{kj}(t)\dd t$, whose derivative is the result. The support $t\ge s_j-s_i$ is what makes the hard-core conditions $h_{ik}=-1$ for $|r-t|<\sigma_{ik}$ apply inside the integral whenever $r<\sigma_{ij}$; see [mixtures](mixtures.md).

## Normalizations in the literature

| Source | Factor | Transform | First equation |
|---|---|---|---|
| Baxter (1968, 1970) | $Q(r)$ | $1-2\pi\rho\int e^{ikr}Q$ | $r\,c=-Q'+2\pi\rho\int Q'(t)Q(t-r)$ |
| These notes and the multi-Yukawa notes | $q=2\pi Q$ | $1-\rho\int e^{ikr}q$ | $2\pi r\,c=-q'+\rho\int q'(t)q(t-r)$ |
| Laplace form (Wertheim, Blum) | $\hat q(p)=\int e^{-pt}q$ | $k=ip$ | |
