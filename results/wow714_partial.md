> Historical, unreviewed campaign material. Novelty and current literature status are not established. Numerical spectral searches use floating point. See [verification notes](../docs/verification.md).

# Graffiti Conjecture 714 (WoW): partial proof + reduction

**Statement (WoW #714).** *"- mean of nonpositive eigenvalues ≤ sum of
reciprocals of all temperatures."* For a connected graph $G$ on $n \ge 2$
vertices with adjacency eigenvalues $\lambda_1 \ge \dots \ge \lambda_n$ and
temperatures $t(v) = d_v/(n - d_v)$:

$$\mathrm{LHS} := -\,\frac{\sum_{\lambda_i \le 0} \lambda_i}{\#\{i : \lambda_i \le 0\}}
\;\le\; \sum_{v} \frac{n - d_v}{d_v} =: \mathrm{RHS}.$$

**Status.** Open since the 1980s; listed open in Roucairol–Cazenave
(arXiv:2409.18626, 2024) after heuristic search to $n \approx 50$–$100$;
survived our exhaustive check ($n \le 9$), simulated annealing ($n = 20$),
and dense-regime stress tests (complete multipartite to $n = 200$,
$K_n$-minus-sparse to $n = 100$). $K_n$ appears asymptotically extremal:
margin $\mathrm{RHS} - \mathrm{LHS} = \tfrac{1}{n-1} \to 0$.

We could not close the conjecture, but we prove it on three large regimes
and reduce any counterexample to a narrow corner.

Throughout: $m = |E|$, $\Delta, \delta$ max/min degree,
$s = 2m = \sum_i \lambda_i^2$, $\varphi = (\sqrt5 - 1)/2 \approx 0.618$.
Basic facts used: LHS $\le -\lambda_n$ (a mean of magnitudes is at most the
max, and $\lambda_n < 0$ for $m \ge 1$); $-\lambda_n \le \lambda_1 \le \Delta$
(Perron–Frobenius); $\lambda_1 \ge 2m/n$; each RHS term is
$\ge (n-\Delta)/\Delta$, so $\mathrm{RHS} \ge n(n-\Delta)/\Delta$ and also
$\mathrm{RHS} \ge (n^2 - 2m)/\Delta$.

## Theorem A (regular graphs)

If $G$ is $d$-regular, the conjecture holds.

*Proof.* $\mathrm{RHS} = n(n-d)/d$.
(i) $-\lambda_n \le \lambda_1 = d$.
(ii) $-\lambda_n \le n - d$: writing $A_G = (J - I) - A_{\overline G}$ and
using $x^\top J x \ge 0$,
$\lambda_n(G) \ge -1 - \lambda_1(\overline G) \ge -1 - \Delta_{\overline G}
= -(n-d)$.
If $d \le n/2$: LHS $\le d \le n(n-d)/d$ since $d^2 \le n^2/4 \le n(n-d)$.
If $d > n/2$: LHS $\le n - d \le n(n-d)/d$ since $d \le n$. $\square$

(The bound $-\lambda_n \le n - \delta$ from (ii) is general, not just
regular.)

## Theorem B (up to half density)

If $\;2m \le \dfrac{n^4}{2n^2 - 2n + 1}\;\left(\approx \tfrac{n^2}{2}\right)$,
the conjecture holds.

*Proof.* $\lambda_n^2 \le \sum_{\lambda_i<0}\lambda_i^2
= 2m - \sum_{\lambda_i>0}\lambda_i^2 \le 2m - \lambda_1^2$, so with
$\lambda_1 \ge 2m/n$:
$$\mathrm{LHS} \le -\lambda_n \le \sqrt{2m - \lambda_1^2}
\le \sqrt{s - s^2/n^2} = \frac{\sqrt{s(n^2-s)}}{n}.$$
Meanwhile $\mathrm{RHS} \ge (n^2 - s)/\Delta \ge (n^2-s)/(n-1)$. So it
suffices that $s(n^2-s)/n^2 \le (n^2-s)^2/(n-1)^2$, i.e.
$s(n-1)^2 \le n^2(n^2 - s)$, i.e. $s\left[(n-1)^2 + n^2\right] \le n^4$,
which is the hypothesis. $\square$

## Theorem C (bounded maximum degree)

If $\;\Delta \le \max\!\Big(\varphi\, n,\; \dfrac{n^2}{2n - \delta}\Big)$,
the conjecture holds.

*Proof.* If $\Delta \le \varphi n$: LHS $\le \lambda_1 \le \Delta$ and
$\mathrm{RHS} \ge n(n-\Delta)/\Delta \ge \Delta$ since
$\Delta^2 \le n(n - \Delta)$ ⟺ $\Delta \le \varphi n$.
If $\Delta \le n^2/(2n-\delta)$: LHS $\le n - \delta$ (Theorem A, fact (ii))
and $n - \delta \le n(n - \Delta)/\Delta$ ⟺ $\Delta(2n - \delta) \le n^2$.
$\square$

## Corollary (counterexample reduction)

Any counterexample $G$ to WoW #714 satisfies **all** of:

1. $n \ge 11$ (exhaustive verification: this repo $n \le 9$;
   Brewster–Dinneen–Faber 1995 tested WoW conjectures on all graphs with
   $\le 10$ vertices);
2. $2m > n^4/(2n^2-2n+1)$ — denser than half of $\binom n2$;
3. irregular;
4. $\Delta > \max\big(\varphi n,\ n^2/(2n-\delta)\big)$ — in particular a
   max degree above $0.618\,n$ **and** a substantial degree spread.

All chain inequalities in Theorems A–C were additionally machine-verified
elementwise on all 12,112 connected graphs with $n \le 8$
(zero assertion failures).

## The remaining gap, honestly

The dense irregular regime resists the elementary bounds because there
LHS must be handled via *dilution* (the count $n - n^+$ of nonpositive
eigenvalues is large) rather than via $-\lambda_n$. Writing
$A_G = (J - I) - A_H$ with $H = \overline G$ and Weyl interlacing gives
$$\mathrm{LHS} \le \frac{n - 1 + t_H}{\,n - 1 - J_H\,}, \qquad
t_H = \!\!\sum_{\mu(H) < -1}\!\!(|\mu| - 1), \quad
J_H = \#\{\mu(H) < -1\},$$
while $\mathrm{RHS} \ge (n + 2m_H)/(n-1)$, so it would suffice that
$$(n-1)\,T_H + J_H\,(2m_H + 1) \;\le\; (2m_H+1)(n-1), \qquad
T_H = t_H + J_H = \!\!\sum_{\mu(H)<-1}\!\!|\mu|.$$
This holds comfortably for the complements we could realize (e.g. $H = C_n$:
$T_H \approx 0.55\,n$, $J_H \approx n/3$), and numerically the original
conjecture holds with slack everywhere we probed — but we could not prove
the displayed inequality for all graphs $H$ (the crude bounds
$T_H \le 2m_H - \mu_1^2$, $J_H \le T_H$ are too lossy when $m_H \sim n$).
Closing this last case would prove the conjecture; the extremal fight is
about how much total magnitude a graph's spectrum can carry strictly below
$-1$ relative to its edge count.
