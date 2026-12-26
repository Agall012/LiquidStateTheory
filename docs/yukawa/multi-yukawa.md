# Multi-Yukawa MSA for mixtures

!!! links "Builds on / leads to"
    **Builds on:** [hard-core Yukawa fluid](yukawa-msa.md), [ionic MSA](ionic-msa.md), [hard-sphere mixtures](../hard-spheres/mixtures.md), [mixture Baxter equations](../hard-spheres/baxter-factorization.md#mixtures).
    **Leads to:** the Baxter-first unified formulation of the multi-Yukawa MSA (research notes, to be connected here).

## Model

$N$ species of additive hard spheres with $M$ Yukawa modes:
$$
\beta u_{ij}(r)=-\sum_{n=1}^MK_n\,d_i^{(n)}d_j^{(n)}\,\frac{e^{-z_nr}}{r}=-\sum_{n=1}^MK_n\,\delta_i^{(n)}\delta_j^{(n)}\,\frac{e^{-z_n(r-\sigma_{ij})}}{r},\qquad r\ge\sigma_{ij}.
$$
The essential restriction is that each mode is **factorized**: its species dependence is a product $d_i^{(n)}d_j^{(n)}$. A general symmetric strength matrix at a given range can be written as a sum of signed rank-one terms, so this is not a loss of generality once repeated ranges are allowed; it only increases $M$.

The MSA conditions are $h_{ij}=-1$ for $r<\sigma_{ij}$ and $c_{ij}=-\beta u_{ij}$ for $r>\sigma_{ij}$.

## History

| Work | Problem solved |
|---|---|
| Waisman and Lebowitz (1970, 1972) | Restricted primitive model |
| Waisman (1973) | One-component hard-core Yukawa |
| Blum (1975) | General primitive model, scaling parameter $\Gamma$ |
| Høye and Blum (1977) | Several Yukawa terms, one component |
| Høye and Stell (1977) | Closed-form energy-route thermodynamics |
| Blum and Høye (1978) | Mixtures with factorized Yukawa interactions |
| Blum (1980) | Hard ions plus Yukawa interactions in mixtures |
| Blum and Rosenfeld (1991) | Variational form of MSA thermodynamics |

The common thread is Baxter's factorization with exponential tails, followed by an algebraic reduction to scaling parameters. For one mode that is a scalar $\Gamma$; for $M$ factorized modes it is an $M\times M$ matrix $\Gamma_{nm}$.

## The ansatz for mixtures

Generalizing the [one-component derivation](yukawa-msa.md#the-baxter-ansatz) to the oriented mixture factor, with the lower-support coordinate $x=t+s_i-s_j$:

**Exterior** ($x>\sigma_i$): a Yukawa tail in every mode, with the same inverse ranges as the potential,
$$
q^B_{ij}(t)=\sum_na_j^{(n)}\,\delta_i^{(n)}\,e^{-z_n(x-\sigma_i)} .
$$
**Core** ($0\le x\le\sigma_i$): the backward part of the second Baxter equation uses only the exterior factor, so the core derivative is the [hard-sphere linear function](../hard-spheres/mixtures.md#the-core-forces-a-quadratic) plus one exponential per mode,
$$
q^{B\prime}_{ij}(t)=P_j\,(x-s_i)+C_j+\sum_na_j^{(n)}W_i^{(n)}e^{-z_nx},
\qquad
W_i^{(n)}=-2\pi\sum_k\rho_k\delta_k^{(n)}\int_{\sigma_{ik}}^\infty r\,e^{-z_n(r-\sigma_{ik})}g_{ik}(r)\,\dd r .
$$
$W_i^{(n)}$ is the species-resolved version of the one-component $w$: the Laplace moment of $g$ around species $i$, weighted by the mode-$n$ amplitudes. It is the mode-$n$ potential felt by a molecule of species $i$, and its density-weighted contraction with $q$-amplitudes is the internal energy.

**Exterior matching** (first Baxter equation for $r>\sigma_{ij}$) gives, mode by mode,
$$
a_i^{(n)}=\frac{2\pi K_n}{z_n}\,\delta_i^{(n)}+\sum_j\rho_j\,e^{z_n(s_j-s_i)}\,\hat q^B_{ij}(z_n)\,a_j^{(n)} .
$$

Counting naively, the unknowns are $NM$ amplitudes $a_i^{(n)}$, $NM$ potentials $W_i^{(n)}$ and the $2N$ polynomial coefficients $P_j,C_j$, coupled nonlinearly through the Laplace transforms. The classical solutions show that this collapses: the polynomial coefficients are fixed by moments, the exterior amplitudes are reconstructed linearly, and the nonlinearity concentrates in a small matrix of scaling parameters, the multi-mode generalization of the primitive-model $\Gamma$.

## What the reduction gives

In the scalar and Coulomb cases the reduced results are on the previous pages:

- one mode, one component: [four algebraic equations](yukawa-msa.md#step-3-a-causal-equation-and-its-laplace-transform), contact value and energy from $w$;
- Coulomb, any number of species: [Blum's $\Gamma$, $P_n$ and screened charges](ionic-msa.md#general-primitive-model), with contact values $g_{ij}^c=g_{ij}^{\HS,c}-\ell_BX_iX_j/\sigma_{ij}$.

For $M$ factorized modes the same pattern is expected, with screened amplitudes for each species and mode playing the role of the screened charges, and with the hard-sphere factor's [separable structure](../hard-spheres/mixtures.md#the-finite-rank-structure) extended by the Yukawa modes. Working this out directly from the Baxter equations is the subject of the next section.

## Toward the Baxter-first formulation

The research notes this project builds toward derive the multi-Yukawa reduction directly from the two oriented Baxter equations of this page, rather than from an ansatz for the energy. That material will be connected here.
