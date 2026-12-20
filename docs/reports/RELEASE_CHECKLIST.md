# Release checklist and technical evidence

For each release, verify application identity, full CI results, visual and motion regression, runtime evidence, security and dependencies, offline operation and owner approval. See [quality gates](QUALITY_GATES.md) and [publication checklist](../PUBLICATION_CHECKLIST.md). Record evidence and limitations; do not infer fresh validation from historical results.

## Historical technical results

- V1.49.0: 25 tests and ten visual scenarios passed in historical CI. Four 60-minute runtime measurements met the three approved numeric limits. The owner confirmed manual offline operation in Edge and approved reuse of runtime evidence after comparing application bytes.
- V1.50.0: 26 tests and ten visual scenarios passed, with zero pixel and repeatability differences. Historical motion reported 23,490 comparisons and localization reported 140 keys. The owner confirmed positive manual functional feedback in Edge. The standard runtime test passed. Native automated visibility coverage remains inconclusive.
- These results describe historical testing, not a new execution on the current repository revision.

## V1.50.2

Confirm the tagged application and file digest, run the applicable quality checks, review results and obtain explicit publication approval. No publication authorization is implied by this checklist.

## V1.50.3

Owner reported successful quality checks on 2026-12-11; the detailed CI report was not independently reviewed. All 15 historical identifiers checked by the separate script were verified. The draft asset digest matched the prepared HTML. Original acceptance requirements: require all 26 quality checks and ten exact visual comparisons on the prepared revision, confirm the embedded legal texts and artifact digest, and review whether prior extended runtime evidence remains applicable to the notice-only and version-label changes. Record separate historical identifier verification and owner approval before publication.

## V1.50.4

Owner reported successful quality checks on 2026-12-14; the detailed CI report was not independently reviewed. All 15 historical identifiers checked by the separate script were verified. The draft asset digest matched the prepared HTML. Only the HTML version identifier changed; performance guidance is qualitative, not a benchmark or optimization. Explicit publication approval remains required.

## V1.50.5

Validation pending. Require full CI, exact visual comparisons, embedded legal text and version identifier checks, historical identifier verification and draft asset digest verification. Only the HTML version identifier changes; the exterior photograph, equipment documentation and roadmap are repository documentation. Review reuse of prior extended runtime evidence on the basis of unchanged runtime behaviour. Verify that the source archive at the release tag includes the updated README, roadmap and exterior photograph. Explicit publication approval remains required.
