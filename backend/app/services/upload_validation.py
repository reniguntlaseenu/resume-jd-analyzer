from pathlib import Path

from fastapi import HTTPException, UploadFile
from pypdf import PdfReader
from pypdf.errors import PdfReadError

MAX_PDF_SIZE = 10 * 1024 * 1024  # 10 MB
CHUNK_SIZE = 64 * 1024


async def save_and_validate_pdf(
    file: UploadFile,
    destination: Path,
) -> str:
    """Save a bounded PDF upload and return its extracted text."""
    if not file.filename or Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(status_code=400, detail="Please upload a PDF file.")

    total_size = 0
    header = b""
    created=False
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)

        with destination.open("xb") as output:
            created = True
            while True:
                chunk = await file.read(CHUNK_SIZE)
                if not chunk:
                    break

                total_size += len(chunk)
                if total_size > MAX_PDF_SIZE:
                    raise HTTPException(
                        status_code=413,
                        detail="PDF exceeds the 10 MB upload limit.",
                    )

                if len(header) < 1024:
                    header += chunk[: 1024 - len(header)]

                output.write(chunk)

        if b"%PDF-" not in header:
            raise HTTPException(
                status_code=400,
                detail="The uploaded file is not a valid PDF.",
            )

        reader = PdfReader(str(destination), strict=True)

        if reader.is_encrypted:
            raise HTTPException(
                status_code=400,
                detail="Password-protected PDFs are not supported.",
            )

        pages = []
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                pages.append(page_text)

        text = "\n".join(pages).strip()
        if not text:
            raise HTTPException(
                status_code=400,
                detail="No extractable text was found in the PDF.",
            )

        return text

    except HTTPException:
        if created:
            destination.unlink(missing_ok=True)
        raise
    except (PdfReadError, OSError, ValueError, KeyError) as exc:
        if created:
            destination.unlink(missing_ok=True)
        raise HTTPException(
            status_code=400,
            detail="The PDF is invalid, damaged, or could not be read.",
        ) from exc
    except Exception:
        if created:
            destination.unlink(missing_ok=True)
        raise
    finally:
        await file.close()
