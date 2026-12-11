# Release checklist and technical evidence

For each release, verify application identity, full CI results, visual and motion regression, runtime evidence, security and dependencies, offline operation and owner approval. See [quality gates](QUALITY_GATES.md) and [publication checklist](../PUBLICATION_CHECKLIST.md). Record evidence and limitations; do not infer fresh validation from historical results.

## Historical technical results

- V1.49.0: 25 tests and ten visual scenarios passed in historical CI. Four 60-minute runtime measurements met the three approved numeric limits. The owner confirmed manual offline operation in Edge and approved reuse of runtime evidence after comparing application bytes.
- V1.50.0: 26 tests and ten visual scenarios passed, with zero pixel and repeatability differences. Historical motion reported 23,490 comparisons and localization reported 140 keys. The owner confirmed positive manual functional feedback in Edge. The standard runtime test passed. Native automated visibility coverage remains inconclusive.
- These results describe historical testing, not a new execution on the current repository revision.

## V1.50.2

Confirm the tagged application and file digest, run the applicable quality checks, review results and obtain explicit publication approval. No publication authorization is implied by this checklist.

## V1.50.3

Validation pending. Require all 26 quality checks and ten exact visual comparisons on the prepared revision, confirm the embedded legal texts and artifact digest, and review whether prior extended runtime evidence remains applicable to the notice-only and version-label changes. Record separate historical identifier verification and owner approval before publication.
