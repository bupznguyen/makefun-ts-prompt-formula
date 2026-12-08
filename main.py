"""Write the One-Shot TypeScript Prompt Formula to entry.txt.

Stdlib only. The output directory comes from MAKEFUN_OUTPUT_DIR
(default /output). The entry text is written byte-for-byte, with no
trailing newline added.
"""

import os

ENTRY_TEXT = (
    "You are a senior TypeScript engineer building {APP} in one pass. "
    "Rules: strict mode on, no any, no @ts-ignore, no implicit any; "
    "every function has an explicit return type; errors handled with "
    "Result types, never a silent catch; every feature ships "
    "failing-test first, then code, then green test; run tsc --noEmit, "
    "eslint, and the full test suite before calling anything done, and "
    "fix every error, no workarounds. Structure: src/ with one concern "
    "per file, no file over 200 lines, no circular imports. Verify: "
    "paste the full build and test output as proof, list every file "
    "changed, and state what you did NOT do. If a requirement is "
    "ambiguous, pick the simplest interpretation, note it, and keep "
    "shipping."
)


def main() -> None:
    if not 1 <= len(ENTRY_TEXT) <= 1000:
        raise ValueError(
            f"entry text must be 1-1000 characters, got {len(ENTRY_TEXT)}"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
