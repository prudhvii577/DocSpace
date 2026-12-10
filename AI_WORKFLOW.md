# AI workflow note — review and complete before submission

## AI tools used

ChatGPT helped interpret the assignment, define the product scope, choose an architecture, generate the initial Django source code and documentation, and create tests.

## Where AI accelerated work

- Broke the open-ended task into document editing, importing, sharing and deployment.
- Drafted separated modules, Django templates, CSS, Quill integration, input validation and test scenarios.
- Prepared setup, deployment and reviewer instructions, allowing more time for hands-on validation.

## Decisions and output changes

The first plan considered adding more collaboration features, but the chosen design focuses on asynchronous sharing and explicit saves. A FastAPI fallback was considered when Django could not be installed in ChatGPT's environment; Django was retained at the candidate's request because it is familiar and suited to the project. The design uses plain-text import rather than complex document conversion, and Django templates rather than a separate React deployment.

## Verification actually completed by AI

See TEST_STATUS.md for the recorded packaging checks and limitations. The Django runtime and browser flow were not verified in the AI environment. Do not represent generated tests as passed until they have actually been run.

## Candidate's own review — fill in after testing

- Which files and decisions I personally reviewed: [complete]
- What AI-generated output I changed or rejected and why: [complete; include only real changes]
- Local Django test result and command: [complete]
- Browser checks and bugs I fixed: [complete]
- Live deployment and persistence verification: [complete]
- What remains incomplete: [complete]

The purpose of this note is to report the actual workflow, not to imply that AI output was manually reviewed when it was not.
