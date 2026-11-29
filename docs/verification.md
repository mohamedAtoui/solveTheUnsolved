# Interpreting verification

## Numerical spectral checks

`campaigns.verify_chains` evaluates the displayed #698 and #714 inequalities on
all connected graphs with 2–7 vertices in the built-in NetworkX atlas. The #714
regime conditions use exact integer/rational arithmetic. Adjacency eigenvalues,
Randić square roots, and their bounds use NumPy floating point, with absolute
assertion tolerance 1e-7 and sign-classification tolerance 1e-8.

Numerical agreement can catch implementation and algebra mistakes. It cannot
establish an inequality for arbitrary graphs or certify eigenvalue signs exactly.
The saved JSON is a fresh bounded run; it does not substantiate the original
session's larger n≤8/n≤9 reports.

## Exact finite certificates

`campaigns.certify_example` includes factors in graph6 form, their cartesian and
tensor products, minimum domination values, and vertex witnesses. Verification
reconstructs the products, checks the witnesses, and exhaustively excludes every
smaller subset. It is restricted to 16 vertices to keep runtime bounded.
A witness by itself proves only an upper bound; the exhaustive lower-bound check
is essential. The example is one finite case, not the general product conjecture.

## Proof drafts and historical reports

The historical campaign log and reports preserve the original author's account.
Priority and open-status statements in that material are historical and unreviewed.
The #698 draft cites a known published theorem. The #714 draft requires an
independent mathematician to check each implication, boundary case, cited premise,
and claimed equality case. The product report needs independently reproduced
families before general sharpness assertions.

No external review has been arranged or fabricated. Record the reviewer, date,
exact revision, objections, and revisions when review becomes available.
