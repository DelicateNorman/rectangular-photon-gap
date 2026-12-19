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
