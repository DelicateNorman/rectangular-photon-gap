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
