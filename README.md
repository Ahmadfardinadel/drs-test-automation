# Disaster Response Coordination – Robust Test Automation Framework (Python/FastAPI)

This repo demonstrates a **robust test automation framework** for a mini disaster-response coordination API.
It includes **unit**, **integration**, and **system (smoke)** tests, **coverage gates**, **test suite tagging**,
**parallel execution**, and a **GitHub Actions** workflow that runs on PRs and `main`.

## Quick Start
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000   # Swagger: http://127.0.0.1:8000/docs
```


# Trigger CI again
