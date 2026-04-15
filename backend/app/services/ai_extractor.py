import json

from openai import OpenAI
from pydantic import ValidationError

from app.config.settings import settings
from app.schemas.resume import ResumeData

EXTRACTION_PROMPT = """
You are an expert resume parser.
Extract information from the resume text into STRICT JSON with this exact shape:
{
  "skills": [],
  "education": [],
  "experience": []
}

Rules:
- Return only valid JSON, no markdown.
- Keep items short and clean.
- Remove duplicates.
- If data is missing, return an empty list.
"""


def extract_resume_data_with_ai(resume_text: str) -> ResumeData:
    """Call OpenAI and coerce response into the ResumeData schema."""
    client = OpenAI(api_key=settings.openai_api_key)

    response = client.responses.create(
        model=settings.openai_model,
        input=[
            {"role": "system", "content": EXTRACTION_PROMPT},
            {"role": "user", "content": resume_text},
        ],
        temperature=0,
    )

    raw_output = (response.output_text or "").strip()
    if not raw_output:
        raise ValueError("AI returned an empty response.")

    try:
        parsed = json.loads(raw_output)
    except json.JSONDecodeError as exc:
        raise ValueError("AI returned invalid JSON output.") from exc

    try:
        return ResumeData(**parsed)
    except ValidationError as exc:
        raise ValueError("AI output did not match required format.") from exc
