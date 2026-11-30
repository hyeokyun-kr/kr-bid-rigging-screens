"""Where data lives and where the API key comes from.

- Data folder: ``--data`` on the command line, else ``BIDSCREENS_DATA_DIR``, else ``./data``.
- API key: ``DATA_GO_KR_SERVICE_KEY`` from the environment, or from a ``.env`` file in the
  current folder (see ``.env.example``). Values already in the environment win.
"""
import os
from pathlib import Path


def load_dotenv(path=".env"):
    p = Path(path)
    if not p.is_file():
        return
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def data_dir(arg=None):
    return Path(arg or os.environ.get("BIDSCREENS_DATA_DIR") or "data")


def service_key():
    load_dotenv()
    key = os.environ.get("DATA_GO_KR_SERVICE_KEY", "").strip()
    if not key:
        raise SystemExit("DATA_GO_KR_SERVICE_KEY is not set. Copy .env.example to .env and fill it in, "
                         "or export the variable.")
    return key
