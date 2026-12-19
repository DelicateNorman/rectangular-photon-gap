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
