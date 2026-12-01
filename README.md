# DriveReady OPC Initiative — Days 1–5

This repository contains the updated, executed Day 1–Day 5 notebooks and supporting source files for the Drive Ready — AI Agents | One Person Company initiative.

## Project structure

```text
DriveReady_OPC_2026/
├── README.md
├── AUDIT.md
├── RESULTS.md
├── .gitignore
├── .env.example
├── Day-1/
├── Day-2/
├── Day-3/
├── Day-4/
└── Day-5/
```

Each day contains its executed notebook, source code, task README, requirements, and relevant test/result/support files. Day-specific structures differ where appropriate.

## Setup

- Python 3.10 or later recommended.
- Install dependencies from the relevant day's `requirements.txt`.
- Set `GROQ_API_KEY` as an environment variable or add it to Google Colab Secrets using the same name.
- Optional: set `GROQ_MODEL`. The default used by the scripts is `openai/gpt-oss-20b`.
- Day 4 Google Sheets integration is optional. Configure `GOOGLE_SERVICE_ACCOUNT_FILE`, `GOOGLE_SHEET_NAME`, and optionally `GOOGLE_SHEET_OWNER_EMAIL`. Do not add service-account JSON files to GitHub.

Example local setup:

```bash
python -m pip install -r Day-3/requirements.txt
```

Run a day’s script from its own folder. Live Groq scripts require a valid API key and may incur API usage.

## Verification notes

- The included notebooks contain saved execution counts and outputs from Colab.
- Day 4's five unit tests passed in the executed notebook and during the final audit.
- Day 5's four offline fact-data tests passed during the final audit.
- Day 5's saved live QA run reported 8/10 using its literal phrase matcher; two marked failures are semantically correct responses and are explained in `Day-5/RESULTS.md`.
- See `AUDIT.md` for a day-by-day score estimate and remaining improvements.

Model responses and live API results may vary on rerun. Never commit API keys, `.env` files, service-account credentials, or private customer data.
