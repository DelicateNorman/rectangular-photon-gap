## 6. A polynomial path with fixed vacuum overlap

Use the Hermite normalization of §2. At each $p\in[0,1]$ let
$$
 a=h+p e,\qquad
 e=\sum_{i=1}^{48} e_i(p)h_{4i},\qquad m=\|a\|^2.
$$
From this point the unsubscripted letter $a$ denotes this test vector. The test potential $pW$ and test eigenvalue $1+p l$ use
$$
 W=\sum_{j\ge k\ge0,\ 1\le j^2+k^2\le20}
 w_{jk}(p)\,\frac{1}{|\mathcal O_{jk}|}
 \sum_{(j',k')\in\mathcal O_{jk}}D_{j'k'} ,
$$
where the orbit consists of distinct signed permutations. Thus $w_{jk}$ is the **total** coefficient of its orbit. The 61 polynomials $e_i,w_{jk},l$ have degree at most six. In the accompanying file path.json, row $i=0,\ldots,6$ gives the coefficients of $p^i$ in this order as integers divided by $10^{18}$. Pairs are in increasing lexicographic order.

The first certificate uses
$$
 \rho^2=\|(H-1)e+(W-l)a\|^2,\qquad
 d_a=\|S_a-m(1+(1-p)W/b)\|_2 .
$$
Here $\rho$ is a residual norm, unrelated to the signal density in §1. The actual eigenvector residual is $p\rho$. The second expression tests the multiplier equation without dividing by $1-p$. We need its behavior at the endpoint as well as in the interior.

The fitted polynomials were obtained by solving approximate equations at seven cosine nodes and using a truncation of the earlier exact-orthogonality trial [2] at $p=1$. None of the node solves or the assumed accuracy of that truncation is used in the inequalities. The coefficients are rational witnesses.
