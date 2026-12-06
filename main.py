"""Export the exact dice-histogram one-liner as UTF-8 without a newline.
Validate the saved bytes and print their SHA-256 for reproducible checks.
"""

import hashlib
import os
from pathlib import Path
import tempfile

LINE = "base=100000; packed=sum(base**face for face in range(1,7))**6; counts=[packed//base**s%base for s in range(6,37)]; print('\\n'.join(f'{s:2}: {n:4} '+ '█'*(n*50//max(counts)) for s,n in enumerate(counts,6)))"
CHAR_LIMIT = 500


def _resolve_output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        directory = Path(configured)
        directory.mkdir(parents=True, exist_ok=True)
        return directory
    try:
        directory = Path("out")
        directory.mkdir(parents=True, exist_ok=True)
        if not os.access(directory, os.W_OK | os.X_OK):
            raise PermissionError("Default output directory is not writable")
        return directory
    except OSError:
        return Path(tempfile.mkdtemp(prefix="makefun-python-"))


def validate(path):
    content = path.read_bytes()
    text = content.decode("utf-8")
    assert content == LINE.encode("utf-8")
    assert 1 <= len(text) <= CHAR_LIMIT
    assert "\n" not in text and "\r" not in text
    assert not content.endswith(b"\n")
    assert text == text.strip()


def main():
    path = _resolve_output_dir() / "entry.txt"
    path.write_bytes(LINE.encode("utf-8"))
    validate(path)
    print(hashlib.sha256(LINE.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
