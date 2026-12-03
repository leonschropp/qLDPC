# From the manuscript to check matrices

Use Leon Schropp’s *Fold-transversal Gates for Tile Codes* for the intended construction.
The following extraction is provisional where a convention is proposed or a comparison still needs verification.

## Sources and revision

All four directories below are tracked in fork commit `5d7e575ede9cd66933774038f29c2cf79908c8d3`.
The Git tree prefixes identify the contents, including figures and macros.

| Source | Where to read | Role |
| --- | --- | --- |
| [Schropp, PDF](../fold-transversal-gates-tile-codes/fold-transversal-tile.pdf), tree `aa49ce62` | Definitions 1.2–1.5, Proposition 1.6, Notations 1.7–1.8, Appendix A | Binary finite complex, preferred bases, and the two check maps |
| Same PDF | 1.9–1.10, Theorem 2.3, Note 2.4, Appendix B | Dual bases and two explicit ZX-dualities |
| Same PDF | Corollaries 2.6–2.7 and Theorems 2.8–2.10 | Physical Clifford gates and their respective hypotheses |
| [Steffan et al., *Tile Codes*](../arXiv-2504.091717/main.tex), tree `1994051d` | T1/T2, `fig: masterfigure`, `eq: surfacecodestabs`, `eq: surfacecodelattice`, `tab:code we found` | Geometric tiles, open layouts, optional pruning, and parameter comparisons; the cited eprint is **2504.09171** |
| [Breuckmann et al., *Logical Operators and Derived Automorphisms of Tile Codes*](../arXiv-2511.14589/main.tex), tree `290ddd05` | `eq:stabilizertiles`, `subsec: tile codes`, `sec:infinitelatticekoszul`, `thm: logicalops`, `thm:logicaldimensiontilecode` | Independent geometric supports and conditional results on dimension and boundary logicals |
| [Gu et al., *Nearest-neighbour gates are all you need*](../arXiv-2606.19482/main.tex), tree `7b4ddc61` | `def:directional_tiles`, `fig:displacement_vec`, `app:automorphism`; notation in [newcommands.tex](../arXiv-2606.19482/newcommands.tex) | Directional words specify ordered measurement walks, with extra displacement-parity conditions, pruning, and routing qubits |

The manuscript PDF is dated 2 December 2026 (SHA-256 `bd7abd2b5c8688d983d5bcadaccf3b7cc8ea43ea8d726d988f8a4c092c1e034d`).
The [main TeX](../fold-transversal-gates-tile-codes/fold-transversal-tile.tex) and [style file](../fold-transversal-gates-tile-codes/ma_style.sty) distinguish the two maps from the horizontal/vertical exchange.
The chapter sources `subfiles/{complex,tile-codes,gates,cech-calculation,serre-duality}.tex` are missing here.
Use the PDF for their contents and the [aux file](../fold-transversal-gates-tile-codes/fold-transversal-tile.aux) for surviving TeX labels.
Breuckmann–Burton, cited as BB24 (Theorems 6–7), is a bibliography reference rather than a bundled full text. [DOI](https://doi.org/10.22331/q-2024-06-13-1372)

## Construction contract

**Manuscript definitions.** Appendix A.5 (`fix-integers`, p. 11) takes integers $D>0$, $L,M>D+1$, and $f,g$ in $\mathbb F_2[x,y]$, **each** of degree $D$ in $x$ and $D$ in $y$.
This permits missing terms anywhere in the support box.
A.6–A.7 define a Koszul complex on $\mathbb P^1\times\mathbb P^1$ with twist $\mathcal O(L+D-1,-M+D-1)$ and apply $H^1$ term by term.

Write $V_{l,m}$ for the space with basis $x^iy^{-j}$ for $0\le i\le l$, $0\le j\le m$.
Propositions 1.6 and A.11 (`prop:tile-code-complex`) identify the following finite maps, using columns for vectors.

| Degree | Basis space | Cardinality | Meaning |
| --- | --- | --- | --- |
| $-2$ | $A=V_{L-D-1,M+D-1}$ | $(L-D)(M+D)$ | Z-check labels |
| $-1$ | $B=V_{L-1,M-1}^h\oplus V_{L-1,M-1}^v$ | $n=2LM$ | Physical qubits |
| $0$ | $C=V_{L+D-1,M-D-1}$ | $(L+D)(M-D)$ | X-check labels |

- $H_Z^T:A\to B$ sends $u\mapsto(g_*u,f_*u)$, with horizontal component first.
- $H_X:B\to C$ sends $(h,v)\mapsto f_*h+g_*v$.
- Each monomial $x^ay^b$ contributes at $(i+a,j-b)$ if the target contains that index, with addition in $\mathbb F_2$.
  The $x$ interval fits by degree and the $y$ interval clips at both ends.
  There is no periodic identification.
- Notation 1.8 (`notat:qubit-basis`, p. 3) orders horizontal before vertical, then $i$ before $j$ lexicographically.
  The zero-based physical column is $sLM+iM+j$, where $s=0,1$ respectively.
  The manuscript labels the checks by monomials.
  Our proposed row order in each sector is also lexicographic in $(i,j)$.

**Deductions for verification.** The product $H_XH_Z^T$ vanishes even at the boundary.
An intermediate $j<0$ can only decrease, and an intermediate $j\ge M$ can decrease by at most $D$, which leaves it above the final maximum $M-D-1$.
Thus both paths give the final projection of the two equal products $fg$ and $gf$, whose sum is zero.
Compute $k=n-\operatorname{rank}_2 H_X-\operatorname{rank}_2 H_Z$; the counts alone yield $2D^2$ only when both endpoint matrices have full row rank.
Definitions 1.2–1.3 give Z logicals in $\ker H_X/\mathrm{im}\,H_Z^T$ and, by duality, X logicals in $\ker H_Z/\mathrm{im}\,H_X^T$.
No ordered logical representatives are prescribed here.

## Two fixtures with different evidence

**Smallest admissible size, proposed input.** Take $D=1$, $L=M=3$, $f=1+x+xy$, and $g=1+y+xy$.
The strict inequalities in A.5 make 18 the minimum number of physical qubits.
This pair is a project test design with a fold from Corollary 2.6.
There is no worked numerical fixture or signed logical tableau for this pair in the manuscript.

An independent hand check gives both matrices shape $8\times18$ and $k=2$.
Write an element of $A$ as $\sum_{j=0}^3 a_j(x)y^{-j}$ with $\deg a_j\le1$.
For its Z-check combination to vanish requires $a_j+(1+x)a_{j+1}=0$ and $(1+x)a_j+xa_{j+1}=0$ for $j=0,1,2$.
Elimination gives $(1+x+x^2)a_{j+1}=0$ in $\mathbb F_2[x]$, so the kernel is zero.
Coordinate transposition identifies the two check maps up to transposition and permutations by Theorem 2.3, giving the other rank.
Two Z-checks witness opposite boundaries.

| Check | Support |
| --- | --- |
| $(0,0)$ | $\{h_{0,0},v_{0,0},v_{1,0}\}$ |
| $(0,3)$ | $\{h_{0,2},h_{1,2},v_{1,2}\}$ |

Independent binary elimination on this instance also gave both ranks 8.
The fixture task should preserve a reproducible geometric derivation of the rows.

**Drawn comparison.** Breuckmann et al. give the asymmetric pair $D=2$, $f=1+x^2y+x^2y^2$, $g=x+x^2+y^2$.
Their TikZ in `eq:stabilizertiles` gives the X tile’s horizontal offsets $(1,0),(2,0),(0,2)$ and vertical offsets $(0,0),(2,1),(2,2)$.
The rectangular example in `subsec: tile codes` has $4\times4$ bulk anchors and $6\times6$ edge anchors per orientation, hence 72 physical qubits.
This pair satisfies neither symmetry in Theorem 2.3.

For this comparison use the edge set and check anchors after Steps 1–3 of the supporting paper.
Step 4 can remove unsupported qubits and empty checks or add corner stabilizers, changing the object being compared.
Our translation to the Steps 1–3 layout maps manuscript qubit $(s,i,j)$ to edge anchor $(s,i,M-1-j)$.
A manuscript Z-check $(u,v)$ becomes their X tile at $(u,M-1-v)$, with horizontal offsets from $g$ and vertical offsets from $f$.
A manuscript X-check $(u,v)$ becomes their Z tile at $(u-D,M-1-v-D)$, with offsets $(D-a,D-b)$ from $f$ horizontally and $g$ vertically.
Intersect each placed support with the edge set.
An independent check of this finite example matched all 64 labeled rows to the drawn tiles and anchors, including the boundary rows, and found rank 32 in each sector.
Repeat the geometric comparison against the eventual implementation.
Their boundary symplectic basis in `thm: logicalops` assumes the corner condition and total topological order; their algebraic dimension theorem assumes algebraic topological order.
Their derived shifts extend and measure a patch.

**Scope of numerical evidence.** Steffan et al.’s drawn distance-four surface patch uses another layout.
They report ILP-checked examples including $[[288,8,12]]$, and separately an upper bound $d\le23$ for a 512-qubit example with equality conjectured.
Gu et al.’s searched parameters and simulated logical error rates refer to their directional layouts and circuits.
Neither a finite search nor a measured error rate supplies a proof of a family identity.

## Folds and phases

A ZX-duality (Definition 1.4) is a degreewise preferred-basis permutation $K\to K^\vee$ commuting with both differentials.
Lemma 1.9, Notation 1.10 (`cor:identified-dual-tile`), and A.12 pair $x^iy^{-j}$ with $x^{-i}y^j$; relabeling the latter by $(i,j)$ gives inverse-variable multiplication with clipping in $x$.
For $D>0$ the two endpoint counts agree only at $L=M$ (Lemma 2.1).
On a square, Theorem 2.3 (`thm:zx-duality`) exchanges the endpoint labels $(i,j)\mapsto(j,i)$ in both cases.
Appendix B.3–B.4 relates the permutations to factor swap and Serre duality.

| Hypothesis and physical permutation | Fixed points and pairs | Manuscript gate |
| --- | --- | --- |
| $g(x,y)=f(y,x)$, $d_{ZX}(s,i,j)=(s,j,i)$ | $2L$ fixed diagonal qubits; pair $i<j$ in each layer | Cor. 2.6: H on every qubit, SWAP once per pair |
| Same $d_{ZX}$ | Same orbits | Thm. 2.8: CZ once per pair, S on horizontal fixed qubits, S† on vertical fixed qubits |
| Both polynomials individually symmetric, $\delta_{ZX}(s,i,j)=(\bar s,j,i)$ with opposite orientation $\bar s$ | $L^2$ pairs $h_{i,j},v_{j,i}$, including $i=j$; no fixed points | Cor. 2.7: H on every qubit, SWAP once per pair |
| Same $\delta_{ZX}$, and at least one polynomial has no $x^ay^a$ term | Same pairs | Thm. 2.9: CZ once per pair |
| Same $\delta_{ZX}$, and the two diagonal monomial supports coincide | Same pairs | Thm. 2.10: CZ once per pair **and** Z on every $h_{a,a}$ |

These results claim preservation of the codespace.
For an H fold, conjugation exchanges X and Z on the permuted support, inducing a map between the two logical quotients.
The encoded Clifford in an ordered basis still has to be derived.
For the phase folds, the proof must account for phases on every X generator, including fully occupied two-cycles and the S/S† imbalance on fixed sites.
In Theorem 2.10 the horizontal-diagonal Z factor compensates the sign calculated on pp. 9–10.
Check the parity and clipping arguments for the chosen domain before generalizing the signed circuit.
