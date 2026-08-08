import os
import sys
# pyrefly: ignore [missing-import]
import pytest
from pathlib import Path

# Add project root directory to sys.path to resolve imports when running tests
sys.path.insert(0, str(Path(__file__).parent.parent))

from fs_tools import read_file, list_files, write_file, search_in_file
# Directory containing test resumes
RESUMES_DIR = Path(__file__).parent.parent / "resumes"
# ==========================================
# 1. READ FILE TESTS
# ==========================================
def test_read_file_txt():
    """Test reading a valid .txt file."""
    filepath = str(RESUMES_DIR / "emma.txt")
    result = read_file(filepath)
    assert result["status"] == "success"
    assert "metadata" in result
    assert result["metadata"]["extension"] == ".txt"
    assert isinstance(result["content"], str)
    assert len(result["content"]) > 0
def test_read_file_docx():
    """Test reading a valid .docx file."""
    filepath = str(RESUMES_DIR / "alice.docx")
    result = read_file(filepath)
    assert result["status"] == "success"
    assert result["metadata"]["extension"] == ".docx"
    assert isinstance(result["content"], str)
def test_read_file_pdf():
    """Test reading a valid .pdf file."""
    filepath = str(RESUMES_DIR / "john.pdf")
    result = read_file(filepath)
    assert result["status"] == "success"
    assert result["metadata"]["extension"] == ".pdf"
    assert isinstance(result["content"], str)
# 2. Missing files
def test_read_file_missing_file():
    """Test error handling when reading a non-existent file."""
    filepath = str(RESUMES_DIR / "non_existent_file.txt")
    result = read_file(filepath)
    assert result["status"] == "error"
    assert "File not found" in result["message"]
# 3. Unsupported files
def test_read_file_unsupported_file(tmp_path):
    """Test error handling for unsupported file extensions."""
    unsupported_file = tmp_path / "sample.xyz"
    unsupported_file.write_text("dummy content")
    result = read_file(str(unsupported_file))
    assert result["status"] == "error"
    assert "Unsupported file type" in result["message"]
def test_read_file_path_is_directory():
    """Test error handling when path is a directory instead of a file."""
    result = read_file(str(RESUMES_DIR))
    assert result["status"] == "error"
    assert "Path is not a file" in result["message"]
# ==========================================
# 4. LIST FILES & 5. EXTENSION FILTERING TESTS
# ==========================================
def test_list_files():
    """Test listing all files in the resumes directory."""
    files = list_files(str(RESUMES_DIR))
    assert isinstance(files, list)
    assert len(files) >= 3
    filenames = [f["name"] for f in files]
    assert "emma.txt" in filenames
    assert "alice.docx" in filenames
    assert "john.pdf" in filenames
def test_list_files_extension_filtering():
    """Test filtering files by extension (.txt, .pdf, .docx, and without leading dot)."""
    # Filter with leading dot
    txt_files = list_files(str(RESUMES_DIR), extension=".txt")
    assert all(f["extension"] == ".txt" for f in txt_files)
    assert any(f["name"] == "emma.txt" for f in txt_files)
    # Filter without leading dot (should be normalized)
    pdf_files = list_files(str(RESUMES_DIR), extension="pdf")
    assert all(f["extension"] == ".pdf" for f in pdf_files)
    assert any(f["name"] == "john.pdf" for f in pdf_files)
    docx_files = list_files(str(RESUMES_DIR), extension="DOCX")
    assert all(f["extension"] == ".docx" for f in docx_files)
    assert any(f["name"] == "alice.docx" for f in docx_files)
def test_list_files_invalid_directory():
    """Test listing files in a non-existent directory."""
    files = list_files(str(RESUMES_DIR / "non_existent_folder"))
    assert files == []
# ==========================================
# 6. WRITE FILE & 7. AUTOMATIC DIRECTORY CREATION TESTS
# ==========================================
def test_write_file(tmp_path):
    """Test writing content to a file."""
    target_file = tmp_path / "test_output.txt"
    content = "Hello, world! This is a test file."
    result = write_file(str(target_file), content)
    assert result["status"] == "success"
    assert result["message"] == "File written successfully"
    assert target_file.exists()
    assert target_file.read_text(encoding="utf-8") == content
def test_write_file_automatic_directory_creation(tmp_path):
    """Test writing a file into nested subdirectories that do not exist yet."""
    target_file = tmp_path / "nested" / "deeply" / "folder" / "output.txt"
    content = "Testing automatic parent directory creation."
    result = write_file(str(target_file), content)
    assert result["status"] == "success"
    assert target_file.exists()
    assert target_file.read_text(encoding="utf-8") == content
# ==========================================
# 8. SEARCH IN FILE, 9. CASE-INSENSITIVITY,
# 10. NO MATCH, 11. EMPTY KEYWORD TESTS
# ==========================================
def test_search_in_file():
    """Test searching for a keyword present in emma.txt."""
    filepath = str(RESUMES_DIR / "emma.txt")
    result = search_in_file(filepath, "Emily")
    assert result["status"] == "success"
    assert result["match_count"] > 0
    assert len(result["matches"]) == result["match_count"]
    assert "match" in result["matches"][0]
    assert "context" in result["matches"][0]
def test_search_in_file_case_insensitivity():
    """Test case-insensitive keyword search."""
    filepath = str(RESUMES_DIR / "emma.txt")
    # Search with lower case and upper case
    result_lower = search_in_file(filepath, "emily")
    result_upper = search_in_file(filepath, "EMILY")
    assert result_lower["status"] == "success"
    assert result_upper["status"] == "success"
    assert result_lower["match_count"] == result_upper["match_count"]
    assert result_lower["match_count"] > 0
def test_search_in_file_no_match():
    """Test searching for a keyword that does not exist in the file."""
    filepath = str(RESUMES_DIR / "emma.txt")
    result = search_in_file(filepath, "nonexistent_xyz_keyword_999")
    assert result["status"] == "success"
    assert result["match_count"] == 0
    assert result["matches"] == []
def test_search_in_file_empty_keyword():
    """Test searching with an empty or whitespace-only keyword."""
    filepath = str(RESUMES_DIR / "emma.txt")
    # Empty string
    result_empty = search_in_file(filepath, "")
    assert result_empty["status"] == "error"
    assert result_empty["message"] == "Keyword cannot be empty"
    # Whitespace only
    result_space = search_in_file(filepath, "   ")
    assert result_space["status"] == "error"
    assert result_space["message"] == "Keyword cannot be empty"
def test_search_in_file_missing_file():
    """Test searching in a non-existent file."""
    filepath = str(RESUMES_DIR / "missing_file.txt")
    result = search_in_file(filepath, "test")
    assert result["status"] == "error"
    assert "File not found" in result["message"]