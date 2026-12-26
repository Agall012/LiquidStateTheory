# Hard-core Yukawa fluid

!!! links "Builds on / leads to"
    **Builds on:** [MSA](../closures/msa.md), [Baxter factorization](../hard-spheres/baxter-factorization.md), [PY hard spheres](../hard-spheres/py-hard-spheres.md).
    **Leads to:** [ionic MSA](ionic-msa.md) (limit $z\to0$), [multi-Yukawa MSA](multi-yukawa.md).

## Model and closure

$$
\beta u(r)=\infty\quad(r<\sigma),\qquad \beta u(r)=-K\delta^2\,\frac{e^{-z(r-\sigma)}}{r}\quad(r\ge\sigma),
$$
where $\delta=d\,e^{-z\sigma/2}$ is the contact amplitude of the [general convention](../conventions.md#yukawa-interactions). With $K\delta^2=\beta\varepsilon\sigma$ the potential at contact is $-\varepsilon$. The MSA conditions are
$$
h(r)=-1\quad(r<\sigma),\qquad c(r)=K\delta^2\,\frac{e^{-z(r-\sigma)}}{r}\quad(r>\sigma).
$$
The model was solved by Waisman (1973); its thermodynamics by Høye and Stell (1977); and Høye and Blum (1977) gave the general structure for several Yukawa terms. The derivation below follows Baxter's method directly. Its result has been checked against a direct numerical solution of the OZ-MSA equations.

## The Baxter ansatz

The [one-dimensional representation](../foundations/structure-factor.md#the-one-dimensional-representation) of the tail is $J_c(r)=2\pi\int_r^\infty t\,c\,\dd t=\frac{2\pi K\delta^2}{z}e^{-z(r-\sigma)}$ for $r>\sigma$, a single exponential. This suggests a factor that is a Yukawa tail of the same range outside the core:
$$
q(r)=A\,e^{-z(r-\sigma)}\qquad(r>\sigma).
$$
The factorization still exists because $1-\rho\tilde c(k)$ is analytic in the strip $|\operatorname{Im}k|<z$ and the same Wiener-Hopf argument applies there.

### Step 1: exterior matching (first Baxter equation)

For $r>\sigma$ every factor $q'(t)$ in the first Baxter equation is exterior, $q'(t)=-zA\,e^{-z(t-\sigma)}$, so
$$
2\pi r\,c(r)=zA\,e^{-z(r-\sigma)}\Big[1-\rho\int_0^\infty e^{-zx}q(x)\,\dd x\Big]
=zA\,e^{-z(r-\sigma)}\big[1-\rho\hat q(z)\big],
$$
with $\hat q(s)=\int_0^\infty e^{-sr}q(r)\dd r$ the Laplace transform. Matching to the closure:

!!! result "Exterior condition"
    $$
    zA\,\big[1-\rho\,\hat q(z)\big]=2\pi K\delta^2 .
    $$

### Step 2: the core (second Baxter equation)

In the $g$-form of the [second equation](../hard-spheres/baxter-factorization.md#the-second-baxter-equation), take $0<r<\sigma$. Now $g(r)=0$, and $g(|r-t|)\neq0$ only if $|r-t|>\sigma$, which inside the integral happens only for $t>r+\sigma$, where $q$ is exterior. That backward piece is
$$
2\pi\rho\int_{r+\sigma}^\infty(r-t)\,g(t-r)\,A\,e^{-z(t-\sigma)}\dd t=-2\pi\rho A\,e^{z\sigma}G(z)\;e^{-zr},
\qquad G(z)=\int_\sigma^\infty e^{-zs}\,s\,g(s)\,\dd s .
$$
So the core derivative is the hard-sphere linear function plus one exponential:
$$
q'(r)=a\,r+b+w\,e^{-zr},\qquad w=-2\pi\rho A\,e^{z\sigma}G(z),\qquad 0<r<\sigma ,
$$
and, since $q$ is continuous at contact,

!!! result "Yukawa Baxter factor"
    $$
    q(r)=A+\tfrac a2(r^2-\sigma^2)+b(r-\sigma)+\frac wz\big(e^{-z\sigma}-e^{-zr}\big)\quad(0<r<\sigma),\qquad q(r)=A\,e^{-z(r-\sigma)}\quad(r>\sigma),
    $$
    with $a=2\pi(1-\rho\mu_0)$ and $b=2\pi\rho\mu_1$, where the moments $\mu_p=\int_0^\infty t^pq$ now include the tail ($A/z$ and $A(\sigma/z+1/z^2)$).

The coefficient $w$ is the Laplace transform of $r\,g(r)$ at the inverse range of the potential. It is proportional to the internal energy, so the energy enters the factor directly. In the multi-Yukawa notes the same quantity, per species and mode, is the molecular potential $W_i^{(n)}$.

### Step 3: a causal equation and its Laplace transform

For any $r>0$ the backward part of the integral is the same exponential $w\,e^{-zr}$, and the remaining part has $t<r$. So the second equation becomes a causal (Volterra) equation valid for all $r>0$:
$$
2\pi r\,g(r)=a\,r+b-q'(r)+w\,e^{-zr}+2\pi\rho\int_0^r(r-t)\,g(r-t)\,q(t)\,\dd t .
$$
Its Laplace transform, with $F(s)=\int_0^\infty e^{-sr}rg(r)\dd r$, is
$$
2\pi F(s)\big[1-\rho\hat q(s)\big]=\frac{a}{s^2}+\frac bs+q(0^+)-s\,\hat q(s)+\frac{w}{s+z}.
$$
At $s=z$, $F(z)=G(z)$; eliminating $G$ with the definition of $w$ and $1-\rho\hat q(z)$ with the exterior condition gives the last equation.

!!! result "The closed algebraic system"
    The four unknowns $a,b,A,w$ satisfy
    $$
    \begin{aligned}
    a&=2\pi(1-\rho\mu_0),\qquad b=2\pi\rho\mu_1,\qquad zA\big[1-\rho\hat q(z)\big]=2\pi K\delta^2,\\
    -\frac{2\pi K\delta^2\,e^{-z\sigma}}{\rho\,z\,A^2}\,w&=\frac{a}{z^2}+\frac bz+q(0^+)-z\,\hat q(z)+\frac{w}{2z},
    \end{aligned}
    $$
    where $\mu_0,\mu_1,\hat q(z),q(0^+)$ are elementary integrals of the factor above. At $K=0$: $A=w=0$ and $a,b$ are the [PY hard-sphere values](../hard-spheres/py-hard-spheres.md#solution-by-baxters-method). The physical solution is the branch connected continuously to that point.

??? note "The elementary integrals"
    With $E=e^{-z\sigma}$,
    $$
    q(0^+)=A-\tfrac a2\sigma^2-b\sigma+\tfrac wz(E-1),\qquad
    \mu_0=\int_0^\sigma q\,\dd r+\frac Az,\qquad
    \mu_1=\int_0^\sigma rq\,\dd r+A\Big(\frac\sigma z+\frac1{z^2}\Big),
    $$
    $$
    \hat q(z)=\int_0^\sigma e^{-zr}q\,\dd r+\frac{A\,E}{2z}.
    $$
    The core integrals are polynomials in $\sigma$ times $1$, $E$ and $E^2$ divided by powers of $z$. In the [Coulomb limit](ionic-msa.md) individual terms diverge as $z\to0$ while the combination stays finite; this is why the multi-Yukawa notes regroup the variables into screened amplitudes before taking limits.

## Structure and thermodynamics from the solution

!!! result "Contact value and energy"
    From the jump of the second equation at $r=\sigma$ ($q'(\sigma^-)=a\sigma+b+wE$, $q'(\sigma^+)=-zA$):
    $$
    2\pi\sigma\,g(\sigma^+)=a\sigma+b+w\,e^{-z\sigma}+zA .
    $$
    From $U/N=2\pi\rho\int r^2u\,g$ and the definition of $w$:
    $$
    \frac{\beta U}{N}=-2\pi\rho K\delta^2e^{z\sigma}G(z)=K\delta^2\,\frac{w}{A}.
    $$

The free energy follows by [coupling-constant integration](../foundations/thermodynamic-routes.md#energy-route) at fixed $z$ and $\delta$:
$$
\frac{\beta F-\beta F_{\HS}}{N}=\int_0^1\frac{\dd t}{t}\,\frac{\beta U}{N}\Big|_{K\to tK}.
$$
Høye and Stell (1977) showed that this integral can be done in closed form, because along the coupling path the solution depends on $t$ only through algebraic scaling parameters. The resulting energy-route free energy, chemical potential and pressure need no numerical integration.

## The scaling parameter

The four equations can be reorganized so that a single nonlinear equation remains, for a scaling parameter $\Gamma$ that plays the role of an inverse screening length; the remaining unknowns are then linear in the contact amplitude. This is the Yukawa analogue of the [primitive-model $\Gamma$](ionic-msa.md), and it reduces to it as $z\to0$. For $M$ Yukawa terms, and for mixtures with factorized amplitudes, $\Gamma$ becomes an $M\times M$ matrix; see [multi-Yukawa MSA](multi-yukawa.md).

## Reconstructing $g(r)$

The causal equation of Step 3 is a Volterra equation for $rg(r)$ on $r>\sigma$. Solving it interval by interval gives $g(r)$ exactly on $[\sigma,2\sigma]$, then $[2\sigma,3\sigma]$, and so on, as for [PY hard spheres](../hard-spheres/py-hard-spheres.md#wertheims-laplace-transform-solution). In Laplace space,
$$
2\pi F(s)=\frac{a/s^2+b/s+q(0^+)-s\hat q(s)+w/(s+z)}{1-\rho\hat q(s)},
$$
an explicit function, so $g(r)$ follows by expanding in $e^{-s\sigma}$ or by numerical inversion.

## Uses

- **Reference model** for colloids with screened electrostatic repulsion ($K<0$) and for short-ranged attraction ($K>0$); $z\sigma\approx1.8$ mimics a Lennard-Jones fluid.
- **Generalized MSA.** Adding a Yukawa term to $c(r)$ outside the hard core keeps the problem in this class, which is how Waisman fit the Carnahan-Starling equation of state ([consistency](../closures/consistency.md#closures-that-enforce-consistency)).
- **Building block.** Any potential that can be written as a sum of Yukawas outside a hard core reduces to the [multi-Yukawa problem](multi-yukawa.md).
