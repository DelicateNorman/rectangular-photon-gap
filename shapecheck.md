## 19. Checking the full rectangle of parameters

In the finite versions of (7) and (8), $p,s$ are formal indeterminates. The terms of (7) before dropping the constant and dividing have $p$ degree at most 20 since $a+s r$ has degree at most 7 and $W,l$ have degree at most 6. The $s$ degree before division is at most 22. The zero linear term follows from the same Fourier parity argument as in §11. In (8), $R_f$ has degrees at most 13 and 11, so its square has degrees at most 26 and 22. These bounds hold separately on the products, without cancellation. Thus encoding $p^i s^j$ by $X^{i+32j}$ is exact for these operations.

The program takes the real displacement matrices on all even indices through 194, allowing the raising step from 192. It expands (8) into
$$
 R_f=F+W x_1+D y_1,\qquad y_1=2d\zeta ,
$$
where $F$ is the part free of the character sums. The squared norm pairs $F,x_1,y_1$ against the identity, $W,D,W^2,D^2,WD$. For the products, convolve the coefficients first. For exchange-even weights use the orbit total times the average of the real matrices at $(j,k)$ and $(k,j)$. For exchange-odd weights take the sum over sign changes of $(j,k)$ with $j>k\ge0$ times the **difference** of the matrices in that order. Equal-coordinate terms then vanish. In particular $D$ gives the matrix at $(0,1)$ minus that at $(1,0)$.

Finally apply the Bernstein rule of §18 in both variables after scaling $s$ by $.172$. On a single rectangle the coefficients for $Q_f$ lie between $.80038$ and $1.22858$. Those for $\|R_f\|^2$ are below $.12850<.359^2$. This way no mesh extension or numerical derivative in either parameter is required.
