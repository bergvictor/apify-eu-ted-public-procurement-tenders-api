"""Pure EU TED API v3 query building and eForms notice normalization helpers."""
from __future__ import annotations

import datetime as dt
from typing import Any


def _pick_lang_text(val: Any) -> str | None:
    if isinstance(val, str):
        return val.strip() or None
    if isinstance(val, list):
        for item in val:
            s = _pick_lang_text(item)
            if s:
                return s
        return None
    if isinstance(val, dict):
        for pref in ("eng", "nob", "nor", "swe", "dan", "deu", "fra"):
            if pref in val:
                s = _pick_lang_text(val[pref])
                if s:
                    return s
        for v in val.values():
            s = _pick_lang_text(v)
            if s:
                return s
    return None


def _first_str(val: Any) -> str | None:
    if isinstance(val, str):
        return val.strip() or None
    if isinstance(val, list):
        for item in val:
            if item is not None and str(item).strip():
                return str(item).strip()
    return None


def _first_float(val: Any) -> float | None:
    if isinstance(val, (int, float)):
        return float(val)
    if isinstance(val, list):
        for item in val:
            n = _first_float(item)
            if n is not None:
                return n
    if isinstance(val, str):
        try:
            return float(val.replace(",", "").strip())
        except ValueError:
            return None
    return None


def build_ted_query(
    *,
    days_back: int = 30,
    countries: list[str] | None = None,
    cpv_codes: list[str] | None = None,
    notice_types: list[str] | None = None,
    query: str = "",
    today: dt.date | None = None,
) -> str:
    ref = today or dt.date.today()
    start = (ref - dt.timedelta(days=max(1, days_back))).strftime("%Y%m%d")
    clauses = [f"publication-date >= {start}"]

    clean_countries = [c.strip().upper() for c in (countries or []) if c and c.strip()]
    if clean_countries:
        if len(clean_countries) == 1:
            clauses.append(f"buyer-country = {clean_countries[0]}")
        else:
            clauses.append("(" + " OR ".join(f"buyer-country = {c}" for c in clean_countries) + ")")

    clean_cpvs = [c.strip() for c in (cpv_codes or []) if c and c.strip()]
    if clean_cpvs:
        if len(clean_cpvs) == 1:
            clauses.append(f"classification-cpv = {clean_cpvs[0]}")
        else:
            clauses.append("(" + " OR ".join(f"classification-cpv = {c}" for c in clean_cpvs) + ")")

    clean_types = [t.strip().lower() for t in (notice_types or []) if t and t.strip()]
    if clean_types:
        if len(clean_types) == 1:
            clauses.append(f"notice-type = {clean_types[0]}")
        else:
            clauses.append("(" + " OR ".join(f"notice-type = {t}" for t in clean_types) + ")")

    q = (query or "").replace('"', "").strip()
    if q:
        clauses.append(f'FT ~ "{q}"')

    return " AND ".join(clauses) + " SORT BY publication-date DESC"


def normalize_notice(raw: dict[str, Any]) -> dict[str, Any]:
    pub_num = str(raw.get("publication-number") or "").strip()
    cpvs_raw = raw.get("classification-cpv") or []
    cpvs: list[str] = []
    for c in cpvs_raw if isinstance(cpvs_raw, list) else [cpvs_raw]:
        s = str(c).strip()
        if s and s not in cpvs:
            cpvs.append(s)

    countries_raw = raw.get("buyer-country") or []
    countries = [str(c).strip().upper() for c in (countries_raw if isinstance(countries_raw, list) else [countries_raw]) if str(c).strip()]

    emails_raw = raw.get("buyer-email") or []
    emails: list[str] = []
    for em in emails_raw if isinstance(emails_raw, list) else [emails_raw]:
        s = str(em).strip().lower()
        if s and "@" in s and s not in emails:
            emails.append(s)

    pub_date = _first_str(raw.get("publication-date"))
    deadline = _first_str(raw.get("deadline-receipt-tender-date-lot"))

    return {
        "publicationNumber": pub_num,
        "title": _pick_lang_text(raw.get("notice-title")) or "",
        "buyerName": _pick_lang_text(raw.get("buyer-name")),
        "buyerCountry": countries[0] if countries else None,
        "buyerCountries": countries,
        "buyerEmail": emails[0] if emails else None,
        "buyerEmails": emails,
        "noticeType": _first_str(raw.get("notice-type")),
        "procedureType": _first_str(raw.get("procedure-type")),
        "cpvCode": cpvs[0] if cpvs else None,
        "cpvCodes": cpvs[:10],
        "estimatedValue": (
            _first_float(raw.get("estimated-value-glo"))
            or _first_float(raw.get("estimated-value-proc"))
            or _first_float(raw.get("estimated-value-lot"))
        ),
        "currency": (
            _first_str(raw.get("estimated-value-cur-glo"))
            or _first_str(raw.get("estimated-value-cur-proc"))
            or _first_str(raw.get("estimated-value-cur-lot"))
        ),
        "publicationDate": pub_date[:10] if pub_date else None,
        "submissionDeadline": deadline[:10] if deadline else None,
        "tedUrl": f"https://ted.europa.eu/en/notice/-/detail/{pub_num}" if pub_num else None,
        "xmlUrl": f"https://ted.europa.eu/en/notice/{pub_num}/xml" if pub_num else None,
    }
