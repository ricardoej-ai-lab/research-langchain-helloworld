import os
from pathlib import Path
from dotenv import load_dotenv

def load_settings() -> None:
    load_dotenv()
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY is not set.")

def load_system_prompt(prompt_filename: str) -> str:
    """
    Load a system prompt from a versioned prompt file.

    Args:
        prompt_filename: File name under app/prompts (e.g., "hello_agent.system.txt").

    Returns:
        The prompt file content as a stripped string.

    Notes:
        - This function intentionally loads exactly one prompt file.
        - It does not merge prompts or apply templates.
    """
    if not prompt_filename or not prompt_filename.strip():
        raise ValueError("prompt_filename must be a non-empty string.")

    # Basic safety: prevent path traversal like "../../secrets.txt"
    if any(part in ("..", "", "~") for part in Path(prompt_filename).parts):
        raise ValueError("Invalid prompt_filename (potential path traversal).")

    base_dir = Path(__file__).resolve().parent.parent  # points to app/
    prompts_dir = base_dir / "prompts"
    prompt_path = (prompts_dir / prompt_filename).resolve()

    # Ensure the resolved path is still inside prompts_dir
    if prompts_dir.resolve() not in prompt_path.parents:
        raise ValueError("Invalid prompt_filename (outside prompts directory).")

    if not prompt_path.is_file():
        raise FileNotFoundError(f"System prompt file not found: {prompt_path}")

    content = prompt_path.read_text(encoding="utf-8").strip()
    if not content:
        raise RuntimeError(f"System prompt file is empty: {prompt_path}")

    return content