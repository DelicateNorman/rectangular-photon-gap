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
