from pathlib import Path
from typing import Dict
from datetime import datetime
import re

# pyrefly: ignore [missing-import]
from docx import Document
# pyrefly: ignore [missing-import]
from pypdf import PdfReader

def read_file(filepath: str) -> Dict:
    """
    Read a TXT, PDF, or DOCX file and return
    its extracted text along with metadata.

    Args:
        filepath: Path to the file.

    Returns:
        Dictionary containing status, content,
        and file metadata.
    """

    path = Path(filepath)

    # -------------------------
    # Validate file
    # -------------------------

    if not path.exists():
        return {
            "status": "error",
            "message": f"File not found: {filepath}"
        }

    if not path.is_file():
        return {
            "status": "error",
            "message": f"Path is not a file: {filepath}"
        }

    # -------------------------
    # Detect extension
    # -------------------------

    extension = path.suffix.lower()

    # -------------------------
    # Extract content
    # -------------------------

    try:

        if extension == ".txt":

            content = path.read_text(
                encoding="utf-8"
            )

        elif extension == ".docx":

            doc = Document(path)

            content = "\n".join(
                paragraph.text
                for paragraph in doc.paragraphs
            )

        elif extension == ".pdf":

            reader = PdfReader(path)

            content = "\n".join(
                page.extract_text() or "" # some pdf page mau not contain extractable text so using 'or ""' to avoid error
                for page in reader.pages
            )

        else:

            return {
                "status": "error",
                "message": (
                    f"Unsupported file type: {extension}"
                )
            }

    except Exception as exc:

        return {
            "status": "error",
            "message": f"Failed to read file: {str(exc)}"
        }

    # -------------------------
    # Metadata
    # -------------------------

    file_stats = path.stat()

    metadata = {
        "filename": path.name,
        "extension": extension,
        "size_bytes": file_stats.st_size,
        "last_modified": datetime.fromtimestamp(
            file_stats.st_mtime
        ).isoformat(),
    }

    # -------------------------
    # Final response
    # -------------------------

    return {
        "status": "success",
        "metadata": metadata,
        "content": content,
    }


def list_files(directory: str, extension: str = None) -> list:
    """
    List files in a directory with optional extension filtering.

    Args:
        directory: Directory to search.
        extension: Optional file extension such as '.pdf'.

    Returns:
        List of dictionaries containing file metadata.
    """

    path = Path(directory)

    # -------------------------
    # Validate directory
    # -------------------------

    if not path.exists():
        return []

    if not path.is_dir():
        return []

    # -------------------------
    # Normalize extension
    # -------------------------

    if extension:
        extension = extension.lower()

        if not extension.startswith("."):
            extension = "." + extension

    files = []

    # -------------------------
    # Iterate directory
    # -------------------------

    for item in path.iterdir():

        # Ignore directories
        if not item.is_file():
            continue

        # Apply extension filter
        if extension and item.suffix.lower() != extension:
            continue

        # -------------------------
        # File metadata
        # -------------------------

        stats = item.stat()

        files.append({
            "name": item.name,
            "extension": item.suffix.lower(),
            "size_bytes": stats.st_size,
            "modified": datetime.fromtimestamp(
                stats.st_mtime
            ).isoformat()
        })

    return files


def write_file(filepath: str, content: str) -> dict:
    """
    Write text content to a file.

    Creates parent directories if they do not exist.
    Relative file paths are automatically saved inside the 'summaries' folder.

    Args:
        filepath: Destination file path.
        content: Text content to write.

    Returns:
        Dictionary containing success/error status and metadata.
    """

    path = Path(filepath)

    # -------------------------
    # Route relative paths to summaries folder
    # -------------------------
    if not path.is_absolute() and "summaries" not in path.parts:
        path = Path("summaries") / path.name

    try:
        # -------------------------
        # Create parent directories
        # -------------------------

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # -------------------------
        # Write content
        # -------------------------

        path.write_text(
            content,
            encoding="utf-8"
        )

        # -------------------------
        # Get file metadata
        # -------------------------

        stats = path.stat()

        return {
            "status": "success",
            "message": "File written successfully",
            "filepath": str(path),
            "size_bytes": stats.st_size
        }

    except Exception as exc:

        return {
            "status": "error",
            "message": f"Failed to write file: {str(exc)}",
            "filepath": str(path)
        }

def search_in_file(filepath: str, keyword: str) -> dict:
    """
    Search for a keyword in a TXT, PDF, or DOCX file.

    The search is case-insensitive and returns
    surrounding text as context for every match.

    Args:
        filepath: Path to the file.
        keyword: Keyword or phrase to search for.

    Returns:
        Dictionary containing search results and context.
    """

    # -------------------------
    # Validate keyword
    # -------------------------

    if not keyword or not keyword.strip():
        return {
            "status": "error",
            "message": "Keyword cannot be empty"
        }

    # -------------------------
    # Read file
    # -------------------------

    file_result = read_file(filepath)

    if file_result.get("status") != "success":
        return file_result

    content = file_result.get("content", "")

    # -------------------------
    # Search configuration
    # -------------------------

    context_chars = 50

    pattern = re.escape(keyword)

    matches = re.finditer(
        pattern,
        content,
        re.IGNORECASE
    )

    results = []

    # -------------------------
    # Extract matches
    # -------------------------

    for match in matches:

        start = max(
            0,
            match.start() - context_chars
        )

        end = min(
            len(content),
            match.end() + context_chars
        )

        context = content[start:end]

        results.append({
            "match": match.group(),
            "context": context.strip()
        })

    # -------------------------
    # Final response
    # -------------------------

    return {
        "status": "success",
        "filepath": filepath,
        "keyword": keyword,
        "match_count": len(results),
        "matches": results
    }