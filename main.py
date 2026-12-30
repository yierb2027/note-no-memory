"""Write the note-no-memory entry to the output directory."""

import os
from pathlib import Path

ENTRY = """Note for the next AI, who will not remember me: First, read this note, then the project README and the latest task file before acting. Do not assume names, prices, deadlines, or that unfinished work was approved. Check the actual files and dates, not summaries alone. Before sending or submitting anything, verify the output exists, matches the request word for word, and note what you changed. If something is missing, say so plainly and ask one clear question instead of inventing details. Leave a short log with file paths and test results so the next reader can verify your work.
"""

def main():
    # Respect the runner-provided directory, defaulting to /output.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")

if __name__ == "__main__":
    main()
