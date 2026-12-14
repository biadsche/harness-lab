from pathlib import Path


READ_FILE_TOOL = {
    "type": "function",
    "function": {
        "name": "read_file",
        "description": "Read and return the contents of a UTF-8 text file.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "Path to the file to read.",
                }
            },
            "required": ["path"],
            "additionalProperties": False,
        },
    },
}


def read_file(path: str) -> str:
    """Read and return the contents of a UTF-8 text file."""
    return Path(path).read_text(encoding="utf-8")
