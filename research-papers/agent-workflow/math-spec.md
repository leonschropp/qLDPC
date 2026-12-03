# The Tile code and its finite chain complex

A Tile code is a binary CSS code on a rectangular patch, with horizontal and vertical qubits and checks determined by two polynomials.
The definition below follows Leon Schropp’s manuscript at fork revision `5d7e575e`.
The [main TeX file](../fold-transversal-gates-tile-codes/fold-transversal-tile.tex) includes the chapters `complex`, `tile-codes`, and `cech-calculation`, whose TeX files are absent from this checkout.
The definitions and formulas are taken from the [compiled manuscript, pp. 1–3 and 11–13](../fold-transversal-gates-tile-codes/fold-transversal-tile.pdf).

## Definition

Take integers $D>0$ and $L,M>D+1$.
Choose $f,g\in\mathbb F_2[x,y]$ with $\deg_x f=\deg_y f=\deg_x g=\deg_y g=D$ (Notation A.5).
Thus the support of each polynomial lies in $\{0,\ldots,D\}^2$ and reaches degree $D$ in each variable, possibly in different monomials.

On $P=\mathbb P^1_{\mathbb F_2}\times_{\mathbb F_2}\mathbb P^1_{\mathbb F_2}$, let $\tilde f,\tilde g$ be the bihomogenizations of $f,g$ of bidegree $(D,D)$.
Definition A.6 puts the Koszul complex $\mathcal K^\bullet(f,g)$ in degrees $-2,-1,0$ with multiplication maps

$$
\mathcal O_P(-2D,-2D)
\xrightarrow{(\tilde g,\tilde f)^T}
\mathcal O_P(-D,-D)^{\oplus 2}
\xrightarrow{(\tilde f,\tilde g)}
\mathcal O_P .
$$

**The Tile code** $\mathbf K_{\mathrm{tile}}(f,g,D,M,L)$ is the CSS code associated to the complex obtained by twisting $\mathcal K^\bullet(f,g)$ by $\mathcal O_P(L+D-1,-M+D-1)$ and applying $H^1(P,-)$ to each term and arrow (Definition A.7).
In the convention of Definition 1.3, the preferred bases in degrees $-2,-1,0$ label Z-checks, physical qubits, and X-checks respectively.

## Explicit complex

Write $e_{i,j}=x^iy^{-j}$ and $V_{l,m}=\operatorname{span}_{\mathbb F_2}\{e_{i,j}:0\le i\le l,\ 0\le j\le m\}$.
Proposition 1.6 and Notation 1.7 give the following concrete form of A.7, derived in Proposition A.11.

$$
\underbrace{V_{L-D-1,M+D-1}}_{A}
\xrightarrow{\ H_Z^T\ }
\underbrace{V_{L-1,M-1}^{h}\oplus V_{L-1,M-1}^{v}}_{B}
\xrightarrow{\ H_X\ }
\underbrace{V_{L+D-1,M-D-1}}_{C}.
$$

With column vectors, $H_Z^T u=(g_*u,f_*u)$ and $H_X(h,v)=f_*h+g_*v$.
Each $p_*$ multiplies by $p$ and projects to the indicated target.
In an arrow with target $V_{l,m}$, a monomial $x^ay^b$ in $p$ contributes $e_{i+a,j-b}$ to $p_*e_{i,j}$ exactly when $0\le j-b\le m$.
The $x$ index already fits by the degree bound.
Use the target window for **each** arrow, omitting terms beyond its ends (open boundaries).

Notation 1.8 orders all horizontal qubits before all vertical qubits and orders each copy lexicographically by $(i,j)$.
Thus $h_{i,j}$ has zero-based column $iM+j$, and $v_{i,j}$ has column $LM+iM+j$.
For serializing check rows in this fork, use lexicographic $(i,j)$ within each endpoint as well.
This last choice orders the manuscript’s check labels.

| Check matrix | Rows | Columns | Support of one row |
| --- | ---: | ---: | --- |
| $H_Z$ | $(L-D)(M+D)$ | $2LM$ | The two components of $H_Z^T e_{i,j}$ for the given basis vector of $A$ |
| $H_X$ | $(L+D)(M-D)$ | $2LM$ | All qubits whose image under $H_X$ has coefficient one at the given basis vector of $C$ |

For a check on the boundary rule, consider the two paths from $A$ to $C$.
An intermediate index $j<0$ stays below zero, and one with $j\ge M$ can decrease by at most $D$, leaving it above the final maximum $M-D-1$.
Both paths therefore give the final projection of the same product $fg$, so their sum $H_XH_Z^T$ vanishes over $\mathbb F_2$.
The encoded dimension is $k=2LM-\operatorname{rank}_2 H_X-\operatorname{rank}_2 H_Z$.
Substituting the check counts for these ranks requires both matrices to have full row rank.

## A small boundary example

As an implementation fixture, take $D=1$, $L=M=3$, $f=1+x+xy$, and $g=1+y+xy$.
These are chosen inputs at the smallest sizes allowed by A.5.
For the Z-check at $(0,0)$, multiplication of $e_{0,0}=1$ leaves $1$ in the horizontal component and $1+x$ in the vertical component after projection.
For the X-check at $(0,0)$, read off which physical basis vectors contribute to the constant monomial in $C$.

| Check | Physical qubits in its support |
| --- | --- |
| Z at $(0,0)$ | $h_{0,0},\ v_{0,0},\ v_{1,0}$ |
| Z at $(0,3)$ | $h_{0,2},\ h_{1,2},\ v_{1,2}$ |
| X at $(0,0)$ | $h_{0,0},\ v_{0,0},\ v_{0,1}$ |

The opposite Z boundary at $j=3$ retains precisely the terms containing $y$, since $j-b$ must lie in $\{0,1,2\}$.
Both matrices are $8\times18$ and exact binary elimination gives rank 8 for each, hence $k=2$ for this example.
