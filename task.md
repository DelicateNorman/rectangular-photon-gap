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
