# Pathwise â€” Career Coach for Engineers

Pathwise is a beginner-friendly Streamlit project for exploring engineering career tracks. It includes a ten-skill self-assessment for Full-Stack, AI/ML, Cloud and DevOps; a weighted skill-gap and readiness calculation; a four-week learning roadmap; a local resume checklist for PDF/TXT files; and illustrative salary and progression information.

## Run locally

Requires Python 3.10 or newer.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Streamlit prints the local address, usually <http://localhost:8501>.

## How the scoring works

Each track defines ten skills with a sample importance weight and a benchmark from 1 to 5. The selected career level scales each benchmark, capped at 5. A skill gap is `max(0, benchmark - rating)`. Readiness is the sum of each rating capped at its benchmark and multiplied by its weight, divided by the weighted sum of benchmarks. It is a planning aid, not a hiring prediction or official industry measure.

Resume review is a transparent checklist based on four section headings, a small set of keywords and up to five bullet points. It is not an AI feature or a real ATS engine. PDF extraction uses `pypdf`; scanned images may need OCR and are not supported. Text is processed in memory and not saved by the app. Common emails, phone-like numbers and URLs are masked in the displayed preview.

Salary examples are broad, illustrative US base-pay ranges in USD, not live data. Check current local sources before making career or financial decisions.

## Project files

- `app.py` â€” Streamlit UI, sample data, calculations, resume extraction and review.
- `requirements.txt` â€” Python package dependencies.
- `VIVA_PREPARATION.md` â€” project explanation and viva practice questions.
- `.gitignore` â€” ignores local environment and private files.

## Deployment

This repository is structured for Streamlit Community Cloud. Push the project to a GitHub repository, then create a new app in Streamlit Community Cloud, select `app.py` as the entry point and use `requirements.txt` for dependencies. Do not commit uploaded resumes, credentials, or `.env` files. Deployment requires the account owner's GitHub and Streamlit authorization.

