#!/usr/bin/env python3
"""Write a three-step burnt-rice rescue to /output/entry.txt.

Standard library only, offline and deterministic. The output directory
defaults to /output and can be overridden with MAKEFUN_OUTPUT_DIR for
local testing.
"""

import os
import stat

# Exactly three steps: vent, lift the clean top layer, deodorise.
ENTRY = (
    "1. Off the heat now, lid off to vent smoke; never stir or scrape. "
    "2. Spoon the top rice shallowly into a clean bowl, stopping an inch "
    "above the scorched layer and leaving the bottom behind. "
    "3. Cover with a clean damp towel 5 minutes to draw off burnt smell, "
    "then fluff gently."
)


def main() -> None:
    # MAKEFUN_OUTPUT_DIR lets the grader (and local tests) redirect output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
