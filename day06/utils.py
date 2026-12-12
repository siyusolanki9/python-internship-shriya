import math
import re


def _validate_non_negative_number(value, name):
    """Validate that value is a finite, non-negative number."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be an int or float")
    if not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    if value < 0:
        raise ValueError(f"{name} cannot be negative")


def ctr(clicks, impressions):
    """Return click-through rate as a percentage; impressions must be greater than zero."""
    _validate_non_negative_number(clicks, "clicks")
    _validate_non_negative_number(impressions, "impressions")
    if impressions == 0:
        raise ValueError("impressions must be greater than zero")
    if clicks > impressions:
        raise ValueError("clicks cannot be greater than impressions")
    return (clicks / impressions) * 100


def cpc(spend, clicks):
    """Return cost per click; clicks must be greater than zero."""
    _validate_non_negative_number(spend, "spend")
    _validate_non_negative_number(clicks, "clicks")
    if clicks == 0:
        raise ValueError("clicks must be greater than zero")
    return spend / clicks


def cpl(spend, leads):
    """Return cost per lead; leads must be greater than zero."""
    _validate_non_negative_number(spend, "spend")
    _validate_non_negative_number(leads, "leads")
    if leads == 0:
        raise ValueError("leads must be greater than zero")
    return spend / leads


def roi(revenue, cost):
    """Return return on investment as a percentage; cost must be greater than zero."""
    _validate_non_negative_number(revenue, "revenue")
    _validate_non_negative_number(cost, "cost")
    if cost == 0:
        raise ValueError("cost must be greater than zero")
    return ((revenue - cost) / cost) * 100


def slugify(text):
    """Convert text to a simple lowercase URL slug with hyphens."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def clean_keywords(items):
    """Return unique, trimmed, lowercase keywords in alphabetical order."""
    if not isinstance(items, (list, tuple, set)):
        raise TypeError("items must be a list, tuple, or set")

    cleaned = set()
    for item in items:
        if not isinstance(item, str):
            raise TypeError("every keyword must be a string")
        keyword = item.strip().lower()
        if keyword:
            cleaned.add(keyword)

    return sorted(cleaned)


def meta_title_ok(text):
    """Return True when a meta title has between 30 and 60 characters, inclusive."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    length = len(text.strip())
    return 30 <= length <= 60


def word_count(text):
    """Return the number of whitespace-separated words in text."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return len(text.split())
