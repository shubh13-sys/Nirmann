from fastapi import APIRouter, File, HTTPException, UploadFile, status

from app.schemas.resume import ResumeData
from app.services.ai_extractor import extract_resume_data_with_ai
from app.services.pdf_parser import extract_text_from_pdf

router = APIRouter()


@router.post("/upload-resume", response_model=ResumeData)
async def upload_resume(file: UploadFile = File(...)) -> ResumeData:
    """Accept a PDF resume and return structured skill intelligence JSON."""
    if not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please upload a PDF file.",
        )

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid file type. Only PDF files are allowed.",
        )

    file_bytes = await file.read()
    if not file_bytes:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Uploaded file is empty.",
        )

    try:
        resume_text = extract_text_from_pdf(file_bytes)
        return extract_resume_data_with_ai(resume_text)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Something went wrong while parsing the resume.",
        ) from exc
