# VoiceGuard — AI Voice Agent Safety Monitoring Prototype

## What this project does
VoiceGuard is a local prototype for Problem 4 of the Yubi Engineering Campus Challenge. It accepts **text transcripts** (not live audio), checks them against a small set of explicit safety rules, assigns a transparent risk score, stores results in SQLite, and shows an admin dashboard.

This is a deterministic, rule-based prototype. It is **not** a trained AI model, a speech-to-text system, a production call-center platform, or proof of production capacity for 100,000 daily calls.

## Requirements
- Windows 10/11
- Python 3.10 or newer
- VS Code (optional but recommended)

## Run on Windows
Double-click `run.bat`, or open a terminal in this folder and run:

```bat
run.bat
```

Then open http://127.0.0.1:8000.

The first run creates `.venv` and installs pinned packages. Internet access is required for the initial package installation.

## Run tests
With the virtual environment activated:

```bat
.venv\Scripts\activate
python -m pytest -q
```

## Run the synthetic benchmark
With the virtual environment activated:

```bat
python benchmark.py
```

The benchmark processes generated sample transcript strings in memory and reports the measured time and throughput on the current machine. It is not a production-scale deployment benchmark.

## Project structure
- `app/main.py` — FastAPI endpoints and SQLite persistence
- `app/analyzer.py` — transparent safety rules and risk scoring
- `app/static/` — dashboard HTML, CSS and JavaScript
- `tests/` — automated tests
- `benchmark.py` — synthetic in-memory throughput test
- `SUBMISSION.md` — editable technical submission report

## Safety rules in this prototype
1. Possible credential/OTP disclosure requests
2. Abusive or threatening language
3. Absolute/guaranteed financial or service claims

The rules are intentionally small and explainable. They can miss context and can flag benign wording. Human review is required before treating an alert as a confirmed policy violation.
