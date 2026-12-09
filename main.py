"""Late Again entry: one excuse for arriving late, said out loud.

Beats: an apology up front, a boss's exact jacket followed in a rush, the
wrong building, and four polite minutes inside a stranger's standup. The
punch lands last; the listener completes why he stayed.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late, I followed my boss's exact jacket into the wrong "
    "building and sat through four minutes of a stranger's standup."
)


def entry_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    target = entry_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(EXCUSE, encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        pass
    print(EXCUSE)


if __name__ == "__main__":
    main()
