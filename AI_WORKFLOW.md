# AI workflow note

## Tools and contribution

ChatGPT helped interpret the assignment, scope the product, design the architecture, and generate the initial Django application, separate frontend files, tests and documentation. It also provided troubleshooting and deployment guidance. The initial source code was AI-generated rather than independently written by the candidate.

## Decisions and rejected suggestions

I chose to retain Django rather than switch to FastAPI when the AI environment could not install Django. I am familiar with Django, and it allows the frontend and backend to be deployed together. The project uses asynchronous sharing, explicit saving and plain-text import rather than complex real-time collaboration or file conversion. This keeps the core workflow manageable within the time limit.

## Verification and candidate contribution

I extracted the generated project, created a virtual environment, installed the dependencies, ran migrations, seeded demo users, ran Django checks and automated tests, and started the application locally. I reported that these commands completed without errors. I created the GitHub repository and pushed the source, created a Neon database, and deployed the project using a Render Blueprint. Render reported Live status, and I opened the hosted application and reported that it works.

The AI environment ran four standalone validation tests and syntax checks. It could not install Django, so Django runtime verification was performed locally instead. See TEST_STATUS.md for the distinction between recorded and candidate-reported checks.

## Remaining verification and limitations

Individual live browser scenarios, UX review details and persistence after a hosting restart have not been separately recorded in this note. Real-time editing, version history and advanced imports are outside scope. Public demo credentials are for demonstration only.

Before submitting, review this note and add any specific code changes, manual browser scenarios or UX improvements you personally performed. Do not claim checks you did not carry out.
