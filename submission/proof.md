# Square optimality up to the vacuum threshold

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST) / Equal contributions / 19 December 2026 UTC

## 1. Result for proposal #3520

A single oscillator with $[a,a^\dagger]=1$ is displaced by a rectangular lattice of area $2\pi$. Write
$$
 W_\alpha=\exp(\alpha a^\dagger-\bar\alpha a),\qquad
 \alpha_{jk}=\sqrt{2\pi}\,(e^{t/2}j+i e^{-t/2}k).
$$
For an arbitrary signal density matrix $\rho$ let
$$
 \Delta_t^2=\sum_{(j,k)\in\mathbb Z^2\setminus\{0\}}
       |\operatorname{Tr}(\rho W_{\alpha_{jk}})|^2,\qquad
 C_\epsilon(t)=\inf_{\Delta_t\le\epsilon}
        (1+2\operatorname{Tr}(\rho a^\dagger a)).
$$
Allowing any reference in a pure joint probe gives this same problem. Only the signal input photons count. Put
$$
 D_0=\sqrt{\left(\sum_{j\in\mathbb Z} e^{-2\pi j^2}\right)^2-1},
 \qquad m(t)=\min(1,t^2).
$$

**Theorem.** For all real $t$ and $0\le\epsilon\le D_0$,
$$
 C_\epsilon(t)-C_\epsilon(0)\ge
       10^{-6}m(t)\big[D_0-\epsilon+m(t)\big]. \tag{1}
$$
Thus the square is the unique best rectangular shape, even with a free reference. The constant is not optimized. Above this budget, the vacuum already attains cost one on an interval of shapes [1, §8].

The central estimate compares *penalized* objectives at the same multiplier. To recover (1) when the multiplier vanishes we deliberately change it by order $t^2$. The proof uses a reproducible interval certificate for two polynomial bounds; all changes from those polynomials to infinite-dimensional operators are estimated below.

## 2. Common representation

Here and below we use the conventions of [1, §§2–3]. With $q=(a+a^\dagger)/\sqrt 2=\sqrt{\pi e^t}\,f$, use the unitarily rescaled window in $L^2(df)$. The shifts are
$$
 D_{jk}u(f)=e^{2\pi i k f}u(f-2j)
$$
since the midpoint phase is one. Define
$$
 A=\pi f^2,\quad B=-\partial_f^2/\pi,\quad H=A+B,\quad L=A-B,
 \qquad H_t=e^t A+e^{-t}B .
$$
The last form is the cost, and its domain has $fu,u'\in L^2$. Write $\|u\|_H^2=H[u]$, using brackets for quadratic forms. Then $-H\le L\le H$. Let $h_n$ be the real oscillator basis with $H h_n=(2n+1)h_n$, $h=h_0=e^{-\pi f^2/2}$; $L$ connects $n$ and $n+2$ with entry $\sqrt{(n+1)(n+2)}$. The scaled Fourier transform $\mathcal F u(f)=2^{-1/2}\widehat u(f/2)$ with kernel $e^{-2\pi i f\xi}$ acts by $(-i)^n$ and exchanges $A,B$. It permutes the shifts. We take $t\ge0$.

With the two-component section
$$
 (Zu)_r(x,y)=\sum_{j\equiv r\pmod2}u(x+j)e^{\pi i jy}
$$
on the unit square, $D_{jk}$ multiplies by $e^{2\pi i(jy+kx)}$. Write $S_u=|Zu|^2$ (sum also over reference components). Parseval and unfolding give unitarity and $\Delta_t=\|S_u-1\|_2$ for unit vectors in this representation. We write potentials on this square as operators on windows. Real potentials even in each coordinate preserve parity and real windows. Conjugation by $\mathcal F$ interchanges the axes of such a potential.

## 3. Inputs and form bounds

These are the inputs from [1–3]. Our new argument covers the intermediate budgets including their approach to $D_0$.

* A scalar unit window $w$ with $S_w=1$ has $H[w]=E<1.020373$. There is a real mean-zero square potential $V_*$ with $\|V_*\|_2<.473$ for which $w$ is a ground state of $H+V_*$ at $E$ on the full scalar space [2, §§4,7–8].
* For $0\le\epsilon\le10^{-8}$ and $0\le t\le\log 2$, [2, §§12–13] gives
$$
 C_\epsilon(t)-C_\epsilon(0)\ge \tanh^2(t)\cosh(t)/16 .
$$
Indeed those bounds hold before optimizing the tilt, with their parameter $\tanh t$ and dividing by $1/\cosh t$. Translation and modulation preserve each overlap modulus and centering cannot raise the tilted energy.
* The vacuum defect $D_0<.087$ [1, §§8,12]. We recall the separate large-aspect estimate in §17.

For a scalar unit window with $U=H[u]$,
$$
 \|S_u-1\|_2\le(\sqrt{2\pi U}+\pi U/2)^{1/2}. \tag{2}
$$
Indeed the two covariant derivative norms of $Zu$ are $a_1,a_2$ with $a_1^2+a_2^2=\pi U$ (derivatives $\partial_x,\partial_y+i\pi x$). In each periodic coordinate, intensity is bounded above by its slice average plus half its total variation. The two bounds depend on separate variables and integrate to at most $1+a_i$ by Cauchy–Schwarz. Multiply and integrate, as in [1, §3]. This extends by approximation to the form domain.

Consequently a real mean-zero potential $R$ has relative form norm at most $2.03\|R\|_2$ by $U\ge1$ and polarization, and is infinitesimally form bounded. Thus ground energies below are well defined with compact resolvent.

## 4. Square optimization

Let $\lambda_t(V)$ denote the scalar bottom of $H_t+V$ for a real mean-zero potential in $L^2$. Write
$$
 P_\tau(t)=\inf_{\|u\|=1}\{ H_t[u]+\tfrac{\tau}{2}\|S_u-1\|_2^2\},
$$
including any reference. For $\tau>0$ one has
$$
 P_\tau(t)\ge \lambda_t(V)-\|V\|_2^2/(2\tau). \tag{3}
$$
Sum the scalar form bound over components before completing the square in $S_u-1$. For $t=0$ maximize the right hand side. Testing on $w$ gives $\lambda_0(V)\le E$; comparing to $V_*$ shows a maximizer exists in the ball $\|V\|_2\le\|V_*\|_2$, by weak upper semicontinuity. Indeed the eigenvalue is an infimum of weakly continuous affine functions. By averaging we can choose $V$ separately even and exchange invariant.

For any such potential in the ball the second scalar level exceeds $1.57$ by (2) on $h^\perp$, where $U\ge3$ and the loss divided by $U$ is decreasing. Thus the ground is simple at $\lambda=\lambda_0(V)\le E$ and has nonzero overlap with $h$. Its unit vector $u$ with positive overlap is real even and $\mathcal F$-fixed by simplicity. The eigenvalue derivative against any bounded mean-zero perturbation $R$ is $\int R S_u$ by the simple ground equation. Since this maximizer is unrestricted, it follows that
$$
 V=\tau (S_u-1),\qquad P_\tau(0)=\lambda-\|V\|_2^2/(2\tau).
$$
In particular $H[u]\le E$. Put $V=0,\lambda=1,u=h$ at $\tau=0$. Then $P_0(0)=1$.

Throughout the proof $V,\lambda,u$ denote these exact square quantities for the indicated multiplier. Achieving (3) at other shapes will not be necessary.

## 5. The shape estimate needed

For $0<\epsilon<D_0$ maximize $\lambda_0(V)-\epsilon\|V\|_2$ just as in §4. The same norm bound and simplicity hold. Zero cannot maximize: in the direction $S_h-1$ the gain has derivative $D_0^2-\epsilon D_0>0$. Variation now gives $S_u-1=\epsilon V/\|V\|_2$, so with $\tau=\|V\|_2/\epsilon$ both (3) at the square and the corresponding constrained lower bound are attained. Thus
$$
 C_\epsilon(0)=P_\tau(0)-\tau\epsilon^2/2,\qquad
 \|S_u-1\|_2=\epsilon .
$$
This also holds at $\epsilon=D_0$ with $\tau=0$. In particular $\tau\le47{,}300{,}000$ for $\epsilon\ge10^{-8}$.

Set
$$
 s=\tanh(t/2),\quad S=.172,\qquad
 b=5.46,\quad p=\tau/(\tau+b).
$$
For $0\le t\le\log\sqrt2$ one has $s\le S$, $s\ge .49 t$. We prove
$$
 P_\tau(t)-P_\tau(0)\ge .02\,p s^2
 \quad(0<\tau\le48{,}000{,}000,\quad 0\le s\le S). \tag{4}
$$
We will also show $p\ge D_0-\epsilon$ for the supporting choice above. Using this multiplier unchanged in (4) only supplies the term proportional to $D_0-\epsilon$. Section 15 adjusts it.

**Outline of the certificate.** A polynomial path approximates the square ground eigenpair and the potential. Its errors are bounded by the penalized dual gap and spectral separation (§§6–9). A second certificate tests the tilted quadratic form at an explicit vector and bounds the residual on a fixed complement (§§10–14). Both steps use full displacement or oscillator tails. Section 18 specifies the evaluation independently of the numerical fitting procedure.

## 6. A polynomial path with fixed vacuum overlap

Use the Hermite normalization of §2. At each $p\in[0,1]$ let
$$
 a=h+p e,\qquad
 e=\sum_{i=1}^{48} e_i(p)h_{4i},\qquad m=\|a\|^2.
$$
From this point the unsubscripted letter $a$ denotes this test vector. The test potential $pW$ and test eigenvalue $1+p l$ use
$$
 W=\sum_{j\ge k\ge0,\ 1\le j^2+k^2\le20}
 w_{jk}(p)\,\frac{1}{|\mathcal O_{jk}|}
 \sum_{(j',k')\in\mathcal O_{jk}}D_{j'k'} ,
$$
where the orbit consists of distinct signed permutations. Thus $w_{jk}$ is the **total** coefficient of its orbit. The 61 polynomials $e_i,w_{jk},l$ have degree at most six. In the accompanying file path.json, row $i=0,\ldots,6$ gives the coefficients of $p^i$ in this order as integers divided by $10^{18}$. Pairs are in increasing lexicographic order.

The first certificate uses
$$
 \rho^2=\|(H-1)e+(W-l)a\|^2,\qquad
 d_a=\|S_a-m(1+(1-p)W/b)\|_2 .
$$
Here $\rho$ is a residual norm, unrelated to the signal density in §1. The actual eigenvector residual is $p\rho$. The second expression tests the multiplier equation without dividing by $1-p$. We need its behavior at the endpoint as well as in the interior.

The fitted polynomials were obtained by solving approximate equations at seven cosine nodes and using a truncation of the earlier exact-orthogonality trial [2] at $p=1$. None of the node solves or the assumed accuracy of that truncation is used in the inequalities. The coefficients are rational witnesses.

## 7. First certificate

On the whole unit interval the following hold:
$$
\begin{gathered}
 1\le m<1.003,\quad \|e\|_H<.151,\quad \|Za\|_\infty<1.2,\\
 \|W\|_\infty<1.084,\quad |l|<.041,\quad \rho<3.3\cdot10^{-7},\\
 d_a<1.78\cdot10^{-11}+1.48\cdot10^{-5}(1-p),\\
 \rho^2<2.12\cdot10^{-15}+1.1\cdot10^{-13}(1-p)
                    +10^{-10}(1-p)^2 .
\end{gathered} \tag{5}
$$
The square checker uses the displacement formula of §18. In $\rho^2$ it expands $W^2$ by convolution **before** taking finite matrix entries: $D_{jk}D_{uv}=D_{j+u,k+v}$. Hence no shifted state is projected away. The last bound uses the value and derivative of $\rho^2$ at 1, then bounds the quotient after removing both terms and dividing by $(1-p)^2$.

For $d_a$ the nonconstant Fourier coefficients are displacement moments of $a$ minus the specified polynomial correction. Through shell $\max(|j|,|k|)=17$ use the Euclidean norm at 1, then the norm of the vector of divided differences from 1. For the supremum of $S_a$, add $m$ to the absolute coefficient sum, bounding each polynomial by the sum of its absolute power coefficients.

For shell $r\ge18$ put $q=2\pi r^2$, $n=192$. A bound on the sum of absolute moments there is
$$
 8r\cdot49 m\,e^{-q/2+n^2/q}\,q^n/n!.
$$
In the normally ordered displacement expansion factor out the term with no annihilation-creation pairing. At actual squared displacement $Q\ge q$, a term with $i$ pairings costs at most $(n^2/Q)^i/i!$ times that leading magnitude. The leading magnitude is at most $e^{-q/2}q^n/n!$ by $q>2n$. Sum the pairs of mode coefficients by Cauchy–Schwarz. The shell ratio is at most $\exp(385/r-\pi(2r+1))<1/2$. The omitted sum is less than $5\cdot10^{-152}m$.

## 8. From dual deficit to potential error

Let $0<\tau\le48{,}000{,}000$. Write $\mathcal D(Y)=\lambda_0(Y)-\|Y\|_2^2/(2\tau)$. The upper bound on $\lambda_0(pW)$ from the exact square ground state and $V=\tau(S_u-1)$ give
$$
 \mathcal D(V)-\mathcal D(pW)\ge\|V-pW\|_2^2/(2\tau).
$$
In the other direction use $a/\sqrt m$ as a primal test. Its Rayleigh quotient $\mu$ for $H+pW$ is at most $1.041+p\rho<1.042$, and its variance is at most $p^2\rho^2$. On the even space the second level is at least $5-1.084=3.916$ and the odd bottom at least $3-1.084$. Hence
$$
 \mu-\lambda_0(pW)\le p^2\rho^2/2 .
$$
Indeed the expectation of $(H+pW-\lambda_0(pW))(H+pW-3.916)$ on the even test is nonnegative. Completing the square in the intensity now gives
$$
 \frac{\|V-pW\|_2^2}{p^2}
 \le \tau\rho^2+(\tau+b)^2 d_a^2/m^2 .
$$
Using (5) and $\tau(1-p)\le b$, the first term is at most
$$
 48{,}000{,}000\cdot2.12\cdot10^{-15}
 +b(1.1\cdot10^{-13}+10^{-10}),
$$
and the second at most
$$
 \left[(48{,}000{,}000+b)\cdot1.78\cdot10^{-11}
           +b\cdot1.48\cdot10^{-5}\right]^2 .
$$
Their sum is below $10^{-6}$. In particular $\|\widetilde W-W\|_2<.001$ with $\widetilde W=V/p$. This comparison handles both small and large multipliers without a perturbative ansatz for the exact solution.

## 9. State and eigenvalue transfer

Write $\lambda=1+p\widetilde l$. The residual with the actual potential but the test eigenvalue obeys
$$
 \|(H+V-1-pl)a\|
 \le p(\rho+.001\|Za\|_\infty)<.00121p .
$$
There is spectrum within this distance of $1+pl$, since $m\ge1$. The second level exceeds $1.57$ by §4. Hence $|\widetilde l-l|<.00121$.

Write the exact square ground vector with vacuum overlap one as
$$
 \widetilde a=h+p\widetilde e,\qquad u=\widetilde a/\|\widetilde a\|.
$$
Both $\widetilde e$ and $e$ have degrees $4,8,\ldots$ in the Hermite basis by Fourier symmetry. On this subspace $H\ge9$ and
$$
 H+V-\lambda\ge(1-.00203)H-2.105\ge .75 H
$$
using §§3,7–8. Test the difference equation against $\widetilde e-e$. The norm of $(H+V-\lambda)a$ is at most $.00121p(1+\sqrt m)$. Consequently
$$
 \|\widetilde e-e\|_H\le
 \frac{.00121(1+\sqrt{1.003})}{.75\sqrt9}<.0011 . \tag{6}
$$
In particular $\|\widetilde e\|_H<.153$. Since $\widetilde e\perp h$, normalization gives $\|u-h\|_H\le(.153+.153^2/2)p<.17p$.

For the supporting multiplier of §5, pair the intensity difference with arbitrary real mean-zero unit potentials and use §3. We get
$$
 D_0-\epsilon\le\|S_u-S_h\|_2\le2.03\cdot .17(2+.17)p<p .
$$
At $\tau=0$ both sides of the desired weak inequality are zero. No division by $p$ at that endpoint is required.

## 10. Trial at the changed aspect

The following definitions apply first to the exact data $(\widetilde e,\widetilde W,\widetilde l)$; for readability omit tildes within §§10–11. Set
$$
 G_s=(1-s^2)(H_t-1)=(H-1)+2sL+s^2(H+1).
$$
Its vacuum with overlap one against $h$ is
$$
 \xi_s=h+s g,\quad
 g=\sum_{i\ge1}(-1)^i s^{i-1}\frac{\sqrt{\binom{2i}{i}}}{2^i}\,h_{2i}.
$$
This follows by expanding the Gaussian $e^{t/4}\exp(-\pi e^t f^2/2)$ and dividing by $(1-s^2)^{1/4}$, or by the tridiagonal equation $G_s\xi_s=0$.

Use the real test directions
$$
\begin{aligned}
 v={}&h_2/\sqrt2+(-2143 h_2+825 h_6+320 h_{10}+83h_{14})/5000,\\
 z={}&(-3688 h_4-1787 h_8-824 h_{12}-284 h_{16}\\
      &\hspace{38mm} -16 h_{20}+17 h_{24})/10000 .
\end{aligned}
$$
The first direction adapts [2, §12] to this parameter and subtracts the vacuum derivative. With $j=v+s z$ define
$$
 f=e+s j,\quad r=g+p j,\quad \zeta=\xi_s+p f=a+s r,
 \qquad a=h+p e .
$$
Thus $\zeta$ has overlap one with $h$.

Write $D=\cos(2\pi x)-\cos(2\pi y)$ in sections and $d=.85$. Define
$$
\begin{aligned}
 \gamma&=2d^2(1-p)/(b(1-S^2)),\qquad Z_0=W-l,\\
 D_s'&=(1-s^2)Z_0+2s d D-\gamma s^2,\\
 T_s&=G_s+p D_s'.
\end{aligned}
$$
The prime is a label, not differentiation. These forms are real and preserve both parity sectors.

## 11. Two quantities without singular cancellation

We aim to prove $T_s\ge .02 p s^2$. With exact data $T_0 a=0$. For $s>0$ define
$$
 Q=\frac{T_s[\zeta]}{p s^2},\qquad R=\frac{T_s\zeta}{p s}.
$$
We compare these to finite expressions. First $G_s\xi_s=0$ and $T_0[a]=0$ give
$$
 Q=\frac{p(G_s[f]-G_0[e])+ D_s'[\zeta]-Z_0[a]}{s^2}. \tag{7}
$$
The numerator is even in $s$: $e,z$ are fixed by $\mathcal F$, $v$ changes sign, and $\mathcal F$ changes the signs of $L,D$. Each bracket difference has zero constant and linear terms. This remains true with the approximate data and the truncated vacuum.

For the residual, subtract $T_0 a$ before division. Using $\zeta=a+s r$ in the potential term gives
$$
\begin{aligned}
 x_1&=(1-s^2)r-sa,\\
 R&=2Le+s(H+1)e+G_s j+ Z_0 x_1\\
  &\hspace{27mm}+2dD\zeta-s\gamma\zeta .
\end{aligned}\tag{8}
$$
For rough potentials read the equality in form duality.

**Second certificate.** Use (7)–(8) with the polynomial data of §6, and with only $1\le i\le10$ in $g$. Denote these quantities by $Q_f,R_f$. On $0\le p\le1$, $0\le s\le S$, the polynomial checker of §19 gives
$$
 Q_f>.8003,\qquad \|R_f\|_2<.359 . \tag{9}
$$
Here the subscript 2 denotes the ordinary Hilbert norm of the vector, not a form-dual norm. We evaluate the already simplified expressions: the free squeezed vacuum is eliminated exactly, never replaced by a finite eigenvector in $G_s$.

## 12. Perturbing the scalar bound

We now compare the finite and exact versions of (7)–(8). All vector bounds in this section are in $H$ norm and operator bounds are form bounds relative to $H$. Between the two versions the changes in $e,a$ are each at most $E_1=.0011$, that in $Z_0$ is at most $Z_1=.0033$ by §§8–9. In either version,
$$
 \|Z_0\|\le1.13,\qquad \|2dD\|\le3.4,\qquad\|Z_0+\gamma\|\le1.41 .
$$
Here $\gamma<.274$. Write $r=r_0+s r_1$ with $r_0$ the value at $s=0$. We use
$$
\begin{aligned}
 \|v\|&<.92,&\|z\|&<1.41,&\|j\|&<1.17,&\|f\|&<.36,\\
 \|a\|&<1.16,&\|r\|&<2.80,&\|r_1\|&<3.31,&\|\zeta\|&<1.65 .
\end{aligned}
$$
Indeed $\|g\|<1.63$ and the norm of $(g-g(0))/s$ is below $1.90$. In the latter, the squared tail beyond 10 is bounded by
$$
 S^{18}\left(45/(1-S^2)+4S^2/(1-S^2)^2\right)<10^{-12}
$$
by the series in §10. Thus the changes of $r,r_1$ are bounded by $J_1=10^{-6}$, and that of $\zeta$ by $U_1=.001101$.

For the free part of (7) the change is bounded by
$$
 E_1(2\cdot1.41+4\cdot1.17+4\cdot.36).
$$
In fact the $G_0$ cross term sees only $z$ after division, since both $e$'s are orthogonal to $G_0 v$. The $L$ term has no diagonal contribution on $e$; the last term uses $H+1\le2H$.

## 13. Errors after division

Use $B_1=2dD$ and $C_1=-Z_0-\gamma$. By symmetry the potential part of (7) equals
$$
 2Z_0[a,r_1]+Z_0[r]+2B_1[a,r]+s B_1[r]+C_1[\zeta].
$$
Two entries in brackets denote the real bilinear form. The terms that would have a negative power of $s$ vanish because $a$ is fixed by $\mathcal F$ and $r_0$ has eigenvalue $-1$. Write $a_b=1.16$, $r_b=2.80$, $j_b=3.31$, $u_b=1.65$ for the bounds on $a,r,r_1,\zeta$ respectively. Changing one factor at a time, the error is at most
$$
\begin{aligned}
 &Z_1(2a_b j_b+r_b^2+u_b^2)\\
 &+2(1.13)(E_1 j_b+a_b J_1+r_b J_1)\\
 &+2(3.4)(E_1 r_b+a_b J_1+S r_b J_1)
       +2(1.41)u_b U_1 .
\end{aligned}
$$
Including the free error of §12 this is below $.105<.17$. Hence $Q>.62$.

The dual norm error for (8), testing on arbitrary unit $H$-norm vectors, is at most
$$
\begin{aligned}
 &(2+2S)E_1+Z_1(r_b+S a_b)+1.13(J_1+S E_1)\\
 &\quad +(3.4+.274 S)U_1 <.017 .
\end{aligned}
$$
Here $G_s j$ is the same in both expressions. For even $y\perp h$ we have $\|y\|_2\le\|y\|_H/\sqrt5$, so (9) gives
$$
 |\langle y,R\rangle|\le(.359/\sqrt5+.017)\|y\|_H<.18\|y\|_H. \tag{10}
$$
Only the finite vector $R_f$ needs the ordinary norm estimate.

## 14. Closing the tilted form

Use exact quantities again. Then
$$
 T_s=(1-s^2)(H_t+V-\lambda)+2s p dD-p\gamma s^2 .
$$
On even vectors perpendicular to $h$, this is at least $.11 H$: the relative loss from $H$ is no more than
$$
 2S+.00203+(2.105+4S d+.274 S^2)/5<.89
$$
by (5), §8 and $H\ge5$. On odd vectors $H_t\ge3$, $H\le1.42H_t$ since $e^t=(1+s)/(1-s)$, so the lower bound is at least
$$
 (1-S^2)\big[3(1-1.42\cdot .00203)-2.105\big]
                       -4S d-.274 S^2>.26 .
$$
For an arbitrary even vector write it as $c\zeta+y$ with $y\perp h$, possible since $\langle h,\zeta\rangle=1$. By §§11–13 its $T_s$ form is at least
$$
 .62ps^2|c|^2-2ps|c|\cdot .18\|y\|_H+.11\|y\|_H^2
 \ge .20ps^2|c|^2+.03\|y\|_H^2
$$
by completing a square with $.08\|y\|_H^2$ and $p\le1$. This also applies to complex vectors since the operator commutes with conjugation. As $\|\zeta\|\le1.65$, we have $T_s\ge .02 p s^2$ on the whole space.

Use (3) with $Y=V+2s p dD/(1-s^2)$. Here $\|D\|_2=1$ and $D\perp V$ by exchange symmetry. The extra penalty multiplied by $1-s^2$ is
$$
 2s^2p^2d^2/(\tau(1-s^2))\le p\gamma s^2
$$
by $p/\tau=(1-p)/b$. This proves (4) after division by $1-s^2$. At $s=0$ it is immediate.

## 15. Moving the multiplier

Fix $10^{-8}\le\epsilon\le D_0$. Take $\tau,V,\lambda,u$ from §5. Let $R_u=S_u-1$, so $V=\tau R_u$, $\|R_u\|_2=\epsilon<.087$. We prove, also for $\tau=0$,
$$
 P_{\tau+\delta}(0)\ge P_\tau(0)+\delta\epsilon^2/2-.07\delta^2
                 \qquad(0<\delta\le.01). \tag{11}
$$
For even $y\perp u$ we have $H[y]\ge4.8\|y\|^2$. Indeed $H[u]\le E<1.021$ implies off-vacuum probability at most $.021/4$ by the even gap, so a perpendicular unit vector has vacuum probability at most $.021/4$. Thus the form
$$
 M=H+V-\lambda+\delta(R_u-\epsilon^2)
$$
is at least $.5H$ on this complement, using the lower bound $(1-.00203)H-2.105$ before the perturbation and §3. On the odd space it is positive by $H\ge3$ and the same bound. These estimates also hold at $\tau=0$ since $V=0$.

Now $M[u]=0$ and the off-diagonal form against $y$ is bounded by
$$
 \delta\,2.03\cdot.087\sqrt{1.021}\|y\|_H < .179\delta\|y\|_H .
$$
Completing the square on $c u+y$ gives $M\ge-.07\delta^2$ since $.179^2/.5<.07$. Therefore
$$
 \lambda_0((\tau+\delta) R_u)\ge\lambda+\delta\epsilon^2-.07\delta^2 .
$$
Substituting this potential in (3) gives (11) because $P_\tau(0)=\lambda-\tau\epsilon^2/2$. An unchanged potential would give a loss singular at the endpoint; here the potential scales with the new multiplier.

## 16. Recovering the constrained gap

For $0<t\le\log\sqrt2$ put $\delta=.02s^2$ and $p'=(\tau+\delta)/(\tau+\delta+b)$. This is within the range of (4), including when the original multiplier is zero. Every feasible input gives
$$
\begin{aligned}
 C_\epsilon(t)-C_\epsilon(0)
 &\ge P_{\tau+\delta}(t)-P_\tau(0)-\delta\epsilon^2/2\\
 &\ge .02p's^2-.07\delta^2 .
\end{aligned}
$$
The first line uses §5 and the second uses (4) and (11). Use $p'\ge p\ge D_0-\epsilon$ in one fifth of the gain and $p'\ge\delta/(b+.001)$ in the rest. This yields
$$
 C_\epsilon(t)-C_\epsilon(0)\ge
 .004(D_0-\epsilon)s^2+.000030s^4 ,
$$
since $.016\cdot .02/5.461-.07\cdot .02^2>.000030$. With $s\ge .49 t$ this proves (1) here. The small-budget estimate of §3 proves (1) on the same shape range for $0\le\epsilon\le10^{-8}$ since $\tanh t\ge s$. The case $t=0$ is equality.

At threshold this argument gains a fourth power without differentiating the exact optimizer twice in shape or obtaining a uniform implicit-function radius. The order cannot be improved there: [1, §§8–12] gives $C_{D_0}(t)=1+K t^4+O(t^6)$ with $1.40181466374318<K<1.40181466374319$.

The result concerns the *total* squared overlap of joint outputs. At positive tolerance it neither implies perfect discrimination nor identifies an error probability. The shape range is rectangular, not an optimization over shears or general lattices.

## 17. The remaining aspect ratios

For completeness recall the estimate from [1, §13]. Take $t\ge\log\sqrt2$. Set $y=1-\epsilon/D_0$, $a_0=.020373$, $e_0=.0001$. Mixing the two square signal states at defects zero and $D_0$ gives $C_\epsilon(0)\le1+a_0 y$. Suppose a feasible purification has $\eta=H_t[u]-1\le d_0=a_0 y+e_0<.021$.

Let $o$ be its odd probability and $r$ its even probability off the tilted vacuum with any reference. Then $2o+4r\le\eta$. The observable $\sqrt2\cos(2\pi f)$ has absolute expectation at most $\epsilon$ by the opposite moment pair. On the tilted vacuum its mean is $\sqrt2 c$ and standard deviation $1-c^2$ with $c=\exp(-\pi e^{-t})$ by Gaussian integration. It preserves parity. Its vacuum cross term costs at most $2\sqrt r$, and its remaining diagonal blocks at most $\sqrt2(o+r)$. Thus
$$
 \sqrt2 c\le \epsilon+2\sqrt r+\sqrt2(1+c)(o+r).
$$
Decrease $c$ to $c_0=\exp(-\pi/\sqrt2)$ on both sides since $o+r<1$. The right hand side increases with $r$ and, at $r=(\eta-2o)/4$, decreases with $o$ by $\eta<.021$. Writing $k=\sqrt2(1+c_0)/4$ we get
$$
 \sqrt2 c_0\le D_0(1-y)+\sqrt{d_0}+k d_0
 \le D_0(1+e_0/a_0)+\frac{1}{4(D_0/a_0-k)} .
$$
The second bound maximizes the quadratic in $\sqrt{d_0}$. Its right side falls short by more than .0015 [1, §12]. The contradiction gives a gap at least $.0001$, sufficient for (1). By Fourier symmetry this completes the proof subject to the two certificates.

## 18. Reproducing the polynomial calculations

For a term $D_{jk}$ use $\alpha=\sqrt{2\pi}(j+i k)$, $q=|\alpha|^2$. For even oscillator indices $n,n+d$, the real part of the matrix entry in either order is
$$
 e^{-q/2} \sqrt{n!/(n+d)!}\,\Re(\alpha^d)\,L_n^{(d)}(q).
$$
Indeed commute the raising exponential to the left in the oscillator displacement and expand both exponentials. The terms with both raising and lowering group into the associated Laguerre polynomial; reversal replaces $\alpha^d$ by $(-\bar\alpha)^d$. All actual potential matrices sum over opposite signs and reflections, so the real parts suffice. In §7 a single expectation on the real even test is itself real by parity. The recurrence is
$$
 (n+1)L_{n+1}^{(d)}
   =(2n+1+d-q)L_n^{(d)}-(n+d)L_{n-1}^{(d)}
$$
starting at $L_{-1}^{(d)}=0$, $L_0^{(d)}=1$.

The square checker needs multiples of four through 192. In addition to the expansion and tail bounds of §7 it uses polynomial matrix contractions: each column contains coefficients at a single power of $p$. After pairing through a displacement matrix, sum along lines of constant total degree to obtain the scalar polynomial. For the last line of (5) the divided differences are taken algebraically, including at 1.

For any interval, first map it from $[0,1]$ affinely. For $f(x)=\sum_{i=0}^n c_i x^i$ on the unit interval its degree-$n$ Bernstein coefficients are
$$
 b_j=\sum_{i\le j}\binom ji c_i/\binom ni.
$$
The Bernstein basis is nonnegative and sums to one, hence the extrema of the coefficients enclose the range. We use 8 equal cells for individual square quantities, 24 for the squared intensity quotient and residual and 32 for the twice divided residual square. All calculations in the certificate use 512-bit Arb balls.

## 19. Checking the full rectangle of parameters

In the finite versions of (7) and (8), $p,s$ are formal indeterminates. The terms of (7) before dropping the constant and dividing have $p$ degree at most 20 since $a+s r$ has degree at most 7 and $W,l$ have degree at most 6. The $s$ degree before division is at most 22. The zero linear term follows from the same Fourier parity argument as in §11. In (8), $R_f$ has degrees at most 13 and 11, so its square has degrees at most 26 and 22. These bounds hold separately on the products, without cancellation. Thus encoding $p^i s^j$ by $X^{i+32j}$ is exact for these operations.

The program takes the real displacement matrices on all even indices through 194, allowing the raising step from 192. It expands (8) into
$$
 R_f=F+W x_1+D y_1,\qquad y_1=2d\zeta ,
$$
where $F$ is the part free of the character sums. The squared norm pairs $F,x_1,y_1$ against the identity, $W,D,W^2,D^2,WD$. For the products, convolve the coefficients first. For exchange-even weights use the orbit total times the average of the real matrices at $(j,k)$ and $(k,j)$. For exchange-odd weights take the sum over sign changes of $(j,k)$ with $j>k\ge0$ times the **difference** of the matrices in that order. Equal-coordinate terms then vanish. In particular $D$ gives the matrix at $(0,1)$ minus that at $(1,0)$.

Finally apply the Bernstein rule of §18 in both variables after scaling $s$ by $.172$. On a single rectangle the coefficients for $Q_f$ lie between $.80038$ and $1.22858$. Those for $\|R_f\|^2$ are below $.12850<.359^2$. This way no mesh extension or numerical derivative in either parameter is required.

## 20. Independent tests and limitations

A separate calculation evaluates the states by a three-term recursion in real position. On each of two shifted uniform meshes, it forms the section sums in §2 directly and builds the potential from real cosines. Rather than forming $L$ by raising and lowering steps, it uses $H_t=e^{-t}H+(e^t-e^{-t})\pi f^2$. It inserts the full squeezed Gaussian in §10.

For the square data, the observed endpoint norm of the operator residual was $4.593\cdot10^{-8}$ to four significant digits. The endpoint intensity mismatch was about $1.7653\cdot10^{-11}$. With approximate square data one must retain the nonzero $T_0 a$: here (7) amounts to subtracting $T_0[a]$ from $T_s[\zeta]$ before division, and (8) to subtracting $T_0 a$ from $T_s\zeta$. The two real-cell meshes (48 and 72 in each dimension) differed by less than $3\cdot10^{-13}$ on the 24 shape pairs tested. The sampled scalar and squared residual differed from the two certificate polynomials by less than $1.1\cdot10^{-9}$ and $7.2\cdot10^{-10}$ respectively.

Adverse tests change the level-four sign, drop a sixth-order coefficient, double a diagonal orbit, remove the constant eigenvalue correction, reverse the axis multiplier or remove the second shape direction. All six are rejected. This is not a proof that any change of the data must fail: other successful certificates may exist.

The mesh and adverse cases are diagnostics only. The proof uses (5) and (9), with the analytic comparisons in §§8–17. In particular the mesh is not used to bound the infinite sum of squared overlaps, the spectral bottom, or the dependence on $p,s$.

## 21. Sources and dependencies

[1] X. Zhang and Z. Cui, [proposal #3520](https://github.com/OpenRSI-Foundation/physics-commons/issues/3520), [note at a9760fd](https://github.com/DelicateNorman/square-vacuum-threshold/blob/a9760fd339ed99d7fc4c78de9a7d5b20cc43d994/submission/proof.md). The definitions, the [section estimate](https://github.com/DelicateNorman/square-vacuum-threshold/blob/a9760fd339ed99d7fc4c78de9a7d5b20cc43d994/sections.md), [vacuum threshold](https://github.com/DelicateNorman/square-vacuum-threshold/blob/a9760fd339ed99d7fc4c78de9a7d5b20cc43d994/threshold.md), [quartic law](https://github.com/DelicateNorman/square-vacuum-threshold/blob/a9760fd339ed99d7fc4c78de9a7d5b20cc43d994/corner.md) and [large aspect bound](https://github.com/DelicateNorman/square-vacuum-threshold/blob/a9760fd339ed99d7fc4c78de9a7d5b20cc43d994/distant.md) are from that proposal. Its [interval program](https://github.com/DelicateNorman/square-vacuum-threshold/blob/a9760fd339ed99d7fc4c78de9a7d5b20cc43d994/verify.py) checks the two numerical facts used here about $D_0$ and the final wide-rectangle inequality. The new proof does not rely on the analyticity or the numerical search in that note.

[2] X. Zhang and Z. Cui, [PC-90241 #3478](https://github.com/OpenRSI-Foundation/physics-commons/issues/3478), [proof at d54afc7](https://github.com/DelicateNorman/wilson-tolerance/blob/d54afc7e56add29b44ffe93afe1c38f0cc139fec/submission/proof.md). We use [§4](https://github.com/DelicateNorman/wilson-tolerance/blob/d54afc7e56add29b44ffe93afe1c38f0cc139fec/inputs.md), [§7](https://github.com/DelicateNorman/wilson-tolerance/blob/d54afc7e56add29b44ffe93afe1c38f0cc139fec/slopes.md) and [§8](https://github.com/DelicateNorman/wilson-tolerance/blob/d54afc7e56add29b44ffe93afe1c38f0cc139fec/full.md) for the exact square dual input, and the uniform tests of [§12](https://github.com/DelicateNorman/wilson-tolerance/blob/d54afc7e56add29b44ffe93afe1c38f0cc139fec/scale.md) and [§13](https://github.com/DelicateNorman/wilson-tolerance/blob/d54afc7e56add29b44ffe93afe1c38f0cc139fec/mesh.md) for budgets at most $10^{-8}$. Our direction in §10 is adapted from §12. The [rational trial](https://github.com/DelicateNorman/wilson-tolerance/blob/d54afc7e56add29b44ffe93afe1c38f0cc139fec/submission/trial.json) helped generate the endpoint of the new path.

[3] X. Zhang and Z. Cui, [PC-90241 #2516](https://github.com/OpenRSI-Foundation/physics-commons/issues/2516), [exact square problem](https://github.com/DelicateNorman/wilson-sharp/blob/5204bd738424d4455a0922f425c911e9c08e3364/sharp.md), [sections](https://github.com/DelicateNorman/wilson-sharp/blob/5204bd738424d4455a0922f425c911e9c08e3364/section.md) and [normal multiplier](https://github.com/DelicateNorman/wilson-sharp/blob/5204bd738424d4455a0922f425c911e9c08e3364/normal.md), providing the underlying optimizer used by [2]. For the independent exact-window work of Q. Qian see [the contribution in #2133](https://github.com/OpenRSI-Foundation/physics-commons/issues/2133#issuecomment-7815182715); the present proof does not require that numerical enclosure.

The original question in [1] was prompted by the small-tolerance extension in [2]. This follow-up addresses the whole new inequality for rectangular alphabets. It does not claim to optimize arbitrary lattices. The dependencies above are mathematical inputs, irrespective of editorial review status.
