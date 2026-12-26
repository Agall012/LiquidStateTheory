# Ionic MSA and the primitive model

!!! links "Builds on / leads to"
    **Builds on:** [MSA](../closures/msa.md), [hard-core Yukawa fluid](yukawa-msa.md), [hard-sphere mixtures](../hard-spheres/mixtures.md), [Debye-Hückel from HNC](../closures/hnc.md#debye-huckel-limit).
    **Leads to:** [multi-Yukawa MSA](multi-yukawa.md), electrolyte thermodynamics, electric double layers.

## The primitive model

Ions are charged hard spheres in a dielectric continuum:
$$
\beta u_{ij}(r)=\infty\quad(r<\sigma_{ij}),\qquad \beta u_{ij}(r)=\frac{\ell_BZ_iZ_j}{r}\quad(r\ge\sigma_{ij}),\qquad \sum_i\rho_iZ_i=0 .
$$
The **restricted primitive model** (RPM) has two species of equal size and charges $\pm Z$. In the [Yukawa convention](../conventions.md#yukawa-interactions) this is $K=-\ell_B$, $d_i=Z_i$ and $z\to0$. The MSA was solved for the RPM by Waisman and Lebowitz (1970, 1972) and for the general primitive model by Blum (1975).

The Coulomb limit of the Yukawa solution is singular term by term, because $\int r\,e^{-zr}\,\dd r$ and the tail moments diverge as $z\to0$. Electroneutrality removes the divergences. It is cleaner to take $z\to0$ only after the equations have been arranged in screened variables, which is what the scaling parameter $\Gamma$ achieves.

## Restricted primitive model

With total ion density $\rho$ and $\kappa^2=4\pi\ell_B\rho Z^2$:

!!! result "RPM in the MSA"
    $$
    2\Gamma(1+\Gamma\sigma)=\kappa\quad\Longleftrightarrow\quad 2\Gamma\sigma=\sqrt{1+2\kappa\sigma}-1,
    $$
    $$
    \frac{\beta\Delta U}{V}=-\frac{\kappa^2}{4\pi}\,\frac{\Gamma}{1+\Gamma\sigma},\qquad
    \frac{\beta\Delta F}{V}=\frac{\beta\Delta U}{V}+\frac{\Gamma^3}{3\pi},\qquad
    \beta\Delta P=-\frac{\Gamma^3}{3\pi},\qquad
    \ln\gamma_\pm=-\frac{\ell_BZ^2\,\Gamma}{1+\Gamma\sigma}.
    $$
    $\Delta$ denotes the electrostatic part, added to the PY (or Carnahan-Starling) hard-sphere reference.

**Debye-Hückel limit.** As $\sigma\to0$, $\Gamma\to\kappa/2$, and $\beta\Delta U/V\to-\kappa^3/8\pi$, $\beta\Delta F/V\to-\kappa^3/12\pi$, the Debye-Hückel limiting laws. For finite $\sigma$, $2\Gamma$ replaces $\kappa$: the MSA screening length is shorter than the Debye length, and $1/(1+\Gamma\sigma)$ replaces the Debye-Hückel factor $1/(1+\kappa\sigma)$.

### The variational structure

Regard $\beta\Delta F/V$ as a function of $\Gamma$ at fixed density:
$$
\mathcal F(\Gamma)=-\frac{\kappa^2}{4\pi}\frac{\Gamma}{1+\Gamma\sigma}+\frac{\Gamma^3}{3\pi},\qquad
\frac{\partial\mathcal F}{\partial\Gamma}=-\frac{\kappa^2}{4\pi(1+\Gamma\sigma)^2}+\frac{\Gamma^2}{\pi}=0
\iff 4\Gamma^2(1+\Gamma\sigma)^2=\kappa^2 .
$$
So the $\Gamma$ equation is the stationarity condition of the free energy (Blum and Rosenfeld 1991). Every thermodynamic derivative can therefore be taken at **fixed** $\Gamma$. For example, $\beta\mu^{\ex}=\partial\mathcal F/\partial\rho|_\Gamma$ gives $\ln\gamma_\pm$ in one line, since only $\kappa^2\propto\rho$ depends on density.

## General primitive model

For unequal sizes the hard cores couple to the charges through one extra parameter $P_n$. With $\Delta_0=1-\frac\pi6\zeta_3$:

!!! result "Blum's solution (1975)"
    $$
    \Omega=1+\frac{\pi}{2\Delta_0}\sum_k\frac{\rho_k\sigma_k^3}{1+\Gamma\sigma_k},\qquad
    P_n=\frac1\Omega\sum_k\frac{\rho_k\sigma_kZ_k}{1+\Gamma\sigma_k},
    $$
    $$
    \Gamma^2=\pi\ell_B\sum_i\rho_i\left[\frac{Z_i-\frac{\pi}{2\Delta_0}\sigma_i^2P_n}{1+\Gamma\sigma_i}\right]^2,
    $$
    $$
    \frac{\beta\Delta U}{V}=-\ell_B\left[\Gamma\sum_i\frac{\rho_iZ_i^2}{1+\Gamma\sigma_i}+\frac{\pi}{2\Delta_0}\,\Omega\,P_n^2\right],\qquad
    \frac{\beta\Delta F}{V}=\frac{\beta\Delta U}{V}+\frac{\Gamma^3}{3\pi},
    $$
    $$
    \beta\Delta P=-\frac{\Gamma^3}{3\pi}-\frac{2\ell_B}{\pi}\left(\frac{\pi P_n}{2\Delta_0}\right)^2 .
    $$
    For equal sizes $P_n=0$ by electroneutrality, and the RPM is recovered.

The combination $(Z_i-\frac{\pi}{2\Delta_0}\sigma_i^2P_n)/(1+\Gamma\sigma_i)$ is the **screened charge** of species $i$: its bare charge, corrected for the charge displaced by its own excluded volume ($P_n$ term), and screened by the ion cloud ($1+\Gamma\sigma_i$). The $\Gamma$ equation says that $\Gamma^2$ is $\pi\ell_B$ times the density-weighted sum of squared screened charges.

??? note "Checks"
    The free energy above is stationary in $\Gamma$ at the solution of the $\Gamma$ equation, with $\Omega$ and $P_n$ treated as explicit functions of $\Gamma$. The pressure formula agrees with $\beta P=\sum_i\rho_i\beta\mu_i-\beta F/V$ computed from that free energy at fixed $\Gamma$. Both statements have been checked numerically for an asymmetric 2:1 electrolyte.

## Structure

The MSA contact values are
$$
g_{ij}(\sigma_{ij}^+)=g^{\HS}_{ij}(\sigma_{ij}^+)-\frac{\ell_B}{\sigma_{ij}}\,X_iX_j,\qquad
X_i=\frac{Z_i-\frac{\pi}{2\Delta_0}\sigma_i^2P_n}{1+\Gamma\sigma_i},
$$
the product of the two screened charges divided by the contact distance. For like ions at strong coupling the MSA contact value becomes negative, a known failure of the linear closure.

For the RPM the electrostatic part of the core DCF is a simple polynomial (Waisman and Lebowitz):
$$
c^{\rm el}_{ij}(r)=-\ell_BZ_iZ_j\,\frac{2\Gamma+\Gamma^2r}{(1+\Gamma\sigma)^2}\quad(r<\sigma),\qquad c^{\rm el}_{ij}(r)=-\frac{\ell_BZ_iZ_j}{r}\quad(r\ge\sigma),
$$
to be added to the PY hard-sphere DCF. Using $2\Gamma\sigma+\Gamma^2\sigma^2=(1+\Gamma\sigma)^2-1$, its jump at contact is $c^{\rm el}(\sigma^+)-c^{\rm el}(\sigma^-)=-\ell_BZ_iZ_j/[\sigma(1+\Gamma\sigma)^2]=-\ell_BX_iX_j/\sigma$, exactly the electrostatic part of the contact value. This is required because $\gamma=h-c$ is continuous, so $c$ and $h$ jump by the same amount.

The MSA also satisfies the Stillinger-Lovett second-moment condition exactly, because $c=-\beta u$ at large $r$ guarantees perfect screening.
