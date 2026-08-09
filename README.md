# 🤖 LLM-Powered File System Assistant

An intelligent, LLM-powered File System Assistant built to inspect, read, search, and manage files across multiple formats (`.txt`, `.docx`, `.pdf`) using OpenRouter / OpenAI Function Calling.

---

## 📁 Directory & File Structure

```text
Airtribe_LLM_Powered_File_Assistant_Project_1/
│
├── llm_file_assistant.py    # Main interactive CLI assistant with LLM loop
├── tool_registry.py         # OpenAI tool schemas & function dispatcher
├── fs_tools.py              # Core file system tools (read, list, write, search)
├── config.py                # Environment variables & OpenAI client configuration
├── requirements.txt         # Project Python dependencies
├── README.md                # Project documentation
│
├── resumes/                 # Sample documents used for testing & demonstration
│   ├── alice.docx           # Sample Word document resume
│   ├── emma.txt             # Sample plain text resume
│   └── john.pdf             # Sample PDF resume
│
├── summaries/               # Default output directory for generated summaries
├── tests/                   # Automated unit test suite
│   └── test_fs_tools.py     # Pytest test suite for core tools
└── output/                  # Additional output files
```

---

## ✨ Features & Functionalities

### 1. 💬 Interactive Continuous CLI Loop (`llm_file_assistant.py`)
- Runs a continuous interactive conversation loop powered by OpenAI / OpenRouter LLM.
- Keeps prompting for user input until the user types **`quit`** or **`exit`**.
- Automatically handles tool calls (function calling) and returns synthesized results to the user.

### 2. 🧰 Core File Tools (`fs_tools.py`)
- **`read_file(filepath)`**: Reads `.txt`, `.docx`, and `.pdf` files, extracting clean text content and metadata.
- **`list_files(directory, extension=None)`**: Lists directory contents with case-insensitive extension filtering (e.g., `.pdf`, `.txt`, `.docx`).
- **`write_file(filepath, content)`**: Writes text content to disk. **Automatically creates missing parent directories** and routes relative file paths into the **`summaries/`** directory.
- **`search_in_file(filepath, keyword)`**: Performs case-insensitive keyword search in `.txt`, `.docx`, or `.pdf` files, returning match counts and surrounding context.

### 3. 🛠️ Tool Registry & Function Calling (`tool_registry.py`)
- Maps LLM function calls directly to underlying Python implementations (`read_file`, `list_files`, `write_file`, `search_in_file`).
- Provides strict JSON Schema definitions for tool calling parameters.

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10+ installed

### 2. Setup Virtual Environment
```bash
# Clone the repository
git clone https://github.com/IonMors/Airtribe_LLM_Powered_File_Assistant_Project_1.git
cd Airtribe_LLM_Powered_File_Assistant_Project_1

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# Linux / macOS:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the project root directory with your API key:
```env
OPENROUTER_API_KEY=your_openrouter_api_key_here
MODEL=google/gemini-2.5-flash
BASE_URL=https://openrouter.ai/api/v1
```

---

## 💻 How to Use the LLM Assistant

Run the main CLI script:

```bash
python llm_file_assistant.py
```

### 💡 Example Interactive Session

```text
LLM File Assistant
==================================================
Type 'quit' or 'exit' to exit.

You: What resumes are available in the resumes folder?

[Tool Call] list_files
[Arguments] {"directory":"resumes"}
[Tool Result] [{'name': 'alice.docx', 'extension': '.docx', 'size_bytes': 10309}, ...]

Assistant:
The following resumes are available in the resumes folder:
1. alice.docx (Word Document)
2. emma.txt (Text Document)
3. john.pdf (PDF Document)

You: Read resumes/john.pdf and create a summary file named john_summary.txt.

[Tool Call] read_file
[Arguments] {"filepath":"resumes/john.pdf"}
[Tool Result] {'status': 'success', 'content': '...'}

[Tool Call] write_file
[Arguments] {"filepath":"summaries/john_summary.txt", "content":"..."}
[Tool Result] {'status': 'success', 'message': 'File written successfully', 'filepath': 'summaries\\john_summary.txt'}

Assistant:
I have read John's resume and created a summary saved to `summaries/john_summary.txt`.

You: Search resumes/emma.txt for Python

[Tool Call] search_in_file
[Arguments] {"filepath":"resumes/emma.txt","keyword":"Python"}
[Tool Result] {'status': 'success', 'match_count': 2, ...}

Assistant:
Found 2 occurrences of "Python" in emma.txt:
1. "Worked closely with engineering on Python-based analytics tools"
2. "Analyzed user behavior using SQL and basic Python scripts"

You: quit

Goodbye!
```

---

## 🐍 Programmatic Usage (`fs_tools.py`)

You can also use the core filesystem tools directly in Python scripts:

### 1. Read a Document (`.txt`, `.pdf`, `.docx`)
```python
from fs_tools import read_file

result = read_file("resumes/emma.txt")
print(result["status"])   # 'success'
print(result["content"])  # Extracted text content
```

### 2. List Files with Extension Filtering
```python
from fs_tools import list_files

# List all PDF files
pdf_files = list_files("resumes", extension=".pdf")
```

### 3. Write a Summary (Auto-routes to `summaries/`)
```python
from fs_tools import write_file

# Automatically saved in summaries/john_summary.txt
result = write_file(
    "john_summary.txt",
    "John is a Senior Software Engineer with expertise in Python and AWS."
)
```

### 4. Search Keyword inside a Document
```python
from fs_tools import search_in_file

result = search_in_file("resumes/emma.txt", "Python")
print(result["match_count"])  # 2
```

---

## 🧪 Running Automated Tests

Run the full Pytest test suite:

```bash
python -m pytest
```

All 16 unit tests verify:
- Reading `.txt`, `.docx`, and `.pdf` files.
- Error handling for missing files and unsupported extensions.
- Extension filtering in directory listing.
- Automatic creation of parent directories on file write.
- Case-insensitive keyword searching with surrounding text context.
