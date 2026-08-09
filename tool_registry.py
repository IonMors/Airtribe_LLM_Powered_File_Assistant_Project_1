from fs_tools import (
    read_file,
    list_files,
    write_file,
    search_in_file,
)

import json


TOOL_FUNCTIONS = {
    "read_file": read_file,
    "list_files": list_files,
    "write_file": write_file,
    "search_in_file": search_in_file,
}

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": (
                "Read a PDF, TXT, or DOCX file and "
                "extract its text and metadata."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {
                        "type": "string",
                        "description": (
                            "Path to the file to read."
                        ),
                    }
                },
                "required": ["filepath"],
            },
        },
    },

    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": (
                "List files in a directory. "
                "Optionally filter by file extension."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "directory": {
                        "type": "string",
                        "description": (
                            "Directory containing the files."
                        ),
                    },
                    "extension": {
                        "type": "string",
                        "description": (
                            "Optional extension such as "
                            ".pdf or .txt."
                        ),
                    },
                },
                "required": ["directory"],
            },
        },
    },

    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": (
                "Write text content to a file. "
                "Creates parent directories if needed. "
                "All created summary files must be stored in the 'summaries' directory."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {
                        "type": "string",
                        "description": (
                            "Destination file path (e.g., summaries/john_summary.txt)."
                        ),
                    },
                    "content": {
                        "type": "string",
                        "description": (
                            "Text content to write."
                        ),
                    },
                },
                "required": [
                    "filepath",
                    "content",
                ],
            },
        },
    },

    {
        "type": "function",
        "function": {
            "name": "search_in_file",
            "description": (
                "Search for a keyword in a PDF, TXT, "
                "or DOCX file. Search is case-insensitive "
                "and returns matching context."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "filepath": {
                        "type": "string",
                        "description": (
                            "Path to the file to search."
                        ),
                    },
                    "keyword": {
                        "type": "string",
                        "description": (
                            "Keyword or phrase to search for."
                        ),
                    },
                },
                "required": [
                    "filepath",
                    "keyword",
                ],
            },
        },
    },
]

def execute_tool(tool_name: str, arguments: str) -> dict:
    """
    Execute a registered tool using JSON arguments.
    """

    try:
        args = json.loads(arguments)

        if tool_name not in TOOL_FUNCTIONS:
            return {
                "status": "error",
                "message": f"Unknown tool: {tool_name}",
            }

        function = TOOL_FUNCTIONS[tool_name]

        result = function(**args)

        return result

    except json.JSONDecodeError as exc:
        return {
            "status": "error",
            "message": f"Invalid tool arguments: {str(exc)}",
        }

    except Exception as exc:
        return {
            "status": "error",
            "message": f"Tool execution failed: {str(exc)}",
        }