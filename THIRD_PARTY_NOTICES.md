# Third-party notices

## Scope

Christmas Window is distributed as standalone HTML with no external runtime libraries. The tools below are installed separately for development, testing or continuous integration; their binaries and dependency trees are not distributed as part of the application. Their own licenses apply independently of the project license.

## Development and CI tools

The versions and action commit identifiers below reflect the repository configuration reviewed on 10 December 2026.

License identifiers describe upstream project-level licensing. They are not a complete inventory of bundled or transitive components.

The listed Python packages are classified as direct or transitive dependencies according to their package metadata. Additional dependencies of external tools and CI environments may exist.

| Tool | Configured version | Dependency | Upstream license | Source |
| --- | --- | --- | --- | --- |
| Playwright | 1.65.3 | Direct | Apache-2.0 | [Release license](https://github.com/microsoft/playwright-python/blob/v1.65.3/LICENSE) |
| Pillow | 13.0.0 | Direct | MIT-CMU | [Release license](https://github.com/python-pillow/Pillow/blob/13.0.0/LICENSE) |
| greenlet | 3.5.6 | Transitive (Playwright) | MIT AND PSF-2.0 | [Release metadata](https://pypi.org/project/greenlet/3.5.6/) |
| TypeScript | 5.8.3 | CI tool | Apache-2.0 | [Release license](https://github.com/microsoft/TypeScript/blob/v5.8.3/LICENSE.txt) |
| actions/checkout | 7.0.1 | GitHub Actions | MIT | [Pinned license](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/LICENSE) |
| actions/setup-python | 7.1.0 | GitHub Actions | MIT | [Pinned license](https://github.com/actions/setup-python/blob/6d4fd22b20465ccc0f7354476588e8df7c9ca0e0/LICENSE) |
| actions/setup-node | 7.2.0 | GitHub Actions | MIT | [Pinned license](https://github.com/actions/setup-node/blob/8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce/LICENSE) |
| actions/upload-artifact | 7.0.2 | GitHub Actions | MIT | [Pinned license](https://github.com/actions/upload-artifact/blob/cf430e030ddbb5b0abf93d22962f4752f3646cd9/LICENSE) |

Python 3.12, Node.js 22 and the Playwright-managed Chromium browser are external execution environments. Consult their respective upstream licenses and third-party notices for the installed distributions. Browser versions are recorded in test evidence where available.

## Maintenance and limitations

Review this inventory when direct dependencies, CI actions or development tools change.

The inventory identifies the direct Python dependencies declared in `requirements.txt` and the transitive dependency `greenlet` identified in the installed Playwright package metadata.

It does not constitute a complete software bill of materials (SBOM) or a comprehensive audit of every transitive dependency of external tools, browser distributions or CI environments.

If third-party code, artwork, fonts or binaries are added to distributed project material, review the applicable terms and include any required notices before distribution.

This inventory does not establish the provenance of every AI-assisted output or constitute legal or public distribution clearance.

See the [licensing policy](docs/LICENSING.md) and [publication checklist](docs/PUBLICATION_CHECKLIST.md).
