# Third-party notices

## Scope

Christmas Window is distributed as standalone HTML with no external runtime libraries. The tools below are installed separately for development, testing or continuous integration; their binaries and dependency trees are not distributed as part of the application. Their own licenses apply independently of the project license.

## Development and CI tools

The versions and action commit identifiers below reflect the repository configuration reviewed on 10 December 2026. License identifiers describe upstream project-level licensing; they are not a complete inventory of bundled or transitive components. The links below identify upstream license sources for review. The Playwright main-branch license is used as a fallback because the exact release license could not be retrieved during review. This is not a complete version-specific or transitive license audit.

| Tool | Configured version | Upstream license | Source |
| --- | --- | --- | --- |
| Playwright | 1.65.3 | Apache-2.0 | [Upstream license (main)](https://github.com/microsoft/playwright/blob/main/LICENSE) |
| Pillow | 13.0.0 | MIT-CMU | [Release license](https://github.com/python-pillow/Pillow/blob/13.0.0/LICENSE) |
| TypeScript | 5.8.3 | Apache-2.0 | [Release license](https://github.com/microsoft/TypeScript/blob/v5.8.3/LICENSE.txt) |
| actions/checkout | 7.0.1 | MIT | [Pinned license](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/LICENSE) |
| actions/setup-python | 7.1.0 | MIT | [Pinned license](https://github.com/actions/setup-python/blob/6d4fd22b20465ccc0f7354476588e8df7c9ca0e0/LICENSE) |
| actions/setup-node | 7.2.0 | MIT | [Pinned license](https://github.com/actions/setup-node/blob/8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce/LICENSE) |
| actions/upload-artifact | 7.0.2 | MIT | [Pinned license](https://github.com/actions/upload-artifact/blob/cf430e030ddbb5b0abf93d22962f4752f3646cd9/LICENSE) |

Python 3.12, Node.js 22 and the Playwright-managed Chromium browser are external execution environments. Consult their respective upstream license and third-party notices for the installed distributions. Browser versions are recorded in test evidence where available.

## Maintenance and limitations

Review this inventory when direct dependencies change. If third-party code, artwork, fonts or binaries are added to distributed project material, review the applicable terms and include any required notices before distribution. This inventory does not establish the provenance of every AI-assisted output or constitute legal or public distribution clearance. See the [licensing policy](docs/LICENSING.md) and [publication checklist](docs/PUBLICATION_CHECKLIST.md).
