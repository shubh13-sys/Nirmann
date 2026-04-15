# AI-Powered Skill Intelligence Platform

Beginner-friendly full-stack project with:

- `frontend` (Next.js): Upload PDF resume and display parsed JSON
- `backend` (FastAPI): Parse PDF text, call OpenAI, return structured data

## Feature 1: Resume Upload + Parser

The API returns strict JSON:

```json
{
  "skills": ["Python", "React"],
  "education": ["B.Tech in Computer Science"],
  "experience": ["Frontend Developer Intern at XYZ"]
}
```

## Project Structure

```text
frontend/
backend/
```

## Prerequisites

- Node.js 18+ and npm
- Python 3.10+
- OpenAI API key

## Backend Setup (FastAPI)

1. Open terminal in `backend`
2. Create virtual environment:
   - Windows PowerShell: `python -m venv .venv`
3. Activate environment:
   - Windows PowerShell: `.venv\Scripts\Activate.ps1`
4. Install dependencies:
   - `pip install -r requirements.txt`
5. Create `.env` from sample:
   - `copy .env.example .env`
6. Run backend:
   - `uvicorn app.main:app --reload`
7. API docs:
   - [http://localhost:8000/docs](http://localhost:8000/docs)

## Frontend Setup (Next.js)

1. Open another terminal in `frontend`
2. Install dependencies:
   - `npm install`
3. Create `.env.local` from sample:
   - `copy .env.example .env.local`
4. Run frontend:
   - `npm run dev`
5. Open app:
   - [http://localhost:3000](http://localhost:3000)

## How It Works

1. User uploads PDF in frontend.
2. Frontend sends file to `POST /upload-resume`.
3. Backend extracts PDF text using `pypdf`.
4. Backend sends text to OpenAI with strict JSON prompt.
5. Backend validates response and returns:
   - `skills[]`
   - `education[]`
   - `experience[]`
6. Frontend shows formatted JSON response.

## Error Handling Included

- Missing file upload
- Wrong file type (non-PDF)
- Empty PDF
- Unreadable PDF
- Invalid or malformed AI output

## Future Features (Prepared, Not Implemented)

- Feature 2: Skill Gap Analysis
- Feature 3: Skill Score Calculation
- Feature 4: Career Roadmap Generator
- Feature 5: Job Matching System

Placeholders are ready in:
- `frontend/src/app/page.tsx`
- `backend/app/services/future_features.py`

## Troubleshooting

- `npm is not recognized`: install Node.js and reopen terminal.
- `ModuleNotFoundError`: ensure backend virtual env is active and run `pip install -r requirements.txt`.
- CORS errors: check `ALLOWED_ORIGINS` in `backend/.env`.
- OpenAI auth errors: verify `OPENAI_API_KEY` in `backend/.env`.
