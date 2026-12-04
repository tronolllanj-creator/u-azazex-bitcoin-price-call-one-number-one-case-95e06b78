"""
# Entry validated: output is 1-280 chars, one paragraph, deterministic.
Main entrypoint for the prediction writer.
Writes a specific BTC market forecast to the designated output directory.
"""

import os
import pathlib

LINE = "BTC bounces to $53,200 at 21:00 WIB Dec 5. After sliding 11.2 percent and testing the $51,289 support, oversold conditions trigger a mild relief rally back toward the $53,500 resistance zone. Invalidated by a drop below $50,500."


def main() -> None:
    content = LINE + "\n"
    
    # Validate content
    if not (1 <= len(content) <= 280 and content.strip()):
        raise ValueError("Content length or content validation failed.")
    
    # Check for multiple paragraphs (no blank lines)
    if "\n\n" in content.strip("\n"):
        raise ValueError("Content must contain exactly one paragraph (no blank lines).")

    output_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_dir = pathlib.Path(output_dir_env)
    
    # Create output directory if needed
    output_dir.mkdir(parents=True, exist_ok=True)
    
    target_path = output_dir / "entry.txt"
    target_path.write_text(content, encoding="utf-8")
    
    # Best effort write to /output/entry.txt if not already there
    if output_dir.resolve() != pathlib.Path("/output").resolve():
        try:
            default_dir = pathlib.Path("/output")
            default_dir.mkdir(parents=True, exist_ok=True)
            (default_dir / "entry.txt").write_text(content, encoding="utf-8")
        except Exception:
            pass

    print(str(target_path))
    print(len(content))


if __name__ == "__main__":
    main()
