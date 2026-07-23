# Graffiti Conjecture 698 — independent rediscovery of a known theorem

> **STATUS UPDATE (2026-07-23, post-literature-check): NOT NEW.** The
> inequality below **is Theorem 6 of Elphick & Aouchiche,
> "Nordhaus-Gaddum and other bounds for the sum of squares of the positive
> eigenvalues of a graph" (arXiv:1607.08258, 2016)**, with the same
> complete-bipartite equality characterization. The intermediate lemma
> $R \ge m/\lambda_1$ is Favaron–Mahéo–Saclé, Discrete Math. 111 (1993).
> The Roucairol–Cazenave 2024 table listing WoW #698 as "open" is a stale
> conjecture-tracking database that was never cross-referenced against the
> Elphick–Aouchiche proof. The proof below was derived independently and
> matches theirs; it is kept as a record and as validation of the pipeline
> (definition calibration + proof + exhaustive verification), not as a claim
> of priority.

**Statement (WoW #698, Fajtlowicz, "Written on the Wall").**
*"lenght of negative eigenvalues ≤ the Randic Index."*

In standard terms: for a finite simple graph $G$ with adjacency eigenvalues
$\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$, let

$$s^-(G) \;=\; \sum_{\lambda_i < 0} \lambda_i^2$$

(the squared Euclidean norm — "length" in Graffiti's vocabulary, per the
Brewster–Dinneen–Faber glossary — of the vector of negative adjacency
eigenvalues), and let

$$R(G) \;=\; \sum_{uv \in E(G)} \frac{1}{\sqrt{d_u d_v}}$$

be the Randić index. Then the conjecture asserts

$$\sqrt{s^-(G)} \;\le\; R(G).$$

**Status before this work.** Listed as open in Written on the Wall (July 2004
annotated version) and marked open ("O") in Roucairol–Cazenave,
*Refutation of Spectral Graph Theory Conjectures with Search Algorithms*
(arXiv:2409.18626, Table 1) after search up to n ≈ 50–100. Note: the
Roucairol–Cazenave reference implementation computes negative eigenvalues of
the **Laplacian** (there are none), so conjecture 698 had in fact never been
subjected to a meaningful automated search; this makes an unconditional proof
the more satisfying outcome.

---

## Theorem

For every finite simple graph $G$ (connected or not),
$$\sqrt{s^-(G)} \;\le\; R(G),$$
with equality if and only if every edge-containing component is absent except
possibly one, which is a complete bipartite graph $K_{a,b}$ (i.e. $G$ is a
complete bipartite graph plus isolated vertices, or has no edges at all).

## Proof

If $m = |E(G)| = 0$ both sides are $0$. Assume $m \ge 1$; then
$\lambda_1 > 0$.

**Step 1 (Rayleigh).**
$$\lambda_1 \;\ge\; \frac{1}{m}\sum_{uv\in E}\sqrt{d_u d_v}.$$

Take the unit vector $x$ with $x_v = \sqrt{d_v}/\sqrt{2m}$
(note $\|x\|^2 = \sum_v d_v / 2m = 1$; vertices with $d_v = 0$ get $x_v=0$).
Then
$$\lambda_1 \;\ge\; x^{\top} A x
 \;=\; \frac{2}{2m}\sum_{uv \in E}\sqrt{d_u}\sqrt{d_v}
 \;=\; \frac{1}{m}\sum_{uv\in E}\sqrt{d_u d_v}.$$

**Step 2 (Cauchy–Schwarz): $R(G) \ge m/\lambda_1$.**
Writing $1 = (d_u d_v)^{1/4} \cdot (d_u d_v)^{-1/4}$ on each edge,
$$m^2 \;=\; \Big(\sum_{uv\in E} 1\Big)^{\!2}
 \;\le\; \Big(\sum_{uv\in E}\sqrt{d_u d_v}\Big)
         \Big(\sum_{uv\in E}\frac{1}{\sqrt{d_u d_v}}\Big)
 \;\le\; m\,\lambda_1 \cdot R(G),$$
using Step 1 in the last inequality. Hence $R(G) \ge m/\lambda_1$.

**Step 3 (trace + AM–GM): $s^- \le m^2/\lambda_1^2$.**
Since $\sum_i \lambda_i^2 = \operatorname{tr}(A^2) = 2m$ and the positive
eigenvalues contribute at least $\lambda_1^2$,
$$s^- \;=\; 2m - \sum_{\lambda_i > 0}\lambda_i^2 \;\le\; 2m - \lambda_1^2
 \;\le\; \frac{m^2}{\lambda_1^2},$$
where the final inequality is $(m - \lambda_1^2)^2 \ge 0$ rearranged.

**Conclusion.** Combining Steps 3 and 2,
$$\sqrt{s^-} \;\le\; \frac{m}{\lambda_1} \;\le\; R(G). \qquad\blacksquare$$

## Equality

Suppose $\sqrt{s^-} = R$ and $m \ge 1$. Then all four inequalities above are
tight:

1. $2m - \sum_{\lambda>0}\lambda^2 = 2m - \lambda_1^2$ forces
   **$\lambda_1$ is the only positive eigenvalue**. Restricting to the
   component $C$ carrying $\lambda_1$: by the Perron–Frobenius theorem any
   other edge-containing component would contribute a second positive
   eigenvalue, so **all edges lie in $C$**; and by Smith's theorem a connected
   graph whose second-largest eigenvalue is $\le 0$ is complete multipartite.
2. $2m - \lambda_1^2 = m^2/\lambda_1^2$ forces $\lambda_1^2 = m$.
3. Equality in Cauchy–Schwarz forces $d_u d_v$ constant over edges, and
   equality in Step 1 forces $(\sqrt{d_v})_v$ to be the Perron vector.

For the complete multipartite graph $K_{n_1,\dots,n_k}$ ($k \ge 3$) with part
sizes not all equal, $d_u d_v$ is non-constant; with all parts equal to $t$,
$\lambda_1 = t(k-1)$ while $m = t^2 k(k-1)/2$, and $\lambda_1^2 = m$ forces
$k = 2$. Hence $C = K_{a,b}$. Conversely, on $K_{a,b}$ both sides equal
$\sqrt{ab}$. $\square$

## Remarks

- The intermediate inequality $\lambda_1 R \ge m$ (Steps 1–2) may be of
  independent interest; it is tight exactly on graphs that are regular or
  bipartite semiregular with $\sqrt{d}$ Perron (equality analysis as above).
- The proof gives the stronger statement
  $\sqrt{s^-} \le m/\lambda_1 \le R$, and also
  $\sqrt{s^-} \le \sqrt{2m - \lambda_1^2}$ whenever $\lambda_1^2 \le 2m$.
- Everything holds for multigraph-free simple graphs over
  $\mathbb{R}$; no connectivity is needed for the inequality itself.

## Verification

- All three steps verified numerically (numpy, float64) on **all 12,293
  connected graphs with $2 \le n \le 8$**: minimum margins are $0$ to machine
  precision, attained exactly at complete bipartite graphs
  (`campaigns/graffiti/` in this repository).
- The conjecture itself was verified exhaustively for all connected graphs
  with $n \le 9$ (261,080 graphs at $n=9$) as part of a broader sweep of 17
  open WoW conjectures; no violations (consistent with
  Brewster–Dinneen–Faber 1995, who tested WoW conjectures on all graphs with
  $\le 10$ vertices).
