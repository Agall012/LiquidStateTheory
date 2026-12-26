<!-- The geometry of hard spheres | The weight functions of fundamental measure theory, their Fourier transforms, and Rosenfeld's deconvolution of the Mayer function. -->
The key observation of FMT is that the excluded volume of two hard spheres, the region where the Mayer function is $-1$, can be written exactly in terms of geometric measures of each sphere separately.

## Weight functions

For species $i$ with radius $R_i=s_i=\sigma_i/2$:

$$
w^{(3)}_i(\mathbf r)=\Theta(R_i-r),\qquad w^{(2)}_i(\mathbf r)=\delta(R_i-r),\qquad \mathbf w^{(V2)}_i(\mathbf r)=\frac{\mathbf r}{r}\,\delta(R_i-r),
$$

$$
w^{(1)}_i=\frac{w^{(2)}_i}{4\pi R_i},\qquad w^{(0)}_i=\frac{w^{(2)}_i}{4\pi R_i^2},\qquad \mathbf w^{(V1)}_i=\frac{\mathbf w^{(V2)}_i}{4\pi R_i}.
$$

The weighted densities are

$$
n_\alpha(\mathbf r)=\sum_i\int\rho_i(\mathbf r')\,w^{(\alpha)}_i(\mathbf r-\mathbf r')\,\dd\mathbf r' .
$$

So $n_3(\mathbf r)$ is the local packing fraction (the fraction of a point's surroundings covered by sphere volumes), $n_2$ is the density of sphere surfaces through $\mathbf r$, and $\mathbf n_{V2}$ measures how unevenly those surfaces are oriented. In a uniform fluid all vector densities vanish.

## The four measures of a sphere

The integrals of the scalar weights are the four **fundamental measures** of a sphere:

| Weight | Integral | Measure |
|---|---|---|
| $w^{(3)}$ | $\frac43\pi R^3$ | volume |
| $w^{(2)}$ | $4\pi R^2$ | surface area |
| $w^{(1)}$ | $R$ | integrated mean curvature, divided by $4\pi$ |
| $w^{(0)}$ | $1$ | Euler characteristic |

Hadwiger's theorem explains why there are exactly four. Any functional of convex bodies that is additive, invariant under rigid motions and continuous is a linear combination of these four measures. The excess free energy of a hard-body fluid at low density is built from overlaps of convex bodies, so these are the natural building blocks.

## Fourier transforms

With $j_0(x)=\sin x/x$ and $j_1(x)=(\sin x-x\cos x)/x^2$:

$$
\hat w^{(3)}=\frac{4\pi}{k^3}\big[\sin(kR)-kR\cos(kR)\big],\qquad
\hat w^{(2)}=4\pi R^2j_0(kR),\qquad
\hat w^{(1)}=R\,j_0(kR),\qquad
\hat w^{(0)}=j_0(kR),
$$

$$
\hat{\mathbf w}^{(V2)}=-4\pi iR^2j_1(kR)\,\hat{\mathbf k},\qquad \hat{\mathbf w}^{(V1)}=-iR\,j_1(kR)\,\hat{\mathbf k}.
$$

<details>
<summary>Derivation of the vector transform</summary>

$\int e^{-i\mathbf k\cdot\mathbf r}\,\hat{\mathbf r}\,\delta(R-r)\,\dd\mathbf r=R^2\int\hat{\mathbf r}\,e^{-ikR\cos\theta}\dd\Omega$. Only the component along $\hat{\mathbf k}$ survives, giving $2\pi R^2\hat{\mathbf k}\int_{-1}^1x\,e^{-ikRx}\dd x=-4\pi iR^2j_1(kR)\,\hat{\mathbf k}$.

</details>

These transforms are what make FMT fast in practice: every weighted density is a convolution, computed with fast Fourier transforms.

## Deconvolution of the Mayer function

<div class="result">

**Rosenfeld (1989).** For two hard spheres $i$ and $j$, with $\ast$ the convolution,

$$
-f_{ij}=w^{(3)}_i\ast w^{(0)}_j+w^{(0)}_i\ast w^{(3)}_j+w^{(2)}_i\ast w^{(1)}_j+w^{(1)}_i\ast w^{(2)}_j-\mathbf w^{(V2)}_i\ast\mathbf w^{(V1)}_j-\mathbf w^{(V1)}_i\ast\mathbf w^{(V2)}_j .
$$

In Fourier space this reads

$$
\frac{4\pi}{k^3}\big[\sin(k\sigma_{ij})-k\sigma_{ij}\cos(k\sigma_{ij})\big]
=\hat w^{(3)}_i\hat w^{(0)}_j+\hat w^{(0)}_i\hat w^{(3)}_j+\hat w^{(2)}_i\hat w^{(1)}_j+\hat w^{(1)}_i\hat w^{(2)}_j-4\pi R_iR_j(R_i+R_j)\,j_1(kR_i)\,j_1(kR_j).
$$

The last term is $\hat{\mathbf w}^{(V2)}_i\cdot\overline{\hat{\mathbf w}^{(V1)}_j}+\hat{\mathbf w}^{(V1)}_i\cdot\overline{\hat{\mathbf w}^{(V2)}_j}$; the factors of $i$ cancel because the vector weights are odd.

</div>

The left side is the transform of the excluded volume, a sphere of radius $\sigma_{ij}=R_i+R_j$. The identity has been checked numerically at several wavevectors.

**Geometric meaning.** Fix two spheres whose centres are a distance $r<\sigma_{ij}$ apart. The terms $w^{(3)}\ast w^{(0)}$ count how much of one sphere's volume is "seen" by the other's surface, weighted by the Euler characteristic, and similarly for the others. The vector terms subtract the part of the surface-surface overlap that comes from the relative orientation of the two surfaces at their circle of intersection. The sum is the Gauss-Bonnet theorem applied to the lens-shaped overlap region, and it equals one whenever the spheres overlap.

## What this gives

At low density the exact excess free energy is $\beta\mathcal F_{\ex}=-\frac12\sum_{ij}\iint\rho_i(\mathbf r)\rho_j(\mathbf r')f_{ij}(|\mathbf r-\mathbf r'|)\,\dd\mathbf r\dd\mathbf r'$. By the deconvolution this is

$$
\beta\mathcal F_{\ex}=\int\big[n_0n_3+n_1n_2-\mathbf n_{V1}\cdot\mathbf n_{V2}\big]\dd\mathbf r+O(\rho^3),
$$

a **local** function of the weighted densities. Rosenfeld's idea was to keep this locality at all densities: $\beta\mathcal F_{\ex}=\int\Phi(\{n_\alpha(\mathbf r)\})\,\dd\mathbf r$. The [next page](rosenfeld-functional.html) constructs $\Phi$.
