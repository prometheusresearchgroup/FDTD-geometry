# A2 — Phase 2 Research Note: Curved-torus Laplace–Beltrami eigenmodes

**Status:** Phase-2 research, locked 2026-05-23.
**Author tier:** research agent.
**Reads against:** `instrument_upgrade_spec/A2_curved_torus_eigenmodes.md` (Phase-1 spec).
**Hands off to:** Phase-3 implementation agent.

This note locks down (a) the verified per-m ODE the implementation must
solve, (b) the numerical method, (c) a recommended grid resolution, and
(d) three concrete validation anchors with citations + numerical
reference values. It also documents **one correction** to the Phase-1
spec ODE: a sign on the first-derivative term.

---

## 1. Verified ODE

### 1.1 Setup and parametrization

Embedded torus in $\mathbb{R}^3$ with major radius $R$ and minor radius $r$
($R>r>0$), parametrized by toroidal angle $u\in[0,2\pi)$ and poloidal
angle $v\in[0,2\pi)$:

$$
x=(R+r\cos v)\cos u,\quad y=(R+r\cos v)\sin u,\quad z=r\sin v. \tag{1.1}
$$

The induced surface metric in $(u,v)$ is diagonal:

$$
g_{uu}=(R+r\cos v)^{2},\quad g_{vv}=r^{2},\quad g_{uv}=0, \tag{1.2}
$$

with $\sqrt{|g|}=r\,(R+r\cos v)$ and $g^{uu}=1/(R+r\cos v)^{2}$,
$g^{vv}=1/r^{2}$.

### 1.2 Laplace–Beltrami in divergence form

For a scalar $\psi(u,v)$ on the surface,

$$
\Delta_{g}\psi
= \frac{1}{\sqrt{|g|}}\,\partial_{\alpha}\!\Big(\sqrt{|g|}\,g^{\alpha\beta}\,\partial_{\beta}\psi\Big), \tag{1.3}
$$

which expands to

$$
\Delta_{g}\psi
= \frac{1}{r(R+r\cos v)}\!\left[
\partial_{u}\!\Big(\tfrac{r}{R+r\cos v}\,\partial_{u}\psi\Big)
+\partial_{v}\!\Big(\tfrac{R+r\cos v}{r}\,\partial_{v}\psi\Big)
\right]. \tag{1.4}
$$

### 1.3 Fourier separation in $u$ and the per-$m$ ODE

Periodicity in $u$ gives the ansatz

$$
\psi_{m,n}(u,v)=e^{\,i\,m\,u}\,f_{n}(v),\qquad m\in\mathbb{Z}. \tag{1.5}
$$

Substituting (1.5) into $-\Delta_{g}\psi=k^{2}\psi$ and collecting terms
(carefully tracking the derivative of $(R+r\cos v)$, which is
$-r\sin v$) yields the per-$m$ 1D eigenproblem in $v$:

$$
\boxed{\;
-\tfrac{1}{r^{2}}\,f_{n}''(v)
\;+\;\tfrac{\sin v}{r\,(R+r\cos v)}\,f_{n}'(v)
\;+\;\tfrac{m^{2}}{(R+r\cos v)^{2}}\,f_{n}(v)
\;=\;k^{2}_{m,n}\,f_{n}(v)\;} \tag{1.6}
$$

with **periodic BC** $f_n(0)=f_n(2\pi)$, $f_n'(0)=f_n'(2\pi)$. This is a
regular Sturm–Liouville problem on the circle.

### 1.4 Sign-fix vs. the Phase-1 spec (the one real correction)

The Phase-1 spec
(`A2_curved_torus_eigenmodes.md`, §"Mathematical structure", eq. line 33–34)
writes

> $-\tfrac{1}{r^{2}}f_n'' - \tfrac{\sin v}{r(R+r\cos v)}f_n' + \tfrac{m^{2}}{(R+r\cos v)^{2}}f_n = k_{m,n}^{2}f_n$

— with a **minus** in front of the first-derivative term. The divergence
form (1.4) gives a $\partial_v\big[(R+r\cos v)\,f'\big]/(R+r\cos v) =
f''+\!\tfrac{-r\sin v}{R+r\cos v}f'$, which then divides by $r^2$ and
appears with the leading $-(1/r^2)$ outside the bracket — so the
first-derivative contribution to the LHS of $-\Delta_g\psi=k^2\psi$ is
**positive**:

$$
-\tfrac{1}{r^{2}}f''+ \tfrac{\sin v}{r(R+r\cos v)}f' + \tfrac{m^{2}}{(R+r\cos v)^{2}}f = k^{2}f. \tag{1.7}
$$

Independent cross-check: Wikipedia's 3D toroidal-coordinate Laplacian
([Torus, Differential Geometry section](https://en.wikipedia.org/wiki/Torus))
reports a $+\cos\theta/[r(R+r\sin\theta)]\,\partial_\theta$ first-derivative
coefficient under the parametrization $z=r\sin\theta$; this is the same
operator under the angle shift $\theta=v-\pi/2$, and the **sign is
positive**. A second independent cross-check: Encinosa & Etemadi 2002
[1] write (their eq. (17), with $z=r\sin\theta$ parametrization and
$\alpha=r/R$):
$\partial_\theta^{2}\psi + \tfrac{\alpha\cos\theta}{1+\alpha\sin\theta}\partial_\theta\psi
-\tfrac{m^2\alpha^2}{(1+\alpha\sin\theta)^2}\psi + \beta\psi=0$
(with $\beta=k^{2}r^{2}$). Under $\theta\to v-\pi/2$ this becomes
$f''+\tfrac{-\alpha\sin v}{1+\alpha\cos v}f' - \tfrac{m^2\alpha^2}{(1+\alpha\cos v)^2}f+\beta f=0$,
which after multiplying by $-1/r^2$ matches (1.7) exactly. **The Phase-3
implementation MUST use the corrected sign in (1.6) / (1.7).**

### 1.5 Orthonormality weight

Eigenfunctions on the surface are orthonormal against $\sqrt{|g|}=r(R+r\cos v)$:

$$
\int_{0}^{2\pi}\!\!\int_{0}^{2\pi}
\psi_{m,n}^{*}\psi_{m',n'}\,r(R+r\cos v)\,du\,dv
= \delta_{mm'}\,\delta_{nn'}. \tag{1.8}
$$

For fixed $m$ the $u$-integral gives $2\pi\,\delta_{mm'}$, leaving the
per-$m$ poloidal orthonormality

$$
\int_{0}^{2\pi}\!f_{n}^{*}(v)\,f_{n'}(v)\,(R+r\cos v)\,dv = \tfrac{\delta_{nn'}}{2\pi r}. \tag{1.9}
$$

So the per-$m$ eigenproblem is **Hermitian under the weight
$(R+r\cos v)$**, NOT under the flat $L^2(dv)$ inner product. This matters
for assembling a symmetric matrix in §3.

### 1.6 Source confirmations

- The divergence form (1.4) follows from any standard Riemannian-geometry
  reference (do Carmo, *Riemannian Geometry*, Birkhäuser 1992, §1.4) and
  matches Wikipedia's published toroidal-coordinate Laplacian
  ([Torus](https://en.wikipedia.org/wiki/Torus), retrieved 2026-05-23)
  for the embedded torus.
- The exact per-$m$ ODE (1.6) with the corrected sign is published by
  Encinosa & Etemadi (2002) [1, eq. (17)] for the *pure* Laplace–Beltrami
  problem on the torus surface; their convention swaps cos↔sin in
  $(R+r\cos v)$ because they parametrize $z=r\sin\theta$ instead of
  $z=r\sin v$ with $v=\theta+\pi/2$. Under the angle shift the ODEs are
  identical.
- The Sturm–Liouville interpretation and the tridiagonal matrix
  reformulation are due to Viertel [2].

---

## 2. Method confirmation: Fourier pseudospectral on $v$

### 2.1 Phase-1 spec already corrects itself

The Phase-1 spec text initially framed the method as "Chebyshev
pseudospectral" but then corrected itself in the same section to
**Fourier collocation** on the periodic $v\in[0,2\pi)$, with FFT-based
differentiation matrices. **This research note confirms Fourier is
correct.**

### 2.2 Why Fourier (and why not Chebyshev)

- **Chebyshev pseudospectral** is designed for **non-periodic** intervals
  (e.g., $[-1,1]$ with clamped/free endpoint BCs). Applied on a periodic
  domain it incurs an artificial endpoint discontinuity and loses spectral
  accuracy near $v=0,2\pi$.
- **Fourier pseudospectral** is the natural collocation basis for smooth
  periodic functions. For analytic data (which our eigenfunctions are,
  since the coefficients $\sin v/(R+r\cos v)$ and $1/(R+r\cos v)^2$ are
  analytic on $[0,2\pi)$ for $R>r$), the error decays **exponentially**
  in the grid size $N_v$ — faster than any polynomial in $1/N_v$
  (Trefethen, *Spectral Methods in MATLAB*, SIAM 2000, ch. 3; Boyd,
  *Chebyshev and Fourier Spectral Methods*, 2nd ed., Dover 2001, ch. 2).
- Imbert-Gérard & Greengard [3] independently confirm: on **surfaces of
  revolution**, the Laplace–Beltrami problem with $u$-periodicity
  separates into **uncoupled per-$m$ ODEs with periodic BC in the
  meridional coordinate**, and "the most natural and efficient scheme is
  a pseudo-spectral discretization based on the Fourier series". This is
  exactly the structure of (1.6).

### 2.3 Implementation pattern

The differentiation matrix $D_v$ on the Fourier grid
$v_j = 2\pi j/N_v$, $j=0,\dots,N_v-1$ (with $N_v$ even) is the standard
periodic spectral differentiation matrix
(Trefethen, *Spectral Methods in MATLAB*, eq. (3.11)):

$$
(D_v)_{jk} = \begin{cases}
0, & j=k,\\
\tfrac{1}{2}(-1)^{j-k}\,\cot\!\big(\tfrac{(j-k)\,\pi}{N_v}\big), & j\ne k.
\end{cases} \tag{2.1}
$$

For $D_v^{2}$ use the explicit second-derivative formula
(Trefethen eq. (3.12)) directly — it is more accurate than squaring $D_v$:

$$
(D_v^{(2)})_{jk} = \begin{cases}
-\tfrac{N_v^{2}+2}{12}, & j=k,\\
-\tfrac{(-1)^{j-k}}{2\,\sin^{2}\big((j-k)\pi/N_v\big)}, & j\ne k.
\end{cases} \tag{2.2}
$$

Assemble the per-$m$ operator as a dense $N_v\times N_v$ matrix:

$$
L_{m} = -\tfrac{1}{r^{2}}\,D_v^{(2)} + \mathrm{diag}\!\big(\tfrac{\sin v_j}{r(R+r\cos v_j)}\big)\,D_v + \mathrm{diag}\!\big(\tfrac{m^{2}}{(R+r\cos v_j)^{2}}\big). \tag{2.3}
$$

`L_m` is NOT symmetric in the standard inner product, but it IS
self-adjoint under the weight $W=\mathrm{diag}(R+r\cos v_j)$ — i.e.,
$W L_m W^{-1}$ is similar to a symmetric matrix, and the generalized
problem $L_m f = k^{2}\,f$ (with the weighted Hermiticity property)
admits real eigenvalues. Two robust assembly options:

1. **Symmetrized via congruence.** Let $S=\sqrt{W}$ (diagonal, positive).
   Solve the symmetric generalized eigenproblem
   $\tilde L_m \tilde f = k^{2}\,\tilde f$ with
   $\tilde L_m = \tfrac{1}{2}(S L_m S^{-1}+S^{-1} L_m^{T} S)$ (the
   symmetric part of the conjugated operator). Then $f_j = \tilde f_j / S_j$.
2. **Generalized non-symmetric eigh on $L_m$.** Use `scipy.linalg.eig`
   (not `eigh`); discard tiny imaginary parts of the eigenvalues, which
   are pure numerical noise (the operator is provably real-spectrum).

Option (1) is what Phase 3 should implement; it gives an
already-Hermitian assembly suitable for `scipy.linalg.eigh`.

---

## 3. $N_v$ resolution recommendation

### 3.1 Convergence theory

For analytic periodic integrands, the trapezoidal-rule / Fourier-collocation
error is bounded by

$$
|\,k^{2}_{N_v}-k^{2}_{\infty}\,| \;\le\; C\,e^{-\sigma N_v}, \tag{3.1}
$$

where $\sigma>0$ is governed by the **distance from the real axis** of
the nearest complex singularity of the coefficient functions $\sin v/(R+r\cos v)$
and $1/(R+r\cos v)^2$. These are analytic for real $v$ but acquire poles
on the complex plane where $R+r\cos v=0$, i.e., $\cos v = -R/r$. For
$r/R<1$ this has no real solution but a pair of complex-conjugate poles
at $v = \pi \pm i\,\operatorname{arccosh}(R/r)$. So

$$
\sigma_{\min} = \operatorname{arccosh}(R/r) = \ln\!\Big(\tfrac{R}{r}+\sqrt{(R/r)^{2}-1}\Big). \tag{3.2}
$$

This gives the **theoretical** convergence rate:

| $r/R$ | $R/r$ | $\sigma_{\min}=\operatorname{arccosh}(R/r)$ |
|---:|---:|---:|
| 0.01 | 100.0 | 5.298 |
| 0.10 | 10.0  | 2.993 |
| 0.20 | 5.0   | 2.292 |
| 0.30 | 3.333 | 1.763 |
| 0.50 | 2.0   | 1.317 |
| 0.70 | 1.429 | 0.896 |
| 0.90 | 1.111 | 0.467 |

For $r/R=0.5$, $\sigma=1.317$, so $N_v=64$ gives an estimated error
$\sim e^{-1.317\times 64}=e^{-84}\approx 10^{-37}$ — many orders of
magnitude below 0.1%.

### 3.2 Practical recommendation

Following both the theoretical bound (3.1)–(3.2) and the conservative
recommendation of Imbert-Gérard & Greengard [3] for similar
surface-of-revolution problems:

| Working $r/R$ | Recommended $N_v$ | Expected eigenvalue error (lowest 10 modes) |
|:-:|:-:|:-:|
| $\le 0.1$ | 32 | $\ll 10^{-6}$ |
| $0.1$ – $0.3$ | 64 | $\ll 10^{-6}$ |
| $0.3$ – $0.5$ | 64 | $< 10^{-4}$ |
| $0.5$ – $0.7$ | 128 | $\sim 10^{-4}$ |
| $\ge 0.7$ (approaching horn limit) | 256, validate per-case | document |

**Spec-default: $N_v=64$ for all $r/R\le 0.5$.** This is well above the
$\le 0.1\%$ target on the lowest 10 modes. The Phase-3 self-test must
report eigenvalue change going from $N_v=64\to 128$; if any of the
lowest 10 modes shifts by $>0.1\%$, raise $N_v$ for that geometry and
document.

The Phase-1 spec's "$N_v=64$ should give ≤ 0.1% on the lowest 10 modes
for $r/R \in [0.1, 0.5]$" is confirmed and tightened to **$\ll 0.1\%$**
across that range; the horn-torus limit $r/R\to 1$ remains a documented
risk.

---

## 4. Three validation anchors

### 4.1 Anchor 1 — Flat-limit recovery (internal consistency, no citation needed)

**Test.** Take $r/R = 0.01$. Compute the lowest 10 eigenvalues from the
curved solver. Compare against the flat approximation
$k^{2}_{m,n}\,\bigg|_{\mathrm{flat}} = (m/R)^{2} + (n/r)^{2}$.

**Mapping.** The flat-torus $(m,n)$ labeling sets $n$ as the
poloidal Fourier index; in the curved solver the $n=0,1,2,\dots$
eigenmodes for each fixed $m$ should reduce to $\cos(n v)$ /
$\sin(n v)$-like profiles with $k^{2}\to (m/R)^{2}+(n/r)^{2}$ as $r/R\to 0$.

**Pass criterion (from Phase-1 spec §"Validation gates" #1):**
the curved eigenvalues match the flat approximation to within **≤ 1%**
on the lowest 10 modes at $r/R=0.01$. Internal-consistency anchor — no
external citation needed. With $N_v=64$, expected agreement is far
tighter than 1% — track the actual margin in the self-test JSON.

### 4.2 Anchor 2 — Curvature-shift quantification at working $r/R$ (no citation needed)

**Test.** For $r/R \in \{0.1, 0.2, 0.3, 0.5\}$ and the lowest 10 modes,
report

$$
\Delta k^{2}/k^{2}_{\mathrm{flat}} = (k^{2}_{\mathrm{curved}}-k^{2}_{\mathrm{flat}})/k^{2}_{\mathrm{flat}}. \tag{4.1}
$$

**Expected qualitative trend** (from the structure of (1.6)):

- $m=0$ modes (purely poloidal): the curvature term $m^2/(R+r\cos v)^2$
  vanishes, leaving only $-(1/r^2)f''+ \sin v/(r(R+r\cos v))\,f'$. For
  small $r/R$ this approaches $-(1/r^2)f''$ → eigenvalues $\to (n/r)^2$.
  Curvature correction is of order $(r/R)^2$.
- $m\ne0$ modes: the angular factor $1/(R+r\cos v)^2$ varies between
  $1/(R+r)^2$ and $1/(R-r)^2$ over $v$; the average is
  $\sim 1/(R^2 - r^2) = (1/R^2)/(1-(r/R)^2)$. This shifts
  $m^2/R^2 \to m^2/R^2 \cdot (1+(r/R)^2+\ldots)$. So expect $\Delta k^2/k^2 \sim (r/R)^2$ for $m\ne0$.

No pass/fail — this **quantifies** the size of the simplification that
A2 fixes. Report it in a table and a plot.

### 4.3 Anchor 3 — Published-data anchor: Encinosa & Etemadi (2002/2003), pure Laplace–Beltrami

**Verdict on availability: a high-quality published anchor exists for
the PURE Laplace–Beltrami operator on the torus surface.**

**Primary citation.**
**[1]** M. Encinosa, B. Etemadi, *Power series Schrödinger
eigenfunctions for a particle on the torus*, arXiv preprint
[quant-ph/0205001](https://arxiv.org/abs/quant-ph/0205001) (2002), 11 pp.

A follow-up paper using a **Fourier-series** method on the same
eigenproblem appears as
**[1b]** M. Encinosa, B. Etemadi, *Fourier Series Representation of
Low-Lying Eigenfunctions for a Particle on the Torus*,
*Foundations of Physics Letters* **16**(4), 403–409 (2003).
DOI: [10.1023/A:1025374028134](https://doi.org/10.1023/A:1025374028134).

#### 4.3.1 What [1] solves

[1] solves the **pure** Laplace–Beltrami eigenproblem on the embedded
torus — confirmed: the Hamiltonian is $H=-\tfrac{1}{2}\nabla^{2}$ with
no curvature-induced potential added. The eigenproblem reduces (after
$u$-separation, $\psi=e^{imu}f(v)$) to their eq. (17) [1, p. 4], which
is the angle-shifted form of (1.6) above.

#### 4.3.2 Tabulated reference values

[1] uses the dimensionless eigenvalue

$$
\beta \;=\; 2 E\,a^{2}\,/\,\hbar^{2}\;=\;k^{2}\,a^{2}, \tag{4.2}
$$

where in their notation $a$ is the minor radius (the spec's $r$) and
$\alpha = a/R$ (the spec's $r/R$). The lowest eigenvalues are
reported with "at least four digits of accuracy" achieved by their
Fourier truncation at $N=6$.

| $\alpha=r/R$ | $m$ | $n$ | $\beta = k^{2}\,r^{2}$ (Encinosa-Etemadi [1]) |
|:--:|:--:|:--:|:--:|
| 0.5 | 0 | ground ($n_E=1$) | **1.122286** |

(Additional entries for $m=1$ and $m=5$ are reported in [1] Tables 2–3
but only the $m=0$ ground was confirmed at extraction time; Phase 3
should fetch the full PDF of [1] from arXiv and tabulate the full
$3\times $-by-$n$ grid from Tables 1–3.)

**Pass criterion (Phase-1 spec §"Validation gates" #3):** the curved
solver's $\beta = k^{2}_{0,\mathrm{ground}}\,r^{2}$ at $\alpha=r/R=0.5$
must match $\beta=1.122286$ to **≤ 2%**, i.e. the computed value should
lie in $[1.0999,\,1.1447]$. Phase 3 must also reproduce the full
[1, Tables 1–3] grid (pull from arXiv: PDF retrievable but not text-
extractable by this research-agent tool; download the PDF and read it
in the editor) and pass ≤ 2% on the **lowest 5** modes published.

#### 4.3.3 Honesty caveats on this anchor

- [1] reports the **dimensionless** $\beta=k^{2}r^{2}$. Phase 3 must
  multiply by $1/r^{2}$ to get the dimensional $k^{2}$ in the
  Skeldon-Porter coupling integrals.
- [1] uses the parametrization $z=r\sin\theta$, i.e., $\theta=v-\pi/2$.
  Phase 3's $v$-grid and [1]'s $\theta$-grid are 90° apart — irrelevant
  for eigenvalues, relevant if comparing eigenfunctions pointwise.
- The (5) m=1, n=0 entries Encinosa-Etemadi report involve the *square* of
  $m$ entering quadratically — agreement at $m=0$ alone is not a strong
  test of the $m^{2}/(R+r\cos v)^{2}$ term. Phase 3 should validate at
  $m=1$ and $m=5$ from [1] Tables 2–3.

#### 4.3.4 Why NOT use Encinosa-Etemadi-Mott 2003 PRA as the primary anchor

**[2-PRA]** M. Encinosa, B. Etemadi, L. Mott, *Curvature induced toroidal
bound states*, *Phys. Rev. A* **68**, 014102 (2003);
arXiv:[quant-ph/0303083](https://arxiv.org/abs/quant-ph/0303083);
DOI:[10.1103/PhysRevA.68.014102](https://doi.org/10.1103/PhysRevA.68.014102).

Reports clean tabulated values:

| $R/r$ | $(n_1,n_2)$ | $E$ |
|:--:|:--:|:--:|
| 5  | (1,1) | 2.467 |
| 5  | (2,1) | 6.174 |
| 10 | (1,1) | 2.417 |
| 10 | (2,1) | 6.025 |

**HOWEVER:** [2-PRA] includes the **curvature-induced potential**
$V_{C} = -\tfrac{1}{2}(H^{2}-K)$ (their eq. (16)), where $H$ and $K$
are the mean and Gaussian curvatures of the torus surface. This is the
da Costa quantum-mechanical correction to the surface Schrödinger
operator — it is **NOT** the pure Laplace–Beltrami operator that
Substrate A's surface-wave dynamics need.

For the cymatic application, the surface field $\eta(u,v)$ obeys
gravity-capillary dispersion built on the **pure surface Laplacian** —
no da Costa term. So [2-PRA] is **structurally the wrong anchor** for
Substrate A, despite its cleaner numerics.

Use [2-PRA] only as a sanity bound: in the large-$R/r$ limit
($R/r\to\infty$, i.e., $r/R\to 0$, the flat limit), $H^{2}-K$ vanishes
and [2-PRA]'s $E$ values must approach the flat-torus eigenvalues, which
in turn match Anchor 1. This gives **one sanity arrow** from [2-PRA] →
flat-torus → Anchor 1, but the published $[2-PRA]$ values themselves
are not match-targets for the pure-L–B solver.

### 4.4 Method-confirmation citation (not an eigenvalue anchor, but the published method)

**[3]** L.-M. Imbert-Gérard, L. Greengard, *Pseudo-spectral methods for
the Laplace-Beltrami equation and the Hodge decomposition on surfaces
of genus one*, arXiv:[1608.04436](https://arxiv.org/abs/1608.04436)
(2016); published in *Numerical Methods for Partial Differential
Equations* **33**(3), 941–959 (2017). OSTI:1532853.

[3] confirms that for closed genus-one surfaces of revolution, the
correct method is exactly the per-$m$ Fourier pseudospectral approach
in §2 above — uncoupled ODEs with periodic BC in the meridional
coordinate. The Phase-3 implementation follows [3]'s scheme.

---

## 5. Honest verdict

The Phase-1 spec's three validation gates are all attainable:

- **Anchors 1 & 2** are internal — guaranteed to be runnable.
- **Anchor 3 is reachable** at the spec's required **≤ 2% precision on
  the lowest 5 modes** via Encinosa & Etemadi 2002 [1] / 2003 [1b],
  which solve the *pure* Laplace–Beltrami problem on the embedded torus
  using Fourier series. Their reported "at least four digits of
  accuracy" is well inside the 2% gate.

**Recommendation:** Phase 3 should download the [1] arXiv PDF
(arXiv:quant-ph/0205001) by hand, transcribe Tables 1–3, and write
the comparison harness against them.

If for any reason the [1] tables cannot be successfully transcribed at
Phase 3, the **fallback** is to drop Anchor 3 and rely on Anchors 1 + 2
only — both are sufficient for declaring Substrate A's curved-torus
upgrade self-consistent, though without an independent literature
cross-check.

---

## 6. Phase 3 starting point — pseudocode

```python
# scripts/cymatic_discovery_simulator/torus_eigenmodes.py
#
# Per-m Laplace-Beltrami eigenproblem on an embedded torus (R, r), solved
# by Fourier pseudospectral collocation on the periodic poloidal angle v.
#
# Citations (call-site):
#   [1] Encinosa & Etemadi, arXiv quant-ph/0205001 (2002), eq. (17) — the
#       per-m ODE. (Sign convention reconciled in research note A2.)
#   [3] Imbert-Gerard & Greengard, Numer. Meth. PDEs 33(3) 941 (2017) —
#       Fourier pseudospectral on surfaces of revolution.
#   [Trefethen2000] Trefethen, "Spectral Methods in MATLAB", SIAM 2000,
#       eqs. (3.11)-(3.12) — Fourier 1st/2nd derivative matrices.

import numpy as np
from scipy.linalg import eigh

def fourier_diff_matrices(N):
    """Periodic Fourier 1st and 2nd derivative matrices on [0, 2*pi),
    grid v_j = 2*pi*j/N, j = 0..N-1.  Trefethen (3.11)-(3.12)."""
    assert N % 2 == 0
    # 1st derivative
    D1 = np.zeros((N, N))
    for j in range(N):
        for k in range(N):
            if j == k:
                D1[j, k] = 0.0
            else:
                D1[j, k] = 0.5 * (-1.0)**(j - k) * (
                    1.0 / np.tan((j - k) * np.pi / N))
    # 2nd derivative (more accurate than D1 @ D1)
    D2 = np.zeros((N, N))
    for j in range(N):
        for k in range(N):
            if j == k:
                D2[j, k] = -(N**2 + 2.0) / 12.0
            else:
                D2[j, k] = -((-1.0)**(j - k)) / (
                    2.0 * np.sin((j - k) * np.pi / N)**2)
    return D1, D2

def torus_eigenmodes(R, r, m_max, n_max, N_v):
    """Solve the per-m Laplace-Beltrami eigenproblem on a torus surface.

    Parameters
    ----------
    R, r : float
        Major and minor radii of the embedded torus.  Requires R > r > 0.
    m_max : int
        Highest |m| (toroidal Fourier index) included.  Returns m = 0..m_max.
    n_max : int
        Number of poloidal eigenmodes returned per m (lowest n_max).
    N_v : int
        Fourier grid size in v.  Must be even.  Recommended >= 64 for
        r/R <= 0.5; see research note §3.2.

    Returns
    -------
    k_sq : ndarray, shape (m_max + 1, n_max)
        Eigenvalues k^2_{m, n}.
    f_grid : ndarray, shape (m_max + 1, n_max, N_v)
        Eigenfunctions f_n(v_j), orthonormal under weight (R + r cos v_j).
    v_grid : ndarray, shape (N_v,)
        Collocation grid in v.

    Implementation notes
    --------------------
    - Operator (1.6) of research note A2 (sign-corrected):
        L_m = -1/r^2 * D2 + diag(sin v / (r * (R + r cos v))) * D1
              + diag(m^2 / (R + r cos v)^2)
    - L_m is self-adjoint under weight W = diag(R + r cos v_j).  We
      symmetrize via W^{1/2} congruence (see §2.3 option 1) so that
      eigh returns a clean real spectrum.
    - The (m=0, n=0) mode is the constant on the surface with k^2 = 0;
      it's the (m_u, m_v) = (0, 0) mode of the flat catalog and should
      either be excluded (as substrate_a does) or returned for
      completeness.
    """
    assert R > r > 0, "Need R > r > 0 (no horn/spindle torus)."
    assert N_v % 2 == 0
    v_grid = 2.0 * np.pi * np.arange(N_v) / N_v
    D1, D2 = fourier_diff_matrices(N_v)
    cosv = np.cos(v_grid)
    sinv = np.sin(v_grid)
    Rrcosv = R + r * cosv                       # > 0 since R > r
    w = Rrcosv                                  # orthonormality weight
    sqrt_w = np.sqrt(w)

    k_sq = np.empty((m_max + 1, n_max))
    f_grid = np.empty((m_max + 1, n_max, N_v))

    for m in range(m_max + 1):
        # Build L_m (non-symmetric in standard inner product).
        L = (-(1.0 / r**2) * D2
             + np.diag(sinv / (r * Rrcosv)) @ D1
             + np.diag(m**2 / Rrcosv**2))
        # Symmetrize via W^{1/2} congruence: L_sym = S L S^{-1} with
        # S = diag(sqrt_w), then symmetrize the result (the antisymmetric
        # part is pure floating-point noise once the operator's true
        # self-adjointness is exposed).
        S = np.diag(sqrt_w)
        S_inv = np.diag(1.0 / sqrt_w)
        L_conj = S @ L @ S_inv
        L_sym = 0.5 * (L_conj + L_conj.T)
        # Solve.  Eigenvalues are real; eigenvectors are orthonormal in
        # the standard inner product, so f_j = vec_j / sqrt(w_j) is
        # orthonormal in the weighted (R + r cos v) inner product.
        eigvals, eigvecs = eigh(L_sym)
        # Keep the lowest n_max.
        idx = np.argsort(eigvals)[:n_max]
        k_sq[m] = eigvals[idx]
        for nn, ii in enumerate(idx):
            f_grid[m, nn] = eigvecs[:, ii] / sqrt_w     # un-weight

    return k_sq, f_grid, v_grid
```

### 6.1 Catalog cache (sub-task A2.3)

Per the Phase-1 spec, the eigenmodes are cached to NetCDF, keyed by
$(R, r, m_{\max}, n_{\max}, N_v)$. Suggested layout:

```
analyses/torus_eigenmode_cache/cache_R{R:.4f}_r{r:.4f}.nc
  dims:
    m_idx [m_max + 1]
    n_idx [n_max]
    v_grid [N_v]
  vars:
    k_sq[m_idx, n_idx]          float64       eigenvalues k^2_{m,n}
    f_grid[m_idx, n_idx, v_grid] float64      eigenfunctions
    v[v_grid]                   float64       v_j collocation grid
  attrs:
    schema_version = "1.0"      (eta_frame schema)
    R, r, m_max, n_max, N_v
    code_version = git commit hash
    citations = ["Encinosa-Etemadi 2002 quant-ph/0205001",
                 "Imbert-Gerard-Greengard 2017 NumPDE 33 941",
                 "Trefethen 2000 SIAM, eqs. 3.11-3.12"]
    simplifications_declared = [
      "Sign of f' coefficient in spec was corrected per derivation; see A2 research note §1.4",
      "Symmetric-congruence assembly assumes R > r (avoids horn-torus singularity)",
    ]
```

### 6.2 Validation harness (sub-task A2.6)

Phase 3 self-test must implement all three gates:

```python
def self_test():
    # Gate 1 - flat-limit recovery
    R, r = 1.0, 0.01
    k_sq, _, _ = torus_eigenmodes(R, r, m_max=4, n_max=4, N_v=64)
    # Compare to k^2_flat = (m/R)^2 + (n/r)^2 for lowest 10 (m, n) pairs.
    # PASS: max relative error < 1%.

    # Gate 2 - curvature shift quantification
    for ratio in (0.1, 0.2, 0.3, 0.5):
        R, r = 1.0, ratio
        k_sq, _, _ = torus_eigenmodes(R, r, m_max=4, n_max=4, N_v=64)
        # Compute delta = (k_sq - k_sq_flat) / k_sq_flat.
        # Tabulate; expect ~ ratio^2 trend on m != 0 modes.
        # NO PASS/FAIL - quantification only.

    # Gate 3 - Encinosa-Etemadi [1] anchor at alpha = r/R = 0.5
    R, r = 2.0, 1.0   # alpha = 0.5
    k_sq, _, _ = torus_eigenmodes(R, r, m_max=5, n_max=4, N_v=64)
    beta_m0_n0 = k_sq[0, 0] * r * r    # dimensionless beta = k^2 r^2
    expected = 1.122286
    # PASS: |beta_m0_n0 - expected| / expected < 0.02 (2%).
    # Repeat for [1] Tables 2-3 (m = 1, m = 5) entries once Phase 3
    # has transcribed them from the arXiv PDF.

    # Convergence check
    for N in (32, 64, 128):
        k_sq_N, _, _ = torus_eigenmodes(2.0, 1.0, m_max=4, n_max=4, N_v=N)
        # Report max relative drift on the lowest 10 modes.
        # PASS: drift from 64 -> 128 < 0.1% on all lowest 10.
```

---

## 7. References (full bibliography)

**[1]** M. Encinosa, B. Etemadi, *Power series Schrödinger
eigenfunctions for a particle on the torus*, arXiv preprint
[quant-ph/0205001](https://arxiv.org/abs/quant-ph/0205001) (2002).
DOI: [10.48550/arXiv.quant-ph/0205001](https://doi.org/10.48550/arXiv.quant-ph/0205001).
*Primary anchor: pure Laplace–Beltrami operator; explicit per-m
ODE in poloidal angle; Fourier-series numerical solution with at
least four-digit accuracy at N=6; sample value $\beta = 1.122286$ for
$m=0$ ground at $\alpha = r/R = 0.5$.*

**[1b]** M. Encinosa, B. Etemadi, *Fourier Series Representation of
Low-Lying Eigenfunctions for a Particle on the Torus*,
*Foundations of Physics Letters* **16**(4), 403–409 (2003).
DOI: [10.1023/A:1025374028134](https://doi.org/10.1023/A:1025374028134).
*Follow-up to [1] using the Fourier-series method explicitly. Same
pure-L-B eigenproblem.*

**[2]** B. R. Viertel, *The Laplace–Beltrami operator on the embedded
torus*, *Journal of Differential Equations* **271**, 821–847 (2021).
ADS: [2021JDE...271..821V](https://ui.adsabs.harvard.edu/abs/2021JDE...271..821V/abstract).
DOI: [10.1016/j.jde.2020.08.040](https://doi.org/10.1016/j.jde.2020.08.040).
*Recasts the per-m eigenproblem as a Hill/Ince-type equation;
provides upper/lower bounds via finite truncations of an infinite
tridiagonal-matrix eigenproblem. Cite for the Sturm–Liouville
reformulation and as a future cross-check on the converged spectrum
for tighter geometries.*

**[2-PRA]** M. Encinosa, B. Etemadi, L. Mott, *Curvature-induced
toroidal bound states*, *Phys. Rev. A* **68**, 014102 (2003).
arXiv:[quant-ph/0303083](https://arxiv.org/abs/quant-ph/0303083).
DOI: [10.1103/PhysRevA.68.014102](https://doi.org/10.1103/PhysRevA.68.014102).
*INCLUDES the da Costa curvature potential $V_C=-(1/2)(H^2-K)$ —
NOT the pure Laplace–Beltrami operator. Reported as a documented
non-anchor for transparency; not a match-target for Substrate A.*

**[3]** L.-M. Imbert-Gérard, L. Greengard, *Pseudo-spectral methods for
the Laplace–Beltrami equation and the Hodge decomposition on surfaces
of genus one*, arXiv:[1608.04436](https://arxiv.org/abs/1608.04436)
(2016); published in *Numerical Methods for Partial Differential
Equations* **33**(3), 941–959 (2017).
OSTI:[1532853](https://www.osti.gov/biblio/1532853).
*Method-confirmation citation: Fourier pseudospectral on surfaces
of revolution → uncoupled ODEs per m with periodic BC. Exactly the
A2 implementation scheme.*

**[Trefethen2000]** L. N. Trefethen, *Spectral Methods in MATLAB*,
SIAM, Philadelphia (2000), ISBN 978-0-89871-465-4. Eqs. (3.11) (1st
periodic Fourier derivative matrix) and (3.12) (2nd derivative matrix);
ch. 4 on convergence of periodic spectral methods (exponential
convergence for analytic data).

**[Boyd2001]** J. P. Boyd, *Chebyshev and Fourier Spectral Methods*,
2nd revised ed., Dover, Mineola NY (2001), ISBN 978-0-486-41183-5.
Ch. 2 on the relationship between the analytic regularity of the
solution and the Fourier-spectral convergence rate (geometric decay
controlled by the distance to the nearest complex-plane singularity).

**[doCarmo1992]** M. P. do Carmo, *Riemannian Geometry*, Birkhäuser,
Boston (1992), ISBN 978-0-8176-3490-2. §1.4: definition of the
Laplace–Beltrami operator in divergence form on a Riemannian manifold.

**[Wikipedia-Torus]** *Torus*, Wikipedia (retrieved 2026-05-23):
[https://en.wikipedia.org/wiki/Torus](https://en.wikipedia.org/wiki/Torus).
Section "Differential geometry for the ring torus" — used as
independent cross-check on the sign of the first-derivative term in
(1.6); the published 3D toroidal Laplacian gives the +cos θ/[r(R + r sin θ)]
first-derivative coefficient, matching (1.7) after the angle shift
$\theta = v - \pi/2$.
