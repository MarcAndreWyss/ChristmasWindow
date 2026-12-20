# Release checklist and technical evidence

For each release, verify application identity, full CI results, visual and motion regression, runtime evidence, security and dependencies, offline operation and owner approval. See [quality gates](QUALITY_GATES.md) and [publication checklist](../PUBLICATION_CHECKLIST.md). Record evidence and limitations; do not infer fresh validation from historical results.

## Historical technical results

- V1.49.0: 25 tests and ten visual scenarios passed in historical CI. Four 60-minute runtime measurements met the three approved numeric limits. The owner confirmed manual offline operation in Edge and approved reuse of runtime evidence after comparing application bytes.
- V1.50.0: 26 tests and ten visual scenarios passed, with zero pixel and repeatability differences. Historical motion reported 23,490 comparisons and localization reported 140 keys. The owner confirmed positive manual functional feedback in Edge. The standard runtime test passed. Native automated visibility coverage remains inconclusive.
- These results describe historical testing, not a new execution on the current repository revision.

## V1.50.2

Historical version identifier and exact source digest are recorded in the [changelog](../../CHANGELOG.md). The release validation requirements above apply; this record does not establish the full release-specific CI result.

## V1.50.3

Owner reported successful quality checks on 2026-12-11; the detailed CI report was not independently reviewed. All 15 historical identifiers checked by the separate script were verified. The draft asset digest matched the prepared HTML. Original acceptance requirements: require all 26 quality checks and ten exact visual comparisons on the prepared revision, confirm the embedded legal texts and artifact digest, and review whether prior extended runtime evidence remains applicable to the notice-only and version-label changes. Separate historical identifier verification and owner approval are part of the standard release criteria.

## V1.50.4

Owner reported successful quality checks on 2026-12-14; the detailed CI report was not independently reviewed. All 15 historical identifiers checked by the separate script were verified. The draft asset digest matched the prepared HTML. Only the HTML version identifier changed; performance guidance is qualitative, not a benchmark or optimization.

## V1.50.5

The version updates the application identifier and localized licensing explanations, and documents the exterior photograph, equipment and future roadmap. The embedded license, additional terms and notice, artwork, styling and application logic remain unchanged.

For this and subsequent releases, review the full CI result, exact visual comparisons, embedded legal text and version identifier checks, separate historical identifier verification and downloadable asset digest for the release revision. Assess reuse of prior extended runtime evidence against the actual change scope. Verify that the tag's source archive includes the updated README, roadmap, release notes and exterior photograph. Record the final workflow result and artifact verification separately in GitHub release evidence, and obtain explicit owner authorization under the [publication checklist](../PUBLICATION_CHECKLIST.md). This document does not claim those steps have already been completed.
