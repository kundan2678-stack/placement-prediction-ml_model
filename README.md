# PlacementIQ

PlacementIQ is an AI-powered placement intelligence platform built around the existing placement-classification implementation.

## Repository Structure

- `placement_pipeline.py` — original training pipeline
- `predict_only.py` — original prediction utility
- `src.ipynb` — original notebook
- `college_student_placement_dataset.csv` — original dataset
- `backend/` — FastAPI application

## Backend Setup

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

API documentation is available at `http://localhost:8000/docs`.

## Database

PlacementIQ expects PostgreSQL. Configure `DATABASE_URL` in `.env` before starting the application.
