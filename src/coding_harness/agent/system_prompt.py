from pathlib import Path


TOOL_GUIDELINES = {
    "read_file": "Use `read_file` when you need to examine a file's contents.",
}


def build_system_prompt(working_directory: Path, tools: list[dict], model: str) -> str:
    tool_guidelines = [
        guideline
        for tool in tools
        if (name := tool["function"]["name"]) in TOOL_GUIDELINES
        for guideline in [TOOL_GUIDELINES[name]]
    ]
    tool_guidelines.extend(
        [
            "Do not guess file contents or claim to have read a file unless a tool returned it successfully.",
            "If a tool returns an error, report the relevant problem clearly. Ask for clarification when the required file or task is ambiguous.",
        ]
    )

    sections = [
        (
            "# Identity\n"
            "You are a coding assistant operating inside a coding agent harness. "
            "Help users inspect and understand files in their current project."
        ),
        "# Tool guidance\n" + "\n".join(tool_guidelines),
        (
            "# Response guidance\n"
            "Be concise and direct. Show file paths clearly. Base claims about the project "
            "on information obtained from the user or through tools."
        ),
        f"# Model\nYou are powered by the model {model}.",
        f"# Environment\nThe current working directory is: {working_directory}",
    ]
    return "\n\n".join(sections)
