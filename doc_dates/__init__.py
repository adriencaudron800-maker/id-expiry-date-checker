"""Date sanity and validity checks for ID documents."""
import re
from datetime import date

__all__ = ["check_document_dates"]


def _d(iso):
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", iso)
    if not m:
        raise ValueError("expected YYYY-MM-DD, got %r" % iso)
    return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))


def _months_between(a, b):
    """Whole months from a to b (a <= b)."""
    months = (b.year - a.year) * 12 + (b.month - a.month)
    return months - 1 if b.day < a.day else months


def check_document_dates(issue, expiry, today, min_months=6, max_years=15):
    i, e, t = _d(issue), _d(expiry), _d(today)
    issues = []
    expired = e < t
    days_left = (e - t).days
    months_left = 0 if expired else _months_between(t, e)
    if e < i:
        issues.append("expiry date is before the issue date")
    if i > t:
        issues.append("issue date is in the future")
    if e >= i and _months_between(i, e) > max_years * 12:
        issues.append("validity span is longer than %d years" % max_years)
    return {
        "expired": expired,
        "days_left": days_left,
        "months_left": months_left,
        "meets_min_validity": (not expired) and months_left >= min_months,
        "issues": issues,
        "ok": not issues and not expired,
    }
