# solveTheUnsolved

Small-graph search and verification experiments for spectral and domination
conjectures. The repository contains graph invariants, search campaigns,
proof drafts, and reproducible checks of selected finite cases.

**Status:** exploratory mathematics. The #698 proof was identified as a
rediscovery of an existing theorem. The #714 partial argument and product
observations remain unreviewed drafts; no new mathematical result is claimed.
A search without counterexamples is not a proof.

## Run the checks

Python 3.10 or later and [uv](https://docs.astral.sh/uv/).

```bash
uv run --extra dev pytest
uv run python -m campaigns.verify_chains --max-n 7
uv run python -m campaigns.certify_example --verify results/product-example.json
```

These commands need no model, network service, nauty, or external mathematician.
The spectral check uses NetworkX's built-in graph atlas and floating-point
arithmetic. The finite product certificate is checked by exhaustive subsets with
integer adjacency operations.

## Evidence levels

| Material | What it establishes |
|---|---|
| [Spectral regression](results/atlas-verification.json) | Numerical checks on connected graphs with 2–7 vertices; tolerance stated |
| [Product example](results/product-example.json) | Exact domination values for one finite factor pair |
| [#698 proof](results/graffiti_698_proof.md) | Exposition of a previously published result; no priority claim |
| [#714 draft](results/wow714_partial.md) | Proposed partial proof requiring independent review |
| [Historical searches](docs/campaign-history.md) | Reports from the original campaign; broader runs not regenerated here |

The new verification scripts reconstruct selected checks from the written
arguments. They are not recovered session-history scripts and do not reproduce
all historical campaign counts. Current literature status has not been rechecked.

## Larger searches

Install nauty's `geng` for exhaustive graph generation. PuLP/CBC is used for the
larger domination searches. Those solver runs report an optimum; they do not
currently export independently checkable optimality certificates.

```bash
uv run python campaigns/graffiti/exhaustive.py
uv run python campaigns/product_domination/sweep.py 6
```

Read [the verification notes](docs/verification.md) before interpreting results.
Independent mathematical review and a fresh literature check are required before
any novelty claim.

## Structure

- `lib/` — graph invariants, graph streams, and finite certificate checks.
- `campaigns/` — bounded verification commands and longer search scripts.
- `results/` — generated check summaries and historical proof/report drafts.
- `tests/` — known-graph regressions and certificate tampering checks.
