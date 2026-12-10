# AI-assisted development and governance

## Development model

Christmas Window is a human-led, AI-assisted software engineering project. Marc André Wyss is the project owner; OpenAI's ChatGPT has provided substantial assistance throughout iterative development, rather than merely proofreading the finished application.

## Owner-reported provenance

On 2026-12-10, the project owner confirmed that development used his own requirements and ChatGPT conversations, with no deliberate incorporation of source code, images, SVG artwork or animations from external projects. This is an owner declaration, not an independent originality or third-party rights verification. Development tools and their dependencies retain their respective licenses.

## Roles and contributions

| Area | Project owner | AI assistance |
| --- | --- | --- |
| Requirements and visual direction | Defines goals and evaluates results | Proposes designs, alternatives and refinements |
| Engineering | Selects approaches and approves integration | Proposes architecture, code, refactoring and fixes |
| Validation | Performs practical tests and accepts or rejects results | Develops tests and assists with diagnostic analysis |
| Documentation | Approves project policies and release records | Drafts and maintains technical documentation |
| Release management | Controls repository integration, release approval and tags | Prepares changes and supports release reviews |

AI is a development tool, not an autonomous release authority or a copyright holder designation.

## Engineering safeguards

- Apply the [development rules](DEVELOPMENT.md) to all contributions, regardless of origin.
- Review proposed changes, their scope and relevant risks before integration. Do not treat AI explanations as proof of correctness.
- Use automated checks, visual regression, runtime diagnostics and practical validation as appropriate. Record actual results and disclose missing or inconclusive checks.
- Keep changes traceable through Git, pull requests and release notes. Obtain owner approval before changing regression references or acceptance criteria.
- Follow the [security review](SECURITY_REVIEW.md); avoid sharing credentials or unnecessary personal or confidential data with AI services. Review third-party code, assets, provenance and applicable licenses when incorporating them.
- Retain human control of release approval and use the [release checklist](reports/RELEASE_CHECKLIST.md) and [quality gates](reports/QUALITY_GATES.md).

## Limitations and transparency

AI-generated proposals can contain defects, inaccurate explanations, insecure patterns or licensing concerns. Review and testing reduce risk but do not establish complete correctness, security or legal clearance. Not every source line has necessarily been inspected manually. AI assistance does not constitute independent certification or endorsement by OpenAI.

The repository records the resulting changes and relevant decisions; it does not claim to preserve every prompt, conversation or model version, or to quantify the percentage of AI-generated code. The README disclosure should be updated if the development model materially changes.

## Runtime independence

AI is used during development, not as an application runtime dependency. The standalone HTML application operates locally without AI services or a network connection.

V1.50.0 adds a localized in-application acknowledgement and an English source-header acknowledgement. V1.49.0 remains unchanged.

See the [licensing and publication policy](LICENSING.md) for rights clearance and external contribution requirements. AI assistance does not establish copyright ownership or alternative licensing rights.
