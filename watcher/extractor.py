"""Price extractor and SQLite history tracker."""

from __future__ import annotations

import json
import re
import sqlite3
from typing import Optional
from bs4 import BeautifulSoup


def extract_price(html: str, selector: Optional[str] = None) -> Optional[float]:
    soup = BeautifulSoup(html, "html.parser")
    if selector:
        el = soup.select_one(selector)
        if el:
            m = re.search(r"(\d+(?:\.\d+)?)", el.get_text())
            if m:
                return float(m.group(1))
    for script in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(script.string or "{}")
            offers = data.get("offers", {})
            if isinstance(offers, dict) and "price" in offers:
                return float(offers["price"])
        except Exception:
            continue
    return None


def record_and_check_drop(db_path: str, item: str, price: float, target: float) -> bool:
    conn = sqlite3.connect(db_path)
    conn.execute("CREATE TABLE IF NOT EXISTS prices (item TEXT, price REAL)")
    conn.execute("INSERT INTO prices VALUES (?, ?)", (item, price))
    conn.commit()
    conn.close()
    return price <= target
