"""A 3 PM text from a mug that was on the call too."""

import os
from pathlib import Path

TEXT = (
    "Your mug here, empty since noon. It's 3 PM and you just ended a client call "
    'with "love you." Get us a refill. He said it back.'
)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
