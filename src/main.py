"""Apify Actor entry point for EU & Norway TED Public Procurement Tenders API."""
from __future__ import annotations

from typing import Any

import httpx
from apify import Actor

from .parser import build_ted_query, normalize_notice

TED_URL = "https://api.ted.europa.eu/v3/notices/search"
HEADERS = {
    "User-Agent": "VimplementEUTedAPI/1.0 (+https://apify.com/vimplement)",
    "Accept": "application/json",
    "Content-Type": "application/json",
}
FIELDS = [
    "publication-number",
    "publication-date",
    "notice-title",
    "buyer-name",
    "buyer-country",
    "buyer-email",
    "classification-cpv",
    "deadline-receipt-tender-date-lot",
    "estimated-value-glo",
    "estimated-value-cur-glo",
    "estimated-value-proc",
    "estimated-value-cur-proc",
    "estimated-value-lot",
    "estimated-value-cur-lot",
    "notice-type",
    "procedure-type",
]
SEEN_KEY = "SEEN_TED_PUBLICATION_NUMBERS"


async def main() -> None:
    async with Actor:
        inp = await Actor.get_input() or {}
        countries = [str(c).strip().upper() for c in (inp.get("countries") or []) if str(c).strip()]
        cpv_codes = [str(c).strip() for c in (inp.get("cpvCodes") or []) if str(c).strip()]
        notice_types = [str(t).strip().lower() for t in (inp.get("noticeTypes") or []) if str(t).strip()]
        query = str(inp.get("query") or "").strip()
        days_back = max(1, min(180, int(inp.get("daysBack", 30))))
        active_only = bool(inp.get("activeOnly", True))
        only_new = bool(inp.get("onlyNew", False))
        state_store_name = str(inp.get("stateStoreName") or "eu-ted-seen").strip() or "eu-ted-seen"
        max_results = max(1, min(500, int(inp.get("maxResults", 25))))

        seen_store = None
        seen_ids: set[str] = set()
        if only_new:
            seen_store = await Actor.open_key_value_store(name=state_store_name)
            prev = await seen_store.get_value(SEEN_KEY)
            if isinstance(prev, list):
                seen_ids = {str(x) for x in prev}

        ted_query = build_ted_query(
            days_back=days_back,
            countries=countries,
            cpv_codes=cpv_codes,
            notice_types=notice_types,
            query=query,
        )
        scope = "ACTIVE" if active_only else "ALL"

        final_rows: list[dict[str, Any]] = []
        local_seen: set[str] = set()
        page_size = min(100, max(25, max_results))
        max_pages = min(8, (max_results // page_size) + 2)
        total_matches = 0

        async with httpx.AsyncClient(headers=HEADERS, timeout=22.0) as client:
            for page in range(1, max_pages + 1):
                if len(final_rows) >= max_results:
                    break
                payload_req = {
                    "query": ted_query,
                    "fields": FIELDS,
                    "page": page,
                    "limit": page_size,
                    "scope": scope,
                }
                try:
                    r = await client.post(TED_URL, json=payload_req)
                    r.raise_for_status()
                    data = r.json()
                except Exception as exc:
                    Actor.log.warning(f"EU TED API error (page={page}): {exc}")
                    break

                if page == 1:
                    total_matches = int(data.get("totalNoticeCount") or 0)

                notices = data.get("notices") or []
                if not notices:
                    break

                for raw in notices:
                    row = normalize_notice(raw)
                    pnum = row.get("publicationNumber") or ""
                    if not pnum or pnum in local_seen or (only_new and pnum in seen_ids):
                        continue
                    local_seen.add(pnum)
                    final_rows.append(row)
                    if len(final_rows) >= max_results:
                        break

                if len(notices) < page_size:
                    break

        final_rows.sort(key=lambda r: str(r.get("publicationDate") or ""), reverse=True)
        if final_rows:
            await Actor.push_data(final_rows)
            try:
                await Actor.charge(event_name="tender-extracted", count=len(final_rows))
            except Exception:
                pass
            if only_new and seen_store is not None:
                seen_ids.update(r["publicationNumber"] for r in final_rows if r.get("publicationNumber"))
                await seen_store.set_value(SEEN_KEY, sorted(seen_ids)[-5000:])

        await Actor.set_value(
            "OUTPUT",
            {
                "ok": len(final_rows),
                "total": len(final_rows),
                "totalMatches": total_matches,
                "tedQuery": ted_query,
                "onlyNew": only_new,
            },
        )
