# DocSpace — Collaborative Document Editor

A small Google Docs-inspired workspace for the Ajaia LLC AI-Native Full Stack Developer assignment. Django handles authentication, permissions and persistence; Quill provides rich-text editing. This is a deliberately scoped asynchronous document-sharing demo, not a real-time co-editing system.

## Live demo

- Application: https://docspace-ckky.onrender.com
- Source: https://github.com/prudhvii577/DocSpace
- Hosted on Render (free instance), backed by Neon PostgreSQL. The service may take 50 seconds or more to wake after inactivity.

## Features

- Seeded login accounts, separate owned/shared document sections.
- Create, rename, edit, explicitly save and reopen documents.
- Bold, italic, underline, three heading levels, bullet and numbered lists. Quill Delta JSON is stored in the database.
- Import UTF-8 `.txt` files (1 MB maximum) into new editable documents.
- Grant editing access by username; only the owner can grant/revoke access. Shared users can edit content and title. Unauthorized users cannot read or save documents.
- Word count, unsaved-change warning, Ctrl/Cmd+S shortcut and save status.
- Server-side validation, Django session authentication and CSRF protection.

## Local setup (Windows CMD)

Install Python 3.11–3.13 and open Command Prompt inside the extracted project folder containing `manage.py`. Internet access is needed for dependency installation and loading Quill from jsDelivr.

```cmd
python -m venv env
env\Scripts\activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py check
python manage.py test
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser. On macOS/Linux, use `python3 -m venv env` and `source env/bin/activate` instead of the Windows activation command. SQLite is configured automatically; no `.env` is required for local use.

If your shell already has a `DATABASE_URL` from another project, clear it before starting (`set DATABASE_URL=` in CMD). Do not use another application's production database.

### Demo accounts

| Username | Password | Purpose |
| --- | --- | --- |
| alex | DocSpaceDemo123! | Owner of the seeded document |
| sarah | DocSpaceDemo123! | Editor of the seeded shared document |
| john | DocSpaceDemo123! | Unshared user for access-control checks |

The seed command is idempotent for accounts and does not reset existing passwords or documents. These are public demo credentials: do not store confidential content.

## Review in five minutes

1. Sign in as `alex`. Click New document, enter a title, write content and use the formatting toolbar. Save. Refresh and verify the title and formatting survive.
2. On the dashboard, import `samples/meeting-notes.txt`. Edit and save the imported document.
3. On the editor, click Share, enter `sarah` and submit. Copy the document's URL. Sign out and sign in as `sarah` (or use a separate private window). Open the document under Shared with me, make a change and save it.
4. Sign in as `alex` and reopen to see Sarah's edits. Sign in as `john` and visit the copied URL: it should return 404.
5. As Alex, remove Sarah's access in the Share dialog; Sarah should no longer be able to open the document.

## Tests

```cmd
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
python -m unittest checks.test_validation
```

The Django suite covers login requirements, document persistence, sharing, access denial, revocation and import validation. The standalone validation suite has no Django dependency. See `TEST_STATUS.md` for packaging checks, candidate-reported local test results and live deployment status.

## Deployment: Render + Neon PostgreSQL

Local SQLite is convenient but should not be used on a free Render web service with ephemeral storage. Use a dedicated Neon PostgreSQL database for production. Free-plan availability and limits may change; choose free options when available.

1. Create a GitHub repository. From the project folder (after testing), execute:
   ```cmd
   git init
   git add .
   git commit -m "Build DocSpace collaborative editor"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```
2. In Neon (https://neon.com/), create a new project and copy its PostgreSQL connection string, including `sslmode=require`. Do not commit this credential.
3. In Render (https://render.com/), create a Web Service connected to the repository. Set Runtime to Python, choose the free instance if available, and leave Root Directory blank if `manage.py` is at repository root.
4. Build command: `bash build.sh`. Start command: `gunicorn config.wsgi:application`.
5. Add these Render environment variables:
   - `PYTHON_VERSION`: `3.12.10`
   - `DEBUG`: `0`
   - `SECRET_KEY`: a unique random secret (generate locally with `python -c "import secrets; print(secrets.token_urlsafe(50))"`).
   - `DATABASE_URL`: the Neon connection string.
6. Deploy. The build script installs dependencies, collects static files, applies migrations and seeds accounts. Render's external hostname is automatically allowed and trusted by Django. For a custom domain, also set `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS`.
7. Open the deployed HTTPS URL and repeat the review flow. Redeploy/restart and confirm the document still exists. Free services may have cold-start delays.

Alternatively use the included `render.yaml` Blueprint and provide `DATABASE_URL` when prompted. The Blueprint was used to deploy the live demo linked above.

## Source organization

```
config/                   Django settings, root URLs, WSGI
 documents/               Application backend
   models.py              Document and DocumentShare models
   views.py               Request handling
   forms.py               Import and sharing validation
   permissions.py         Access-filtered document lookup
   validation.py          Title and Quill Delta validation
   urls.py                Application routes
   migrations/            Initial database schema
   management/commands/   Demo data command
   tests.py               Django integration tests
 templates/               Separate HTML pages and layout
 static/css/style.css     Responsive styling
 static/js/editor.js      Editing and save interactions
 static/js/sharing.js     Sharing dialog interactions
 checks/                  Standalone validation tests
 samples/                 Example text file for import
```

## Scope and limitations

- Sharing is asynchronous, not simultaneous multi-user editing. A later save can overwrite another user's changes. Save/reopen before changing accounts.
- Only `.txt` import; no DOCX/PDF import or export. No comments, revision history, public registration or email invitations.
- The Quill editor is fetched from a pinned CDN version; an internet connection is required. The UI shows an error if it cannot load.
- Public demo accounts are intentionally reusable, so reviewers can encounter documents created by earlier visitors. A production product would need unique accounts and abuse controls.
- The live service was deployed successfully and the candidate reported that it works. Individual browser checks and persistence across a service restart have not been separately recorded.

See `ARCHITECTURE.md`, `AI_WORKFLOW.md`, `SUBMISSION.md` and `VIDEO_LINK.txt`.
