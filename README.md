# Pathwise - Career Coach for Engineers

Pathwise is a beginner-friendly Streamlit project for exploring engineering career tracks. It includes ten-skill self-assessments for Full-Stack, AI/ML, Cloud and DevOps; a weighted skill-gap and readiness calculation; a four-week roadmap; a local resume checklist for PDF/TXT files; and illustrative salary and progression information.

## Requirements

- Python 3.10 or newer
- Windows PowerShell, macOS Terminal, or Linux shell

## Run locally on Windows

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Streamlit prints the local URL, usually <http://localhost:8501>.

If Windows reports that `python` or `py` cannot start, inspect the `ComSpec` environment variable. On Windows it normally points to `%SystemRoot%\System32\cmd.exe`. To test a correction in the current PowerShell window only, use:

```powershell
$env:ComSpec = Join-Path $env:SystemRoot 'System32\cmd.exe'
```

This changes only that PowerShell process. A permanent machine-level setting requires administrator access; verify with the device administrator before changing it.

## Tests

```powershell
python -m py_compile app.py test_app.py
python -m unittest -v test_app
python -m pip check
```

## How scoring works

Each track defines ten skills with a sample importance weight and benchmark from 1 to 5. The selected career level scales the benchmark, capped at 5. A skill gap is `max(0, benchmark - rating)`. Readiness is the weighted sum of ratings capped at their benchmarks divided by the weighted sum of benchmarks, expressed as a percentage. It is a planning aid, not an official industry measure or hiring prediction.

The resume score is a transparent checklist: section headings contribute 40 points, selected keywords 35 points, and up to five bullet points 25 points. It is not an AI feature or a real ATS result. PDF extraction uses `pypdf`; scanned images need OCR, which is not included. Text is processed in memory and is not saved by the app. Common emails, phone-like numbers and URLs are masked in the displayed preview.

Salary examples are broad, illustrative US base-pay ranges in USD, not live data. Check current local sources before making career decisions.

## Project files

- `app.py` - Streamlit UI, sample data, calculations, resume extraction and review.
- `requirements.txt` - tested Python package versions.
- `test_app.py` - unit tests for calculations, roadmaps and resume files.
- `VIVA_PREPARATION.md` - project explanation and viva practice questions.
- `.gitignore` - ignores local environments and private files.
- `.streamlit/config.toml` - visual theme.

## Deployment

The repository is prepared for Streamlit Community Cloud. In Community Cloud, create an app from `pruthvirajc288-cmyk/Pathwise-AI-Career-Coach`, select branch `main`, and set `app.py` as the entry point. The deployment reads dependencies from `requirements.txt`. Deployment and its public URL still need to be completed and verified in the account owner's Streamlit Community Cloud workspace.

