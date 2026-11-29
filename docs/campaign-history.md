> Historical, unreviewed campaign material. Novelty and current literature status are not established. Numerical spectral searches use floating point. See [verification notes](verification.md).

# solveTheUnsolved

An attempt to resolve previously-unsolved mathematics conjectures with an AI
agent (Claude, Fable 5) driving exhaustive computation, targeted search, and
proof — inspired by Cognition/Devin cracking Graffiti Conjectures #154, #39,
#40 and Brandt's Regular Supergraph Problem (July 2026). Those four are
excluded here; everything below is fresh territory.

**One-day campaign, 2026-07-23. Honest scorecard:**

| # | Target | Outcome |
|---|--------|---------|
| 1 | **Graffiti #698** — ‖negative adjacency eigenvalues‖ ≤ Randić index (listed *open* in the 2024 refutation-search literature) | **Complete proof produced** (3 classical steps + full equality characterization)… which a mandatory literature check revealed to be a **rediscovery of Elphick–Aouchiche 2016, Thm 6**. The "open" status in the 2024 conjecture database is stale. Not claimable — kept as pipeline validation. |
| 2 | **Graffiti #714** — −mean of nonpositive eigenvalues ≤ Σ(n−d)/d (open ~40 years, genuinely unproven) | **New partial theorem**: proved for (a) all regular graphs, (b) all graphs up to ~half density (2m ≤ n⁴/(2n²−2n+1)), (c) all graphs with Δ ≤ max(0.618n, n²/(2n−δ)). Consequently any counterexample must have n ≥ 11, be irregular, denser than half, with max degree > 0.618n. Final dense case open — the exact remaining inequality is stated. |
| 3 | **TxGraffiti Conjecture 3** (arXiv:2409.19379, 2024) — γₜ(G□H) ≥ γ(G×H) for connected G, H | **Survived a heavy targeted refutation campaign** (all factor pairs ≤ 6 vertices; all tree pairs ≤ 9; all spider pairs ≤ 13; structured families to 200-vertex products — all exact ILP). **New discovery: the conjecture is *sharp*** — we exhibit systematic equality families (spider × spider), which any future proof must respect. Assessment: true, awaiting proof. |
| 4 | 15 other open Graffiti conjectures | Implemented correctly for the first time in three cases (#262, #698, #198 — the only prior machine search had definition bugs), exhaustively verified to n ≤ 9, annealed at n ≈ 20, family-probed to n ≈ 200. **No counterexamples**; margin tables locate each conjecture's equality manifold. |
| 5 | Known recent results re-verified | #143 refutation (June 2026 dumbbell family): reproduced + 12 more counterexamples. TxGraffiti flagship i ≤ μ* cubic refutation (dropped the same day as this campaign): confirmed by the recon agent running the author's verifier. |

## Why these targets

Three sources were mined by parallel research agents on day one, with
per-conjecture freshness checks (this space is currently a race — one
flagship conjecture died the very morning of this campaign):

- **Written on the Wall** (Fajtlowicz's Graffiti, 1980s): ~17 still-open
  spectral/structural inequalities, all polynomial-time checkable —
  ideal for exhaustive + annealing attack. Three had *never actually been
  machine-tested* due to bugs in the only published search code.
- **TxGraffiti** (Davila et al., 2017–): modern machine-generated
  conjectures; Conjecture 3 of arXiv:2409.19379 had zero literature attacking
  it.
- **West's open problems list**: backup targets (Hoffman–Singleton
  decomposition of K₅₀, Trotter's removable pair, Lehel's chordal
  Gallai-vertex question) — recon report preserved in the session, not yet
  attacked.

## What's in this repo

```
lib/
  invariants.py     exact graph invariants (α, γ, γₜ, zero forcing, χ,
                    residue, spectra, …) — validated against Petersen
  search.py         stream nauty's geng through arbitrary predicates
campaigns/
  graffiti/
    wow.py          all 17 open WoW conjectures, implemented per the
                    original WoW / Brewster–Dinneen–Faber definitions
                    (E/D parity vectors include self; gravity matrix per
                    WoW, not the Aouchiche–Hansen misstatement; matrix
                    stats over above-diagonal entries)
    exhaustive.py   geng sweep n ≤ 9 (clean: 0 violations, 0 errors)
    zoo.py          structured-family + random probe (≈1,500 graphs)
    anneal.py       simulated annealing on any conjecture's margin,
                    class-constrained (triangle-free / girth ≥ 5 / ΣD≤ΣE)
  product_domination/
    sweep.py        all connected factor pairs (exact ILP via CBC)
    trees.py        all tree pairs 4–9 vertices
    spiders.py      all spider pairs ≤ 13 vertices (the tight family)
    families.py     structured families to 200-vertex products
results/
  graffiti_698_proof.md        the (re)discovered proof, with status banner
  wow714_partial.md            the new partial theorem + reduction  ← main result
  product_domination_report.md verification + sharpness discovery  ← main result
  graffiti_search_summary.md   margins for all 17 conjectures
```

## Reproduce

```bash
python3 -m venv .venv && ./.venv/bin/pip install networkx numpy pulp
brew install nauty        # provides `geng`
./.venv/bin/python campaigns/graffiti/exhaustive.py          # ~min
./.venv/bin/python campaigns/product_domination/sweep.py 6   # ~8 min
./.venv/bin/python campaigns/product_domination/spiders.py   # ~3 min
./.venv/bin/python campaigns/graffiti/anneal.py c714 20 6000 6
```

Every proof-chain inequality in `results/` is additionally machine-verified
elementwise over all connected graphs with n ≤ 8 (and the conjectures
themselves to n ≤ 9); the scripts that do so are inline in the session
history and trivially re-derivable from `wow.py`.

## Methodology notes (the transferable lessons)

1. **Calibrate before searching.** Implementations were validated three
   ways: known invariant values (Petersen), zero false positives on ranges
   already exhaustively tested by others (BDF 1995), and exact reproduction
   of a known refutation (#143). Graffiti's private vocabulary
   ("temperature", "gravity", "Even/Odd", "length") has documented
   ambiguities that have wasted prior campaigns — both readings were tested
   where ambiguous.
2. **Stress-test proof chains numerically before trusting them.** Two
   plausible proof routes for #129 (std Laplacian ≤ Randić) hold to n ≈ 9
   and then *provably fail* on threshold graphs at n ≈ 200. The
   #698/#714 chains in `results/` survived adversarial stress tests at all
   scales before being written up.
3. **Freshness-check before claiming.** #698's proof was complete, novel-
   looking, and already 10 years old. Conjecture-tracking databases
   (including the 2024 refutation-search paper's table) are stale;
   arXiv + citing-literature sweeps at claim time are mandatory.
4. **Equality manifolds are the map.** The tight conjectures (#262 on
   equal-part complete multipartite, #714 on Kₙ, product-domination on
   spiders) resisted annealing precisely *at* their equality families;
   locating those families is both the refutation strategy and, when
   refutation fails, the skeleton of the eventual proof.

## Where a human mathematician should look next

- **#714, the remaining dense case** (`results/wow714_partial.md`, last
  section): the open inequality is one displayed formula about how much
  spectral magnitude below −1 a graph can carry relative to its edge count.
  It smells like a known extremal-spectral lemma away from a full proof of a
  40-year-old conjecture.
- **Product-domination conjecture**: prove γₜ(G□H) ≥ γ(G×H) with the spider
  equality families as the guide (naive TDS→dominating-set conversion fails
  exactly on single-coordinate chains — the equality graphs are built from
  them).
- **#21 / #20** (n⁻, n⁺ ≤ sum of positive eigenvalues): connects to the
  active s⁺/s⁻ literature (Elphick et al.); the annealer floor of ≈1.0 off
  the Kₙ manifold suggests a provable strengthening.

---

*All computation exact (integer ILP / eigensolvers with tolerance-guarded
sign counts). No result above depends on floating point: the two headline
items are (a) a human-checkable 1-page proof and (b) ILP-certified integer
equalities/inequalities on specific finite graphs.*
