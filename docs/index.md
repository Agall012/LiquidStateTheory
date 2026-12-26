# Liquid State Theory

A derivation-first development of the equilibrium theory of classical liquids, built as a set of linked notes. The goal is a complete, self-contained path from the definition of the pair distribution function to the analytic solution of the mean spherical approximation (MSA) for mixtures with several Yukawa tails.

The emphasis is on **where each result comes from**: every closure, every factorization and every closed-form solution is derived from the equations before it, and each page says what it builds on and what it leads to. Numerical calculation is deliberately out of scope at this stage.

!!! links "How to read these notes"
    - Start with the [roadmap](roadmap.md), an interactive map of how the topics depend on each other.
    - [Notation and conventions](conventions.md) fixes the Fourier, Baxter and Yukawa conventions used throughout. They follow the conventions of the multi-Yukawa MSA research notes that this project builds toward.
    - Long derivations are folded into expandable **Derivation** boxes. Key results are boxed in orange.

## The five parts

1. **[Foundations](foundations/index.md).** Distribution functions, the three thermodynamic routes (energy, virial, compressibility), the structure factor and the radial Fourier transforms.
2. **[Ornstein-Zernike](oz/index.md).** The OZ equation from chain sums and from density functional theory, and the diagrammatic definitions of $h$, $c$ and the bridge function.
3. **[Closures](closures/index.md).** HNC, Percus-Yevick and the MSA derived three ways (diagrams, functional expansion, linearization), and the problem of thermodynamic consistency.
4. **[Hard spheres and Baxter](hard-spheres/index.md).** Baxter's Wiener-Hopf factorization, the Wertheim-Thiele PY solution, Lebowitz's mixture solution and Baxter's sticky spheres.
5. **[Yukawa and ionic MSA](yukawa/index.md).** The hard-core Yukawa fluid, the primitive model of electrolytes and the multi-Yukawa MSA for mixtures, where the Baxter method reduces the whole problem to a small set of scaling parameters.

```mermaid
flowchart LR
  F[Foundations] --> OZ[Ornstein-Zernike]
  OZ --> C[Closures]
  C --> HS[Hard spheres and Baxter]
  HS --> Y[Yukawa and ionic MSA]
  C --> Y
```
