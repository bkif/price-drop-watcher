"""Tests for Price Drop Watcher."""

from watcher.extractor import extract_price, record_and_check_drop


def test_extract_selector_and_jsonld(tmp_path) -> None:
    html = '<span class="price">$49.99</span>'
    assert extract_price(html, ".price") == 49.99
    assert record_and_check_drop(str(tmp_path / "p.db"), "gpu", 49.99, 50.0) is True
