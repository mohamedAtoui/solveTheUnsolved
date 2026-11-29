> Historical, unreviewed campaign material. Novelty and current literature status are not established. Numerical spectral searches use floating point. See [verification notes](../docs/verification.md).

# TxGraffiti Conjecture 3 (arXiv:2409.19379): γₜ(G□H) ≥ γ(G×H)

**Conjecture** (TxGraffiti / Davila et al., *Automated conjecturing with
TxGraffiti*, arXiv:2409.19379, Sept 2024, Conjecture 3): if $G$ and $H$ are
connected graphs with $n(G), n(H) \ge 2$, then
$$\gamma_t(G \,\square\, H) \;\ge\; \gamma(G \times H),$$
where $\square$ is the Cartesian product, $\times$ the direct (tensor)
product, $\gamma_t$ the total domination number and $\gamma$ the domination
number.

As of 2026-07-23 we found **no literature attacking this conjecture** since
its publication.

## Verification performed (all exact, ILP via CBC)

| Sweep | Scope | Result |
|---|---|---|
| All pairs | every pair of connected graphs, both factors ≤ 6 vertices (10,153 unordered pairs) | holds |
| Tree pairs | every pair of trees with 4–9 vertices, product ≤ 81 vertices | holds |
| Spider pairs | every pair of spiders (subdivided stars), 5–13 vertices, legs ≤ 4, product ≤ 150 vertices | holds |
| Structured families | paths, cycles, stars, double stars, spiders, coronas, complete/complete bipartite, hypercubes, Petersen; products ≤ 200 vertices | holds |

Code: `campaigns/product_domination/` (`sweep.py`, `trees.py`, `spiders.py`,
`families.py`).

## Discovery: the conjecture is tight on infinite-looking spider families

Dozens of pairs achieve **equality** $\gamma_t(G\square H) = \gamma(G\times H)$.
The smallest: $P_6 \times$ spider$(3,3,1)$ (values $14 = 14$). Clean
parametric patterns among spiders $S(l_1,\dots,l_k)$ (legs $l_i$ from a
common center):

- $S(2,3) \times S(2,2,\dots,2)$ — equality at every tested number of legs
  (values $14, 18$ for 3, 4 legs, growing by 4 per leg);
- $S(1,\dots,1,4) \times S(2,2,\dots,2)$ — equality for 1–5 pendant legs and
  4–6 length-2 legs (values $18, 22, 26$);
- $S(2,3) \times S(1,\dots,1,3,\dots,3)$ — equality across the whole grid
  tested;
- $S(1,4,4) \times S(2^k)$, $S(1,1,4,4)\times S(2^k)$ — equality
  ($27, 33, 39$).

**Companion conjecture (ours, machine-generated evidence):** equality holds
for $S(2,3)\,\square/\times\, S(2^k)$ for all $k \ge 3$, with common value
$4k + 2$. This pins the original conjecture as *sharp*, meaning any proof
must be tight on these families — useful guidance for whoever proves it.

## Easy upper bound (for context)

$\gamma(G\times H) \le \gamma_t(G)\,\gamma_t(H)$: if $T_G, T_H$ are total
dominating sets, every $(g,h)$ has $g' \in T_G$ with $gg' \in E(G)$ and
$h' \in T_H$ with $hh' \in E(H)$, and $(g',h') \in T_G \times T_H$ is a
$\times$-neighbor. The conjecture would follow from
$\gamma_t(G\square H) \ge \gamma_t(G)\gamma_t(H)$, but that is **false** in
general (and Vizing-type lower bounds for $\gamma_t(G \square H)$ only give
$\tfrac12\gamma_t(G)\gamma_t(H)$, Ho 2008), so a proof needs a genuinely
different route. A direct construction (converting a total dominating set of
$G\square H$ into a dominating set of $G\times H$) fails naively: the
obstruction is total-domination "chains" confined to a single coordinate;
the equality families above are exactly graphs built from such chains.

## Status

**Open; conjecture survives a substantial, targeted computational assault
and is sharp on structured families.** Refutation now looks unlikely; we
assess it as a true theorem awaiting proof, with the spider equality
families as the extremal cases any proof must respect.
