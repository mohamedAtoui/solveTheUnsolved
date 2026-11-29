> Historical, unreviewed campaign material. Novelty and current literature status are not established. Numerical spectral searches use floating point. See [verification notes](../docs/verification.md).

# Refutation campaign over 17 open Written-on-the-Wall (Graffiti) conjectures

Fajtlowicz's Graffiti program (1984–) generated hundreds of conjectures;
the annotated list "Written on the Wall" (WoW) still contains ~20 open ones.
We implemented all 17 that remained open as of Roucairol–Cazenave
(arXiv:2409.18626, 2024) — excluding #39/#40/#154 (resolved by
Cognition/Devin, July 2026) and #143 (refuted June 2026, independently
re-verified here) — using the original WoW/Brewster–Dinneen–Faber
definitions (see `campaigns/graffiti/wow.py` header for the definition
conventions: E/D parity vectors include the vertex itself, gravity matrix
per WoW not per the Aouchiche–Hansen misstatement, matrix statistics over
above-diagonal entries, etc.).

**Calibration.** Zero violations and zero implementation errors on all
connected graphs with $n \le 9$ (~285k graphs) — consistent with BDF 1995's
exhaustive $n \le 10$ testing — while exactly reproducing the known
counterexamples to the dead conjecture #143 (dumbbell family; margin
$-0.958$ on dumbbell(7,12,20), plus 12 more we found in the same family).
This validates both the implementations and the search harness.

**Note on #262, #698, #198:** the only prior automated search
(Roucairol–Cazenave) implemented these three incorrectly (e.g. #698 was
tested with negative *Laplacian* eigenvalues, which do not exist), so they
had never been meaningfully machine-searched before this campaign.

## Searches run (no violations found)

1. Exhaustive: all connected graphs $n \le 9$.
2. Family zoo (~1,500 structured graphs to $n \approx 120$): lollipops,
   dumbbells, complete bipartite ±edge/±pendant, crowns, cocktail-party,
   complete multipartite (equal and unequal parts), splits, double stars,
   brooms, spiders, subdivided stars, hypercubes, cages, Kneser graphs.
3. Random probes: $G(n,p)$ across densities, random trees, random regular,
   threshold graphs, to $n = 200$.
4. Simulated annealing directly minimizing each conjecture's margin
   ($n = 18$–24, edge-toggle moves, class-constrained for triangle-free /
   girth-5 / ΣD≤ΣE conjectures, multi-restart).

## Outcome per conjecture (minimum margin observed; smaller = tighter)

| WoW # | statement (abbrev.) | min margin | where | assessment |
|---|---|---|---|---|
| 698 | ‖negative eigenvalues‖ ≤ Randić | 0 | all $K_{a,b}$ | **PROVED — but known** (Elphick–Aouchiche 2016; see `graffiti_698_proof.md`) |
| 714 | −mean nonpos. eigenvalues ≤ Σ1/temperature | $1/(n-1)$ | $K_n$ | **partial proof + reduction** (see `wow714_partial.md`) |
| 262 | $-\lambda_{\min}$ ≤ max Even | 0 | equal-part complete multipartite | true-looking, sharp on huge manifold |
| 21 | #negative eigenvalues ≤ sum of positives | 0 | $K_n$ | true-looking; annealer floor ≈ 1.0 off-manifold |
| 195 | $\lambda_{\max}$ ≤ max Even (ΣD≤ΣE class) | 0 | $K_{13,13}$ | true-looking, sharp |
| 20 | #positive eigenvalues ≤ sum of positives | ~1 | — | comfortable |
| 129 | std(Laplacian spectrum) ≤ Randić | 0.25 | $K_3$ | true-looking; NB: the natural proof chain via $R \ge m/\lambda_1$ **provably fails** on threshold graphs — needs a new idea |
| 712 | min temperature ≤ #nonpositive eigenvalues | 0 | $K_n$ | comfortable off-manifold |
| 252/254 | min Laplacian gap ≤ Σ1/dualdeg, Σ1/Odd | ≈1.0–1.2 | — | comfortable |
| 198 | min adjacency gap ≤ n/mean gravity | ≈3.8 | — | comfortable (first genuine machine test) |
| 284/290/292/295 | girth-5 gravity/distance-spectral family | ≥3 | — | far from violation |
| 219/322 | triangle-free gravity/distance family | ≥33 | — | far from violation |

**Conclusion:** none of the 17 falls to search at these scales. The tight
ones (262, 21, 195, 714, 129) are sharp on infinite families — consistent
with being true theorems awaiting proofs, and #714's remaining open case is
precisely characterized in `wow714_partial.md`.
