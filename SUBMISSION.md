# DocSpace — Submission manifest

**Assignment:** Ajaia LLC AI-Native Full Stack Developer Assignment

## Links

- Google Drive folder: [paste shareable folder URL]
- Live application: https://docspace-ckky.onrender.com
- Walkthrough video: [paste accessible video URL]
- Source repository (optional): https://github.com/prudhvii577/DocSpace

## Included

- Full Django source code (`config`, `documents`, `templates`, `static`)
- Initial database migration and demo user seed command
- `requirements.txt`, `.env.example`, `.gitignore`, `build.sh`, `render.yaml`
- `README.md` — setup and deployment instructions
- `ARCHITECTURE.md` — decisions and limitations
- `AI_WORKFLOW.md` — AI assistance and candidate-reported verification
- `TEST_STATUS.md` — packaging checks, local results and deployment status
- `documents/tests.py`, `checks/test_validation.py` — automated tests
- `samples/meeting-notes.txt` — import example
- `VIDEO_LINK.txt` — replace placeholder with actual video link

## Demo credentials

`alex`, `sarah`, `john` — password for each: `DocSpaceDemo123!`.

Alex owns the seeded sample, Sarah can edit it, and John cannot access it unless granted access. See README for local setup and review steps.

## Implementation status

Source implementation includes creation, renaming, rich-text editing, saving, reopening, text import and access-controlled sharing. See TEST_STATUS.md for what was actually checked. The candidate reported successful local setup and Django tests. Render deployment is live, and the candidate reported that the hosted application works. Individual live scenarios and restart persistence are not separately recorded. Video recording and final shareable links are pending.

Intentional limitations: no real-time co-editing, DOCX/PDF import/export, comments, public registration or version history. Concurrent saves are last-write-wins.

Next 2–4 hours: optimistic concurrency, browser automation, better public demo isolation and additional production hardening.
