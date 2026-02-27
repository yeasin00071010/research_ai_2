from __future__ import annotations
import requests

def download_pdf(url: str, timeout_sec: int, user_agent: str) -> bytes:
    headers = {"User-Agent": user_agent}
    r = requests.get(url, headers=headers, timeout=timeout_sec)
    r.raise_for_status()
    return r.content
