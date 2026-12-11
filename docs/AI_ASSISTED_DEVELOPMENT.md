# AI-assisted development and governance

## Development model

Christmas Window is a human-led, AI-assisted software engineering project. Marc André Wyss is the project owner; OpenAI's ChatGPT has provided substantial assistance throughout iterative development, rather than merely proofreading the finished application.

## Owner-reported provenance

The following account of the visual development reflects the project owner's statements on 2026-12-10 and supplementary clarification on 2026-12-11:

- To the best of the owner's recollection, no external photographs, illustrations, screenshots or other visual reference material were directly uploaded for ChatGPT to reproduce or adapt when creating the project artwork. The owner provided links to external online resources during development. Whether and to what extent those resources influenced the artwork has not been independently verified.
- According to the owner’s recollection, ChatGPT initially generated images before development of the HTML application began.
- ChatGPT developed SVG drawings, geometric constructions and JavaScript drawing functions in response to the owner's descriptions and project requirements. The results were iteratively reviewed and revised by the owner and ChatGPT.
- The owner did not knowingly or deliberately incorporate source code, images, SVG artwork or animations taken from external projects.
- The owner cannot independently establish what source material may have influenced ChatGPT during model training, or whether any generated visual output may resemble material in that training data. The owner also cannot establish from the available development record whether ChatGPT accessed the linked resources or otherwise consulted or retrieved external images during its processing. No such retrieval has been established in this project review.

These statements record the owner's recollection and are not an independent originality, training-data, browsing-history or third-party rights verification. The reported absence of directly uploaded external visual references does not establish that generated output is wholly independent of third-party works. Providing links does not by itself establish that external material was accessed, reproduced or incorporated. The current HTML representation and its embedded SVG/JavaScript can document the implementation, but cannot by themselves establish the provenance of every historical design decision or generated element.

The historical review should therefore inspect the introduction and evolution of significant SVG artwork and drawing functions across the preserved Git history, identify any external assets or references that are actually evidenced, and record unresolved similarities or provenance questions. Git history can show when project code and artwork changed; it cannot reveal ChatGPT's training sources or prove the absence of stylistic influence.

Development tools and their dependencies retain their respective licenses.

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
