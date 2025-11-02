# MCP Keyword Search Server

Search for keywords in various file formats (text, PDF, DOCX, PPTX, XLSX) using MCP.

## Quick Start

### 1. Install Dependencies
```bash
uv pip install fastmcp pypdf python-docx python-pptx openpyxl
```

### 2. Run the Server
```bash
python main.py
```

Server will start at: `http://127.0.0.1:8000/mcp`

### 3. Test with MCP Inspector

Open a new terminal and run:
```bash
npx @modelcontextprotocol/inspector http://127.0.0.1:8000/mcp
```

The inspector will automatically open in your browser.

## How to Test

### Using MCP Inspector

1. **Start the server** (if not already running):
   ```bash
   python main.py
   ```

2. **Launch MCP Inspector** in another terminal:
   ```bash
   npx @modelcontextprotocol/inspector http://127.0.0.1:8000/mcp
   ```

3. **In the Inspector UI**:
   - Click on the `search_file` tool
   - Enter the **file path** (e.g., `test_sample.txt` or `/absolute/path/to/file.pdf`)
   - Enter a **keyword** to search for
   - Click "Run Tool"

### Example Test

Try searching the included sample file:
```
file_path: test_sample.txt
keyword: search
```

Expected result: Multiple matches with line numbers and context.

## Tool Parameters

- `file_path` (string): Path to the file to search
- `keyword` (string): Keyword to find in the file

## Supported File Types

- **Text files**: .txt, .py, .js, .java, .cpp, .c, .h, .cs, .html, .css, .md, .json, .xml, .yml, .yaml
- **PDF**: .pdf
- **Word**: .docx
- **PowerPoint**: .pptx
- **Excel**: .xlsx

## Example Response

```json
{
  "filename": "test_sample.txt",
  "file_path": "test_sample.txt",
  "file_size_bytes": 456,
  "keyword": "search",
  "total_matches": 3,
  "results": [
    {
      "line_number": 3,
      "line_content": "The keyword \"search\" appears multiple times...",
      "context": "...",
      "match_positions": [12]
    }
  ]
}
```
