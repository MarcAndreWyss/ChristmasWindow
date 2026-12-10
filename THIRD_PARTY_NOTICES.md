# Third-party notices

## Scope

Christmas Window is distributed as standalone HTML with no external runtime libraries. The tools below are installed separately for development, testing or continuous integration; their binaries and dependency trees are not distributed as part of the application. Their own licenses apply independently of the project license.

## Development and CI tools

The versions and action commit identifiers below reflect the repository configuration reviewed on 10 December 2026. License identifiers describe upstream project-level licensing; they are not a complete inventory of bundled or transitive components. Exact pinned license files have not all been independently verified.

| Tool | Configured version | Upstream license | Source |
| --- | --- | --- | --- |
| Playwright | 1.65.3 | Apache-2.0 | [Upstream](https://github.com/microsoft/playwright) |
| Pillow | 13.0.0 | MIT-CMU | [Release](https://github.com/python-pillow/Pillow/releases/tag/13.0.0) |
| TypeScript | 5.8.3 | Apache-2.0 | [Upstream](https://github.com/microsoft/TypeScript) |
| actions/checkout | 7.0.1 | MIT | [Pinned source](https://github.com/actions/checkout/tree/3d3c42e5aac5ba805825da76410c181273ba90b1) |
| actions/setup-python | 7.1.0 | MIT | [Pinned source](https://github.com/actions/setup-python/tree/6d4fd22b20465ccc0f7354476588e8df7c9ca0e0) |
| actions/setup-node | 7.2.0 | MIT | [Pinned source](https://github.com/actions/setup-node/tree/8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce) |
| actions/upload-artifact | 7.0.2 | MIT | [Pinned source](https://github.com/actions/upload-artifact/tree/cf430e030ddbb5b0abf93d22962f4752f3646cd9) |

Python 3.12, Node.js 22 and the Playwright-managed Chromium browser are external execution environments. Consult their respective upstream license and third-party notices for the installed distributions. Browser versions are recorded in test evidence where available.

## Maintenance and limitations

Review this inventory when direct dependencies change. If third-party code, artwork, fonts or binaries are added to distributed project material, review the applicable terms and include any required notices before distribution. This inventory does not establish the provenance of every AI-assisted output or constitute legal or public distribution clearance. See the [licensing policy](docs/LICENSING.md) and [publication checklist](docs/PUBLICATION_CHECKLIST.md).
