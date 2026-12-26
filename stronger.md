# A uniform photon gap with coefficient 0.0007

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal solver contributions. PC-90441, 26 December 2026 UTC.

## 1. Statement and inputs

In the notation of [PC-90441](https://github.com/OpenRSI-Foundation/physics-commons/issues/3520) and [our earlier proof, §§1–21](https://github.com/DelicateNorman/rectangular-photon-gap/blob/b822fcd7725d847fe9d55fa3602485a7d31f30e4/submission/proof.md), let $C_\epsilon(t)$ be the infimum of one plus twice the mean signal input photon number over all signal density operators. The sum of the squared displacement moments off the origin is bounded by $\epsilon^2$ on the rectangular lattice $\sqrt{2\pi}(j e^{t/2}+i k e^{-t/2})$. Set $D_0^2=(\sum_{n\in\mathbb Z}e^{-2\pi n^2})^2-1$ and $m=\min(t^2,1)$.

**Claim.** For all real $t$ and $0\le\epsilon\le D_0$,
$$
 C_\epsilon(t)-C_\epsilon(0)\ \ge\ 0.0007\,m(D_0-\epsilon+m).
$$
This strengthens the $10^{-6}$ in [our original comment](https://github.com/OpenRSI-Foundation/physics-commons/issues/3520#issuecomment-7865089490) and in [Titov's accepted #4039](https://github.com/OpenRSI-Foundation/physics-commons/issues/4039). It is not a claim of first solution or optimal constant. The present proof uses our original certificate, not the estimates from #4039. Section references below refer to the earlier proof. For the two small-budget scale checks in its reference [2] see also [the verifier update](https://github.com/OpenRSI-Foundation/physics-commons/issues/3478#issuecomment-8083707766).

By Fourier symmetry take $t\ge0$. First suppose $0<t\le\log\sqrt2$. Put $s=\tanh(t/2)$, $S=.172$, $b=5.46$, $p=\tau/(\tau+b)$. Then $.49t\le s\le S$. Let $P_\tau$ denote the cost with penalty $\tau\Delta_t^2/2$ in place of the constraint. We improve (4) to
$$
 P_\tau(t)-P_\tau(0)\ \ge\ .34 p s^2\qquad (0<\tau\le48{,}000{,}000).
$$

Our change is to retain the vacuum component of the exact trial vector when transferring form bounds to the ordinary norm. It has coefficient one, and every remaining even component has oscillator energy at least five.

\newpage

## 2. A sharper two-dimensional form comparison

Use the same $T_s,\zeta,h,H$ and scalar $Q$ as in §§10–14. In particular $H$ is the oscillator with eigenvalues $2n+1$, and $h$ the unit vacuum. The polynomial certificate gives $Q_f>.8003$ and the transfer loss in §13 is below $.105$, so **$Q>.695$**. The scaled residual on even $y\perp h$ has form-dual norm below $.18$, and $T_s[y]\ge .11 H[y]$. The odd-sector bound is $.26$. These are the intermediate inequalities *before* the last square completion in §14, with the same rounding and tail allowances.

Write an even vector as $\alpha\zeta+y$ with $y\perp h$. In the form norm $\|\cdot\|_H$ one has
$$
 \|\zeta-h\|_H\le p\|\widetilde e\|_H+s\|r\|_H
       <.153+.172\cdot2.80<.65
$$
by §§9–12, and $\zeta-h\perp h$. Put $X=\sqrt p\,s|\alpha|$, $Y=\|y\|_H$. Then
$$
 \begin{aligned}
 T_s[\alpha\zeta+y]&\ge .695 X^2-2\cdot.18 XY+.11Y^2,\\
 ps^2\|\alpha\zeta+y\|^2&\le X^2+\tfrac15(.65X+SY)^2.
 \end{aligned}
$$
In the first line we used $\sqrt p\le1$ in the cross term. In the second, use the exact orthogonal decomposition along $h$ and the spectral gap on its even complement. The first quadratic form minus .34 times the second has matrix
$$
 \begin{pmatrix}
 .32627&-.1876024\\
 -.1876024&.107988288
 \end{pmatrix},
 \qquad \det=\frac{241739}{6250000000}>0 .
$$
Both diagonal entries are positive. Since $.34S^2<.26$, the estimate covers the odd sector as well, and summation covers any reference. Thus $T_s\ge.34ps^2$ in the ordinary Hilbert norm. The same potential as in §14 pays for the extra penalty: substitute it in (3), cancel at most $p\gamma s^2$ and divide by $1-s^2$. This proves the stronger common-penalty comparison. At zero tilt it holds by equality.

\newpage

## 3. The shift and all remaining parameters

For $10^{-8}\le\epsilon\le D_0$ start at the supporting multiplier from §5, including $\tau=0$ at threshold. Take $\delta=.33s^2\le .00976272$. This lies in the validity range of (11) and $\tau+\delta<48{,}000{,}000$. With $p'=(\tau+\delta)/(\tau+\delta+b)$ the constrained gap is at least
$$
 .34 p's^2-.07\delta^2
 \ \ge\ .01(D_0-\epsilon)s^2+
 \left(\frac{.33^2}{5.47}-.07\cdot.33^2\right)s^4 .
$$
Indeed §9 gives $p'\ge p\ge D_0-\epsilon$, and $p'\ge\delta/(b+\delta)$. The quartic coefficient times $.49^4$ exceeds $.0007082$, and $.01\cdot.49^2>.0007$. For $\epsilon\le10^{-8}$ the bound $\tanh^2(t)\cosh(t)/16$ in §3 suffices by $\tanh t\ge s$ and $D_0<.087$.

For $\log\sqrt2\le t\le.55$, §17 gives at least $.0001$, more than $.0007\cdot.55^2(.087+.55^2)$. For $t\ge.55$ repeat §17 with $c_0=e^{-\pi e^{-.55}}$ and $e_0=.001$. Explicitly put $a=.020373$, $z=1-\epsilon/D_0$, $d_0=az+e_0<.022$. If a purification has excess over vacuum $\eta\le d_0$, its odd and nonvacuum even probabilities $o,r$ have $2o+4r\le\eta$. The cosine test in §17 gives
$$
 \sqrt2 c_0\le \epsilon+2\sqrt r+\sqrt2(1+c_0)(o+r).
$$
It increases with $r$ on the right. Substituting $r=(\eta-2o)/4$ maximizes the result at $o=0$ since $\sqrt{.022}\sqrt2(1+c_0)<2$. Maximizing the resulting quadratic in $\sqrt{d_0}$ gives
$$
 \sqrt2 c_0\le D_0(1+e_0/a)+
 \frac{1}{4(D_0/a-\sqrt2(1+c_0)/4)} .
$$
The right side falls short by more than $.074$. The square cost is at most $1+az$, so the gap is at least $.001>.0007(1+.087)$. This completes the proof.

**Verification.** Run the original certificates and then **strengthen.py**. For $q=e^{-2\pi}$ the two-sided theta sum after $|n|\le5$ omits at most $2q^{36}/(1-q^{13})$. The script uses rational comparisons and 256-bit balls; the rejected parameter changes are failures of this test, not impossibility results.
