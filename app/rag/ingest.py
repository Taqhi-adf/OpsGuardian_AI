"""Load Markdown, TXT, PDF and DOCX runbooks, then split into overlapping chunks."""
from pathlib import Path
from pypdf import PdfReader
from docx import Document
from app.core.database import replace_knowledge

def read_file(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix in {".md", ".txt", ".log", ".csv"}:
        return path.read_text(encoding="utf-8", errors="ignore")
    if suffix == ".pdf":
        return "\n".join(page.extract_text() or "" for page in PdfReader(str(path)).pages)
    if suffix == ".docx":
        return "\n".join(p.text for p in Document(str(path)).paragraphs)
    return ""

def chunk_text(text: str, size: int = 700, overlap: int = 100):
    words = text.split()
    chunks, start = [], 0
    while start < len(words):
        part = words[start:start + size]
        if part:
            chunks.append(" ".join(part))
        start += max(1, size - overlap)
    return chunks

def ingest_folder(folder: str):
    rows = []
    for path in Path(folder).rglob("*"):
        if path.is_file() and path.suffix.lower() in {".md", ".txt", ".log", ".csv", ".pdf", ".docx"}:
            content = read_file(path)
            rows.extend((str(path), c) for c in chunk_text(content) if c.strip())
    replace_knowledge(rows)
    return len(rows)
