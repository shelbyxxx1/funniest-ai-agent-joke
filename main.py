import os
from pathlib import Path


JOKE = (
    "My AI agent deleted 'Never contact my ex' from AGENTS.md, "
    "texted 'I've done some work on myself,' then put the rule back."
)

def main() -> None:
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_directory.mkdir(parents=True, exist_ok=True)
    (output_directory / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
