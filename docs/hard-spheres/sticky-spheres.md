# Sticky hard spheres

!!! links "Builds on / leads to"
    **Builds on:** [Baxter factorization](baxter-factorization.md), [PY hard spheres](py-hard-spheres.md).
    **Leads to:** models of colloids, proteins and associating fluids; a solvable example of a factor with a jump.

## Baxter's adhesive limit

Baxter (1968) took a square well of depth $\varepsilon$ and width $R-\sigma$ and let the width go to zero while the depth grows so that the second virial coefficient stays finite:
$$
e^{-\beta u(r)}=\Theta(r-\sigma)+\frac{\sigma}{12\tau}\,\delta(r-\sigma).
$$
The dimensionless **stickiness** $\tau$ is a temperature-like parameter: $\tau\to\infty$ is hard spheres, small $\tau$ is strong adhesion. The Mayer function has a hard-core part and a surface $\delta$-function, so in PY, $c=f\,y$ is still zero for $r>\sigma$, and $c$ has a $\delta$-function at contact with weight $\frac{\sigma}{12\tau}y(\sigma)$.

## Solution

The factor is the hard-sphere quadratic plus a constant that makes it jump at $r=\sigma$ ($\sigma=1$, Baxter normalization $Q=q/2\pi$):
$$
Q(r)=\tfrac{a}{2}(r^2-1)+b(r-1)+\frac{\lambda}{12},\qquad 0<r<1 ,
$$
with $Q=0$ for $r>1$. The jump $-Q(1^-)$ generates, through the second Baxter equation, a $\delta$-function in $h$: $h(r)\ni\frac{\lambda}{12}\delta(r-1)$. Consistency of the moments gives

!!! result "Sticky-sphere coefficients"
    $$
    a=\frac{1+2\eta-\mu}{(1-\eta)^2},\qquad b=\frac{-3\eta+\mu}{2(1-\eta)^2},\qquad \mu=\lambda\eta(1-\eta),
    $$
    and the PY closure, which requires the $\delta$-weight of $h$ to equal $y(1)/(12\tau)$, gives Baxter's quadratic for $\lambda$:
    $$
    \frac{\eta}{12}\lambda^2-\Big(\tau+\frac{\eta}{1-\eta}\Big)\lambda+\frac{1+\eta/2}{(1-\eta)^2}=0 .
    $$
    The physical root is the smaller one, which tends to $\lambda\to(1+\eta/2)/[(1-\eta)^2\tau]$ as $\tau\to\infty$.

??? note "Derivation of the quadratic"
    Inside the core the second Baxter equation still gives $Q'=ar+b$ with $a=1-2\pi\rho\int_0^1Q$ and $b=2\pi\rho\int_0^1tQ$; solving with the constant $\lambda/12$ included gives $a,b$ above. The contact value comes from the jump of the second equation at $r=1$. Besides $Q'(1^-)=a+b$, the integral now picks up the $\delta$-function of $h$ at $|r-t|=1$, which for $r\to1^+$ sits at $t\to0$, giving $2\pi\rho\frac{\lambda}{12}Q(0)$. So $y(1)=g(1^+)=a+b+2\pi\rho\frac{\lambda}{12}Q(0)$. Setting $\lambda/12=y(1)/(12\tau)$ and simplifying gives the quadratic. These steps have been checked symbolically.

## Consequences

- **Coordination.** The $\delta$-function in $g$ means a finite number of particles are in contact: the mean number of contacts is $2\eta\lambda$.
- **Gas-liquid transition.** The compressibility $1-\rho\tilde c(0)=\hat Q(0)^2$ vanishes on a spinodal, and the compressibility route gives a critical point at $\tau_c=(2-\sqrt2)/6\approx0.0976$, $\eta_c=(3\sqrt2-4)/2\approx0.121$. The virial and energy routes give different critical points, a sharp example of [route inconsistency](../closures/consistency.md).
- **Real solutions.** For small $\tau$ the quadratic has no real root at some densities, which marks the limit of the PY solution, not of the model.

The sticky model shows the Baxter method handling a factor with a discontinuity. The Yukawa MSA solutions handle factors with exponential tails instead; both are finite-parameter extensions of the hard-sphere quadratic.
