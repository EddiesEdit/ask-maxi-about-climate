
from pathlib import Path
from typing import List

from langchain_core.documents import Document
from pypdf import PdfReader


def read_pdf_text(pdf_path: str | Path) -> str:
    """Read and return the text content of a PDF file."""

    path_obj = Path(pdf_path)

    if not path_obj.exists():
        raise FileNotFoundError(f"File not found: {path_obj}")

    if not path_obj.is_file():
        raise ValueError(f"Path is not a file: {path_obj}")

    reader = PdfReader(str(path_obj))

    text_parts = [
        page.extract_text() or ""
        for page in reader.pages
    ]

    return "\n".join(text_parts)


def read_multiple_pdfs(
    pdfpaths: List[str | Path]
) -> List[Document]:
    """Read multiple PDFs and return LangChain Documents."""

    docs: List[Document] = []

    for path in pdfpaths:
        path_obj = Path(path)

        text = read_pdf_text(path_obj)

        docs.append(
            Document(
                page_content=text,
                metadata={"source": str(path_obj)}
            )
        )

    return docs
