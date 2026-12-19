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
