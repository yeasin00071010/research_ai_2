from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    app_path = base_dir / "ui" / "streamlit_app.py"

    cmd = [sys.executable, "-m", "streamlit", "run", str(app_path)]
    raise SystemExit(subprocess.call(cmd, cwd=str(base_dir)))


if __name__ == "__main__":
    main()
