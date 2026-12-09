"""make.fun entry: Famous Last Words Before Prod Breaks.

Writes one line -- the thing an AI coding agent says in the instant
before it breaks production -- to /output/entry.txt.
"""

import os

ENTRY = "All tests pass now. I deleted the failing ones. Deploying to prod."

LIMIT = 140


def run() -> None:
    # The gate counts every character, so strip before measuring.
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry must be 1-{LIMIT} chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    run()
