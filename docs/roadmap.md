# Roadmap

Each box is a page. An arrow means "is used to derive". Click a box to open the page.

```mermaid
flowchart TD
  DF["Distribution functions<br/>g, h, y, potential of mean force"]
  TR["Thermodynamic routes<br/>energy, virial, compressibility"]
  SF["Structure factor<br/>radial transforms, 1D representation"]
  OZ["Ornstein-Zernike equation"]
  DG["Diagrams<br/>Mayer f, nodal and bridge graphs"]
  CL["Closures and the bridge function"]
  HNC["HNC"]
  PY["Percus-Yevick"]
  MSA["MSA"]
  CON["Thermodynamic consistency"]
  BAX["Baxter factorization"]
  PYHS["PY hard spheres<br/>Wertheim-Thiele"]
  MIX["Hard-sphere mixtures<br/>Lebowitz, BMCSL"]
  STK["Sticky hard spheres"]
  YUK["Hard-core Yukawa MSA<br/>Waisman, Hoye-Stell"]
  ION["Ionic MSA<br/>Waisman-Lebowitz, Blum"]
  MY["Multi-Yukawa MSA<br/>Hoye-Blum, Blum-Hoye"]

  DF --> TR
  DF --> SF
  DF --> OZ
  SF --> OZ
  OZ --> DG
  DG --> CL
  CL --> HNC
  CL --> PY
  HNC --> MSA
  PY --> MSA
  TR --> CON
  HNC --> CON
  PY --> CON
  MSA --> CON
  SF --> BAX
  OZ --> BAX
  BAX --> PYHS
  PY --> PYHS
  PYHS --> MIX
  BAX --> MIX
  BAX --> STK
  MSA --> YUK
  MIX --> YUK
  YUK --> ION
  MIX --> ION
  YUK --> MY
  ION --> MY

  click DF "../foundations/distribution-functions/"
  click TR "../foundations/thermodynamic-routes/"
  click SF "../foundations/structure-factor/"
  click OZ "../oz/ornstein-zernike/"
  click DG "../oz/diagrams/"
  click CL "../closures/overview/"
  click HNC "../closures/hnc/"
  click PY "../closures/percus-yevick/"
  click MSA "../closures/msa/"
  click CON "../closures/consistency/"
  click BAX "../hard-spheres/baxter-factorization/"
  click PYHS "../hard-spheres/py-hard-spheres/"
  click MIX "../hard-spheres/mixtures/"
  click STK "../hard-spheres/sticky-spheres/"
  click YUK "../yukawa/yukawa-msa/"
  click ION "../yukawa/ionic-msa/"
  click MY "../yukawa/multi-yukawa/"
```

## Three threads to follow

**The closure thread.** [OZ](oz/ornstein-zernike.md) leaves one equation for two unknown functions. The [diagrammatic analysis](oz/diagrams.md) shows that the missing equation is the exact relation $g=\exp(-\beta u+h-c+B)$ with an unknown bridge function $B$. Every closure is an approximation to $B$: [HNC](closures/hnc.md) sets $B=0$, [PY](closures/percus-yevick.md) sets $B=\ln(1+\gamma)-\gamma$, and the [MSA](closures/msa.md) linearizes HNC outside a hard core.

**The factorization thread.** The [one-dimensional representation](foundations/structure-factor.md#the-one-dimensional-representation) of a radial Fourier transform turns the OZ equation into a convolution on a line. When $c(r)$ has finite range, or finite range plus exponential tails, [Baxter's factorization](hard-spheres/baxter-factorization.md) splits $1-\rho\tilde c(k)$ into a product of two functions analytic in opposite half planes. This gives two real-space equations that are solved in closed form for [PY hard spheres](hard-spheres/py-hard-spheres.md), [mixtures](hard-spheres/mixtures.md), [sticky spheres](hard-spheres/sticky-spheres.md), and the [Yukawa](yukawa/yukawa-msa.md), [ionic](yukawa/ionic-msa.md) and [multi-Yukawa](yukawa/multi-yukawa.md) MSA.

**The thermodynamics thread.** The [three routes](foundations/thermodynamic-routes.md) give different answers for any approximate closure. The [consistency page](closures/consistency.md) shows why, and why the MSA energy route is special: for Yukawa and Coulomb tails the MSA internal energy and free energy depend on the state only through a small number of scaling parameters $\Gamma$.
