import os
import tempfile

from unstructured.chunking.title import chunk_by_title
from unstructured.partition.auto import partition


# Supported MIME types mapped to extensions for response
EXTENSION_MAP = {
    "application/pdf": "pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": "docx",
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": "xlsx",
    "text/plain": "txt",
    "text/html": "html",
    "message/rfc822": "eml",
}

# Content-type detection from filename extension
EXTENSION_CONTENT_TYPES = {
    ".pdf": "application/pdf",
    ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ".doc": "application/msword",
    ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    ".xls": "application/vnd.ms-excel",
    ".txt": "text/plain",
    ".html": "text/html",
    ".htm": "text/html",
    ".csv": "text/csv",
    ".md": "text/markdown",
    ".eml": "message/rfc822",
}


def get_doc_type(filename: str) -> str:
    """Extract document type from filename extension."""
    _, ext = os.path.splitext(filename)
    return ext.lstrip(".").lower() or "unknown"


def _fallback_pypdf_chunk(file_path: str) -> list[dict]:
    """Resilient fallback PDF reader using pypdf."""
    try:
        import pypdf
        reader = pypdf.PdfReader(file_path)
        full_text = []
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text and page_text.strip():
                full_text.append(page_text.strip())
        combined = "\n\n".join(full_text)
        if not combined.strip():
            return []

        chunk_size = 1200
        paragraphs = combined.split("\n\n")
        chunks = []
        current_chunk = []
        current_len = 0

        for para in paragraphs:
            if current_len + len(para) > chunk_size and current_chunk:
                chunks.append("\n\n".join(current_chunk))
                current_chunk = [para]
                current_len = len(para)
            else:
                current_chunk.append(para)
                current_len += len(para)

        if current_chunk:
            chunks.append("\n\n".join(current_chunk))

        return [
            {"text": c.strip(), "chunk_index": i}
            for i, c in enumerate(chunks)
            if c.strip()
        ]
    except Exception:
        return []


def parse_and_chunk(file_content: bytes, filename: str) -> list[dict]:
    """Parse a file and return semantic chunks.

    Writes the file to a temp location, partitions with unstructured,
    then chunks by title for RAG-ready output. Includes pypdf fallback for PDFs.
    """
    suffix = os.path.splitext(filename)[1]

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(file_content)
        tmp_path = tmp.name

    try:
        try:
            elements = partition(filename=tmp_path, strategy="auto")
            chunks = chunk_by_title(
                elements,
                max_characters=1500,
                new_after_n_chars=1000,
                combine_text_under_n_chars=500,
                include_orig_elements=False,
                isolate_table=True,
            )
            result = [
                {"text": chunk.text, "chunk_index": i}
                for i, chunk in enumerate(chunks)
                if chunk.text and chunk.text.strip()
            ]
            if result:
                return result
        except Exception:
            pass

        if suffix.lower() == ".pdf":
            fallback_res = _fallback_pypdf_chunk(tmp_path)
            if fallback_res:
                return fallback_res

        return []
    finally:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
