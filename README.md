# fill-fixture

A small Rust workspace that fafhub.one's deploy check reads on purpose with a tiny read budget, so the read is cut short and faf-cli's Mode B fill has to fetch the crates' manifests it didn't reach.

Keep the crates past a 5-file read budget (more than five files sort before `crates/`), and keep `.github/workflows/ci.yml` within the first five files (fafHub reads the CI from it; the fill fetches only manifests). Don't change either without updating fafHub's `/health/fill` and `/health/trophy` tests.

## No project.faf, on purpose

This repo keeps no `project.faf`, by an approved exception (James Wolfe, 2026-12-20). fafHub hosts its context: it reads this repo with a 5-file budget, fills every crate it didn't reach, and re-authors the owner's approved facts into the file it writes (the goal, the six W's, hosting). That file is this repo's page on fafHub: [fafhub.one/github.com/faf-one/fill-fixture](https://fafhub.one/github.com/faf-one/fill-fixture).

It must score 100% (Trophy ✪). fafHub's deploy check requires it, and so does this repo's daily run: [fafhub.one/health/trophy](https://fafhub.one/health/trophy). A deploy that breaks it rolls back, unless the check was already failing before that deploy (then the deploy says so with a warning, and the daily receipt here records it as failed).

The approved facts live in fafHub's code, not here, so the file is reproduced on demand rather than kept. A `project.faf` here would be served as it is, and fafHub's check refuses it: the 100% has to be one fafHub wrote.

## Tests and receipts

`cargo nextest run --profile ci` runs the crates' tests. Every push to `main` appends a TAF receipt to the [`taf-receipts`](../../tree/taf-receipts) branch (append-only). The daily run adds one more test to its receipt: fafHub re-authors this repo at 100%.

MIT licensed.
