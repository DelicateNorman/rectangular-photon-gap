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
