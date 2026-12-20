# fill-fixture

A small Rust workspace that fafhub.one's deploy check reads on purpose with a tiny read budget, so the read is cut short and faf-cli's Mode B fill has to fetch the crates' manifests it didn't reach.

Don't add files before `crates/` in sort order or change the crates without updating fafHub's `/health/fill` test.

No `project.faf` here on purpose: fafHub serves a repo's own project.faf as it is, and this repo exists to test the file fafHub writes.

MIT licensed.
