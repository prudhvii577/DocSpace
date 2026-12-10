# Architecture and product decisions

## Goal

Deliver the core create → edit → save → share → reopen flow with minimal infrastructure and clear authorization. The design uses familiar Python/Django and plain JavaScript rather than separate frontend/backend deployments.

## Components

- **Frontend:** Django templates render the login, dashboard and editor pages. CSS provides a responsive workspace. Quill 2.0.3 handles formatting and emits Delta JSON. `editor.js` handles saving and status; `sharing.js` handles the sharing dialog.
- **Backend:** Django views use session authentication and CSRF protection. Document access is filtered through a central permission helper. Form and Delta validation reject unsupported input before persistence.
- **Storage:** SQLite locally and PostgreSQL via `DATABASE_URL` in production. Django's built-in User model owns documents; DocumentShare joins a document to a recipient. A unique constraint prevents duplicate grants.

```
Browser / Quill -> Django views -> permission + validation -> database
```

The dashboard queries owned and received documents separately. All read/write/share paths check access server-side; only the owner can add/remove grants. Shared users can edit title and text. A missing/unauthorized document returns 404; a shared editor's attempt to change access returns 403.

## Key decisions

1. Use Quill rather than implement rich text from scratch. Store structured text operations, not arbitrary HTML; explicitly allow only supported text formats. No embeds or user-supplied links are supported.
2. Use Django sessions, seeded accounts and same-origin HTTP rather than build custom auth or cross-origin APIs. This cuts setup complexity and supports meaningful access tests.
3. Explicit save instead of background autosave. Status and unsaved-change warnings make the persistence boundary visible. The Share button saves pending changes before opening the dialog.
4. Import UTF-8 plain text only, limited to 1 MB, directly into editable content; no binary attachment storage required.
5. Separate local SQLite and production Postgres so reviewers can test persistence across hosting restarts. No paid dependency is required in the intended configuration, subject to hosting plan availability.

## Tradeoffs and next steps

This is a small shared workspace, not Google Docs. Concurrent editing is last-write-wins, which may lose changes. With another 2–4 hours, the priority would be optimistic concurrency (revision token and conflict response), additional browser tests, and stronger handling of session expiry and public demo isolation. After those, version history or read-only permissions would be useful. Real-time collaboration, commenting and export were deliberately excluded.

## Verification

The package includes backend integration tests and independent validation tests. See TEST_STATUS.md for actual results. The candidate reported successful local Django setup and tests and a working live service. Individual live browser checks and restart persistence are not separately recorded.
