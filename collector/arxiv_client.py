from __future__ import annotations
from typing import Any, Dict, List
import time
import requests
import xml.etree.ElementTree as ET


ARXIV_API = "https://export.arxiv.org/api/query"


def fetch_arxiv(
    query: str,
    max_results: int,
    timeout_sec: int,
    user_agent: str,
    retries: int = 3,
    backoff_sec: float = 2.0,
) -> List[Dict[str, Any]]:

    params = {
        "search_query": query,
        "start": 0,
        "max_results": max_results,
        "sortBy": "submittedDate",
        "sortOrder": "descending",
    }

    headers = {"User-Agent": user_agent}

    last_error: Exception | None = None

    for attempt in range(1, retries + 1):
        try:
            r = requests.get(
                ARXIV_API,
                params=params,
                headers=headers,
                timeout=timeout_sec,
            )
            r.raise_for_status()
            return _parse_arxiv_xml(r.text)

        except requests.exceptions.ReadTimeout as e:
            last_error = e
            time.sleep(backoff_sec * attempt)

        except requests.exceptions.RequestException as e:
            # Other network errors, do not retry too aggressively
            last_error = e
            break

    # Fail gracefully: return empty list, not crash the app
    return []


def _parse_arxiv_xml(xml_text: str) -> List[Dict[str, Any]]:
    root = ET.fromstring(xml_text)
    ns = {"a": "http://www.w3.org/2005/Atom"}

    out: List[Dict[str, Any]] = []

    for entry in root.findall("a:entry", ns):
        arxiv_id = entry.findtext("a:id", default="", namespaces=ns).strip()
        title = entry.findtext("a:title", default="", namespaces=ns).strip().replace("\n", " ")
        summary = entry.findtext("a:summary", default="", namespaces=ns).strip()

        published = entry.findtext("a:published", default="", namespaces=ns).strip()
        updated = entry.findtext("a:updated", default="", namespaces=ns).strip()

        authors = []
        for au in entry.findall("a:author", ns):
            name = au.findtext("a:name", default="", namespaces=ns).strip()
            if name:
                authors.append(name)

        categories = []
        for cat in entry.findall("a:category", ns):
            term = (cat.attrib.get("term") or "").strip()
            if term:
                categories.append(term)

        pdf_url = ""
        for link in entry.findall("a:link", ns):
            if link.attrib.get("title") == "pdf":
                pdf_url = (link.attrib.get("href") or "").strip()
                break

        out.append({
            "arxiv_id": arxiv_id,
            "title": title,
            "summary": summary,
            "authors": authors,
            "published": published,
            "updated": updated,
            "categories": categories,
            "pdf_url": pdf_url,
        })

    return out
