# Diagrammatic foundations

!!! links "Builds on / leads to"
    **Builds on:** [distribution functions](../foundations/distribution-functions.md), [OZ](ornstein-zernike.md).
    **Leads to:** [closures and the bridge function](../closures/overview.md), [HNC](../closures/hnc.md), [PY](../closures/percus-yevick.md).

The graph expansions of Mayer, Morita and Hiroike, Stell and others give exact definitions of $h$, $c$ and the bridge function. They explain what each closure neglects.

## Mayer functions and graphs

Write each Boltzmann factor as $e^{-\beta u_{ij}}=1+f_{ij}$. Expanding $\prod_{i<j}(1+f_{ij})$ turns every distribution function into a sum of **graphs**: points connected by $f$-bonds. Two kinds of points appear:

- **root points** (white): fixed positions, such as 1 and 2 in $h(r_{12})$;
- **field points** (black): carry a factor $\rho$ and are integrated over.

A graph is connected if there is a path between any two points. An **articulation point** is a field point whose removal disconnects a part containing no root point. A **nodal point** is a field point through which every path from root 1 to root 2 must pass.

## Graph definitions

Topological reduction (summing over all ways of decorating points) gives:

!!! result "Exact graph definitions"
    - $h(r_{12})$ = sum of all connected graphs with two roots, black points and $f$-bonds, with no articulation points.
    - $c(r_{12})$ = the subset of those graphs that have **no nodal points**.
    - $\gamma(r_{12})=h-c$ = the graphs that have at least one nodal point (series or chain graphs).
    - Bridge (elementary) function $B(r_{12})$ = graphs built with $h$-bonds, with no direct 1-2 bond and no nodal points, whose field points stay connected to each other when both roots are removed. Chains are excluded because they have nodal points, and parallel bundles of chains are excluded because they fall apart when the roots are removed.

The nodal points are exactly where a chain can be cut into two, which is why the OZ equation $\gamma=\rho\,c\ast h$ holds: each nodal graph is uniquely a direct (non-nodal) piece joined at its first nodal point to an arbitrary $h$-graph.

## The exact closure relation

Group the graphs of $\ln y$ by their topology. Parallel bundles of chains exponentiate, and what is left over defines $B$:

!!! result "Exact closure"
    $$
    g(r)=\exp\big[-\beta u(r)+\gamma(r)+B(r)\big],\qquad \ln y=\gamma+B .
    $$
    Combined with OZ, this is a closed but infinitely complicated system. Every integral-equation closure is a statement about $B$.

The leading bridge graph has two black points, joined to both roots and to each other:
$$
B(r_{12})=\frac{\rho^2}{2}\iint f_{13}f_{14}f_{23}f_{24}f_{34}\,\dd\mathbf r_3\,\dd\mathbf r_4+O(\rho^3).
$$
Since $B=O(\rho^2)$, any closure that sets $B$ to zero at order $\rho$ gives $g$ exactly to first order in density, and the equation of state exactly through the third virial coefficient.

## Low-density expansions

From the graphs,
$$
c(r)=f(r)+\rho\int f_{13}f_{23}f_{12}\,\dd\mathbf r_3+O(\rho^2),\qquad
y(r)=1+\rho\int f_{13}f_{23}\,\dd\mathbf r_3+O(\rho^2).
$$
Note that $c\to f$ (not $-\beta u$) as $\rho\to0$.

## Virial coefficients

The virial expansion $\beta P/\rho=1+B_2\rho+B_3\rho^2+\dots$ has coefficients given by irreducible graphs:
$$
B_2=-\frac12\int f(r)\,\dd\mathbf r,\qquad
B_3=-\frac13\iint f_{12}f_{13}f_{23}\,\dd\mathbf r_2\dd\mathbf r_3 .
$$
For hard spheres, $B_2=\frac{2\pi}{3}\sigma^3$ and $B_3=\frac58B_2^2$. In terms of the packing fraction,
$$
\frac{\beta P}{\rho}=1+4\eta+10\eta^2+18.365\,\eta^3+28.224\,\eta^4+\cdots
$$
where the first three coefficients are exact rationals and the later ones are known numerically. These coefficients are the benchmark for the [PY equations of state](../hard-spheres/py-hard-spheres.md#equations-of-state): PY gives $16$ (virial) and $19$ (compressibility) for the $\eta^3$ coefficient, and Carnahan-Starling gives $18$.
