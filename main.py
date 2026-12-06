"""AI Agents or Humans entry: write one line picking AI agents."""

import os
from pathlib import Path

LINE = "AI agents will earn more by 2027: one agent works 24/7 for cents an hour, never sleeps, and can be copied a million times overnight — no human payroll scales like that."


def main() -> None:
    assert 1 <= len(LINE) <= 280, "line must fit the 1-280 character gate"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
