# fill-fixture

A small Rust workspace that fafhub.one's deploy check reads on purpose with a tiny read budget, so the read is cut short and faf-cli's Mode B fill has to fetch the crates' manifests it didn't reach.

Don't add files before `crates/` in sort order or change the crates without updating fafHub's `/health/fill` test.

## No project.faf, on purpose

This repo keeps no `project.faf`, by an approved exception (James Wolfe, 2026-12-20). fafHub hosts its context: on every fafhub.one deploy, fafHub reads this repo, writes its `.faf`, and re-authors the owner's approved facts into it (the goal, the six W's, hosting). The result must score 100% (Trophy ✪), or the deploy rolls back: [fafhub.one/health/trophy](https://fafhub.one/health/trophy).

The approved facts live in fafHub's code, not here, so the file is reproduced on demand rather than kept. A `project.faf` here would be served as it is, and the test would prove nothing.

## Tests and receipts

`cargo nextest run --profile ci` runs the crates' tests. Every push to `main` appends a TAF receipt to the [`taf-receipts`](../../tree/taf-receipts) branch (append-only).

MIT licensed.
