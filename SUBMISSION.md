# DocSpace — Submission manifest

**Assignment:** Ajaia LLC AI-Native Full Stack Developer Assignment

## Links (complete after deployment and recording)

- Google Drive folder: [paste shareable folder URL]
- Live application: [paste deployed HTTPS URL]
- Walkthrough video: [paste accessible video URL]
- Source repository (optional): [paste GitHub URL]

## Included

- Full Django source code (`config`, `documents`, `templates`, `static`)
- Initial database migration and demo user seed command
- `requirements.txt`, `.env.example`, `.gitignore`, `build.sh`, `render.yaml`
- `README.md` — setup and deployment instructions
- `ARCHITECTURE.md` — decisions and limitations
- `AI_WORKFLOW.md` — AI assistance and candidate verification section
- `TEST_STATUS.md` — actual checks performed during packaging
- `documents/tests.py`, `checks/test_validation.py` — automated tests
- `samples/meeting-notes.txt` — import example
- `VIDEO_LINK.txt` — replace placeholder with actual video link
- `WALKTHROUGH_GUIDE.md` — recording and submission instructions

## Demo credentials

`alex`, `sarah`, `john` — password for each: `DocSpaceDemo123!`.

Alex owns the seeded sample, Sarah can edit it, and John cannot access it unless granted access. See README for local setup and review steps.

## Implementation status

Source implementation includes creation, renaming, rich-text editing, saving, reopening, text import and access-controlled sharing. See TEST_STATUS.md for what was actually checked. Full Django runtime tests, browser testing, live deployment and video recording must be completed by the candidate before marking them verified.

Intentional limitations: no real-time co-editing, DOCX/PDF import/export, comments, public registration or version history. Concurrent saves are last-write-wins.

Next 2–4 hours: optimistic concurrency, browser automation, better public demo isolation and additional production hardening.
