import os
import re
from typing import List, Dict, Any

from fastmcp import FastMCP

# ---------- Extraction libraries ----------
from pypdf import PdfReader
from docx import Document as DocxDocument
from pptx import Presentation
from openpyxl import load_workbook

# ---------- Supported extensions ----------
TEXT_EXTS = {
    ".txt", ".py", ".js", ".java", ".cpp", ".c", ".h", ".cs",
    ".html", ".htm", ".css", ".md", ".json", ".xml", ".yml", ".yaml"
}
PDF_EXT  = ".pdf"
DOCX_EXT = ".docx"
PPTX_EXT = ".pptx"
XLSX_EXT = ".xlsx"

# ---------- Helper extractors ----------
def _read_text(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def _extract_pdf(path: str) -> str:
    reader = PdfReader(path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)

def _extract_docx(path: str) -> str:
    doc = DocxDocument(path)
    return "\n".join(p.text for p in doc.paragraphs if p.text)

def _extract_pptx(path: str) -> str:
    prs = Presentation(path)
    lines = []
    for slide in prs.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text") and shape.text.strip():
                lines.append(shape.text)
    return "\n".join(lines)

def _extract_xlsx(path: str) -> str:
    wb = load_workbook(path, read_only=True, data_only=True)
    lines = []
    for ws in wb.worksheets:
        for row in ws.iter_rows(values_only=True):
            row_str = "\t".join(str(cell) if cell is not None else "" for cell in row)
            if row_str.strip():
                lines.append(row_str)
    return "\n".join(lines)

def extract_text(file_path: str, ext: str) -> str:
    ext = ext.lower()
    if ext in TEXT_EXTS:   return _read_text(file_path)
    if ext == PDF_EXT:     return _extract_pdf(file_path)
    if ext == DOCX_EXT:    return _extract_docx(file_path)
    if ext == PPTX_EXT:    return _extract_pptx(file_path)
    if ext == XLSX_EXT:    return _extract_xlsx(file_path)
    raise ValueError(f"Unsupported file type: {ext}")

def search_keyword(text: str, keyword: str, context_lines: int = 2) -> List[Dict[str, Any]]:
    if not keyword.strip():
        raise ValueError("Keyword cannot be empty")

    lines = text.splitlines()
    keyword_lc = keyword.lower()
    matches = []

    for i, line in enumerate(lines):
        if keyword_lc in line.lower():
            start = max(0, i - context_lines)
            end = min(len(lines), i + context_lines + 1)
            context = "\n".join(lines[start:end])

            positions = [m.start() for m in re.finditer(re.escape(keyword), line, re.IGNORECASE)]

            matches.append({
                "line_number": i + 1,
                "line_content": line,
                "context": context,
                "match_positions": positions
            })
    return matches

mcp = FastMCP(name="MCP Keyword Search Server", version="1.0")

@mcp.tool()
def search_file(
    file_path: str,
    keyword: str
) -> Dict[str, Any]:
 
    # Check if file exists
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    filename = os.path.basename(file_path)
    suffix = os.path.splitext(file_path)[1]
    file_size = os.path.getsize(file_path)

    full_text = extract_text(file_path, suffix)
    if not full_text.strip():
        raise ValueError("No extractable text found in the file")

    results = search_keyword(full_text, keyword)

    return {
        "filename": filename,
        "file_path": file_path,
        "file_size_bytes": file_size,
        "keyword": keyword,
        "total_matches": len(results),
        "results": results
    }

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
