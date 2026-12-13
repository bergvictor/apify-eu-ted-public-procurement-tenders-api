import datetime as dt

from src.parser import build_ted_query, normalize_notice


def test_build_ted_query():
    q = build_ted_query(
        days_back=30,
        countries=["nor", "swe"],
        cpv_codes=["72000000"],
        notice_types=["cn-standard"],
        query="cloud",
        today=dt.date(2026, 12, 13),
    )
    assert "publication-date >= 20261113" in q
    assert "(buyer-country = NOR OR buyer-country = SWE)" in q
    assert "classification-cpv = 72000000" in q
    assert "notice-type = cn-standard" in q
    assert 'FT ~ "cloud"' in q


def test_normalize_notice():
    row = normalize_notice({
        "publication-number": "831871-2026",
        "publication-date": "2026-12-01+01:00",
        "notice-type": "cn-standard",
        "procedure-type": "open",
        "buyer-country": ["NOR"],
        "buyer-name": {"eng": ["Oslo Kommune"], "nob": ["Oslo kommune"]},
        "buyer-email": ["anskaffelser@oslo.kommune.no"],
        "notice-title": {"eng": "Norway – Cloud platform services", "nob": "Norge – Skyplattform"},
        "classification-cpv": ["72000000", "72222000", "72000000"],
        "deadline-receipt-tender-date-lot": ["2027-01-15+01:00"],
        "estimated-value-glo": [4500000],
        "estimated-value-cur-glo": ["NOK"],
    })
    assert row["publicationNumber"] == "831871-2026"
    assert row["title"] == "Norway – Cloud platform services"
    assert row["buyerName"] == "Oslo Kommune"
    assert row["buyerCountry"] == "NOR"
    assert row["buyerEmail"] == "anskaffelser@oslo.kommune.no"
    assert row["cpvCodes"] == ["72000000", "72222000"]
    assert row["estimatedValue"] == 4500000.0
    assert row["currency"] == "NOK"
    assert row["submissionDeadline"] == "2027-01-15"
    assert row["tedUrl"] == "https://ted.europa.eu/en/notice/-/detail/831871-2026"
