# Day 4 — Tools, Structured Output and Google Sheets (Groq)

`task.py` defines price and opening-hours tools, Pydantic order/order-draft models, 24-hour pickup validation, Google Sheets saving with CSV fallback, and both descriptive and deliberately vague tool wrappers.

`test_task.py` covers price validation, opening hours, the 24-hour rule, CSV header/row writing, and a fake worksheet save path. The executed notebook shows all five tests passing.

Audit note: the saved notebook does not contain evidence of the README-claimed five-message extraction and tool-description experiment, and the code does not currently demonstrate a full LLM agent invoking the tools or model-based structured order extraction. The fake worksheet verifies the save interface, not live Google Sheets credentials or remote writes.

Optional Google Sheets setup: set `GOOGLE_SERVICE_ACCOUNT_FILE` (default `service_account.json`), `GOOGLE_SHEET_NAME`, and optionally `GOOGLE_SHEET_OWNER_EMAIL`. Never commit service-account credentials.
