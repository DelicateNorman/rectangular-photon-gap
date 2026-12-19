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
