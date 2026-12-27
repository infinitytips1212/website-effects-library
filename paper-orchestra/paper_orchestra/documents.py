from pathlib import Path
from pypdf import PdfReader
from .models import Source

def extract_pdf(path: str | Path) -> Source:
    path=Path(path)
    reader=PdfReader(str(path))
    pages=[]
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    text="\n".join(pages).strip()
    if not text: raise ValueError(f"No extractable text found in {path.name}; it may be scanned. Use OCR first.")
    lines=[x.strip() for x in text.splitlines() if x.strip()]
    title=lines[0][:300] if lines else path.stem
    return Source(title=title, url=str(path.resolve()), provider="Local PDF", local_text=text)
