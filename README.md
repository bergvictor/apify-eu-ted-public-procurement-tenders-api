# EU & Norway TED Public Procurement Tenders API (eForms)

[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/et9lvzmhZh8/maxresdefault.jpg)](https://youtu.be/et9lvzmhZh8)
> **Watch the live walkthrough:** [EU & Norway TED Public Procurement Tenders API ($5/1k | eForms + n8n + MCP Demo)](https://youtu.be/et9lvzmhZh8)

Fast, zero-proxy **Official EU TED v3 Public Procurement Tender scraper** covering all 27 EU member states plus Norway, Iceland, and Liechtenstein — extract active public RFPs, buyer names & emails, CPV industry codes, estimated contract values, and submission deadlines at **`$5 / 1,000` tenders** (`$0.005/tender`, `$0/mo` minimum).

> **Try free & compare before you automate:**
> - **Free Live Browser Checker (zero signup):** [Free EU & Norway TED Tenders Lookup](https://vimplement-tools.pages.dev/eu-ted-tenders/)
> - **BOFU Comparison & Guide:** [GovCon & Public Tenders API Suite (EU TED + SAM.gov + USASpending)](https://vimplement-tools.pages.dev/govcon-tenders-api/) · [SAM.gov + EU TED Automated n8n Alerts Guide](https://vimplement-tools.pages.dev/guides/sam-gov-eu-ted-tenders-n8n-alerts/)
> - **Ecosystem & Setup:** [22 Free Tools](https://vimplement-tools.pages.dev) · [22 MIT n8n Workflows](https://vimplement-tools.pages.dev/n8n-templates/) · [22 Live APIs](https://apify.com/vimplement) · [Done-For-You 48h Pipeline Setup (`$299` flat)](https://vimplement-tools.pages.dev/dfy-setup/?preset=govcon)

## Why Use This API vs `$3,000–$12,000/yr` Mercell, Opic & TED Aggregators

| Feature | This Actor (`vimplement`) | Mercell / Opic / Aggregators | DIY TED v3 eForms Scripts |
| --- | --- | --- | --- |
| **Pricing** | **`$5 / 1,000` tenders** (`$0.005/tender`, `$0/mo`) | `$3,000–$12,000/yr` annual contract | Engineering & maintenance time |
| **Coverage & Source** | **27 EU states + Norway / EEA (official TED v3 API)** | Country-tiered seat packages | Raw TED v3 expert query syntax |
| **Proxies / API Keys** | **None required** | Enterprise login / paid API tier | Query schema & pagination handling |
| **Clean Normalized Fields** | **English-preferred title, buyer email, CPVs, value & deadline** | Web portal / CSV exports | Nested eForms XML/JSON parsing |
| **Delta Deduplication (`onlyNew`)** | **Built-in KV store (`eu-ted-seen`, dupes free)** | Email digests only | DIY state database |
| **MCP + n8n Native** | **Yes** (Official MCP Registry + MIT n8n workflows) | No native MCP | Custom HTTP glue |

## 10-Second Claude Code / Cursor MCP Setup

Add this to Claude Desktop, Claude Code, Cursor, VS Code, or Windsurf (or generate multi-Actor configs at **[vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/)**):

```json
{
  "mcpServers": {
    "eu-ted-tenders": {
      "type": "http",
      "url": "https://mcp.apify.com/?actors=vimplement/eu-ted-public-procurement-tenders-api",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

- **n8n Synchronous Endpoint:** `POST https://api.apify.com/v2/acts/vimplement~eu-ted-public-procurement-tenders-api/run-sync-get-dataset-items`
- **Done-For-You 48h Tender Pipeline (`$299` flat):** [Get daily EU/Nordic CPV alerts wired into Slack, HubSpot, Clay, or n8n](https://vimplement-tools.pages.dev/dfy-setup/?preset=govcon) — `$0` retainer.

## What This Actor Extracts

- **Official EU Publications Office TED v3 API:** Direct eForms structured JSON with zero browsers, zero proxies, and zero API keys required.
- **27 EU Countries + Norway / EEA:** Filter by ISO-3 `countries` (`NOR`, `SWE`, `DNK`, `DEU`, `FRA`, `NLD`, `FIN`, etc.), 8-digit `cpvCodes` (`72000000` IT/Software, `79000000` Consulting, `33000000` Medical, `45000000` Construction), full-text `query`, and `noticeTypes` (`cn-standard`, `pin-only`, `can-standard`).
- **Clean Normalized Fields:** English-preferred title (`eng` -> local fallback), public buyer name & country, buyer email (when published), deduplicated CPV codes, estimated value & currency, publication date, submission deadline, and direct `ted.europa.eu` detail & XML URLs.
- **Delta Monitoring (`onlyNew: true`):** Persists seen TED publication numbers in a named Apify Key-Value Store (`eu-ted-seen`) so daily scheduled GovTech/bid monitors only emit and charge for newly published tenders.

## Transparent Pay-Per-Event Pricing

- **Actor start:** `$0.001`
- **Per extracted tender (`tender-extracted`):** `$0.005` (`$5` per `1,000` tenders — already-seen `onlyNew` notices are free).

## Example Input

```json
{
  "countries": ["NOR", "SWE", "DNK"],
  "cpvCodes": ["72000000"],
  "noticeTypes": ["cn-standard"],
  "daysBack": 45,
  "activeOnly": true,
  "maxResults": 15
}
```

## Official Global MCP Registry & Interactive Setup Hubs

Connect this Actor alongside all **22 Live APIs** in seconds:

- **Official Global MCP Registry (`v1.22.0`):** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **Interactive MCP Config Generator:** [vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, and n8n.
- **22 Free MIT n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **22 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup live checkers including our [EU & Norway TED Tenders Lookup](https://vimplement-tools.pages.dev/eu-ted-tenders/).
- **Done-For-You 48h Pipeline Setup (`$299` flat):** [Book a custom GovTech / Slack / HubSpot / Clay / n8n setup](https://vimplement-tools.pages.dev/dfy-setup/?preset=govcon) — live in 48 hours, fixed price, no retainers.

---

### More Fast Zero-Proxy APIs by Victor (`vimplement` — 22 Live APIs)
- **[SAM.gov US Federal Contracts API](https://apify.com/vimplement/sam-gov-federal-contracts-api)** (`$5/1k`) — Active US RFPs & `.gov`/`.mil` officer emails
- **[USASpending.gov Federal Contract Awards API](https://apify.com/vimplement/usaspending-federal-contract-awards-api)** (`$5/1k`) — Awarded US contracts, prime winners & recompete dates
- **[Norway Brreg Company & CEO Registry](https://apify.com/vimplement/norway-brreg-company-lead-registry-scraper)** (`$5/1k`) — Official `data.brreg.no` firms & CEOs
- **[SEC Form D Startup Funding Leads](https://apify.com/vimplement/sec-form-d-startup-funding-leads-api)** (`$8/1k`) — Private USD rounds, CEOs & phones
- **[ClinicalTrials.gov Studies & PI Contacts](https://apify.com/vimplement/clinicaltrials-gov-studies-contacts-api)** (`$4/1k`) — Recruiting biotech trials & emails
- **[FDA 510(k) Medical Devices & Recalls](https://apify.com/vimplement/openfda-medical-devices-recalls-api)** (`$4/1k`) — Clearances & Class I recalls
- **[Browse all 22 Zero-Proxy Apify APIs](https://apify.com/vimplement)** — EU/US GovCon, SEC EDGAR, FDA, jobs, docs, lead gen & AI search
