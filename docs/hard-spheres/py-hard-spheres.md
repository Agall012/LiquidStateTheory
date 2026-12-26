# PY hard spheres (Wertheim-Thiele)

!!! links "Builds on / leads to"
    **Builds on:** [PY closure](../closures/percus-yevick.md), [Baxter factorization](baxter-factorization.md).
    **Leads to:** [mixtures](mixtures.md), [sticky spheres](sticky-spheres.md), the hard-sphere reference in the [Yukawa MSA](../yukawa/yukawa-msa.md).

The PY equation for hard spheres was solved independently by Wertheim (1963) and Thiele (1963). Take $\sigma=1$ where convenient and $\eta=\pi\rho\sigma^3/6$.

## Solution by Baxter's method

The PY conditions are $h=-1$ for $r<\sigma$ and $c=0$ for $r>\sigma$, so $R=\sigma$.

**Step 1: the core fixes the shape of $q$.** For $0<r<\sigma$ and $0<t<\sigma$, $|r-t|<\sigma$, so $h(|r-t|)=-1$ everywhere in the integral of the [second Baxter equation](baxter-factorization.md#the-second-baxter-equation):
$$
-2\pi r=-q'(r)-2\pi\rho\,(r\mu_0-\mu_1)\quad\Longrightarrow\quad q'(r)=a\,r+b,\qquad a=2\pi(1-\rho\mu_0),\ b=2\pi\rho\mu_1 .
$$
With $q(\sigma)=0$ (since $c=0$ outside, $q$ is continuous at $\sigma$):
$$
q(r)=\tfrac{a}{2}(r^2-\sigma^2)+b\,(r-\sigma),\qquad 0\le r\le\sigma .
$$

**Step 2: self-consistency of the moments.** Compute $\mu_0=\int_0^\sigma q=-\frac{a\sigma^3}{3}-\frac{b\sigma^2}{2}$ and $\mu_1=\int_0^\sigma tq=-\frac{a\sigma^4}{8}-\frac{b\sigma^3}{6}$, and insert them in the definitions of $a,b$. With $2\pi\rho\sigma^3=12\eta$ this is a linear system whose solution is

!!! result "Baxter coefficients for PY hard spheres"
    $$
    a=2\pi\,\frac{1+2\eta}{(1-\eta)^2},\qquad b=-2\pi\,\frac{3\eta\,\sigma}{2(1-\eta)^2}.
    $$
    In Baxter's normalization ($Q=q/2\pi$) these are the familiar $\frac{1+2\eta}{(1-\eta)^2}$ and $-\frac{3\eta\sigma}{2(1-\eta)^2}$.

??? note "Derivation of the coefficients"
    The $b$ equation reads $b=2\pi\rho\mu_1=-\frac{12\eta}{8}\sigma a-2\eta b$, so $b=-\frac{3\eta\sigma}{2(1+2\eta)}a$. The $a$ equation reads $a=2\pi+4\eta a+6\eta\frac{b}{\sigma}$. Substituting, $a\big[(1-4\eta)+\frac{9\eta^2}{1+2\eta}\big]=2\pi$. The bracket is $\frac{(1-\eta)^2}{1+2\eta}$.

**Step 3: contact value.** The integral term of the second equation is continuous at $r=\sigma$, and $h$ jumps from $-1$ to $h(\sigma^+)$:
$$
2\pi\sigma\,g(\sigma^+)=q'(\sigma^-)=a\sigma+b\quad\Longrightarrow\quad g(\sigma^+)=\frac{1+\eta/2}{(1-\eta)^2}.
$$

**Step 4: the direct correlation function.** Insert $q$ in the [first Baxter equation](baxter-factorization.md#the-first-baxter-equation) for $0<r<\sigma$:

!!! result "PY hard-sphere DCF"
    $$
    c(r)=-\lambda_1-6\eta\lambda_2\,\frac{r}{\sigma}-\frac{\eta\lambda_1}{2}\Big(\frac{r}{\sigma}\Big)^3\quad(r<\sigma),\qquad c(r)=0\quad(r>\sigma),
    $$
    $$
    \lambda_1=\frac{(1+2\eta)^2}{(1-\eta)^4},\qquad \lambda_2=-\frac{(1+\eta/2)^2}{(1-\eta)^4}.
    $$
    A cubic polynomial in the core. Note $c(0)=-\lambda_1$ and $c(\sigma^-)=-g(\sigma^+)$: in PY, $c=-y$ inside the core, and $y$ is continuous.

## Wertheim's Laplace-transform solution

Wertheim worked with $G(s)=\int_0^\infty e^{-sx}\,x\,g(x)\,\dd x$ ($\sigma=1$). PY makes $G$ a ratio of polynomials and exponentials:
$$
G(s)=\frac{s\,L(s)}{12\eta\big[L(s)+S(s)e^{s}\big]},
$$
$$
L(s)=12\eta\big[(1+\tfrac{\eta}{2})s+1+2\eta\big],\qquad
S(s)=(1-\eta)^2s^3+6\eta(1-\eta)s^2+18\eta^2s-12\eta(1+2\eta).
$$
Two checks: as $s\to\infty$, $G\simeq\frac{1+\eta/2}{(1-\eta)^2}\frac{e^{-s}}{s}$, which is the contact value; and expanding the denominator in powers of $e^{-s}$,
$$
G(s)=\frac{s}{12\eta}\sum_{n\ge1}(-1)^{n-1}\Big(\frac{L(s)}{S(s)}\Big)^{n}e^{-ns}
=\sum_{n\ge1}G_n(s)e^{-ns},
$$
each term inverts to a piece of $r\,g(r)$ that starts at $r=n\sigma$. This is the **shell expansion**: $g(r)$ is given exactly, in finitely many terms, on any finite interval $n\sigma<r<(n+1)\sigma$. The same structure, with exponentials from Yukawa tails, appears in the multi-Yukawa RDF reconstruction.

Wertheim's $L$ and $S$ are, up to normalization, the Laplace transform of Baxter's factor: $\hat Q(-is)$ is a combination of $1$, $s^{-1},s^{-2},s^{-3}$ and $e^{-s}$ terms.

## Equations of state

!!! result "The three PY routes"
    $$
    Z_v=\frac{\beta P}{\rho}=1+4\eta\,g(\sigma^+)=\frac{1+2\eta+3\eta^2}{(1-\eta)^2},
    \qquad
    Z_c=\frac{1+\eta+\eta^2}{(1-\eta)^3}.
    $$
    The energy route is undefined for hard spheres ($u\,g=0$ everywhere).

The compressibility result comes from $\partial(\beta P)/\partial\rho=1-\rho\tilde c(0)=\hat Q(0)^2=(a/2\pi)^2=\lambda_1$, integrated in density. Their expansions,
$$
Z_v=1+4\eta+10\eta^2+16\eta^3+22\eta^4+\cdots,\qquad Z_c=1+4\eta+10\eta^2+19\eta^3+31\eta^4+\cdots,
$$
bracket the exact $18.365\eta^3$ and $28.224\eta^4$.

**Carnahan-Starling (1969).** The combination $Z_{\rm CS}=\frac23Z_c+\frac13Z_v=\frac{1+\eta+\eta^2-\eta^3}{(1-\eta)^3}$ has virial coefficients $n^2+3n$ ($4,10,18,28,40,\dots$), close to the exact ones, and matches simulation to within a fraction of a percent up to the freezing density $\eta\approx0.494$. The corresponding contact value is $g_{\rm CS}(\sigma^+)=\frac{1-\eta/2}{(1-\eta)^3}$.

**Free energy.** Integrating $Z-1$ over $\eta/\eta'$, the CS excess free energy per particle is $\beta F_{\ex}/N=\frac{4\eta-3\eta^2}{(1-\eta)^2}$.

## Accuracy of the structure

PY $g(r)$ is accurate to a few percent up to $\eta\approx0.45$. Its contact value is too low and its oscillations are slightly out of phase at large $r$. Verlet and Weis (1972) corrected both with an effective packing fraction $\eta_w=\eta-\eta^2/16$ and a short-ranged contact correction tuned to CS. For analytic theory the PY result is used as is, because it is the reference that keeps the MSA solvable.
