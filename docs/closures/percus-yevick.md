# Percus-Yevick

!!! links "Builds on / leads to"
    **Builds on:** [closure overview](overview.md), [diagrams](../oz/diagrams.md).
    **Leads to:** [PY hard spheres](../hard-spheres/py-hard-spheres.md), [mixtures](../hard-spheres/mixtures.md), [sticky spheres](../hard-spheres/sticky-spheres.md), [MSA](msa.md).

## Closure

Percus and Yevick (1958) obtained their closure from a collective-coordinate argument. In modern form:

!!! result "PY closure"
    $$
    c(r)=f(r)\,y(r)=\big[1-e^{\beta u(r)}\big]g(r),\qquad y=1+\gamma .
    $$
    Equivalently, $B=\ln(1+\gamma)-\gamma$.

The physical content is that the direct correlation is the Mayer function weighted by the cavity function: wherever $u=0$, $c=0$. For a hard core plus nothing else, $c(r)=0$ for $r>\sigma$, so **$c$ has the range of the potential**. This finite range is exactly what makes the [Baxter factorization](../hard-spheres/baxter-factorization.md) work.

## Hard-core form

For hard spheres, $f=-1$ inside and $0$ outside, so
$$
c(r)=-y(r)\quad(r<\sigma),\qquad c(r)=0\quad(r>\sigma),
$$
together with the exact core condition $h=-1$ for $r<\sigma$. These two conditions, one for $r<\sigma$ and one for $r>\sigma$, are the structure shared by PY hard spheres and the [MSA](msa.md): the core condition on $h$ inside, and a prescribed $c$ outside. The MSA simply replaces "$c=0$ outside" by "$c=-\beta u$ outside".

## Exact results and limits

- **Hard rods in one dimension.** PY is exact (the bridge graphs cancel for nearest-neighbour hard rods).
- **Low density.** PY is exact for $g$ to first order in $\rho$ and gives $B_2$, $B_3$ exactly. For hard spheres it gives $B_4/B_2^3$ as $0.2500$ (virial) and $0.2969$ (compressibility), against the exact $0.2869$.
- **Hard spheres at high density.** PY gives a good $g(r)$ up to $\eta\approx0.45$, with a slightly low contact value and phase errors at large $r$. The Verlet-Weis correction repairs both.
- **Long-ranged tails.** PY is poor: for $r\to\infty$ it gives $c\approx-\beta u\,(1+\gamma)$ instead of $-\beta u$, which fails for Coulomb interactions. Use HNC or MSA there.

## Analytic solvability

For any potential with a hard core and nothing outside (hard spheres, hard-sphere mixtures) and for Baxter's adhesive limit (sticky spheres), PY gives a $c(r)$ of finite range. The Wiener-Hopf factor $q(r)$ is then a low-order polynomial, and the solution is closed form:

- [Wertheim and Thiele (1963)](../hard-spheres/py-hard-spheres.md): one-component hard spheres by Laplace transform;
- [Lebowitz (1964)](../hard-spheres/mixtures.md): additive hard-sphere mixtures;
- [Baxter (1968, 1970)](../hard-spheres/baxter-factorization.md): the factorization method, which reproduces all of these in a few lines and extends to [sticky spheres](../hard-spheres/sticky-spheres.md).
